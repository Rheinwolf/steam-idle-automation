// v4.6.3: going back to an older version, and the mark of versions that are not finished.
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/changelog_view.dart';
import 'package:steam_idle_preview/core/changelog.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/update_auto.dart';
import 'package:steam_idle_preview/core/updater.dart';
import 'package:steam_idle_preview/core/version_back.dart';
import 'package:steam_idle_preview/theme.dart';
import 'package:steam_idle_preview/version_back_dialog.dart';

final _shared = jsonDecode(File('../tests/fixtures/shared/version_back.json').readAsStringSync()) as Map<String, dynamic>;
List<Map<String, dynamic>> _cases(String name) => (_shared[name] as List).cast<Map<String, dynamic>>();
List<String> _names(Object? v) => (v as List).cast<String>();
UpdateInfo _r(String version, {bool unfinished = false}) => UpdateInfo(version: version, pageUrl: 'https://x', unfinished: unfinished);

void main() {
  group('rules shared with the Python app', () {
    test('which versions, which warnings', () {
      expect(VersionBack.waitSeconds, _shared['wait_seconds']);
      for (final c in _cases('possible')) {
        expect(VersionBack.possible(c['version'] as String, c['installed'] as String, _names(c['unfinished'])), c['want'], reason: '$c');
      }
      for (final c in _cases('warnings')) {
        expect(VersionBack.warnings(c['version'] as String, swap: c['swap'] as bool), c['want'], reason: '$c');
      }
    });

    test('marks', () {
      const words = {'upd_log_is_new': 'new', 'upd_log_installed': 'installed', 'upd_log_preview': 'Preview'};
      for (final c in _cases('marks')) {
        final got = ChangeLogs.mark(c['version'] as String, [for (final v in _names(c['unfinished'])) _r(v, unfinished: true)],
            c['installed'] as String, (k) => words[k]!);
        expect(got, c['want'], reason: '$c');
      }
      expect(ChangeLogs.newest([_r('4.6.5'), _r('4.6.10'), _r('4.6.4')], '4.6.4'), '4.6.10');
      expect(ChangeLogs.newest(const [], '4.6.4'), '4.6.4');
    });

    test('settings on the way down and up', () {
      for (final c in _cases('held')) {
        expect(VersionBack.held(c['config'] as Map<String, dynamic>, c['choice'] as String), c['want'], reason: '$c');
      }
      for (final c in _cases('round_trips')) {
        final note = VersionBack.makeNote(c['before'] as Map<String, dynamic>, '4.0.0', c['choice'] as String, '4.6.4');
        expect(VersionBack.filled(c['after'] as Map<String, dynamic>, note), c['want'], reason: '${c['name']}');
      }
      final s = _shared['second_step'] as Map<String, dynamic>;
      expect(
          VersionBack.makeNote(s['config'] as Map<String, dynamic>, s['to'] as String, 'stay', s['installed'] as String,
              s['old'] as Map<String, dynamic>),
          s['want']);
      for (final c in _cases('due')) {
        expect(VersionBack.due({'from': c['from']}, c['installed'] as String), c['want'], reason: '$c');
      }
    });
  });

  test('options', () {
    final o = AppUpdater.normalize({'update_back_updates': 'nonsense', 'update_back_keep': 900});
    expect((o['update_back_updates'], o['update_back_backup'], o['update_back_keep']), ('stay', true, 50));
    expect(updateFits('update_back_keep', {...o, 'update_back_backup': false}), isFalse);
    expect(updateFits('update_back_updates', o), isTrue);
  });

  group('files', () {
    late Directory dir;
    String at(String rel) => '${dir.path}/$rel';
    String plain(String path) => path.replaceAll(r'\', '/'); // Windows
    void put(String rel, String text) => File(at(rel))
      ..createSync(recursive: true)
      ..writeAsStringSync(text);
    Map<String, dynamic> config() => jsonDecode(File(at('config.json')).readAsStringSync()) as Map<String, dynamic>;
    setUp(() => dir = Directory.systemTemp.createTempSync('sia_back_'));
    tearDown(() => dir.deleteSync(recursive: true));

    test('the copy has settings and lists, no login profile and no older copies', () async {
      for (final f in [
        'config.json', 'done.json', 'accounts/1/config.json', 'steam_login_profile/x', 'accounts/1/steam_login_profile/x',
        'resume.json', 'update_handoff_flutter.json', 'somebody.txt', //
      ]) {
        put(f, '{}');
      }
      for (var day = 1; day < 5; day++) {
        put('version_backups/v4.0.$day-2026010$day-000000/config.json', '{}');
      }
      put('version_backups/my own/keep.txt', 'x');
      final now = DateTime(2026, 12, 24, 1, 2, 3);
      final made = await VersionBack.backup(dir.path, '4.6.4', keep: 3, now: now);
      expect(plain(made), plain(at('version_backups/v4.6.4-20261224-010203')));
      final got = [
        for (final f in Directory(made).listSync(recursive: true).whereType<File>()) plain(f.path.substring(made.length + 1)),
      ]..sort();
      expect(got, ['accounts/1/config.json', 'config.json', 'done.json']);
      final left = [for (final d in Directory(at('version_backups')).listSync()) plain(d.path).split('/').last]..sort();
      expect(left, ['my own', 'v4.0.3-20260103-000000', 'v4.0.4-20260104-000000', 'v4.6.4-20261224-010203']);
      expect(await VersionBack.backup(dir.path, '4.6.4', now: now), endsWith('-2'));
    });

    test('no copy, no half copy', () async {
      put('version_backups', 'a file is in the way');
      put('config.json', '{}');
      await expectLater(VersionBack.backup(dir.path, '4.6.4'), throwsA(isA<BackupFailed>()));
    });

    test('there and back: updates off, dropped settings are back', () async {
      put('config.json', '{"update_mode": "auto", "update_auto_download": true, "hours": 5, "new_thing": 1}');
      expect((await VersionBack.hold(dir.path, '4.6.2', 'stay', '4.6.4'))['check_updates'], isTrue);
      expect((config()['update_mode'], config()['update_auto_download'], config()['hours']), ('off', false, 5));
      expect(await VersionBack.comeBack(dir.path, '4.6.2'), isFalse);
      expect(File(at(VersionBack.noteFile)).existsSync(), isTrue);
      put('config.json', '{"update_mode": "off", "update_auto_download": false, "check_updates": true, "hours": 7}');
      expect(await VersionBack.comeBack(dir.path, '4.6.4'), isTrue);
      expect(config(), {'update_mode': 'auto', 'update_auto_download': true, 'hours': 7, 'new_thing': 1});
      expect(File(at(VersionBack.noteFile)).existsSync(), isFalse);
      expect((await ConfigStore.loadReadOnly(overrideDir: dir.path)).config.updateOptions['update_mode'], 'auto');
    });

    test('a damaged note never stops the start', () async {
      put('config.json', '{"hours": 5}');
      put(VersionBack.noteFile, '{broken');
      expect(await VersionBack.comeBack(dir.path, '4.6.4'), isFalse);
      expect(config(), {'hours': 5});
    });
  });

  group('window', () {
    final p = AppPalette.of(AppStylePreset.values.first);
    setUp(() => L10n.setLanguage('en'));

    testWidgets('the mark goes by itself, the button only stands under older versions', (tester) async {
      var waits = true;
      final asked = <String>[];
      List<LogEntry> entries(String upto) => [
            for (final v in ['4.6.5', '4.6.4', '4.6.3'])
              if (!AppUpdater.isNewer(v, upto)) LogEntry(v, '2026-12-24', [('shared', '- Text of $v')]),
          ];
      await tester.pumpWidget(MaterialApp(
          home: Scaffold(
              body: ChangeLogView(
        palette: p,
        installed: '4.6.4',
        upto: '4.6.4',
        load: (upto, _) async => ChangeLog(entries: entries(upto)),
        fetch: () async => [_r('4.6.5', unfinished: waits), _r('4.6.4'), _r('4.6.3')],
        goBack: (v, say) async {
          asked.add(v);
          say('one moment');
        },
      ))));
      await tester.pumpAndSettle();
      expect(find.text('v4.6.5  ·  new (Preview)'), findsOneWidget);
      waits = false;
      await tester.pump(ChangeLogView.lookEvery);
      await tester.pumpAndSettle();
      expect(find.text('v4.6.5  ·  new'), findsOneWidget);
      final button = find.byKey(const ValueKey('version_back'));
      expect(button, findsNothing);
      await tester.tap(find.byKey(const ValueKey('changelog_4.6.4')));
      await tester.pumpAndSettle();
      expect(button, findsNothing);
      await tester.tap(find.byKey(const ValueKey('changelog_4.6.3')));
      await tester.pumpAndSettle();
      expect(find.textContaining('4.6.3'), findsWidgets);
      await tester.tap(button);
      await tester.pumpAndSettle();
      expect(asked, ['4.6.3']);
      expect(find.text('one moment'), findsOneWidget);
      await tester.tap(button);
      expect(asked, hasLength(1));
    });

    testWidgets('ten seconds, not one less', (tester) async {
      bool? answer;
      await tester.pumpWidget(MaterialApp(
          home: Builder(
              builder: (c) => TextButton(
                  onPressed: () async => answer = await VersionBackDialog.ask(c, p, '4.0.0', '4.6.4', ['Careful.']),
                  child: const Text('go')))));
      Future<void> open() async {
        await tester.tap(find.text('go'));
        await tester.pump();
        await tester.pump(const Duration(milliseconds: 300));
      }

      final next = find.byKey(const ValueKey('version_back_next'));
      bool ready() => tester.widget<ElevatedButton>(next).onPressed != null;
      await open();
      expect(find.text('Careful.'), findsOneWidget);
      for (var i = 0; i < 9; i++) {
        await tester.pump(const Duration(seconds: 1));
        expect(ready(), isFalse, reason: 'after ${i + 1} s');
      }
      await tester.tap(next, warnIfMissed: false);
      await tester.tapAt(const Offset(2, 2)); // next to the window
      await tester.pump();
      expect(answer, isNull);
      await tester.pump(const Duration(seconds: 1));
      expect(ready(), isTrue);
      await tester.tap(next);
      await tester.pumpAndSettle();
      expect(answer, isTrue);
      await open();
      await tester.tap(find.byKey(const ValueKey('version_back_cancel')));
      await tester.pumpAndSettle();
      expect(answer, isFalse);
    });
  });
}
