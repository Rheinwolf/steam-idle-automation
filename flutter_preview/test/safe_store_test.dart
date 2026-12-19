// Crash-safe storage + three-way merge (v3.4.2). Only artificial data in temp folders.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/safe_store.dart';

final _fixtures = '..${Platform.pathSeparator}tests${Platform.pathSeparator}fixtures${Platform.pathSeparator}shared';

Map<String, dynamic> _cases() =>
    jsonDecode(File('$_fixtures${Platform.pathSeparator}merge_cases.json').readAsStringSync()) as Map<String, dynamic>;

String? _python() {
  for (final exe in [Platform.environment['PYTHON_BIN'] ?? '', 'python3', 'python']) {
    if (exe.isEmpty) continue;
    try {
      final r = Process.runSync(exe, ['-c', 'import sys; print(sys.version_info[0])']);
      if (r.exitCode == 0 && '${r.stdout}'.trim() == '3') return exe;
    } catch (_) {
      // Not installed under that name; try the next one.
    }
  }
  return null;
}

void main() {
  late Directory tmp;
  setUp(() => tmp = Directory.systemTemp.createTempSync('sia_store_'));
  tearDown(() {
    SafeStore.renameOverride = null;
    if (tmp.existsSync()) tmp.deleteSync(recursive: true);
  });
  String p(String name) => '${tmp.path}${Platform.pathSeparator}$name';
  List<String> leftovers() => [
        for (final e in tmp.listSync())
          if (e.path.endsWith('.tmp') || e.path.endsWith('.lock')) e.path
      ];

  group('Shared merge fixture (same file as tests/test_safe_store.py)', () {
    test('dict cases', () {
      for (final c in (_cases()['dict_cases'] as List).cast<Map<String, dynamic>>()) {
        final got = SafeStore.mergeDict(
          c['base'] == null ? null : Map<String, dynamic>.from(c['base'] as Map),
          Map<String, dynamic>.from(c['ours'] as Map),
          Map<String, dynamic>.from(c['disk'] as Map),
        );
        expect(SafeStore.valuesEqual(got, c['expected']), isTrue, reason: '${c['name']}: $got');
      }
    });
    test('id set cases', () {
      for (final c in (_cases()['id_set_cases'] as List).cast<Map<String, dynamic>>()) {
        final base = c['base'] == null ? null : (c['base'] as List).cast<int>();
        expect(
          SafeStore.mergeIdSet(base, (c['ours'] as List).cast<int>(), (c['disk'] as List).cast<int>()),
          (c['expected'] as List).cast<int>(),
          reason: c['name'] as String,
        );
      }
    });
  });

  group('Atomic write', () {
    test('backup holds the previous valid version, exactly one .bak', () async {
      for (var i = 0; i < 10; i++) {
        await SafeStore.atomicWriteJson(p('config.json'), {'v': i});
      }
      expect(jsonDecode(File(p('config.json')).readAsStringSync()), {'v': 9});
      expect(jsonDecode(File(p('config.json.bak')).readAsStringSync()), {'v': 8});
      expect(tmp.listSync().map((e) => e.path.split(Platform.pathSeparator).last).toSet(),
          {'config.json', 'config.json.bak'});
    });

    test('damaged file never overwrites a good backup', () async {
      await SafeStore.atomicWriteJson(p('config.json'), {'v': 1});
      await SafeStore.atomicWriteJson(p('config.json'), {'v': 2});
      File(p('config.json')).writeAsStringSync('{ broken');
      await SafeStore.atomicWriteJson(p('config.json'), {'v': 3});
      expect(jsonDecode(File(p('config.json.bak')).readAsStringSync()), {'v': 1});
    });

    test('interrupted rename keeps the old file and leaves no temp file', () async {
      await SafeStore.atomicWriteJson(p('config.json'), {'v': 1});
      SafeStore.renameOverride = (_, __) async => throw const FileSystemException('simulated crash');
      await expectLater(SafeStore.atomicWriteJson(p('config.json'), {'v': 2}), throwsA(isA<FileSystemException>()));
      SafeStore.renameOverride = null;
      expect(jsonDecode(File(p('config.json')).readAsStringSync()), {'v': 1});
      expect(leftovers(), isEmpty);
    });

    test('savePatch reports failure instead of claiming success', () async {
      await SafeStore.atomicWriteJson(p('config.json'), {'max_parallel': 30});
      Object? reported;
      ConfigStore.onSaveError = (_, e) => reported = e;
      SafeStore.renameOverride = (_, __) async => throw const FileSystemException('disk full');
      final ok = await ConfigStore.savePatch({'max_parallel': 3}, customDir: tmp.path);
      SafeStore.renameOverride = null;
      ConfigStore.onSaveError = null;
      expect(ok, isFalse);
      expect(reported, isNotNull);
      expect(jsonDecode(File(p('config.json')).readAsStringSync()), {'max_parallel': 30});
    });

    test('stray temp cleanup removes only old own files', () async {
      final old = File(p('config.json.123.deadbeef.tmp'))..writeAsStringSync('x');
      old.setLastModifiedSync(DateTime.now().subtract(const Duration(hours: 2)));
      final fresh = File(p('config.json.123.cafebabe.tmp'))..writeAsStringSync('x');
      final foreign = File(p('foreign.tmp'))..writeAsStringSync('x');
      foreign.setLastModifiedSync(DateTime.now().subtract(const Duration(hours: 2)));
      expect(await SafeStore.cleanupStrayTempFiles(tmp.path), 1);
      expect(old.existsSync(), isFalse);
      expect(fresh.existsSync() && foreign.existsSync(), isTrue);
    });
  });

  group('Recovery', () {
    test('empty file -> backup used, damaged copy kept', () async {
      await SafeStore.atomicWriteJson(p('config.json'), {'v': 1});
      await SafeStore.atomicWriteJson(p('config.json'), {'v': 2});
      File(p('config.json')).writeAsStringSync('');
      expect(await SafeStore.readJson(p('config.json'), expect: (v) => v is Map), {'v': 1});
      expect(SafeStore.lastStatus(p('config.json')), SafeStore.statusRecovered);
      expect(File(p('config.json.corrupt')).existsSync(), isTrue);
    });

    test('invalid JSON without backup -> fallback + corrupt status', () async {
      File(p('done.json')).writeAsStringSync('[1, 2');
      expect(await SafeStore.readJson(p('done.json'), fallback: const <int>[]), const <int>[]);
      expect(SafeStore.lastStatus(p('done.json')), SafeStore.statusCorrupt);
    });

    test('loadReadOnly survives a damaged config.json and uses the backup', () async {
      await SafeStore.atomicWriteJson(p('config.json'), {'max_parallel': 7, 'steam_id': '76561190000000001'});
      await SafeStore.atomicWriteJson(p('config.json'), {'max_parallel': 8, 'steam_id': '76561190000000001'});
      File(p('config.json')).writeAsStringSync('{"max_parallel": ');
      final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(st.config.maxParallel, 7);
    });
  });

  group('Lock', () {
    test('stale lock is taken over, foreign fresh lock is not deleted', () async {
      final lock = File(p('config.json.lock'))..writeAsStringSync('python 999999 0\n');
      lock.setLastModifiedSync(DateTime.now().subtract(const Duration(minutes: 2)));
      await SafeStore.saveJsonMerged(p('config.json'), {'a': 1});
      expect(lock.existsSync(), isFalse);

      final fresh = File(p('done.json.lock'))..writeAsStringSync('python 1 0\n');
      final oldWait = SafeStore.lockWait;
      SafeStore.lockWait = const Duration(milliseconds: 200);
      await SafeStore.saveIdSetMerged(p('done.json'), [1]);
      SafeStore.lockWait = oldWait;
      expect(fresh.existsSync(), isTrue);
      expect(jsonDecode(File(p('done.json')).readAsStringSync()), [1]);
    });

    test('many parallel saves in one isolate keep every key', () async {
      await Future.wait([
        for (var i = 0; i < 20; i++) SafeStore.saveJsonMerged(p('config.json'), {'k$i': i}),
      ]);
      final data = jsonDecode(File(p('config.json')).readAsStringSync()) as Map;
      expect(data.length, 20);
      expect(leftovers(), isEmpty);
    });
  });

  group('Settings compatibility with the Python app (shared fixtures)', () {
    Future<void> copyFixture(String name) async {
      File(p('config.json')).writeAsStringSync(File('$_fixtures${Platform.pathSeparator}$name').readAsStringSync());
      SafeStore.forget(p('config.json'));
    }

    test('python-written file loads; python-only keys survive a Flutter save', () async {
      await copyFixture('config_python_written.json');
      final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path, asBaseline: true);
      expect(st.config.maxParallel, 29);
      expect(await ConfigStore.savePatch({'ui_theme': 'midnight'}, customDir: tmp.path), isTrue);
      final data = jsonDecode(File(p('config.json')).readAsStringSync()) as Map;
      expect(data['python_only_future_key'], {
        'kept': [1, 2, 3]
      });
      expect(data['debug_log_level'], 'all');
      expect(data['ui_theme'], 'midnight');
    });

    test('Python changes a key meanwhile; Flutter saves its whole form with the old value', () async {
      await copyFixture('config_flutter_written.json');
      await ConfigStore.loadReadOnly(overrideDir: tmp.path, asBaseline: true);
      final raw = jsonDecode(File(p('config.json')).readAsStringSync()) as Map<String, dynamic>;
      raw['max_parallel'] = 4; // the Python app
      raw['language'] = 'de';
      await SafeStore.atomicWriteJson(p('config.json'), raw);
      await ConfigStore.savePatch({'max_parallel': 12, 'skip_above_hours': 30.0}, customDir: tmp.path);
      final data = jsonDecode(File(p('config.json')).readAsStringSync()) as Map;
      expect(data['max_parallel'], 4);
      expect(data['skip_above_hours'], 30.0);
      expect(data['language'], 'de');
      expect(data['name_filter'], 'Ünïcødé 日本語');
    });

    test('legacy and invalid configs load without crashing', () async {
      await copyFixture('config_legacy_v1.json');
      var st = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(st.config.excluded, {730, 570, 440});
      await copyFixture('invalid_values.json');
      st = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(st.config.maxParallel, 32);
      expect(st.config.remotePort, 8765);
      expect(st.config.remoteEnabled, isFalse);
    });

    test('done list merges with the other app', () async {
      File(p('done.json')).writeAsStringSync('[1, 2]');
      SafeStore.forget(p('done.json'));
      final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path, asBaseline: true);
      final done = {...st.doneAppIds};
      File(p('done.json')).writeAsStringSync('[1, 2, 50]'); // Python finished game 50
      done.add(3);
      await ConfigStore.saveIdSet('done.json', done, customDir: tmp.path);
      expect(jsonDecode(File(p('done.json')).readAsStringSync()), [1, 2, 3, 50]);
      expect(done, {1, 2, 3, 50});
    });
  });

  group('Real interplay with the Python implementation', () {
    final py = _python();
    final src = Directory('..${Platform.pathSeparator}src').absolute.path;

    ProcessResult runPy(String code) => Process.runSync(py!, ['-c', code],
        environment: {'PYTHONPATH': src, 'PYTHONIOENCODING': 'utf-8'});

    test('Python saves one setting, Flutter another, both survive a restart of both', () async {
      final cfgPath = p('config.json').replaceAll('\\', '/');
      // 1: both apps are open; the Flutter form was filled from this file.
      File(p('config.json')).writeAsStringSync('{"language": "", "max_parallel": 30}');
      SafeStore.forget(p('config.json'));
      await ConfigStore.loadReadOnly(overrideDir: tmp.path, asBaseline: true);
      // 2: Python starts, loads, changes "language" and saves.
      var r = runPy('''
from pathlib import Path
from unittest import mock
from steam_idle import config as cfg
with mock.patch.object(cfg.credstore, "available", return_value=False):
    s = cfg.load_settings(Path("$cfgPath"))
    s.language = "en"
    cfg.save_settings(s, Path("$cfgPath"))
''');
      expect(r.exitCode, 0, reason: '${r.stderr}');
      // 3: Flutter (opened before, form loaded then) changes max_parallel, saves its form.
      await ConfigStore.savePatch({'max_parallel': 9, 'language': ''}, customDir: tmp.path);
      // Flutter had loaded language "" before Python changed it -> must keep "en".
      final data = jsonDecode(File(p('config.json')).readAsStringSync()) as Map;
      expect(data['max_parallel'], 9);
      // 5: both restart and read the file.
      r = runPy('''
from pathlib import Path
from unittest import mock
from steam_idle import config as cfg
with mock.patch.object(cfg.credstore, "available", return_value=False):
    s = cfg.load_settings(Path("$cfgPath"))
print(s.max_parallel, s.language)
''');
      expect(r.exitCode, 0, reason: '${r.stderr}');
      expect('${r.stdout}'.trim(), '9 en');
      final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(st.config.maxParallel, 9);
      expect(st.config.language, 'en');
    }, skip: py == null ? 'python3 not installed' : false);
  });
}
