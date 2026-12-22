// v4.2.0: automatic updates. The rules are checked with the cases of tests/test_update_auto.py.
import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/changelog_view.dart';
import 'package:steam_idle_preview/core/elevate.dart';
import 'package:steam_idle_preview/core/handoff.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/self_update.dart';
import 'package:steam_idle_preview/core/update_auto.dart';
import 'package:steam_idle_preview/core/update_permission.dart';
import 'package:steam_idle_preview/core/update_push.dart';
import 'package:steam_idle_preview/core/update_texts.dart';
import 'package:steam_idle_preview/core/update_watch.dart';
import 'package:steam_idle_preview/core/updater.dart';
import 'package:steam_idle_preview/main.dart' show SteamIdlePreviewApp;
import 'package:steam_idle_preview/theme.dart';
import 'package:steam_idle_preview/update_auto_widgets.dart';

final _shared = jsonDecode(File('../tests/fixtures/shared/update_auto.json').readAsStringSync()) as Map<String, dynamic>;
List<Map<String, dynamic>> _cases(String name) => (_shared[name] as List).cast<Map<String, dynamic>>();
Map<String, Object> _opts([Map<String, dynamic> changed = const {}]) => AppUpdater.normalize({...kUpdateDefaults, ...changed});
final _palette = AppPalette.of(AppStylePreset.values.first);
String _sep(String a, String b) => '$a${Platform.pathSeparator}$b';

UpdateFacts _facts(Map<String, dynamic> f) {
  double? d(String k) => (f[k] as num?)?.toDouble();
  final known = {
    'hour', 'age_hours', 'gap_hours', 'unused_minutes', 'away_minutes', 'uptime_minutes', 'games', 'dialog', 'work', 'later', 'tried' //
  };
  expect(known.containsAll(f.keys), isTrue, reason: '$f');
  return UpdateFacts(
    hour: f['hour'] as int? ?? 12,
    ageHours: d('age_hours'),
    gapHours: d('gap_hours'),
    unusedMinutes: d('unused_minutes') ?? 0,
    awayMinutes: d('away_minutes') ?? 0,
    uptimeMinutes: d('uptime_minutes') ?? 0,
    games: f['games'] as int? ?? 0,
    dialog: f['dialog'] == true,
    work: f['work'] == true,
    later: f['later'] == true,
    tried: f['tried'] == true,
  );
}

class _QuietLine extends PushLine {
  _QuietLine(DateTime Function() clock) : super(clock: clock);
  @override
  void want(bool on) {} // no real connection
}

void main() {
  late Directory dir;
  var now = DateTime(2026, 12, 22, 7);
  setUp(() {
    dir = Directory.systemTemp.createTempSync('sia-auto-');
    now = DateTime(2026, 12, 22, 7);
  });
  tearDown(() => dir.deleteSync(recursive: true));

  group('rules shared with the Python app', () {
    test('good moment', () {
      for (final c in _cases('decide')) {
        expect(updateDecide(_opts(c['opts'] as Map<String, dynamic>), _facts(c['facts'] as Map<String, dynamic>)), c['want'], reason: '$c');
      }
    });
    test('Free Packages never hold an update up for good', () {
      for (final c in _cases('free')) {
        final start = DateTime(2026, 12, 22, 7);
        var t = start;
        final auto = UpdateAuto(dir.path, clock: () => t);
        for (final step in (c['steps'] as List).cast<List>()) {
          t = start.add(Duration(seconds: step[0] as int));
          expect(auto.freeBlocks(step[1] as String), step[2], reason: '${c['why']}: $step');
        }
      }
    });
    test('Free Packages go on in the next version', () {
      final at = DateTime(2026, 12, 22, 7);
      Map<String, dynamic> pass(FreeNote n) => jsonDecode(jsonEncode({'free': n.toJson()})) as Map<String, dynamic>;
      final rest = FreeNote.read(pass(FreeNote(until: at.add(const Duration(minutes: 40)), reason: 'limit', claimed: 7)), now: at)!;
      expect((rest.until, rest.reason, rest.claimed), (at.add(const Duration(minutes: 40)), 'limit', 7));
      final busy = FreeNote.read(pass(const FreeNote(claimed: 3)), now: at)!;
      expect((busy.until, busy.claimed), (null, 3));
      expect(FreeNote.read(const {'auto': true}), isNull);
      expect(FreeNote.read(pass(FreeNote(until: at.subtract(const Duration(minutes: 1)))), now: at)!.until, isNull);
      expect(FreeNote.read(pass(FreeNote(until: at.add(const Duration(days: 3)))), now: at)!.until, isNull);
      expect(FreeNote.read(const {'free': {'until': 'x', 'claimed': 'y'}}, now: null)!.claimed, 0);
    });
    test('next look', () {
      for (final c in _cases('next')) {
        final got = updateNextLook(_opts(c['opts'] as Map<String, dynamic>), DateTime.parse(c['last'] as String), told: c['told'] == true);
        expect(got, DateTime.parse(c['want'] as String), reason: '$c');
      }
    });
    test('options that change nothing', () {
      for (final c in _cases('fits')) {
        final o = _opts(c['opts'] as Map<String, dynamic>);
        expect(
            kUpdateDefaults.keys.where((k) => !updateFits(k, o, looking: c['looking'] as bool)).toList()..sort(), c['off'], reason: '$c');
      }
    });
    test('level of older settings', () {
      for (final c in _cases('mode')) {
        expect(updateModeFrom(c['raw'] as Map<String, dynamic>), c['want'], reason: '$c');
      }
    });
  });

  test('options: the old hours are kept, nonsense falls back, every choice has a text', () {
    expect(AppUpdater.normalize({'update_check_hours': 12})['update_check_every'], 12);
    expect(AppUpdater.normalize({'update_check_hours': 12, 'update_check_every': 2})['update_check_every'], 2);
    final o = AppUpdater.normalize({'update_check_unit': 'years', 'update_push_rest_hours': 999, 'update_check_plan': 'clock', 'update_mode': 'maybe'});
    expect(o, {...kUpdateDefaults, 'update_push_rest_hours': 168});
    for (final key in kUpdateDefaults.keys) {
      expect(kUpdateDe, contains(key));
      for (final c in kUpdateChoices[key] ?? const <String>[]) {
        expect(kUpdateDe, contains('${key}_$c'));
      }
    }
  });

  group('push (v4.2.8)', () {
    late PushLine line;
    late UpdateWatch w;
    final o = _opts({'update_check_plan': 'push', 'update_push_spread_seconds': 0});
    setUp(() {
      line = _QuietLine(() => now);
      w = UpdateWatch(dir.path, clock: () => now, line: line);
    });
    void say(String event, [String version = '']) {
      line.hear(jsonEncode({'event': event, 'time': 1797978171, 'message': version}));
      w.listen(o, looking: true, current: '4.2.8');
    }

    bool dueAfter(Duration d) {
      now = now.add(d);
      return w.due(o);
    }

    test('lines', () {
      for (final c in _cases('push')) {
        final (event, at, version) = readPush(c['line'] as String);
        expect([event, at, version], c['want'], reason: '$c');
      }
    });

    test('an open line saves looks, a ring brings one', () async {
      say('open');
      await w.looked(o);
      expect(dueAfter(const Duration(hours: 23)), isFalse);
      say('message', '4.2.8'); // already have it
      expect(w.due(o), isFalse);
      say('message', '4.3.0');
      expect((w.due(o), w.signIsEnough(o)), (true, true));
      await w.looked(o);
      expect(dueAfter(const Duration(hours: 23)), isFalse);
      expect(dueAfter(const Duration(hours: 1)), isTrue);
    });

    test('without the line it looks every hour, and an unconfirmed ring is not forgotten', () async {
      await w.looked(o);
      expect(dueAfter(const Duration(minutes: 59)), isFalse);
      expect(dueAfter(const Duration(minutes: 1)), isTrue);
      say('open');
      expect(w.due(o), isTrue); // nobody knows what was missed before
      await w.looked(o);
      say('message', '4.3.0');
      await w.looked(o, full: false);
      expect(dueAfter(const Duration(hours: 1)), isTrue);
      await w.looked(o);
      expect(dueAfter(const Duration(hours: 1)), isFalse);
    });

    test('false alarms are rare', () async {
      say('open');
      await w.looked(o);
      var looks = 0;
      for (var i = 0; i < 3600; i++) {
        now = now.add(const Duration(seconds: 1));
        say('message', '99.0.0');
        if (!w.due(o)) continue;
        looks++;
        expect(w.signIsEnough(o), isTrue);
        await w.looked(o, full: false);
      }
      expect(looks, 12);
    });

    test('the connection comes back and asks for what it missed', () async {
      final asked = <String>[], done = Completer<void>();
      final real = PushLine(
          sleep: (_) => Future<void>.delayed(const Duration(milliseconds: 1)),
          connect: (url) async {
            asked.add('$url');
            if (asked.length == 2) throw const SocketException('no internet');
            if (asked.length == 3) done.complete();
            // One line in two pieces, as it may come from the network.
            return asked.length == 1
                ? Stream.fromIterable(
                    ['{"event":"open","time":50}\n{"event":"mes', 'sage","time":60,"message":"4.9.9"}\n'].map(utf8.encode))
                : const Stream.empty();
          });
      real.want(true);
      await done.future.timeout(const Duration(seconds: 10));
      expect(real.take(), '4.9.9');
      real.want(false);
      expect(asked.take(3), [kPushUrl, '$kPushUrl?since=60', '$kPushUrl?since=60']);
    });
  });

  group('when to look', () {
    Future<UpdateWatch> watch() async {
      final w = UpdateWatch(dir.path, clock: () => now);
      await w.load();
      return w;
    }

    test('an interval of weeks survives a restart', () async {
      final o = _opts({'update_check_start': false, 'update_check_every': 2, 'update_check_unit': 'weeks'});
      final w = await watch();
      expect(w.due(o), isTrue);
      await w.looked(o);
      now = now.add(const Duration(days: 13));
      expect((await watch()).due(o), isFalse);
      expect((await watch()).due(_opts()), isTrue); // when the program starts
      now = now.add(const Duration(days: 1));
      expect((await watch()).due(o), isTrue);
    });

    test('failure and a version being built are looked at again soon', () async {
      final o = _opts({'update_check_every': 1, 'update_check_unit': 'months'});
      final w = await watch();
      for (final failed in [true, false]) {
        await w.looked(o, failed: failed, building: !failed);
        now = now.add(const Duration(minutes: 14));
        expect(w.due(o), isFalse);
        now = now.add(const Duration(minutes: 1));
        expect(w.due(o), isTrue);
        expect((await watch()).last, failed ? isNull : isNotNull);
      }
    });

    test('a broken file or a clock that was set back', () async {
      final o = _opts({'update_check_start': false});
      final w = await watch();
      await w.looked(o);
      now = now.subtract(const Duration(days: 400));
      expect((await watch()).due(o), isTrue);
      for (final text in ['{"last": 5}', '[]', '{"last": "2026-01-01T00:00:00+00:00"}']) {
        File(_sep(dir.path, 'update_watch_flutter.json')).writeAsStringSync(text);
        expect((await watch()).last, isNull);
      }
    });

    test('the door sign is enough for short intervals, once an hour it asks properly', () async {
      final fast = _opts({'update_check_every': 1, 'update_check_unit': 'minutes'});
      final w = await watch();
      expect(w.signIsEnough(fast), isFalse);
      await w.looked(fast);
      expect(w.signIsEnough(_opts()), isFalse);
      for (var i = 0; i < 59; i++) {
        now = now.add(const Duration(minutes: 1));
        expect(w.signIsEnough(fast), isTrue);
        await w.looked(fast, full: false);
      }
      now = now.add(const Duration(minutes: 1));
      expect(w.signIsEnough(fast), isFalse);
    });

    test('a number the last answer knew needs no question', () {
      UpdateInfo r(String v, {bool unfinished = false}) => UpdateInfo(version: v, pageUrl: '', notes: '', unfinished: unfinished);
      final seen = UpdateLook(releases: [r('9.0.0'), r('9.1.0', unfinished: true)]);
      expect([for (final n in ['9.0.0', '8.0.0', '9.1.0', '']) AppUpdater.signIsNew(n, seen, '4.2.0')], [false, false, true, true]);
      expect(AppUpdater.signIsNew('4.2.0', const UpdateLook(), '4.2.0'), isFalse);
    });
  });

  test('countdown, "Later", and a version is tried only once', () async {
    Future<UpdateAuto> auto() async {
      final a = UpdateAuto(dir.path, clock: () => now);
      await a.load();
      return a;
    }

    void wait(int seconds) => now = now.add(Duration(seconds: seconds));
    var a = await auto();
    final o = _opts();
    String tick({bool front = false, bool dialog = false}) => a.tick(o, a.facts('5.0.0', '', front: front, dialog: dialog));
    expect(tick(front: true), 'wait');
    wait(299);
    expect((tick(), a.reason), ('wait', 'unused'));
    wait(1);
    expect((tick(), a.left), ('count', 30));
    wait(12);
    expect((tick(), a.left), ('count', 18));
    expect(tick(dialog: true), 'wait');
    expect((tick(), a.left), ('count', 30));
    a.later(o);
    expect((tick(), a.reason), ('wait', 'later'));
    wait(4 * 3600);
    expect(tick(), 'count');
    wait(30);
    expect(tick(), 'go');
    await a.remember('5.0.0');
    a = await auto();
    wait(9999);
    expect((tick(), a.reason), ('wait', 'tried'));
  });

  group('permission for Program Files', () {
    late SelfUpdateCopy copy;
    late String root;
    final calls = <List<String>>[];
    var xml = '';
    setUp(() {
      root = _sep(dir.path, 'Program Files');
      final folder = Directory(_sep(root, 'Sam & Max'))..createSync(recursive: true);
      copy = SelfUpdateCopy(SelfUpdateCopy.kindFolder, _sep(folder.path, SelfUpdate.appExeName), folder.path);
      calls.clear();
    });
    Future<(int, String)> run(List<String> args) async {
      calls.add(args);
      if (args.first == '/Create') {
        final raw = File(args[args.indexOf('/XML') + 1]).readAsBytesSync();
        expect(raw.sublist(0, 2), [0xFF, 0xFE]); // schtasks wants UTF-16
        xml = String.fromCharCodes([for (var i = 2; i < raw.length; i += 2) raw[i] | raw[i + 1] << 8]);
      }
      return (0, xml);
    }

    test('only there, the task takes no input and is locked', () async {
      expect(UpdatePermission.protected(copy, roots: [root]), isTrue);
      expect(UpdatePermission.protected(copy, roots: [_sep(dir.path, 'Program')]), isFalse);
      expect(await UpdatePermission.setMain(['on'], copy: copy, roots: const [], run: run), ElevatedUpdate.badCall);
      expect(calls, isEmpty);
      expect(await UpdatePermission.setMain(['on'], copy: copy, roots: [root], run: run), 0);
      expect(Directory(copy.folder!).listSync(), isEmpty);
      expect(xml, contains('<Arguments>--update-task</Arguments>'));
      expect(xml, contains('Sam &amp; Max'));
      expect(xml, contains('D:P(A;;FA;;;BA)(A;;FA;;;SY)(A;;GRGX;;;IU)'));
      expect(xml, isNot(contains('Trigger')));
      expect(await UpdatePermission.granted(copy, run: run), isTrue);
      expect(await UpdatePermission.granted(SelfUpdateCopy(copy.kind, '/other/x.exe', '/other'), run: run), isFalse);
      expect(await UpdatePermission.setMain(['off'], copy: copy, run: run), 0);
      expect(calls.last, contains('/Delete'));
    });

    test('the task installs the newest release with a checksum and leaves an answer', () async {
      const name = 'SteamIdleAutomation-v9.9.9-Flutter-Dart-windows-x64-Update.zip';
      final digest = 'ab' * 32;
      List<String> got = [];
      Future<int> task(UpdateInfo? offer) => UpdatePermission.taskMain('4.2.0',
          copy: copy,
          roots: [root],
          look: (has) async => UpdateLook(offer: offer != null && has(offer) ? offer : null),
          get: (url, n, sha) async => (File(_sep(Directory(_sep(dir.path, 'dl')).path, n))..createSync(recursive: true)).path,
          helper: (args, {copy}) {
            got = args;
            return 0;
          });
      UpdateInfo offer(Map<String, String> digests) =>
          UpdateInfo(version: '9.9.9', pageUrl: '', notes: '', assets: const {name: 'https://github.com/x'}, digests: digests);
      if (!isWindowsArm64Build) {
        expect(await task(offer({name: digest})), 0);
        expect(got.sublist(2), [digest, '9.9.9']);
        expect(UpdatePermission.readResult(copy.folder!)['version'], '9.9.9');
        expect(Directory(_sep(dir.path, 'dl')).existsSync(), isFalse);
      }
      expect(await task(offer(const {})), UpdatePermission.nothingNew);
      expect(UpdatePermission.readResult(copy.folder!)['code'], UpdatePermission.nothingNew);
    });

    test('the window waits for the answer', () async {
      var n = 0;
      Future<String> go(int code, String version, {bool answer = true}) => UpdatePermission.install(copy, '9.9.9', start: () async {
            if (answer) {
              File(_sep(copy.folder!, UpdatePermission.resultName))
                  .writeAsStringSync(jsonEncode({'code': code, 'version': version, 'detail': 'disk full', 'time': n++}));
            }
            return true;
          }, poll: const Duration(milliseconds: 1), limit: const Duration(milliseconds: 30));
      expect(await go(0, '9.9.9'), copy.exe);
      await expectLater(go(22, '9.9.9'), throwsA(isA<SelfUpdateError>()));
      await expectLater(go(0, '9.9.8'), throwsA(isA<SelfUpdateError>()));
      await expectLater(go(0, '9.9.9', answer: false), throwsA(isA<SelfUpdateError>()));
    });
  });

  test('the hand-over remembers how the window stood', () {
    final file = _sep(dir.path, 'h.json');
    Handoff.saveApp(
        file,
        HandoffData(edition: 'flutter', oldPid: 1, created: Handoff.nowSeconds(), versionFrom: '4.2.0', extra: const {'window': 'tray'}));
    expect(Handoff.loadApp(file)?.extra, {'window': 'tray'});
  });

  testWidgets('settings: only what changes something is shown', (tester) async {
    L10n.setLanguage('en');
    var options = Map.of(kUpdateDefaults);
    var look = true;
    await tester.pumpWidget(MaterialApp(
        home: Scaffold(
            body: SingleChildScrollView(
                child: StatefulBuilder(
                    builder: (_, set) => UpdateOptionsBox(
                        palette: _palette,
                        options: options,
                        checkUpdates: look,
                        onCheckUpdates: (v) => set(() => look = v),
                        onChanged: (o) => set(() => options = o)))))));
    Finder k(String key) => find.byKey(ValueKey(key));
    Future<void> pick(String key, String text) async {
      await tester.ensureVisible(find.text(updateT(key)).first);
      await tester.tap(find.text(updateT('${key}_${options[key]}')).last);
      await tester.pumpAndSettle();
      await tester.tap(find.text(updateT(text)).last);
      await tester.pumpAndSettle();
    }

    expect(k('update_check_every'), findsOneWidget);
    expect(k('update_check_hour'), findsNothing); // gone since v4.2.8
    expect(k('check_updates_switch'), findsNothing);
    await pick('update_check_plan', 'update_check_plan_push');
    expect(k('update_check_every'), findsNothing);
    expect(find.text(updateT('update_check_plan_hint')), findsOneWidget);
    await pick('update_mode', 'update_mode_off');
    await tester.tap(k('check_updates_switch'));
    await tester.pumpAndSettle();
    expect((look, options['update_mode']), (false, 'off'));
    expect(find.text(updateT('update_check_plan_hint')), findsNothing);
    await pick('update_mode', 'update_mode_auto');
    await tester.ensureVisible(k('updates_advanced'));
    await tester.tap(k('updates_advanced'));
    await tester.pumpAndSettle();
    expect(k('update_quiet_minutes'), findsOneWidget);
    expect(k('update_hours_from'), findsNothing);
    await tester.ensureVisible(k('update_hours_on'));
    await tester.tap(k('update_hours_on'));
    await tester.pumpAndSettle();
    expect(k('update_hours_from'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('the permission can be given and taken back; a "No" is told', (tester) async {
    L10n.setLanguage('en');
    var given = false, no = true, told = 0;
    await tester.pumpWidget(MaterialApp(
        home: Scaffold(
            body: UpdatePermissionRow(
                palette: _palette,
                granted: () async => given,
                ask: (on) async => no ? throw const SelfUpdateError('declined') : given = on,
                onChanged: () async => told++))));
    await tester.pumpAndSettle();
    Future<void> press() async {
      await tester.tap(find.byKey(const ValueKey('update_permission_button')));
      await tester.pumpAndSettle();
    }

    await press();
    expect(find.text(updateT('upd_perm_failed', {'error': 'declined'})), findsOneWidget);
    no = false;
    await press();
    expect(find.text(updateT('upd_perm_on')), findsOneWidget);
    await press();
    expect(find.text(updateT('upd_perm_off')), findsOneWidget);
    expect(told, 3);
  });

  testWidgets('the notice stays until a button is pressed, the app starts with it', (tester) async {
    L10n.setLanguage('en');
    final notice = ValueNotifier<UpdateNotice?>(null);
    addTearDown(notice.dispose);
    await tester.pumpWidget(MaterialApp(home: Scaffold(body: UpdateNoticeBar(palette: _palette, notice: notice))));
    expect(find.byKey(const ValueKey('update_notice')), findsNothing);
    notice.value = UpdateNotice('30 s', counting: true, buttons: [('Later', () => notice.value = null)]);
    await tester.pump();
    await tester.tap(find.text('Later'));
    await tester.pump();
    expect(find.byKey(const ValueKey('update_notice')), findsNothing);
    tester.view.physicalSize = const Size(1440, 900);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(const SteamIdlePreviewApp(autoLoadRealLibrary: false));
    await tester.pump(const Duration(milliseconds: 100));
    expect(find.byType(UpdateNoticeBar), findsOneWidget);
    await tester.pumpWidget(const SizedBox());
  });
}
