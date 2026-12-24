import 'dart:convert';
import 'dart:ffi';
import 'dart:io';
import 'dart:math';
import 'dart:typed_data';

import 'package:pointycastle/export.dart';

import 'master_key.dart';

/// Secrets of both apps as `sia1:` AES-256-GCM, on every system (v3.7.9).
///
/// v3.6.5–v3.7.8 sealed them with Windows DPAPI only (`dpapi1:`, other systems
/// kept plain text). Now every secret is `sia1:<base64(nonce 12 | ciphertext | tag 16)>`,
/// AES-256-GCM (pointycastle, no own crypto) under the master key of
/// [MasterKey], whose only copy is guarded by the system vault. `dpapi1:` and
/// plain text of older versions open and are sealed again as `sia1:` on the next save.
///
/// Same prefix, associated data and base64 as `secret_box.py`, so a value sealed
/// by one app opens in the other. A sealed value is cached per plain text, so
/// saving an unchanged secret writes the same text again (every encryption uses a
/// new random nonce, which would otherwise look like a change to the merge).
/// Pure `dart:ffi`/`dart:io` (no Flutter import), so the self tests run with `dart`.
abstract class SecretVault {
  Uint8List protect(Uint8List data);
  Uint8List unprotect(Uint8List blob);
}

class SecretBox {
  static const prefix = 'sia1:';
  static const legacyPrefix = 'dpapi1:';
  static const aad = 'SteamIdleAutomation/sia1';
  static const nonceBytes = 12;
  static const entropy = 'SteamIdleAutomation/config-secrets/v1';
  static const keys = [
    'api_key', 'itad_key', 'igdb_client_secret', 'remote_token', 'remote_pair_secret', 'ai_key', 'sgdb_key', 'ladder_key',
    'free_sessionid', 'free_steam_login_secure', // v3.7.9: the Steam login cookies too
    'push_topic', 'push_token', // v4.3.1: whoever knows the channel can read along
    'remote_relay_access', 'remote_relay_key', // v4.5.9: the letter box for the road
  ];

  static SecretVault? _vault;
  static bool _checked = false;
  static final Map<String, String> _cache = {};
  static Uint8List? Function()? _keyOverride;

  /// Tests can plug in their own DPAPI; `null` = automatic (Windows only).
  static void setVault(SecretVault? v, {bool disableAuto = false}) {
    _vault = v;
    _checked = v != null || disableAuto;
    _cache.clear();
  }

  /// Tests: replace the master key source (null = [MasterKey]).
  static void setKeySource(Uint8List? Function()? source) {
    _keyOverride = source;
    _cache.clear();
  }

  static void clearCache() => _cache.clear();

  /// Windows DPAPI (opens `dpapi1:` values and guards the master key), null elsewhere.
  static SecretVault? get legacyVault {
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

  static Uint8List? _key() => _keyOverride != null ? _keyOverride!() : MasterKey.key();

  /// True when new secrets can be sealed (the master key is at hand).
  static bool get available => _key() != null;

  static bool isSealed(Object? value) =>
      value is String && (value.startsWith(prefix) || value.startsWith(legacyPrefix));

  /// Plain text or an old `dpapi1:` value: to be sealed as `sia1:`.
  static bool needsSeal(Object? value) => value is String && value.isNotEmpty && !value.startsWith(prefix);

  static Uint8List _random(int n) {
    final r = Random.secure();
    return Uint8List.fromList(List.generate(n, (_) => r.nextInt(256)));
  }

  static GCMBlockCipher _gcm(bool encrypt, Uint8List key, Uint8List nonce) => GCMBlockCipher(AESEngine())
    ..init(encrypt, AEADParameters(KeyParameter(key), 128, nonce, Uint8List.fromList(utf8.encode(aad))));

  static String encrypt(String plain, Uint8List key) {
    final nonce = _random(nonceBytes);
    final ct = _gcm(true, key, nonce).process(Uint8List.fromList(utf8.encode(plain)));
    return prefix + base64.encode([...nonce, ...ct]);
  }

  /// Throws when the value is damaged or sealed with another key.
  static String decrypt(String value, Uint8List key) {
    final raw = base64.decode(value.substring(prefix.length));
    if (raw.length < nonceBytes + 16) throw const FormatException('too short');
    final nonce = Uint8List.sublistView(raw, 0, nonceBytes);
    return utf8.decode(_gcm(false, key, nonce).process(Uint8List.sublistView(raw, nonceBytes)));
  }

  /// Plain text (or `dpapi1:`) -> `sia1:…`. Empty, already `sia1:` or no key: unchanged.
  static String seal(String plain) {
    if (plain.isEmpty || plain.startsWith(prefix)) return plain;
    final original = plain;
    if (plain.startsWith(legacyPrefix)) {
      final (opened, ok) = open(plain);
      if (!ok) return plain; // keep what cannot be opened here untouched
      if (opened.isEmpty) return '';
      plain = opened;
    }
    final key = _key();
    if (key == null) return original; // never turn a dpapi1: value into plain text
    final hit = _cache[plain];
    if (hit != null) return hit;
    try {
      final sealed = encrypt(plain, key);
      _cache[plain] = sealed;
      return sealed;
    } catch (_) {
      return original;
    }
  }

  /// `(plain text, ok)`; `ok` is false when a sealed value cannot be opened
  /// (other PC or account, damaged, vault locked) – the text is empty then.
  static (String, bool) open(Object? value) {
    if (value == null) return ('', true);
    if (value is! String) return ('$value', true);
    if (value.startsWith(prefix)) {
      final key = _key();
      if (key == null) return ('', false);
      try {
        final plain = decrypt(value, key);
        _cache[plain] = value;
        return (plain, true);
      } catch (_) {
        return ('', false);
      }
    }
    if (!value.startsWith(legacyPrefix)) return (value, true);
    final v = legacyVault;
    if (v == null) return ('', false);
    try {
      return (utf8.decode(v.unprotect(base64.decode(value.substring(legacyPrefix.length)))), true);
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

  /// Seals plain-text and `dpapi1:` secret keys of a config map in place (and returns it).
  static Map<String, dynamic> sealMap(Map<String, dynamic> data) {
    for (final k in keys) {
      final v = data[k];
      if (needsSeal(v)) data[k] = seal((v as String).startsWith(legacyPrefix) ? v : v.trim());
    }
    return data;
  }

  /// True when a secret key holds plain text or `dpapi1:` that can be sealed as `sia1:` now.
  static bool hasPlain(Map<String, dynamic> data) => keys.any((k) => needsSeal(data[k])) && available;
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
