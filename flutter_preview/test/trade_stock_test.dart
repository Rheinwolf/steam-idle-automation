import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/market.dart';
import 'package:steam_idle_preview/core/market_desk.dart';
import 'package:steam_idle_preview/core/market_texts.dart';
import 'package:steam_idle_preview/core/trade_stock.dart';
import 'package:steam_idle_preview/market_dialog.dart';
import 'package:steam_idle_preview/theme.dart';

/// Missing cards at the exchange bot (v4.3.4). Same fixture as tests/test_trade_stock.py; no request leaves the test.
Map<String, dynamic> _read(String name) =>
    jsonDecode(File('../tests/fixtures/shared/$name.json').readAsStringSync()) as Map<String, dynamic>;
final Map<String, dynamic> fix = _read('trade_stock');
final Map<String, dynamic> steam = _read('market');

MarketBadge badge(int have, int total, {bool ready = false, bool foil = false}) =>
    MarketBadge(440, 'Game', have: have, total: total, ready: ready, foil: foil);
BotGame? game(Object? row) =>
    row is List ? BotGame(row[0] as int, row[1] as int, row[2] as int, row[3] as bool) : null;

void main() {
  late Directory dir;
  late Map<String, Object> opts;
  late List<String> asked;
  Object? problem; // exception or status

  setUp(() {
    dir = Directory.systemTemp.createTempSync('sia_trade_');
    opts = Map.of(kMarketDefaults);
    asked = [];
    problem = null;
    L10n.setLanguage('de');
  });
  tearDown(() {
    CacheStore.closeAll();
    dir.deleteSync(recursive: true);
  });

  Future<(int, String)> site(Uri uri, Map<String, String> headers) async {
    expect(headers, {'user-agent': kTradeUserAgent}); // no login, no cookie
    final p = problem;
    if (p is int) return (p, '');
    if (p is String) return (200, p);
    if (p != null) throw p;
    asked.add('$uri');
    return (200, '$uri' == kTradeListUrl ? jsonEncode(fix['list']) : fix['page'] as String);
  }

  MarketDesk makeDesk() => MarketDesk(
        () => opts,
        MarketClient('abc', 'x', 76561197960265729, send: (uri, _, body) async {
          expect(body, isNull); // nothing is sent to Steam
          if (uri.path.contains('/badges')) return (200, steam['badges'] as String, '$uri');
          if (uri.path.contains('/gamecards')) return (200, steam['cards'] as String, '$uri');
          return (200, '{"success":true}', '$uri');
        }),
        pricesPath: '${dir.path}/$kMarketPricesFile',
        logPath: '${dir.path}/$kMarketLogFile',
        sleep: (_) async {},
        trader: TradeClient(get: site),
      );

  test('rules follow the shared fixture', () {
    final got = BotGame.parse(fix['list']);
    expect({for (final e in got.entries) '${e.key}': [e.value.worth, e.value.total, e.value.stocked, e.value.open]},
        fix['parsed']);
    for (final broken in <Object?>[null, <Object>[], <String, Object>{}, {'data': null}, {'data': [1, <String, Object>{}, <Object>[]]}]) {
      expect(BotGame.parse(broken), isEmpty);
    }
    expect([for (final c in BotCard.parse(fix['page'] as String)) [c.name, c.stock, c.price]], fix['cards']);
    expect(BotCard.parse('<html>Not found</html>'), isEmpty);
    for (final [a, b, same] in (fix['names'] as List).cast<List<dynamic>>()) {
      expect(BotCard.same(a as String) == BotCard.same(b as String), same, reason: a);
    }
    for (final [have, total, ready, foil, row, want] in (fix['available'] as List).cast<List<dynamic>>()) {
      final (low, high) =
          tradeAvailable(badge(have as int, total as int, ready: ready as bool, foil: foil as bool), game(row));
      expect([low, high], want, reason: '$have/$total $row');
    }
    for (final [o, have, total, row, want] in (fix['filter'] as List).cast<List<dynamic>>()) {
      expect(tradeFits(badge(have as int, total as int), game(row), marketOptions(o as Map)), want, reason: '$o $row');
    }
    for (final c in (fix['options'] as List).cast<Map<dynamic, dynamic>>()) {
      final cleaned = marketOptions(c['in'] as Map);
      for (final e in (c['out'] as Map).entries) {
        expect(cleaned[e.key], e.value, reason: '${e.key}');
      }
    }
    for (final (values, start) in kMarketChoices.values) {
      expect(kMarketDe.keys, containsAll([for (final v in values) '$start$v']));
    }
  });

  test('one request for all games, exact after opening the set', () async {
    final desk = makeDesk();
    for (var i = 0; i < 2; i++) {
      expect(desk.loadTrade(), isTrue);
      await desk.finished;
      expect(desk.problem, isFalse, reason: desk.status);
    }
    expect(asked, [kTradeListUrl]);
    final b = desk.badges.firstWhere((b) => b.appid == 440);
    expect(desk.tradeRange(b), (0, 1));
    opts['market_trade_filter'] = 'complete';
    expect(desk.shownBadges(), isEmpty);
    for (var i = 0; i < 2; i++) {
      desk.loadSet(b);
      await desk.finished;
    }
    expect(asked, [kTradeListUrl, tradeGameUrl(440)]);
    expect(desk.tradeRange(b), (1, 1));
    expect(desk.shownBadges(), [b]);
    expect([for (final c in desk.sets[b.key]!) desk.botCardText(b, c)],
        ['', marketT('mk_trade_card', {'n': 1, 'credits': 9}), '']);
    final again = makeDesk(); // a new start uses the stored list
    expect(again.stock.games.length, desk.stock.games.length);
    expect(again.stock.fresh(6), isTrue);
    expect(again.stock.fresh(6, now: again.stock.time + 6 * 3600), isFalse);
    expect(again.stock.cards(440, 6)!.length, 3);
  });

  test('only when wanted, and the badges survive a dead site', () async {
    final desk = makeDesk();
    desk.loadBadges();
    await desk.finished;
    expect(asked, isEmpty);
    opts['market_trade_auto'] = true;
    for (final p in <Object>[const SocketException('gone'), 503, '<html>', '{}']) {
      problem = p;
      desk.loadBadges();
      await desk.finished;
      expect(desk.problem, isFalse);
      expect(desk.badges.length, 2);
      expect(desk.status, contains('SteamCardExchange'));
      desk.loadTrade();
      await desk.finished;
      expect(desk.problem, isTrue);
    }
    opts['market_trade_filter'] = 'some';
    expect(desk.shownBadges().length, 2);
  });

  testWidgets('dialog shows and links', (tester) async {
    tester.view.physicalSize = const Size(1300, 1000);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final desk = makeDesk();
    final opened = <String>[];
    await tester.runAsync(() async {
      desk.loadTrade();
      await desk.finished;
      desk.loadSet(desk.badges.firstWhere((b) => b.appid == 440));
      await desk.finished;
    });
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: MarketDialog(
          palette: AppPalette.of(AppStylePreset.values.first),
          desk: desk,
          options: () => opts,
          onOption: (k, v) => opts[k] = v,
          openUrl: opened.add,
        ),
      ),
    ));
    Future<void> tap(String key) async {
      for (var i = 0; i < 200 && desk.busy.isNotEmpty; i++) {
        await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 5)));
        await tester.pump();
      }
      await tester.ensureVisible(find.byKey(ValueKey(key)));
      await tester.tap(find.byKey(ValueKey(key)));
      await tester.pumpAndSettle();
    }

    await tap('mk_tab_badges');
    expect(find.textContaining('Beim Tauschbot: alle 1'), findsOneWidget);
    await tap('mk_trade_open');
    expect(opened, isEmpty); // nothing chosen yet
    await tap('mk_row_440');
    expect(find.textContaining('1 auf Lager, 9 Guthaben'), findsOneWidget);
    await tap('mk_trade_open');
    await tap('mk_trade_matcher');
    expect(opened, [tradeGameUrl(440), kTradeMatcherUrl]);
    opts['market_trade_bot'] = false;
    await tap('mk_tab_options');
    await tap('mk_tab_badges');
    expect(find.byKey(const ValueKey('mk_trade_load')), findsNothing);
    expect(find.textContaining('Beim Tauschbot'), findsNothing);
  });
}
