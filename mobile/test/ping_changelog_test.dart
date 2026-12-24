// v4.6.8: the ping button and the change log. The rules for reading the change log are checked in
// flutter_preview/test/changelog_test.dart; the same cases run in mobile/ios-native/SIARemoteTests/CoreTests.swift.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/api/api.dart';
import 'package:steam_idle_remote/api/app_prefs.dart';
import 'package:steam_idle_remote/api/change_log.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/api/pc_store.dart';
import 'package:steam_idle_remote/api/ping_log.dart';
import 'package:steam_idle_remote/api/reach.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/ui/change_log_page.dart';
import 'package:steam_idle_remote/ui/ping_page.dart';
import 'package:steam_idle_remote/version.dart';

class _Store extends PcStore {
  AppPrefs prefs = const AppPrefs();
  @override
  Future<void> savePrefs(AppPrefs p) async => prefs = p;
}

class _RealHttp extends HttpOverrides {}

void main() {
  setUp(() {
    L10n.init(const Locale('de'));
    HttpOverrides.global = _RealHttp();
    Api.roadMode = 'auto';
    Api.forgetWays();
    Api.discoverTarget = InternetAddress.loopbackIPv4;
  });

  test('the measurements of one press', () {
    final log = PingLog();
    expect((log.result, log.best, log.mean), (null, null, null));
    log
      ..begin()
      ..add(const PingShot(100))
      ..add(const PingShot(200));
    expect((log.result, log.best, log.slowest), (150, 100, 200));
    log
      ..begin()
      ..add(const PingShot(null));
    expect((log.result, log.mean, log.run), (null, 150, 1));
    for (var i = 0; i < 50; i++) {
      log.add(const PingShot(1));
    }
    expect(log.shots.length, PingLog.keep);
    expect([5.0, 30.0, 99.0, 100.0, 250.0, 600.0, 1500.0].map(PingLog.remark), [1, 2, 2, 3, 4, 5, 6]);
  });

  test('options are kept, nonsense is not', () {
    const p = AppPrefs(pingCount: 5, pingJokes: false, logOthers: true, logTests: true);
    final back = AppPrefs.fromJson(p.toJson());
    expect((back.pingCount, back.pingJokes, back.logOthers, back.logTests), (5, false, true, true));
    final old = AppPrefs.fromJson(const {'pingCount': 999});
    expect((old.pingCount, old.pingJokes, old.logOthers, old.logTests), (1, true, false, false));
  });

  testWidgets('press, wait, read the milliseconds', (tester) async {
    await tester.binding.setSurfaceSize(const Size(400, 1600));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    late final HttpServer pc;
    var calls = 0;
    await tester.runAsync(() async {
      pc = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
      pc.listen((r) async {
        calls++;
        await Future<void>.delayed(const Duration(milliseconds: 120));
        r.response
          ..headers.contentType = ContentType.json
          ..write('{"ok":true}');
        await r.response.close();
      });
    });
    final store = _Store(), s = AppState(store: store)
      ..pcs = [Pc(id: 'a', host: '127.0.0.1', port: pc.port, token: 't', name: 'PC')]
      ..openId = 'a';
    addTearDown(s.dispose);
    await s.setPrefs(s.prefs.copyWith(pingCount: 3));
    await tester.pumpWidget(MaterialApp(home: PingPage(s: s)));
    expect(find.text(t('ping_hint')), findsOneWidget);

    await tester.tap(find.byKey(const ValueKey('ping')));
    await tester.pump(const Duration(milliseconds: 20));
    expect(find.text(t('ping_wait')), findsOneWidget);
    expect(tester.widget<FilledButton>(find.byKey(const ValueKey('ping'))).onPressed, isNull);
    for (var i = 0; i < 100 && s.pinging != null; i++) {
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 30)));
      await tester.pump(const Duration(milliseconds: 100));
    }
    await tester.pump();
    expect((calls, s.pings.run), (3, 3));
    expect(s.pings.best, greaterThanOrEqualTo(115));
    expect(s.pings.shots.last.reach, Reach.of('127.0.0.1', far: false));
    expect(find.text(pingText(s.pings.result)), findsWidgets);
    expect(find.text(t('ping_avg', [3])), findsOneWidget);
    expect(find.text(t('ping_j${PingLog.remark(s.pings.result!)}')), findsOneWidget);

    await tester.tap(find.byKey(const ValueKey('ping_jokes')));
    await tester.pump();
    expect(store.prefs.pingJokes, isFalse);
    expect(find.text(t('ping_j${PingLog.remark(s.pings.result!)}')), findsNothing);

    await tester.runAsync(() => pc.close(force: true));
    await tester.tap(find.byKey(const ValueKey('ping')));
    for (var i = 0; i < 100 && s.pinging != null; i++) {
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 30)));
      await tester.pump(const Duration(milliseconds: 100));
    }
    await tester.pump();
    expect((s.pings.result, s.pings.run), (null, 1)); // it stops at the first one without an answer
    expect(find.text(t('ping_none')), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  group('change log', () {
    late Directory dir;
    late Map<String, String> web;
    late List<(String, String)> asked;
    var down = false;
    const raw = 'https://raw.githubusercontent.com/rheinwolf/steam-idle-automation/main/';

    LogLoader loader() => LogLoader(
        file: File('${dir.path}/changelog.json'),
        fetch: (url, tag) async {
          asked.add((url, tag));
          if (down) throw const SocketException('no internet');
          if (url.startsWith('https://api.github.com/')) {
            return (code: 200, tag: '', body: jsonEncode([{'tag_name': 'v99.0.0', 'prerelease': true}, {'tag_name': 'v$kAppVersion', 'prerelease': false}]));
          }
          final body = web[url.toLowerCase().replaceFirst(raw, '')];
          if (body == null) return (code: 404, tag: '', body: '');
          return tag == '"${body.length}"' ? (code: 304, tag: '', body: '') : (code: 200, tag: '"${body.length}"', body: body);
        });

    setUp(() {
      dir = Directory.systemTemp.createTempSync('cl');
      asked = [];
      down = false;
      web = {
        'docs/i18n/de/changelog.md': '# L\n\n## [99.0.0] – 2030-01-01\n\n### Neu – Zukunft\n- **Alles:** schwebt\n\n## [$kAppVersion] – 2026-12-24\n\n- Ping\n\n'
            '## [1.0.2] – 2020-01-03\n\n- drei\n\n## [1.0.1] – 2020-01-02\n\n- vier versteckt\n',
        'changelog.md': '## [1.0.0]\n\n- english\n',
        'changelog-mobile.md': '## [1.0.1]\n\n- phone\n',
        'docs/i18n/de/changelog-python.md': '## [1.0.0] – 2020-01-01\n\n- **Tests:** +5\n',
      };
      LogLoader.create = loader;
    });
    tearDown(() {
      dir.deleteSync(recursive: true);
      LogLoader.create = LogLoader.new;
    });

    test('kept on the phone, asked again with its tag, English where a translation is missing', () async {
      var (cache, offline) = await loader().load('de', others: false);
      expect(offline, isFalse);
      expect(cache.unfinished, {'99.0.0'});
      final (texts, english) = cache.texts('de');
      expect(texts.keys, unorderedEquals(['shared', 'mobile']));
      expect(english, isTrue);
      expect(asked.any((a) => a.$1.contains('Python')), isFalse);
      asked.clear();
      (cache, offline) = await loader().load('de', others: true);
      expect(asked.first.$2, isNotEmpty);
      expect(cache.texts('de').$1.keys, contains('python'));
      expect(cache.texts('de').$1['shared'], texts['shared']); // 304: the copy stays
      down = true;
      (cache, offline) = await loader().load('de', others: true);
      expect((offline, cache.texts('de').$1['shared']), (true, texts['shared']));
      expect(cache.unfinished, {'99.0.0'});
      File('${dir.path}/changelog.json').writeAsStringSync('{broken');
      expect((await loader().stored()).files, isEmpty);
    });

    testWidgets('a tap on the version opens it: marks, search, options', (tester) async {
      await tester.binding.setSurfaceSize(const Size(420, 1600));
      addTearDown(() => tester.binding.setSurfaceSize(null));
      final store = _Store(), s = AppState(store: store);
      addTearDown(s.dispose);
      // The list is read in an isolate, which takes its time on a busy machine: wait for the result, not for the clock.
      Future<void> settle([Finder? result]) async {
        for (var i = 0; i < 15 || (i < 400 && result != null && result.evaluate().isEmpty); i++) {
          await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 40)));
          await tester.pump(const Duration(milliseconds: 100));
        }
      }

      await tester.pumpWidget(MaterialApp(home: Scaffold(body: VersionTile(s))));
      await tester.tap(find.text(t('app_version', [kAppVersion])));
      await tester.pump();
      await settle(find.text('v99.0.0'));
      expect(find.text('v99.0.0'), findsOneWidget);
      expect(find.text(t('cl_new')), findsOneWidget);
      expect(find.text('(${t('cl_preview')})'), findsOneWidget);
      expect(find.text(t('cl_installed')), findsOneWidget);
      expect(find.text(t('cl_english')), findsOneWidget);
      expect(find.text('phone'), findsNothing); // older than the first three: closed
      await tester.tap(find.text('v1.0.1'));
      await tester.pump();
      expect(find.text('phone'), findsOneWidget);

      await tester.enterText(find.byType(TextField), 'versteckt VIER');
      await tester.pump();
      expect(find.text('v99.0.0'), findsNothing);
      expect(find.text('vier versteckt'), findsOneWidget);
      await tester.enterText(find.byType(TextField), 'gibtsnicht');
      await tester.pump();
      expect(find.text(t('cl_empty')), findsOneWidget);
      await tester.enterText(find.byType(TextField), '');
      await tester.pump();

      expect(find.text('v1.0.0'), findsNothing);
      await tester.tap(find.byKey(const ValueKey('cl_options')));
      await settle();
      await tester.tap(find.byType(CheckedPopupMenuItem<String>).first);
      await settle(find.text('v1.0.0'));
      expect(store.prefs.logOthers, isTrue);
      await tester.tap(find.text('v1.0.0'));
      await tester.pump();
      expect(find.text(t('cl_nothing')), findsOneWidget); // only test lines, and those are off
      expect(tester.takeException(), isNull);
    });
  });
}
