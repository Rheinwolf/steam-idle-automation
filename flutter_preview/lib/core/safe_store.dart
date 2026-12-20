import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'debug_log.dart';
import 'readable_json.dart';

/// Crash-safe, merge-aware JSON storage — the Dart twin of
/// `src/steam_idle/safe_store.py` (same file names, same lock, same merge rules).
///
/// * Atomic replace: write `<name>.<pid>.<random>.tmp` in the same folder,
///   flush to disk, read back + validate, then rename over the real file.
/// * One rolling `<name>.bak` (only refreshed from a *valid* file).
/// * Recovery on load: damaged/empty file -> kept as `<name>.corrupt`, `.bak` used.
/// * Cross-process `<name>.lock` (exclusive create; stale after 30 s), shared with Python.
/// * Three-way merge against the values this process last loaded/saved, so a
///   setting changed meanwhile in the Python app is not overwritten.
///
/// The merge rules are pinned by `tests/fixtures/shared/merge_cases.json`,
/// run by both test suites.
class SafeStore {
  SafeStore._();

  static const lockSuffix = '.lock';
  static const backupSuffix = '.bak';
  static const corruptSuffix = '.corrupt';
  static const tmpSuffix = '.tmp';
  static Duration lockStale = const Duration(seconds: 30);
  static Duration lockWait = const Duration(seconds: 5);
  static const replaceRetries = 8;

  static const statusOk = 'ok';
  static const statusMissing = 'missing';
  static const statusRecovered = 'recovered';
  static const statusCorrupt = 'corrupt';

  static final Map<String, Object?> _baselines = {};
  static final Map<String, String> _lastStatus = {};
  static final Map<String, Future<void>> _queues = {};
  static final _rand = Random.secure();

  /// Test hook: replaces the final rename (simulate crashes / locked files).
  static Future<void> Function(File tmp, String target)? renameOverride;

  static String _key(String path) => File(path).absolute.path;

  static void _log(String level, String msg) {
    try {
      if (level == 'error') {
        DebugLogger.instance.error('store', msg);
      } else {
        DebugLogger.instance.warn('store', msg);
      }
    } catch (_) {
      // Logging must never break saving.
    }
  }

  // ------------------------------------------------------------------ equality / merge

  /// JSON-value equality where 1 == 1.0 (Python and Dart decode numbers differently).
  static bool valuesEqual(Object? a, Object? b) {
    if (a is bool || b is bool) return a == b;
    if (a is num && b is num) return a.toDouble() == b.toDouble();
    if (a is Map && b is Map) {
      if (a.length != b.length) return false;
      for (final k in a.keys) {
        if (!b.containsKey(k) || !valuesEqual(a[k], b[k])) return false;
      }
      return true;
    }
    if (a is List && b is List) {
      if (a.length != b.length) return false;
      for (var i = 0; i < a.length; i++) {
        if (!valuesEqual(a[i], b[i])) return false;
      }
      return true;
    }
    return a == b;
  }

  /// Three-way merge (see the Python docstring for the rules).
  static Map<String, dynamic> mergeDict(
    Map<String, dynamic>? base,
    Map<String, dynamic> ours,
    Map<String, dynamic>? disk,
  ) {
    final merged = <String, dynamic>{...?disk};
    final b = base ?? const <String, dynamic>{};
    ours.forEach((key, value) {
      if (b.containsKey(key) && merged.containsKey(key) && valuesEqual(b[key], value)) return;
      merged[key] = value;
    });
    return merged;
  }

  static List<int> mergeIdSet(Iterable<int>? base, Iterable<int> ours, Iterable<int>? disk) {
    final oursSet = ours.toSet();
    if (base == null) return oursSet.toList()..sort();
    final baseSet = base.toSet();
    final added = oursSet.difference(baseSet);
    final removed = baseSet.difference(oursSet);
    final out = disk?.toSet() ?? <int>{};
    out.addAll(added);
    out.removeAll(removed);
    return out.toList()..sort();
  }

  // ------------------------------------------------------------------ baselines

  static Object? _copy(Object? v) => v == null ? null : jsonDecode(jsonEncode(v));

  static void remember(String path, Object? data) => _baselines[_key(path)] = _copy(data);
  static Object? baseline(String path) => _copy(_baselines[_key(path)]);
  static void forget(String path) => _baselines.remove(_key(path));
  static String lastStatus(String path) => _lastStatus[_key(path)] ?? statusMissing;

  // ------------------------------------------------------------------ lock

  /// Runs [action] while holding `<path>.lock` (shared with the Python app).
  /// Calls inside one isolate are queued, so the same file is never written twice at once.
  static Future<T> withLock<T>(String path, Future<T> Function() action) {
    final key = _key(path);
    final previous = _queues[key] ?? Future<void>.value();
    final run = previous.then((_) => _locked(path, action));
    _queues[key] = run.then((_) {}, onError: (_) {});
    return run;
  }

  static Future<T> _locked<T>(String path, Future<T> Function() action) async {
    final lock = File('$path$lockSuffix');
    final owned = await _acquire(lock);
    try {
      return await action();
    } finally {
      if (owned) {
        try {
          if (await lock.exists()) await lock.delete();
        } catch (e) {
          _log('warn', 'Could not remove lock ${_name(lock.path)}: ${e.runtimeType}');
        }
      }
    }
  }

  static Future<bool> _acquire(File lock) async {
    final deadline = DateTime.now().add(lockWait);
    var delay = 20;
    try {
      await lock.parent.create(recursive: true);
    } catch (_) {
      // Folder creation failure surfaces again in the write itself.
    }
    while (true) {
      try {
        await lock.create(exclusive: true);
        await lock.writeAsString('dart $pid ${DateTime.now().millisecondsSinceEpoch / 1000}\n');
        return true;
      } on FileSystemException {
        try {
          if (await lock.exists()) {
            final age = DateTime.now().difference(await lock.lastModified());
            if (age > lockStale) {
              _log('warn', 'Taking over stale lock ${_name(lock.path)} (${age.inSeconds} s old)');
              await lock.delete();
              continue;
            }
          } else {
            continue;
          }
        } catch (_) {
          // Raced with the other app releasing it: just retry.
        }
      }
      if (DateTime.now().isAfter(deadline)) {
        _log('warn', 'Lock ${_name(lock.path)} still held after ${lockWait.inSeconds} s; saving anyway');
        return false;
      }
      await Future<void>.delayed(Duration(milliseconds: delay));
      delay = min(delay * 2, 250);
    }
  }

  // ------------------------------------------------------------------ write

  static String _name(String path) => path.split(RegExp(r'[\\/]')).last;

  static String _tmpName(String path) =>
      '$path.$pid.${_rand.nextInt(1 << 32).toRadixString(16).padLeft(8, '0')}$tmpSuffix';

  static Future<void> _rename(File tmp, String target) async {
    if (renameOverride != null) return renameOverride!(tmp, target);
    var delay = 50;
    for (var attempt = 0; attempt < replaceRetries; attempt++) {
      try {
        await tmp.rename(target); // replaces an existing target on Windows, Linux, macOS
        return;
      } on FileSystemException {
        // A virus scanner or cloud-sync client can hold the target for a moment.
        if (attempt == replaceRetries - 1) rethrow;
        await Future<void>.delayed(Duration(milliseconds: delay));
        delay = min(delay * 2, 1000);
      }
    }
  }

  static Future<bool> _isValid(File f) async {
    try {
      final text = await f.readAsString();
      if (text.trim().isEmpty) return false;
      jsonDecode(text);
      return true;
    } catch (_) {
      return false;
    }
  }

  static Future<void> _refreshBackup(File target) async {
    if (!await target.exists() || !await _isValid(target)) return;
    final bak = '${target.path}$backupSuffix';
    final tmp = File(_tmpName(bak));
    try {
      await tmp.writeAsBytes(await target.readAsBytes(), flush: true);
      await _rename(tmp, bak);
    } catch (e) {
      _log('warn', 'Backup of ${_name(target.path)} not refreshed: ${e.runtimeType}');
    } finally {
      try {
        if (await tmp.exists()) await tmp.delete();
      } catch (_) {
        // Stray temp file; removed by cleanupStrayTempFiles on a later start.
      }
    }
  }

  /// Writes [text] crash-safely. Throws [FileSystemException]/[FormatException];
  /// the previous file stays untouched then.
  static Future<void> atomicWriteText(String path, String text,
      {bool validateJson = true, bool keepBackup = true}) async {
    final target = File(path);
    final tmp = File(_tmpName(path));
    try {
      await target.parent.create(recursive: true);
      await tmp.writeAsString(text, flush: true);
      if (validateJson) jsonDecode(await tmp.readAsString());
      if (keepBackup) await _refreshBackup(target);
      await _rename(tmp, path);
    } catch (e) {
      _log('error', 'Saving ${_name(path)} failed (${e.runtimeType}: $e); previous file kept');
      rethrow;
    } finally {
      try {
        if (await tmp.exists()) await tmp.delete();
      } catch (_) {
        // See above.
      }
    }
  }

  /// Synchronous variant (no backup, no lock) for code paths that cannot await,
  /// e.g. saving a cache from `dispose`. Same temp-file + rename guarantee.
  static void atomicWriteTextSync(String path, String text, {bool validateJson = true}) {
    final tmp = File(_tmpName(path));
    try {
      File(path).parent.createSync(recursive: true);
      tmp.writeAsStringSync(text, flush: true);
      if (validateJson) jsonDecode(tmp.readAsStringSync());
      tmp.renameSync(path);
    } catch (e) {
      _log('error', 'Saving ${_name(path)} failed (${e.runtimeType}); previous file kept');
      rethrow;
    } finally {
      try {
        if (tmp.existsSync()) tmp.deleteSync();
      } catch (_) {
        // Removed by cleanupStrayTempFiles later.
      }
    }
  }

  /// Every JSON file of the app: readable, keys A to Z / 0 to infinity (v3.6.0,
  /// [indent] is ignored). Same layout as Python's `safe_store.dumps`.
  static String encode(Object? data, {String? indent = '  '}) => readableJson(data);

  /// Writes JSON crash-safely, always in the readable sorted layout. A ready [text]
  /// is parsed and laid out the same way, so no file can skip the sorting.
  static Future<void> atomicWriteJson(String path, Object? data,
          {String? indent = '  ', String? text, bool keepBackup = true}) =>
      atomicWriteText(path, encode(data ?? (text == null ? null : jsonDecode(text))), keepBackup: keepBackup);

  // ------------------------------------------------------------------ read

  /// Loads JSON; damaged/empty -> `.corrupt` copy + `.bak` fallback. Never throws.
  static Future<Object?> readJson(String path, {Object? fallback, bool Function(Object?)? expect}) async {
    final key = _key(path);
    final file = File(path);
    final bak = File('$path$backupSuffix');
    Future<Object?> parse(File f) async {
      final v = jsonDecode(await f.readAsString());
      if (expect != null && !expect(v)) throw const FormatException('unexpected structure');
      return v;
    }

    if (!await file.exists()) {
      if (await bak.exists()) {
        try {
          final v = await parse(bak);
          _lastStatus[key] = statusRecovered;
          _log('warn', '${_name(path)} was missing; restored the values from ${_name(bak.path)}');
          return v;
        } catch (_) {
          // Unusable backup: treated like a missing file.
        }
      }
      _lastStatus[key] = statusMissing;
      return fallback;
    }
    String reason;
    try {
      final v = await parse(file);
      _lastStatus[key] = statusOk;
      return v;
    } catch (e) {
      reason = e.runtimeType.toString();
    }
    try {
      await File('$path$corruptSuffix').writeAsBytes(await file.readAsBytes(), flush: true);
    } catch (e) {
      _log('warn', 'Could not keep a copy of damaged ${_name(path)}: ${e.runtimeType}');
    }
    try {
      final v = await parse(bak);
      _lastStatus[key] = statusRecovered;
      _log('warn',
          '${_name(path)} was damaged ($reason); kept it as ${_name(path)}$corruptSuffix and used ${_name(bak.path)}');
      return v;
    } catch (_) {
      _lastStatus[key] = statusCorrupt;
      _log('error', '${_name(path)} is damaged ($reason) and no usable backup exists');
      return fallback;
    }
  }

  // ------------------------------------------------------------------ merged saves

  static Future<Map<String, dynamic>> saveJsonMerged(
    String path,
    Map<String, dynamic> ours, {
    Map<String, dynamic> Function(Map<String, dynamic>)? transform,
  }) {
    return withLock(path, () async {
      final raw = await readJson(path, fallback: <String, dynamic>{}, expect: (v) => v is Map);
      final disk = lastStatus(path) == statusCorrupt || raw is! Map
          ? <String, dynamic>{}
          : Map<String, dynamic>.from(raw);
      final base = baseline(path);
      var merged = mergeDict(base is Map ? Map<String, dynamic>.from(base) : null, ours, disk);
      if (transform != null) merged = transform(merged);
      await atomicWriteJson(path, merged);
      final newBase = base is Map ? Map<String, dynamic>.from(base) : <String, dynamic>{};
      newBase.addAll(ours);
      remember(path, newBase);
      return merged;
    });
  }

  static Future<List<int>> saveIdSetMerged(String path, Iterable<int> ours) {
    return withLock(path, () async {
      final raw = await readJson(path, fallback: const [], expect: (v) => v is List);
      final disk = <int>[
        if (raw is List)
          for (final v in raw)
            if (int.tryParse('$v') != null) int.parse('$v'),
      ];
      final base = baseline(path);
      final merged = mergeIdSet(
        base is List ? [for (final v in base) int.parse('$v')] : null,
        ours,
        disk,
      );
      await atomicWriteJson(path, merged);
      remember(path, merged);
      return merged;
    });
  }

  /// Removes `<name>.<pid>.<hex>.tmp` leftovers of crashed saves older than [olderThan].
  static Future<int> cleanupStrayTempFiles(String folder, {Duration olderThan = const Duration(hours: 1)}) async {
    var removed = 0;
    final dir = Directory(folder);
    if (!await dir.exists()) return 0;
    final now = DateTime.now();
    try {
      await for (final e in dir.list()) {
        if (e is! File || !e.path.endsWith(tmpSuffix)) continue;
        final parts = _name(e.path).split('.');
        if (parts.length < 4 || int.tryParse(parts[parts.length - 3]) == null) continue;
        try {
          if (now.difference(await e.lastModified()) > olderThan) {
            await e.delete();
            removed++;
          }
        } catch (_) {
          // In use by the other app right now: next start.
        }
      }
    } catch (_) {
      return removed;
    }
    return removed;
  }
}
