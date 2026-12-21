import 'dart:convert';
import 'dart:io';
import 'dart:math';
import 'dart:typed_data';

import 'package:crypto/crypto.dart' as crypto;

import 'secret_box.dart';

/// The master key of the `sia1:` secrets and the system vault that guards it, v3.7.9.
///
/// Envelope principle: every secret of both apps is encrypted with AES-256-GCM
/// under ONE random 256-bit master key; only that key goes to the vault of the
/// system: Windows DPAPI, the macOS keychain (`security`), the Linux Secret
/// Service (`secret-tool`), otherwise a key file readable only for the user
/// (mode 0600, the settings say so).
///
/// Same `master_key.json`, folder and names as `key_vault.py`, so both apps use
/// the same key. A new key is only made while no `master_key.json` exists; when
/// the vault does not hand out the key (keychain locked), nothing new is made.
/// Pure `dart:io` (no Flutter import), so the self tests run with plain `dart`.
typedef VaultPair = (bool Function(Uint8List key) store, Uint8List? Function() load);

class MasterKey {
  static const fileName = 'master_key.json';
  static const format = 'sia-master-key';
  static const service = 'SteamIdleAutomation';
  static const account = 'master-key';
  static const keyBytes = 32;

  static Uint8List? _key;
  static String _vault = '';
  static String _error = '';
  static String? _dirOverride;
  static Map<String, VaultPair>? _vaultOverride;

  static String kidOf(List<int> key) =>
      crypto.sha256.convert([...utf8.encode('sia1-kid'), ...key]).toString().substring(0, 16);

  static String defaultDir() {
    final env = Platform.environment;
    final home = env['HOME'] ?? env['USERPROFILE'] ?? '.';
    if (Platform.isWindows) {
      final base = env['LOCALAPPDATA'] ?? '$home\\AppData\\Local';
      return '$base\\$service';
    }
    if (Platform.isMacOS) return '$home/Library/Application Support/$service';
    final xdg = env['XDG_CONFIG_HOME'];
    return '${(xdg == null || xdg.isEmpty) ? '$home/.config' : xdg}/$service';
  }

  /// `SIA_KEY_DIR` (CI self test) only counts inside the temp folder.
  static String keyDir() {
    if (_dirOverride != null) return _dirOverride!;
    final env = (Platform.environment['SIA_KEY_DIR'] ?? '').trim();
    if (env.isNotEmpty) {
      try {
        final real = Directory(env).resolveSymbolicLinksSync();
        final tmp = Directory.systemTemp.resolveSymbolicLinksSync();
        if (real.startsWith('$tmp${Platform.pathSeparator}')) return real;
      } catch (_) {}
    }
    return defaultDir();
  }

  static String keyFile() => '${keyDir()}${Platform.pathSeparator}$fileName';

  /// Tests: another folder (null = default). Forgets the loaded key.
  static void setKeyDir(String? dir) {
    _dirOverride = dir;
    reset();
  }

  /// Tests: replace the system vaults; null = real ones.
  static void setVaults(Map<String, VaultPair>? vaults) {
    _vaultOverride = vaults;
    reset();
  }

  static void reset() {
    _key = null;
    _vault = '';
    _error = '';
  }

  static String get lastError => _error;

  static String get vaultName {
    key();
    return _vault;
  }

  // ---- system vaults ----------------------------------------------------------

  /// The key travels in an environment variable of a short `sh` (never in the
  /// process list, which other users could read), then over stdin to the tool.
  static String? _sh(String script, {String keyHex = ''}) {
    try {
      final res = Process.runSync('/bin/sh', ['-c', script], environment: {'SIA_K': keyHex});
      return res.exitCode == 0 ? '${res.stdout}' : null;
    } catch (_) {
      return null;
    }
  }

  static bool _has(String tool) => _sh('command -v $tool >/dev/null 2>&1') != null;

  static Uint8List? _hex(String? out) {
    if (out == null) return null;
    final s = out.trim();
    if (s.length != keyBytes * 2) return null;
    final b = Uint8List(keyBytes);
    for (var i = 0; i < keyBytes; i++) {
      final v = int.tryParse(s.substring(i * 2, i * 2 + 2), radix: 16);
      if (v == null) return null;
      b[i] = v;
    }
    return b;
  }

  static String _toHex(List<int> b) => b.map((x) => x.toRadixString(16).padLeft(2, '0')).join();

  static bool _isolated() => _dirOverride == null && keyDir() != defaultDir();

  static Map<String, VaultPair> _systemVaults() {
    if (_vaultOverride != null) return _vaultOverride!;
    final vaults = <String, VaultPair>{};
    if (_isolated()) return vaults;
    if (Platform.isMacOS && _has('security')) {
      vaults['keychain'] = (
        (k) => _sh('printf "add-generic-password -U -a $account -s $service -w %s\\n" "\$SIA_K" | security -i',
                keyHex: _toHex(k)) !=
            null,
        () => _hex(_sh('security find-generic-password -a $account -s $service -w')),
      );
    }
    if (Platform.isLinux && _has('secret-tool')) {
      vaults['secret-service'] = (
        (k) => _sh('printf %s "\$SIA_K" | secret-tool store --label="Steam Idle Automation" service $service account $account',
                keyHex: _toHex(k)) !=
            null,
        () => _hex(_sh('secret-tool lookup service $service account $account')),
      );
    }
    return vaults;
  }

  // ---- master_key.json ----------------------------------------------------------

  /// Parsed file; `{}` while another process is still writing it; null when missing.
  static Map<String, dynamic>? _readFile(File f) {
    if (!f.existsSync()) return null;
    try {
      final data = jsonDecode(f.readAsStringSync());
      if (data is Map<String, dynamic> && data['format'] == format) return data;
    } catch (_) {}
    return {};
  }

  static (Uint8List?, String) _openEntry(Map<String, dynamic> data) {
    final vault = '${data['vault'] ?? ''}';
    final kid = '${data['kid'] ?? ''}';
    Uint8List? key;
    if (vault == 'dpapi') {
      final dp = SecretBox.legacyVault;
      if (dp == null) return (null, 'DPAPI is not available');
      try {
        final raw = '${data['key'] ?? ''}';
        key = dp.unprotect(base64.decode(raw.substring(raw.indexOf(':') + 1)));
      } catch (_) {
        return (null, 'DPAPI could not open the master key (other Windows account?)');
      }
    } else if (vault == 'file') {
      try {
        key = base64.decode('${data['key'] ?? ''}');
      } catch (_) {}
    } else if (vault == 'keychain' || vault == 'secret-service') {
      final pair = _systemVaults()[vault];
      if (pair == null) return (null, '$vault is not available');
      key = pair.$2();
      if (key == null) return (null, '$vault did not hand out the master key (locked?)');
    } else {
      return (null, "unknown vault '$vault'");
    }
    if (key == null || key.length != keyBytes || kidOf(key) != kid) {
      return (null, 'the master key does not match master_key.json');
    }
    return (key, '');
  }

  static (Uint8List?, String) _create(File f) {
    f.parent.createSync(recursive: true);
    try {
      f.createSync(exclusive: true);
    } on FileSystemException {
      return (null, ''); // someone else was faster
    }
    if (!Platform.isWindows) {
      try {
        Process.runSync('chmod', ['600', f.path]);
      } catch (_) {}
    }
    final rnd = Random.secure();
    final key = Uint8List.fromList(List.generate(keyBytes, (_) => rnd.nextInt(256)));
    final entry = <String, dynamic>{'format': format, 'version': 1, 'kid': kidOf(key)};
    var done = false;
    final dp = Platform.isWindows ? SecretBox.legacyVault : null;
    if (dp != null) {
      try {
        entry['vault'] = 'dpapi';
        entry['key'] = 'dpapi1:${base64.encode(dp.protect(key))}';
        done = true;
      } catch (_) {}
    }
    if (!done) {
      for (final e in _systemVaults().entries) {
        final back = e.value.$1(key) ? e.value.$2() : null;
        if (back != null && _toHex(back) == _toHex(key)) {
          entry['vault'] = e.key;
          entry.remove('key');
          done = true;
          break;
        }
      }
    }
    if (!done) {
      entry['vault'] = 'file';
      entry['key'] = base64.encode(key);
    }
    final sorted = Map.fromEntries(entry.entries.toList()..sort((a, b) => a.key.compareTo(b.key)));
    f.writeAsStringSync(const JsonEncoder.withIndent('  ').convert(sorted), flush: true);
    return (key, entry['vault'] as String);
  }

  static bool _stale(File f) {
    try {
      return DateTime.now().difference(f.lastModifiedSync()).inSeconds > 30;
    } catch (_) {
      return false;
    }
  }

  /// The master key (made on first use); null = the vault does not hand it out now.
  static Uint8List? key() {
    if (_key != null) return _key;
    final f = File(keyFile());
    for (var attempt = 0; attempt < 40; attempt++) {
      final data = _readFile(f);
      if (data == null) {
        try {
          final (k, vault) = _create(f);
          if (k != null) {
            _key = k;
            _vault = vault;
            _error = '';
            return k;
          }
        } catch (e) {
          _error = 'master_key.json could not be written: ${e.runtimeType}';
          return null;
        }
        continue;
      }
      if (data.isNotEmpty) {
        final (k, err) = _openEntry(data);
        _vault = '${data['vault'] ?? ''}';
        if (k != null) {
          _key = k;
          _error = '';
          return k;
        }
        _error = err;
        return null;
      }
      if (_stale(f)) {
        // Empty/broken for a long time: nothing was ever sealed with it -> start over.
        try {
          f.renameSync('${f.path}.broken');
        } catch (_) {
          break;
        }
        continue;
      }
      sleep(const Duration(milliseconds: 50));
    }
    if (_error.isEmpty) _error = 'master_key.json could not be read';
    return null;
  }
}
