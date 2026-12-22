import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/event_helper.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/events_card.dart';
import 'package:steam_idle_preview/theme.dart';

// Same scenarios as the Python app (tests/test_event_helper.py), against a made-up Steam.
final int start = evSteamTime(2026, 12, 22) + 3600;
final String calendar = File('../tests/fixtures/shared/event_calendar.html').readAsStringSync();

String login([int expires = 0]) {
  final claims = base64Url.encode(utf8.encode('{"exp": $expires}')).replaceAll('=', '');
  return '76561190000000001||a.$claims.c';
}

/// Counts one item per finished queue, as long as [perDay] allows.
class FakeSteam {
  int total = 3, perDay = 9, earned = 0, finished = 0, next = 100, community = 0;
  bool sale = true, sticker = false;
  List<int> queue = [];
  final Map<String, Object> fail = {};
  final List<(String, String)> calls = [];

  int count(String name) => calls.where((c) => c.$2 == name).length;

  Future<(int, String)> open(Uri uri, String cookies) async {
    community++;
    return (200, '{"success":1,"data":{"webapi_token":"fresh"}}');
  }

  Future<(int, String, int)> call(Uri uri, String? body) async {
    (int, String, int) ok(Map m) => (200, jsonEncode({'response': m}), 1);
    if (uri.host.startsWith('partner.')) {
      calls.add(('GET', 'calendar'));
      if (fail.containsKey('calendar')) throw const SocketException('offline');
      return (200, calendar, 0);
    }
    final args = {...uri.queryParameters, if (body != null) ...Uri.splitQueryString(body)};
    final name = uri.pathSegments[1];
    calls.add((body == null ? 'GET' : 'POST', name));
    final trouble = fail[name];
    if (trouble is int) return trouble >= 400 ? (trouble, '', 0) : (200, '{"response":{}}', trouble);
    if (trouble is String) return (200, trouble, 0);
    if (name == 'GetCurrentDefinition') {
      expect(args.containsKey('access_token'), isFalse);
      if (!sale) return (200, '{"response":{}}', 42);
      return ok({
        'definition': {
          'sale_reward_def_id': 11,
          'rtime_start_time': start - 5 * kEvDay,
          'rtime_end_time': start + 13 * kEvDay,
          'num_items_per_def': total,
        },
        'reward_items': [
          {'community_definition': {'item_title': 'Long Scarf'}},
        ],
      });
    }
    if (args['access_token'] != 'fresh' && args['access_token'] != login().split('||')[1]) return (401, '', 0);
    switch (name) {
      case 'GetClaimedSaleRewards':
        return ok({if (earned > 0) 'num_items_earned': earned});
      case 'CanClaimItem':
        return ok({if (sticker) 'can_claim': true});
      case 'ClaimItem':
        sticker = false;
        return ok({'next_claim_time': start + kEvDay});
      case 'GetDiscoveryQueue':
        if (args['rebuild_queue'] == 'true') {
          queue = [next, next + 1, next + 2];
          next += 3;
        }
        return ok({if (queue.isNotEmpty) 'appids': queue});
      case 'SkipDiscoveryQueueItem':
        expect(queue.remove(int.parse(args['appid']!)), isTrue);
        if (queue.isEmpty) {
          finished++;
          if (finished <= perDay && earned < total) earned++;
        }
        return ok({});
    }
    throw StateError(name);
  }
}

void main() {
  late Directory dir;
  late FakeSteam steam;
  late EvHelper helper;
  late int now;

  setUp(() {
    dir = Directory.systemTemp.createTempSync('events');
    steam = FakeSteam();
    now = start;
    helper = EvHelper(() => dir.path, http: steam.call, get: steam.open, clock: () => now, wait: (_) async {});
  });
  tearDown(() => dir.deleteSync(recursive: true));

  EvOptions opts(String mode, [Map<String, dynamic> more = const {}]) =>
      EvOptions.fromConfig({'event_mode': mode, ...more});
  Future<EvOutcome> go(
          {String mode = 'auto', bool signed = true, bool? run, String account = '1', Map<String, dynamic> more = const {}}) =>
      helper.round(opts(mode, more), account: account, loginSecure: signed ? login() : '', run: run);

  test('calendar page, summer time and Steam days', () {
    expect([
      for (final e in evParseCalendar(calendar))
        (e.kind, e.name, evSteamDay(e.start), evSteamDay(e.end), e.cancelled),
    ], [
      ('sale', 'Winter Sale 2026', '2026-12-17', '2027-01-04', false),
      ('fest', 'Desktop Companion Fest', '2027-01-14', '2027-01-18', false),
      ('fest', 'Shop & Keeper Fest', '2027-01-25', '2027-02-01', false),
      ('nextfest', 'Next Fest', '2027-02-22', '2027-03-01', true),
      ('sale', 'Spring Sale 2027', '2027-03-18', '2027-03-25', false),
      ('nextfest', 'Next Fest', '2027-06-14', '2027-06-21', false),
    ]);
    expect(evSteamTime(2026, 12, 17), 1797530400);
    expect(evSteamTime(2027, 6, 24) % kEvDay, 17 * 3600);
    final turn = evSteamTime(2026, 12, 22);
    expect((evSteamDay(turn - 1), evSteamDay(turn)), ('2026-12-21', '2026-12-22'));
    for (final page in ['', '<h2>x</h2>', '<h2>Winter Sale | February 31, 2026 - March 3, 2026</h2>']) {
      expect(evParseCalendar(page), isEmpty);
    }
    final awards = evWithAwards(evParseCalendar(calendar)).singleWhere((e) => e.kind == 'awards');
    expect((awards.name, evSteamDay(awards.end)), ('Steam Awards 2026', '2027-01-02'));
    expect(evAwardsPage(awards), endsWith('/2026'));
  });

  test('options: defaults and nonsense', () {
    final d = EvOptions.defaults;
    expect((d.mode, d.queueType, d.on('event_queue_always'), d.number('event_item_seconds')), ('remind', 'new', false, 5));
    expect(d.notify, kEvDefaultNotices);
    final o = opts('steal', {'event_queues_max': 99, 'event_check_hours': 'x', 'event_notify': ['fest', 7], 'event_queue': 1});
    expect((o.mode, o.number('event_queues_max'), o.number('event_check_hours'), o.on('event_queue')), ('remind', 10, 6, true));
    expect(o.notify, ['fest']);
    expect(EvOptions.fromConfig(o.toConfig()).toConfig(), o.toConfig());
  });

  test('auto earns everything and then stops', () async {
    final out = await go();
    expect((out.report!.queues, out.report!.apps, out.report!.gained, out.report!.error), (3, 9, 3, ''));
    expect((out.overview.earned, out.overview.open), (3, 0));
    final before = steam.count('GetDiscoveryQueue');
    expect((await go()).report!.apps, 0);
    expect(steam.count('GetDiscoveryQueue'), before);
  });

  test('stops when Steam counts one a day, keeps the daily maximum per account', () async {
    steam.perDay = 1;
    final out = await go();
    expect((out.report!.queues, out.report!.gained, out.report!.capped), (2, 1, true));
    expect((await go()).report!.capped, isTrue);
    expect(steam.finished, 2);
    steam.perDay = 9;
    now += kEvDay;
    expect((await go()).overview.earned, 3);
    steam.earned = 0;
    expect((await go(account: '2', more: {'event_queues_max': 1})).report!.queues, 1);
    expect((await go(account: '2', more: {'event_queues_max': 1})).report!.queues, 0);
  });

  test('remind only looks and says everything once', () async {
    final out = await go(mode: 'remind');
    expect(out.report, isNull);
    expect({for (final c in steam.calls) c.$1}, {'GET'});
    expect(steam.count('GetDiscoveryQueue'), 0);
    expect([for (final n in out.notices) n.kind], ['awards', 'sale', 'open']);
    expect((await go(mode: 'remind')).notices, isEmpty);
    now += kEvDay;
    expect([for (final n in (await go(mode: 'remind')).notices) n.kind], ['open']);
    now = start + 12 * kEvDay;
    expect([for (final n in (await go(mode: 'remind')).notices) n.kind], contains('ending'));
    now = evSteamTime(2027, 3, 18) - 3600;
    expect([for (final n in (await go(mode: 'remind')).notices) (n.kind, n.name, n.soon)], [('sale', 'Spring Sale 2027', true)]);
  });

  test('without login, without sale, sticker', () async {
    final out = await go(mode: 'remind', signed: false);
    expect((out.overview.earned, out.overview.error, out.overview.reward!.names.single), (null, '', 'Long Scarf'));
    expect((await go(signed: false)).report!.error, 'login');
    steam.sticker = true;
    final s = await go(more: {'event_queue': false});
    expect((s.report!.sticker, s.report!.apps, s.overview.stickerNext), (true, 0, start + kEvDay));
    steam.sale = false;
    expect((await go()).report!.queues, 0);
    expect((await go(more: {'event_queue_always': true, 'event_queues_max': 2})).report!.queues, 2);
  });

  test('every problem has a reason and never shows the login', () async {
    for (final (name, trouble, kind) in <(String, Object, String)>[
      ('GetDiscoveryQueue', 404, 'changed'),
      ('GetDiscoveryQueue', 429, 'busy'),
      ('GetDiscoveryQueue', '<html>', 'changed'),
      ('SkipDiscoveryQueueItem', 84, 'busy'),
      ('SkipDiscoveryQueueItem', 8, 'changed'),
      ('GetClaimedSaleRewards', 503, 'busy'),
      ('GetCurrentDefinition', '{"response":{"definition":{}}}', 'changed'),
    ]) {
      steam
        ..fail.clear()
        ..fail[name] = trouble
        ..earned = 0;
      final out = await go(account: '$name$trouble');
      expect([out.overview.error, out.report?.error], contains(kind), reason: '$name $trouble');
      expect((await helper.load())['busy'], 0);
    }
    steam.fail
      ..clear()
      ..['GetDiscoveryQueue'] = 404;
    await expectLater(EvClient(loginSecure: login(), http: steam.call).queue('new'),
        throwsA(isA<EvError>().having((e) => '$e', 'text', isNot(contains('token')))));
    steam.fail
      ..clear()
      ..['CanClaimItem'] = 42
      ..['calendar'] = true;
    dir.listSync().forEach((f) => f.deleteSync());
    final out = await go();
    expect((out.report!.error, out.overview.error), ('', ''));
    expect([for (final e in out.overview.events) e.name], contains('Spring Sale 2027'));
  });

  test('an expired login gets a fresh token', () async {
    await helper.round(opts('remind'), account: '1', loginSecure: login(1));
    expect(steam.community, 1);
  });

  test('stop, due and a broken state file', () async {
    var left = 20;
    helper = EvHelper(() => dir.path, http: steam.call, get: steam.open, clock: () => now, wait: (_) async {
      if (--left == 0) helper.stopping = true;
    });
    var out = await go();
    expect((out.report!.apps, out.report!.stopped, out.overview.queuesToday), (3, true, 1));
    helper.stopping = false;
    final auto = opts('auto');
    expect(await helper.due(opts('off'), '2'), isFalse);
    expect((await helper.due(auto, '1'), await helper.due(auto, '2')), (false, true));
    now += 6 * 3600;
    expect(await helper.due(auto, '1'), isTrue);
    await helper.change({'busy': now}); // the other app is at it
    expect(await helper.due(auto, '1'), isFalse);
    File('${dir.path}/$kEvStateFile').writeAsStringSync(
        '{"accounts": 5, "calendar": [1, {}], "reward": "x", "told": 3, "busy": "x", "error": 4}');
    left = 9999;
    out = await go();
    expect(out.overview.earned, 3);
  });

  EventDesk makeDesk(List<String> log, List<String> pc, List<String> phone, {bool Function()? blocked}) => EventDesk(
        helper: helper,
        login: () => (account: '1', sessionId: 's', loginSecure: login(), country: 'DE'),
        log: log.add,
        desktop: (_, x) => pc.add(x),
        phone: (_, x) => phone.add(x),
        blocked: blocked ?? () => false,
      );

  test('desk: news go to the log, the PC and the phone', () async {
    final log = <String>[], pc = <String>[], phone = <String>[];
    var blocked = true;
    final desk = makeDesk(log, pc, phone, blocked: () => blocked)..setOptions(opts('auto', {'event_phone': false}));
    expect(await desk.start(true), isFalse);
    blocked = false;
    expect(await desk.start(), isTrue);
    expect(log.first, contains('9'));
    expect((pc.length, phone.length, desk.running), (1, 0, false));
    expect((desk.status()['items_earned'], desk.status()['items_total'], desk.status()['mode']), (3, 3, 'auto'));
    log.clear();
    steam.fail['GetCurrentDefinition'] = 404;
    await desk.start();
    await desk.start();
    expect(log.length, 1); // the same problem only once
    desk.dispose();
  });

  testWidgets('card: state, question, options', (tester) async {
    L10n.setLanguage('en');
    addTearDown(() => L10n.setLanguage('de'));
    final asked = <String>[], opened = <String>[], saved = <String, dynamic>{};
    final desk = makeDesk([], [], []);
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: EventsCard(
            palette: AppPalette.of(AppStylePreset.values.first),
            desk: desk,
            onOptions: (patch) {
              saved.addAll(patch);
              desk.setOptions(desk.options.patched(patch));
            },
            confirm: (m) async {
              asked.add(m);
              return false;
            },
            openUrl: opened.add,
          ),
        ),
      ),
    ));
    await tester.pump();
    Future<void> tap(String key) async {
      await tester.ensureVisible(find.byKey(ValueKey(key)));
      await tester.tap(find.byKey(ValueKey(key)));
      await tester.pump();
    }

    await tap('event_run');
    expect(asked, hasLength(1));
    expect(steam.calls, isEmpty); // a "no" does nothing
    await tap('ev_open_queue');
    expect(opened, [kEvQueuePage]);
    await tap('event_advanced');
    await tap('event_notify_fest');
    await tap('event_sticker');
    expect(saved['event_notify'], kEvNotices);
    expect(saved['event_sticker'], isFalse);
    final field = find.byKey(const ValueKey('event_queues_max'));
    await tester.ensureVisible(field);
    await tester.enterText(field, '50');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await tester.pump();
    expect(desk.options.number('event_queues_max'), 10);
    expect(tester.takeException(), isNull);
  });

  test('every language fills every line', () {
    addTearDown(() => L10n.setLanguage('de'));
    final view = EvOverview(
        checked: start,
        reward: EvReward(1, 0, start + 9, 3, const ['A']),
        earned: 1,
        events: [EvEvent('sale', 'S', 0, start + 9), EvEvent('fest', 'F', start + 9, start + 99, cancelled: true)],
        queuesToday: 2,
        stickerNext: start + 9,
        error: 'busy');
    final rep = EvReport()
      ..queues = 1
      ..apps = 12
      ..sticker = true
      ..capped = true
      ..stopped = true
      ..error = 'login';
    for (final lang in L10n.tables.keys) {
      L10n.setLanguage(lang);
      for (final line in [
        ...evOverviewLines(evT, view, start, signedIn: true),
        ...evOverviewLines(evT, const EvOverview(), start, signedIn: false),
        ...evEventLines(evT, view, start),
        evReportText(evT, rep, view),
        for (final k in kEvNotices)
          for (final soon in [false, true]) evNoticeText(evT, EvNotice('k', k, 'Name', 5, earned: -1, total: 3, soon: soon)),
      ]) {
        expect(line, isNotEmpty);
        expect(line, isNot(anyOf(contains('{'), contains('ev_'))), reason: lang);
      }
    }
  });
}
