// v4.1.4: which version is offered while the newest one is still being built, and the change log window.
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/changelog_view.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/changelog.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/updater.dart';
import 'package:steam_idle_preview/main.dart' show SteamIdlePreviewApp;
import 'package:steam_idle_preview/theme.dart';

final _shared = jsonDecode(File('../tests/fixtures/shared/changelog.json').readAsStringSync()) as Map<String, dynamic>;
final _files = (_shared['files'] as Map).cast<String, String>();

UpdateInfo _release(String version,
        {bool unfinished = false, String published = '', List<String> files = const [], String notes = ''}) =>
    UpdateInfo(
        version: version,
        pageUrl: 'https://x',
        notes: notes,
        unfinished: unfinished,
        published: published,
        assets: {for (final f in files) f: 'https://x/$f'});

void main() {
  test('the offered version (cases shared with the Python app)', () {
    for (final c in (_shared['choose'] as List).cast<Map<String, dynamic>>()) {
      final rows = (c['releases'] as List).cast<List<dynamic>>();
      final ready = {for (final r in rows) if (r[2] == true) r[0]};
      final found = AppUpdater.choose(
          [for (final r in rows) _release(r[0] as String, unfinished: r[1] as bool, published: r[3] as String)],
          c['current'] as String,
          (r) => ready.contains(r.version),
          unfinished: c['mode'] as String,
          now: DateTime.parse(_shared['now'] as String));
      expect(found.offer?.version, c['offer'], reason: '${c['name']}');
      expect(found.building?.version, c['building'], reason: '${c['name']}');
    }
  });

  test('the answer of GitHub: drafts out, pre-releases marked, sorted by version', () {
    Map<String, dynamic> r(String tag, {bool pre = false, bool draft = false}) =>
        {'tag_name': tag, 'prerelease': pre, 'draft': draft, 'published_at': '2026-12-22T04:42:05Z'};
    final got = AppUpdater.parseReleases([r('v4.1.0'), r('v4.1.1', pre: true), r('v5.0.0', draft: true)]);
    expect([for (final x in got) (x.version, x.unfinished)], [('4.1.1', true), ('4.1.0', false)]);
    expect(got.first.published, '2026-12-22T04:42:05Z');
    expect(() => AppUpdater.parseReleases({}), throwsFormatException);
  });

  test('a file for this copy', () {
    final own = _release('4.1.1', files: ['SteamIdleAutomation-v4.1.1-Flutter-Dart-windows-x64-Update.zip']);
    final other = _release('4.1.1', files: ['SteamIdleAutomation-v4.1.1-Python-Tkinter-windows-x64-Update.zip']);
    if (!isWindowsArm64Build) expect(AppUpdater.hasFile(own, canSwap: true, system: 'windows'), isTrue);
    expect(AppUpdater.hasFile(other, canSwap: true, system: 'windows'), isFalse);
    expect(AppUpdater.hasFile(other, canSwap: false, system: 'windows'), isFalse);
    expect(AppUpdater.hasFile(own, canSwap: false, system: 'windows'), isTrue);
    expect(AppUpdater.hasFile(own, canSwap: false, system: 'linux'), isFalse);
  });

  test('the last version of this program does not offer one without it (v4.7.0)', () {
    const own = 'SteamIdleAutomation-v4.7.0-Flutter-Dart-windows-x64-Update.zip';
    const setup = 'SteamIdleAutomation-v4.7.1-Windows-Setup.exe';
    final now = DateTime.now().toUtc().toIso8601String();
    UpdateLook at(String current, List<UpdateInfo> releases) =>
        AppUpdater.choose(releases, current, (r) => AppUpdater.hasFile(r, canSwap: false, system: 'windows'), ships: AppUpdater.ships);
    final releases = [
      _release('4.7.2', unfinished: true, published: now),
      _release('4.7.1', published: now, files: [setup]),
      _release('4.7.0', files: [own]),
      _release('4.6.9', files: [own]),
    ];
    expect(at('4.7.0', releases).offer, isNull);
    expect(at('4.7.0', releases).building, isNull);
    expect(at('4.6.9', releases).offer?.version, '4.7.0'); // an older copy still gets the last one
    expect(at('4.7.0', [_release('4.7.1', published: now, files: [own]), releases[2]]).offer?.version, '4.7.1');
  });

  test('options: broken values fall back', () {
    final o = AppUpdater.normalize({
      'update_unfinished': 'x',
      'update_check_hours': 0,
      'update_pending_minutes': 'a',
      'update_log_language': '../../etc',
      'update_log_others': 1,
    });
    expect(o, {...kUpdateDefaults, 'update_check_every': 1}); // the name before v4.2.0
    expect(const AppConfig().updateOptions, kUpdateDefaults);
  });

  test('versions and lines (cases shared with the Python app)', () {
    for (final c in (_shared['build'] as List).cast<Map<String, dynamic>>()) {
      final got = ChangeLogs.build(_files, c['upto'] as String,
          own: c['own'] as String, others: c['others'] as bool, tests: c['tests'] as bool);
      expect([
        for (final e in got)
          {'version': e.version, 'date': e.date, 'parts': [for (final p in e.parts) [p.$1, p.$2]]}
      ], c['entries']);
    }
    final lines = _shared['lines'] as Map<String, dynamic>;
    expect([
      for (final (kind, spans) in ChangeLogs.lines(lines['text'] as String))
        [kind, [for (final s in spans) [s.$1, s.$2]]]
    ], lines['out']);
  });

  group('loading', () {
    late Directory dir;
    late List<String> asked;
    var missing = <String>{};
    var offline = false;
    setUp(() {
      dir = Directory.systemTemp.createTempSync('sia-log-');
      asked = [];
      missing = {};
      offline = false;
    });
    tearDown(() {
      CacheStore.closeAll();
      dir.deleteSync(recursive: true);
    });
    String cache([String name = 'a']) => '${dir.path}${Platform.pathSeparator}$name.json';
    Future<(int, String)> fetch(String url) async {
      asked.add(url);
      if (offline) throw const SocketException('offline');
      final path = url.split('/v').last.split('/').skip(1).join('/');
      if (missing.contains(path)) return (404, '');
      final kind = ChangeLogs.files.entries.firstWhere((e) => path.split('/').last == e.value).key;
      return (200, _files[kind]!.replaceAll('Alt', 'Alt $path'));
    }

    test('once per version, from its tag, in the language', () async {
      final got = await ChangeLogs.load('4.1.2', 'de', cache(), fetch: fetch);
      expect(asked.first,
          'https://raw.githubusercontent.com/Rheinwolf/steam-idle-automation/v4.1.2/docs/i18n/de/CHANGELOG.md');
      expect(got.texts.keys, ChangeLogs.files.keys);
      expect((got.english, got.offline), (false, false));
      asked.clear();
      await ChangeLogs.load('4.1.2', 'de', cache(), fetch: fetch);
      await ChangeLogs.load('4.1.0', 'de', cache(), fetch: fetch);
      expect(asked, isEmpty);
      await ChangeLogs.load('4.1.3', 'de', cache(), fetch: fetch);
      expect(asked, hasLength(4));
    });

    test('English when there is no translation', () async {
      missing = {'docs/i18n/de/CHANGELOG.md'};
      final got = await ChangeLogs.load('4.1.2', 'de', cache(), fetch: fetch);
      expect(got.english, isTrue);
      expect(got.texts['shared'], contains('Alt CHANGELOG.md'));
    });

    test('offline: the last files and the release texts', () async {
      await ChangeLogs.load('4.1.0', 'de', cache(), fetch: fetch);
      offline = true;
      final releases = [_release('4.1.4', notes: 'too new'), _release('4.1.3', notes: '- News')];
      final log = await ChangeLogs.read(kUpdateDefaults, '4.1.3', 'de', cache(), releases: releases, fetch: fetch);
      expect(log.offline, isTrue);
      expect([for (final e in log.entries) e.version], containsAllInOrder(['4.1.3', '4.1.0']));
      expect([for (final e in log.entries) e.version], isNot(contains('4.1.4')));
      final fresh = await ChangeLogs.read(kUpdateDefaults, '4.1.3', 'de', cache('b'), releases: releases, fetch: fetch);
      expect([for (final e in fresh.entries) e.version], ['4.1.3']);
      expect(CacheStore.exists(cache('b')), isFalse);
    });

    test('kept before anybody opens it, in the database of all caches', () async {
      expect(await ChangeLogs.stored(kUpdateDefaults, '4.1.2', 'de', cache()), isNull);
      await ChangeLogs.keep(kUpdateDefaults, '4.1.2', 'de', cache(), fetch: fetch);
      asked.clear();
      await ChangeLogs.keep(kUpdateDefaults, '4.1.2', 'de', cache(), fetch: fetch);
      final kept = (await ChangeLogs.stored(kUpdateDefaults, '4.1.2', 'de', cache()))!;
      expect(asked, isEmpty);
      expect(kept.entries.first.version, '4.1.2');
      expect(File(cache()).existsSync(), isFalse);
      CacheStore.expire(cache()); // "Refresh" in the cache table
      expect((await ChangeLogs.stored(kUpdateDefaults, '4.1.2', 'de', cache()))!.entries, hasLength(kept.entries.length));
      await ChangeLogs.keep(kUpdateDefaults, '4.1.2', 'de', cache(), fetch: fetch);
      expect(asked, hasLength(4));
    });

    test('own language for the change log', () async {
      await ChangeLogs.read({...kUpdateDefaults, 'update_log_language': 'fr'}, '4.1.2', 'de', cache(), fetch: fetch);
      expect(asked.first, contains('/docs/i18n/fr/'));
    });
  });

  testWidgets('all new versions first, older ones by click and by search', (tester) async {
    L10n.setLanguage('en');
    final p = AppPalette.of(AppStylePreset.values.first);
    final log = ChangeLog(offline: true, entries: [
      for (final v in ['4.1.2', '4.1.1', '4.1.0', '4.0.9']) LogEntry(v, '2026-12-22', [('shared', '- Text of $v')]),
    ]);
    await tester.pumpWidget(MaterialApp(
        home: Scaffold(
            body: ChangeLogView(palette: p, installed: '4.1.0', upto: '4.1.2', load: (_, _) async => log))));
    await tester.pumpAndSettle();
    expect(find.text('Text of 4.1.2', findRichText: true), findsOneWidget);
    expect(find.text('Text of 4.1.1', findRichText: true), findsOneWidget);
    expect(find.text('Text of 4.1.0', findRichText: true), findsNothing);
    expect(find.text(updateT('upd_log_offline')), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('changelog_4.0.9')));
    await tester.pumpAndSettle();
    expect(find.text('Text of 4.0.9', findRichText: true), findsOneWidget);
    expect(find.text('Text of 4.1.2', findRichText: true), findsNothing);
    await tester.enterText(find.byKey(const ValueKey('changelog_search')), '4.1.1');
    await tester.pumpAndSettle();
    expect(find.text('Text of 4.1.1', findRichText: true), findsOneWidget);
    await tester.enterText(find.byKey(const ValueKey('changelog_search')), 'nowhere');
    await tester.pumpAndSettle();
    expect(find.text(updateT('upd_log_empty')), findsOneWidget);
  });

  testWidgets('the options are changed and stay valid', (tester) async {
    L10n.setLanguage('en');
    var options = Map.of(kUpdateDefaults);
    await tester.pumpWidget(MaterialApp(
        home: Scaffold(
            body: SingleChildScrollView(
                child: StatefulBuilder(
                    builder: (_, set) => UpdateOptionsBox(
                        palette: AppPalette.of(AppStylePreset.values.first),
                        options: options,
                        onChanged: (o) => set(() => options = o)))))));
    await tester.tap(find.byKey(const ValueKey('updates_advanced')));
    await tester.pumpAndSettle();
    await tester.enterText(find.byKey(const ValueKey('update_check_every')), '12');
    await tester.enterText(find.byKey(const ValueKey('update_pending_minutes')), '1'); // below the limit
    await tester.ensureVisible(find.byKey(const ValueKey('update_log_others')));
    await tester.tap(find.byKey(const ValueKey('update_log_others')));
    await tester.pumpAndSettle();
    expect(options, {...kUpdateDefaults, 'update_check_every': 12, 'update_log_others': true});
  });

  testWidgets('the settings open the big window without an update', (tester) async {
    L10n.setLanguage('en');
    tester.view.physicalSize = const Size(1440, 900);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(const SteamIdlePreviewApp(autoLoadRealLibrary: false));
    await tester.pump(const Duration(milliseconds: 100));
    await tester.tap(find.text('Themes & Settings').first);
    await tester.pump(const Duration(milliseconds: 300));
    await tester.ensureVisible(find.byKey(const ValueKey('open_changelog')));
    await tester.tap(find.byKey(const ValueKey('open_changelog')));
    await tester.pump(const Duration(milliseconds: 400));
    expect(tester.getSize(find.byType(ChangeLogView)).width, greaterThan(900));
    expect(find.byKey(const ValueKey('update_self')), findsNothing);
    await tester.tap(find.text('Close').last);
    await tester.pump(const Duration(milliseconds: 400));
    expect(find.byType(ChangeLogView), findsNothing);
    await tester.pumpWidget(const SizedBox());
  });
}
