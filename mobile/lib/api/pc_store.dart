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
      final list = (jsonDecode(raw) as List).whereType<Map>().map((m) => Pc.fromJson(m.cast<String, dynamic>())).toList();
      return [for (final p in list) await _watched(p)];
    } catch (_) {
      return [];
    }
  }

  Future<void> save(List<Pc> pcs) => _s.write(key: _key, value: jsonEncode(pcs.map((p) => p.toJson()).toList()));

  /// What the watch in the background knows about a PC (last event, last sign of life). It has a place of its own
  /// per PC since v4.7.7: the open line writes all the time and must never get in the way of the app's list of PCs.
  static String _watchKey(String id) => 'watch_$id';

  Future<Pc> _watched(Pc pc) async {
    final raw = await _s.read(key: _watchKey(pc.id));
    if (raw == null) return pc;
    final w = Pc.fromJson({...pc.toJson(), ...(jsonDecode(raw) as Map).cast<String, dynamic>()});
    return pc.copyWith(lastSeq: w.lastSeq, lastOkMs: w.lastOkMs, offlineAlerted: w.offlineAlerted);
  }

  Future<void> saveWatch(Pc pc) => _s.write(
      key: _watchKey(pc.id),
      value: jsonEncode({'lastSeq': pc.lastSeq, 'lastOkMs': pc.lastOkMs, 'offlineAlerted': pc.offlineAlerted}));

  Future<void> forgetWatch(String id) => _s.delete(key: _watchKey(id));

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
