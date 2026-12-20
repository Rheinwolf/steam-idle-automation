import 'dart:convert';
import 'dart:ffi';
import 'dart:io';
import 'dart:typed_data';

/// Secrets in `config.json` encrypted with the Windows login (DPAPI), v3.6.5.
///
/// Until v3.6.4 the Steam Web API key, the phone pairing code and secret, the AI
/// key and the IsThereAnyDeal key were written in plain text. On Windows both
/// apps now store them as `dpapi1:<base64>`, encrypted with `CryptProtectData`
/// and bound to the Windows user account. Other systems keep plain text.
///
/// Same prefix, entropy and base64 as `secret_box.py`, so a value sealed by one
/// app opens in the other. A sealed value is cached per plain text, so saving an
/// unchanged secret writes the same text again (DPAPI output is random and would
/// otherwise look like a change to the three-way merge of `config.json`).
/// Pure `dart:ffi` (no Flutter import), so `tool/secret_box_selftest.dart` runs on
/// a Windows runner.
abstract class SecretVault {
  Uint8List protect(Uint8List data);
  Uint8List unprotect(Uint8List blob);
}

class SecretBox {
  static const prefix = 'dpapi1:';
  static const entropy = 'SteamIdleAutomation/config-secrets/v1';
  static const keys = ['api_key', 'itad_key', 'remote_token', 'remote_pair_secret', 'ai_key'];

  static SecretVault? _vault;
  static bool _checked = false;
  static final Map<String, String> _cache = {};

  /// Tests can plug in their own vault; `null` = automatic (Windows only).
  static void setVault(SecretVault? v, {bool disableAuto = false}) {
    _vault = v;
    _checked = v != null || disableAuto;
    _cache.clear();
  }

  static SecretVault? get _v {
    if (!_checked) {
      _checked = true;
      if (Platform.isWindows) {
        try {
          _vault = WinDpapiVault();
        } catch (_) {
          _vault = null;
        }
      }
    }
    return _vault;
  }

  static bool get available => _v != null;

  static bool isSealed(Object? value) => value is String && value.startsWith(prefix);

  /// Plain text -> `dpapi1:…`. Empty, already sealed or no vault: unchanged.
  static String seal(String plain) {
    if (plain.isEmpty || isSealed(plain)) return plain;
    final v = _v;
    if (v == null) return plain;
    final hit = _cache[plain];
    if (hit != null) return hit;
    try {
      final sealed = prefix + base64.encode(v.protect(Uint8List.fromList(utf8.encode(plain))));
      _cache[plain] = sealed;
      return sealed;
    } catch (_) {
      return plain;
    }
  }

  /// `(plain text, ok)`; `ok` is false when a sealed value cannot be opened
  /// (other PC or Windows account, damaged, no vault) – the text is empty then.
  static (String, bool) open(Object? value) {
    if (value == null) return ('', true);
    if (value is! String) return ('$value', true);
    if (!isSealed(value)) return (value, true);
    final v = _v;
    if (v == null) return ('', false);
    try {
      final plain = utf8.decode(v.unprotect(base64.decode(value.substring(prefix.length))));
      _cache[plain] = value;
      return (plain, true);
    } catch (_) {
      return ('', false);
    }
  }

  /// Opens the secret keys of a config map in place; returns the keys that could not be opened.
  static List<String> openMap(Map<String, dynamic> data) {
    final failed = <String>[];
    for (final k in keys) {
      if (!data.containsKey(k)) continue;
      final (plain, ok) = open(data[k]);
      data[k] = plain;
      if (!ok) failed.add(k);
    }
    return failed;
  }

  /// Seals the plain-text secret keys of a config map in place (and returns it).
  static Map<String, dynamic> sealMap(Map<String, dynamic> data) {
    for (final k in keys) {
      final v = data[k];
      if (v is String && v.isNotEmpty && !isSealed(v)) data[k] = seal(v.trim());
    }
    return data;
  }

  /// True when a secret key holds plain text the vault could seal.
  static bool hasPlain(Map<String, dynamic> data) =>
      available && keys.any((k) => data[k] is String && (data[k] as String).isNotEmpty && !isSealed(data[k]));
}

// ---- crypt32 ----------------------------------------------------------------

final class _DataBlob extends Struct {
  @Uint32()
  external int cbData;
  external Pointer<Uint8> pbData;
}

typedef _ProtectN = Int32 Function(Pointer<_DataBlob>, Pointer<Uint16>, Pointer<_DataBlob>, Pointer<Void>,
    Pointer<Void>, Uint32, Pointer<_DataBlob>);
typedef _ProtectD = int Function(
    Pointer<_DataBlob>, Pointer<Uint16>, Pointer<_DataBlob>, Pointer<Void>, Pointer<Void>, int, Pointer<_DataBlob>);
typedef _UnprotectN = Int32 Function(Pointer<_DataBlob>, Pointer<Pointer<Uint16>>, Pointer<_DataBlob>,
    Pointer<Void>, Pointer<Void>, Uint32, Pointer<_DataBlob>);
typedef _UnprotectD = int Function(Pointer<_DataBlob>, Pointer<Pointer<Uint16>>, Pointer<_DataBlob>, Pointer<Void>,
    Pointer<Void>, int, Pointer<_DataBlob>);
typedef _LocalFreeN = Pointer<Void> Function(Pointer<Void>);
typedef _GetProcessHeapN = Pointer<Void> Function();
typedef _HeapAllocN = Pointer<Void> Function(Pointer<Void>, Uint32, IntPtr);
typedef _HeapAllocD = Pointer<Void> Function(Pointer<Void>, int, int);
typedef _HeapFreeN = Int32 Function(Pointer<Void>, Uint32, Pointer<Void>);
typedef _HeapFreeD = int Function(Pointer<Void>, int, Pointer<Void>);

class WinDpapiVault implements SecretVault {
  static const _uiForbidden = 0x1;

  WinDpapiVault() {
    final crypt = DynamicLibrary.open('crypt32.dll');
    final k32 = DynamicLibrary.open('kernel32.dll');
    _protect = crypt.lookupFunction<_ProtectN, _ProtectD>('CryptProtectData');
    _unprotect = crypt.lookupFunction<_UnprotectN, _UnprotectD>('CryptUnprotectData');
    _localFree = k32.lookupFunction<_LocalFreeN, _LocalFreeN>('LocalFree');
    _heap = k32.lookupFunction<_GetProcessHeapN, _GetProcessHeapN>('GetProcessHeap')();
    _alloc = k32.lookupFunction<_HeapAllocN, _HeapAllocD>('HeapAlloc');
    _heapFree = k32.lookupFunction<_HeapFreeN, _HeapFreeD>('HeapFree');
  }

  late final _ProtectD _protect;
  late final _UnprotectD _unprotect;
  late final _LocalFreeN _localFree;
  late final Pointer<Void> _heap;
  late final _HeapAllocD _alloc;
  late final _HeapFreeD _heapFree;

  Pointer<Void> _mem(int bytes, List<Pointer<Void>> owned) {
    final p = _alloc(_heap, 0x08, bytes < 1 ? 1 : bytes); // HEAP_ZERO_MEMORY
    if (p == nullptr) throw StateError('HeapAlloc failed');
    owned.add(p);
    return p;
  }

  Pointer<_DataBlob> _blob(List<int> data, List<Pointer<Void>> owned) {
    final buf = _mem(data.length, owned).cast<Uint8>();
    buf.asTypedList(data.length).setAll(0, data);
    final b = _mem(sizeOf<_DataBlob>(), owned).cast<_DataBlob>();
    b.ref
      ..cbData = data.length
      ..pbData = buf;
    return b;
  }

  Pointer<Uint16> _wide(String s, List<Pointer<Void>> owned) {
    final units = s.codeUnits;
    final p = _mem((units.length + 1) * 2, owned).cast<Uint16>();
    for (var i = 0; i < units.length; i++) {
      p[i] = units[i];
    }
    return p;
  }

  Uint8List _take(Pointer<_DataBlob> out) {
    final r = out.ref;
    try {
      return Uint8List.fromList(r.pbData.asTypedList(r.cbData));
    } finally {
      _localFree(r.pbData.cast());
    }
  }

  @override
  Uint8List protect(Uint8List data) {
    final owned = <Pointer<Void>>[];
    try {
      final out = _mem(sizeOf<_DataBlob>(), owned).cast<_DataBlob>();
      final ok = _protect(_blob(data, owned), _wide('SteamIdleAutomation', owned),
          _blob(ascii.encode(SecretBox.entropy), owned), nullptr, nullptr, _uiForbidden, out);
      if (ok == 0) throw StateError('CryptProtectData failed');
      return _take(out);
    } finally {
      for (final p in owned) {
        _heapFree(_heap, 0, p);
      }
    }
  }

  @override
  Uint8List unprotect(Uint8List blob) {
    final owned = <Pointer<Void>>[];
    try {
      final out = _mem(sizeOf<_DataBlob>(), owned).cast<_DataBlob>();
      final ok = _unprotect(
          _blob(blob, owned), nullptr, _blob(ascii.encode(SecretBox.entropy), owned), nullptr, nullptr, _uiForbidden, out);
      if (ok == 0) throw StateError('CryptUnprotectData failed');
      return _take(out);
    } finally {
      for (final p in owned) {
        _heapFree(_heap, 0, p);
      }
    }
  }
}
