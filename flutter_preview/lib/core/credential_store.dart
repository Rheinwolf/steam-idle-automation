import 'dart:convert';
import 'dart:ffi';
import 'dart:io';
import 'dart:typed_data';

/// Steam web cookies in the Windows Credential Manager instead of `config.json`.
///
/// Free Packages needs two Steam cookies (`sessionid`, `steamLoginSecure`).
/// Before v3.0.7 they were written in plain text into `config.json`. On
/// Windows both apps now keep them in the Credential Manager (encrypted with
/// the Windows login) and leave empty strings in the file. Same entry and
/// JSON blob as `credstore.py`, so a login made in one app works in the other.
/// Pure `dart:ffi` (no Flutter import), so `tool/credstore_selftest.dart`
/// can test it on a Windows runner.
abstract class CredentialBackend {
  Uint8List? read(String target);
  bool write(String target, Uint8List blob);
  bool delete(String target);
}

class CredentialStore {
  static const target = 'SteamIdleAutomation/FreePackagesCookies';
  static const userName = 'steam';
  static const maxBlob = 2560; // CRED_MAX_CREDENTIAL_BLOB_SIZE

  static CredentialBackend? _backend;
  static bool _checked = false;

  /// Tests can plug in their own store; `null` = automatic (Windows only).
  static void setBackend(CredentialBackend? b) {
    _backend = b;
    _checked = b != null;
  }

  static CredentialBackend? get _b {
    if (!_checked) {
      _checked = true;
      if (Platform.isWindows) {
        try {
          _backend = WinCredBackend();
        } catch (_) {
          _backend = null;
        }
      }
    }
    return _backend;
  }

  static bool get available => _b != null;

  static Uint8List encode(String sessionId, String steamLoginSecure) => Uint8List.fromList(utf8.encode(
      jsonEncode({'version': 1, 'sessionid': sessionId, 'steamLoginSecure': steamLoginSecure})));

  static (String, String) decode(Uint8List? blob) {
    if (blob == null || blob.isEmpty) return ('', '');
    try {
      final raw = jsonDecode(utf8.decode(blob));
      if (raw is! Map) return ('', '');
      return ('${raw['sessionid'] ?? ''}'.trim(), '${raw['steamLoginSecure'] ?? ''}'.trim());
    } catch (_) {
      return ('', '');
    }
  }

  static (String, String) loadCookies() {
    final b = _b;
    if (b == null) return ('', '');
    try {
      return decode(b.read(target));
    } catch (_) {
      return ('', '');
    }
  }

  /// Stores both cookies (deletes the entry when both are empty). False = not stored.
  static bool saveCookies(String sessionId, String steamLoginSecure) {
    final b = _b;
    if (b == null) return false;
    final sid = sessionId.trim(), sec = steamLoginSecure.trim();
    try {
      if (sid.isEmpty && sec.isEmpty) {
        b.delete(target);
        return true;
      }
      final blob = encode(sid, sec);
      if (blob.length > maxBlob) return false;
      return b.write(target, blob);
    } catch (_) {
      return false;
    }
  }

  /// `config.json` map in, map out: Windows fills the cookies from the
  /// Credential Manager; plain-text cookies of an older file are moved there.
  /// Returns `true` when the file content changed and must be written back.
  static bool applyOnLoad(Map<String, dynamic> raw) {
    if (!available) return false;
    final fileSid = '${raw['free_sessionid'] ?? ''}'.trim();
    final fileSec = '${raw['free_steam_login_secure'] ?? ''}'.trim();
    if (fileSid.isNotEmpty || fileSec.isNotEmpty) {
      return saveCookies(fileSid, fileSec);
    }
    final (sid, sec) = loadCookies();
    if (sid.isNotEmpty || sec.isNotEmpty) {
      raw['free_sessionid'] = sid;
      raw['free_steam_login_secure'] = sec;
    }
    return false;
  }

  /// Before `config.json` is written: cookie keys in [patch] go to the
  /// Credential Manager and are blanked in the patch. A patch with only one of
  /// the two cookies keeps the other one from the store.
  static void applyOnSave(Map<String, dynamic> patch) {
    if (!available) return;
    if (!patch.containsKey('free_sessionid') && !patch.containsKey('free_steam_login_secure')) return;
    final (oldSid, oldSec) = loadCookies();
    final sid = patch.containsKey('free_sessionid') ? '${patch['free_sessionid'] ?? ''}' : oldSid;
    final sec = patch.containsKey('free_steam_login_secure') ? '${patch['free_steam_login_secure'] ?? ''}' : oldSec;
    if (saveCookies(sid, sec)) {
      if (patch.containsKey('free_sessionid')) patch['free_sessionid'] = '';
      if (patch.containsKey('free_steam_login_secure')) patch['free_steam_login_secure'] = '';
    }
  }
}

// ---- advapi32 -------------------------------------------------------------

final class _FileTime extends Struct {
  @Uint32()
  external int low;
  @Uint32()
  external int high;
}

final class _CredentialW extends Struct {
  @Uint32()
  external int flags;
  @Uint32()
  external int type;
  external Pointer<Uint16> targetName;
  external Pointer<Uint16> comment;
  external _FileTime lastWritten;
  @Uint32()
  external int credentialBlobSize;
  external Pointer<Uint8> credentialBlob;
  @Uint32()
  external int persist;
  @Uint32()
  external int attributeCount;
  external Pointer<Void> attributes;
  external Pointer<Uint16> targetAlias;
  external Pointer<Uint16> userName;
}

typedef _CredReadN = Int32 Function(Pointer<Uint16>, Uint32, Uint32, Pointer<Pointer<_CredentialW>>);
typedef _CredReadD = int Function(Pointer<Uint16>, int, int, Pointer<Pointer<_CredentialW>>);
typedef _CredWriteN = Int32 Function(Pointer<_CredentialW>, Uint32);
typedef _CredWriteD = int Function(Pointer<_CredentialW>, int);
typedef _CredDeleteN = Int32 Function(Pointer<Uint16>, Uint32, Uint32);
typedef _CredDeleteD = int Function(Pointer<Uint16>, int, int);
typedef _CredFreeN = Void Function(Pointer<Void>);
typedef _CredFreeD = void Function(Pointer<Void>);
typedef _GetProcessHeapN = Pointer<Void> Function();
typedef _HeapAllocN = Pointer<Void> Function(Pointer<Void>, Uint32, IntPtr);
typedef _HeapAllocD = Pointer<Void> Function(Pointer<Void>, int, int);
typedef _HeapFreeN = Int32 Function(Pointer<Void>, Uint32, Pointer<Void>);
typedef _HeapFreeD = int Function(Pointer<Void>, int, Pointer<Void>);

class WinCredBackend implements CredentialBackend {
  static const _credTypeGeneric = 1;
  static const _persistLocalMachine = 2;

  WinCredBackend() {
    final adv = DynamicLibrary.open('advapi32.dll');
    final k32 = DynamicLibrary.open('kernel32.dll');
    _read = adv.lookupFunction<_CredReadN, _CredReadD>('CredReadW');
    _write = adv.lookupFunction<_CredWriteN, _CredWriteD>('CredWriteW');
    _delete = adv.lookupFunction<_CredDeleteN, _CredDeleteD>('CredDeleteW');
    _free = adv.lookupFunction<_CredFreeN, _CredFreeD>('CredFree');
    _heap = k32.lookupFunction<_GetProcessHeapN, _GetProcessHeapN>('GetProcessHeap')();
    _alloc = k32.lookupFunction<_HeapAllocN, _HeapAllocD>('HeapAlloc');
    _heapFree = k32.lookupFunction<_HeapFreeN, _HeapFreeD>('HeapFree');
  }

  late final _CredReadD _read;
  late final _CredWriteD _write;
  late final _CredDeleteD _delete;
  late final _CredFreeD _free;
  late final Pointer<Void> _heap;
  late final _HeapAllocD _alloc;
  late final _HeapFreeD _heapFree;

  Pointer<Void> _mem(int bytes) {
    final p = _alloc(_heap, 0x08, bytes); // HEAP_ZERO_MEMORY
    if (p == nullptr) throw StateError('HeapAlloc failed');
    return p;
  }

  Pointer<Uint16> _wide(String s, List<Pointer<Void>> owned) {
    final units = s.codeUnits;
    final p = _mem((units.length + 1) * 2).cast<Uint16>();
    for (var i = 0; i < units.length; i++) {
      p[i] = units[i];
    }
    owned.add(p.cast());
    return p;
  }

  void _release(List<Pointer<Void>> owned) {
    for (final p in owned) {
      _heapFree(_heap, 0, p);
    }
  }

  @override
  Uint8List? read(String target) {
    final owned = <Pointer<Void>>[];
    try {
      final out = _mem(sizeOf<Pointer<Void>>()).cast<Pointer<_CredentialW>>();
      owned.add(out.cast());
      if (_read(_wide(target, owned), _credTypeGeneric, 0, out) == 0) return null;
      final cred = out.value;
      try {
        final c = cred.ref;
        final n = c.credentialBlobSize;
        return n == 0 ? Uint8List(0) : Uint8List.fromList(c.credentialBlob.asTypedList(n));
      } finally {
        _free(cred.cast());
      }
    } finally {
      _release(owned);
    }
  }

  @override
  bool write(String target, Uint8List blob) {
    final owned = <Pointer<Void>>[];
    try {
      final cred = _mem(sizeOf<_CredentialW>()).cast<_CredentialW>();
      owned.add(cred.cast());
      final data = _mem(blob.isEmpty ? 1 : blob.length).cast<Uint8>();
      owned.add(data.cast());
      data.asTypedList(blob.length).setAll(0, blob);
      cred.ref
        ..type = _credTypeGeneric
        ..targetName = _wide(target, owned)
        ..comment = _wide('Steam Idle Automation - Free Packages login cookies', owned)
        ..credentialBlobSize = blob.length
        ..credentialBlob = data
        ..persist = _persistLocalMachine
        ..userName = _wide(CredentialStore.userName, owned);
      return _write(cred, 0) != 0;
    } finally {
      _release(owned);
    }
  }

  @override
  bool delete(String target) {
    final owned = <Pointer<Void>>[];
    try {
      return _delete(_wide(target, owned), _credTypeGeneric, 0) != 0;
    } finally {
      _release(owned);
    }
  }
}
