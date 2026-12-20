import 'dart:convert';

import 'package:flutter_secure_storage/flutter_secure_storage.dart';

import 'app_prefs.dart';
import 'models.dart';

/// The paired PCs (address, port, pairing code), kept in the phone's safe:
/// Keychain on the iPhone, Keystore-encrypted storage on Android – as
/// docs/REMOTE_API.md asks for. Even a copy of the app's files is useless without the chip's key.
class PcStore {
  PcStore([FlutterSecureStorage? storage])
      : _s = storage ??
            const FlutterSecureStorage(
              iOptions: IOSOptions(accessibility: KeychainAccessibility.first_unlock),
            );

  final FlutterSecureStorage _s;
  static const _key = 'pcs_v1';

  Future<List<Pc>> load() async {
    try {
      final raw = await _s.read(key: _key);
      if (raw == null || raw.isEmpty) return [];
      return (jsonDecode(raw) as List).whereType<Map>().map((m) => Pc.fromJson(m.cast<String, dynamic>())).toList();
    } catch (_) {
      return [];
    }
  }

  Future<void> save(List<Pc> pcs) => _s.write(key: _key, value: jsonEncode(pcs.map((p) => p.toJson()).toList()));

  static const _prefsKey = 'prefs_v1';

  /// Settings of the app itself (start screen, hidden PCs), v3.6.5.
  Future<AppPrefs> loadPrefs() async {
    try {
      final raw = await _s.read(key: _prefsKey);
      if (raw == null || raw.isEmpty) return const AppPrefs();
      final j = jsonDecode(raw);
      return j is Map ? AppPrefs.fromJson(j.cast<String, dynamic>()) : const AppPrefs();
    } catch (_) {
      return const AppPrefs();
    }
  }

  Future<void> savePrefs(AppPrefs prefs) => _s.write(key: _prefsKey, value: jsonEncode(prefs.toJson()));

  Future<void> update(String id, Pc Function(Pc) change) async {
    final list = await load();
    await save([for (final p in list) p.id == id ? change(p) : p]);
  }
}
