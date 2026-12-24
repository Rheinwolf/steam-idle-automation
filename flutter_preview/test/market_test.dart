import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/card_farming.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/market.dart';
import 'package:steam_idle_preview/core/market_desk.dart';
import 'package:steam_idle_preview/core/market_texts.dart';
import 'package:steam_idle_preview/core/trade_stock.dart';
import 'package:steam_idle_preview/market_dialog.dart';
import 'package:steam_idle_preview/theme.dart';

/// Inventory and market (v4.0.4). Same fixture as tests/test_market.py; Steam is never asked.
final Map<String, dynamic> fix =
    jsonDecode(File('../tests/fixtures/shared/market.json').readAsStringSync()) as Map<String, dynamic>;
final MarketWallet wallet = MarketWallet.parse((fix['wallet'] as Map)['page'] as String);
List<MarketListing> ownListings() =>
    [for (final part in MarketListing.parts) ...MarketListing.parse((fix['listings'] as Map)[part], part)];
List<MarketItem> allItems() => MarketItem.parse(fix['inventory'] as List);

/// Answers like Steam and remembers what would have been sent.
class FakeSteam {
  final List<String> sent = [];
  final Map<String, Object> fail = {}; // asset id -> status or exception

  Future<(int, String, String)> call(Uri uri, Map<String, String> headers, String? body) async {
    String json(Object? o) => jsonEncode(o);
    final path = uri.path;
    if (headers.containsKey('x-valve-request-type')) {
      final change = body != null;
      expect(headers['x-valve-request-type'], change ? 'mutationAction' : 'queryAction');
      final m = change ? jsonDecode(body) as Map : const {};
      final args = (change ? m['mp'] : jsonDecode(uri.queryParameters['qp']!)) as List;
      Object? data;
      switch (change ? m['m'] : uri.queryParameters['q']) {
        case 'Load':
          sent.add('orders');
          data = {
            'success': true,
            'data': {'eCurrency': 3, 'amtMinSellOrder': 6, 'cBuyOrders': 2, 'rgCompactBuyOrders': [5, 2]},
          };
        case 'QueryMyListings':
          data = (fix['listings'] as Map)[(args[2] as Map)['category']];
        case 'CancelSellListing':
          sent.add('cancel ${args[0]}');
          data = 1;
        case 'UpdateSellListingPrice':
          final problem = fail.remove('${args[0]}');
          if (problem is Exception) throw problem;
          if (problem == null) sent.add('reprice ${args.join(' ')}');
          data = problem != null
              ? {'eResult': 1, 'eUpdateResult': 84, 'csecCooldown': 130}
              : {'eResult': 1, 'eUpdateResult': 1, 'bRequiresConfirmation': true, 'eConfirmationMethod': 2};
      }
      return (200, json({'data': data}), '$uri');
    }
    if (body != null) {
      final form = Uri.splitQueryString(body);
      expect(form['sessionid'], 'abc');
      final asset = form['assetid'] ?? form['communityitemid'] ?? '';
      final problem = fail.remove(asset);
      if (problem is Exception) throw problem;
      if (problem is int) return (problem, json({'success': false, 'message': 'No'}), '$uri');
      if (path.contains('ajaxunpackbooster')) {
        sent.add('open $asset');
        return (200, json({'success': 1, 'rgItems': [{'name': 'Red Spy'}, {'name': 'Blue', 'foil': true}]}), '$uri');
      }
      if (path.contains('ajaxcreatebooster')) {
        sent.add('create ${form['appid']} ${form['series']} ${form['tradability_preference']}');
        return (200, json({'purchase_result': {'success': 1}, 'goo_amount': '1150', 'tradable_goo_amount': 1050}), '$uri');
      }
      sent.add('${path.split('/').where((x) => x.isNotEmpty).last} $asset ${form['price'] ?? ''}'.trim());
      return (200, json({'success': true, 'needs_mobile_confirmation': true}), '$uri');
    }
    if (path.startsWith('/inventory/')) {
      final pages = fix['inventory'] as List;
      return (200, json(pages[uri.queryParameters.containsKey('start_assetid') ? 1 : 0]), '$uri');
    }
    if (path.contains('priceoverview')) {
      sent.add('price');
      final name = uri.queryParameters['market_hash_name'];
      final p = name == kSackOfGems ? [59, null] : (fix['prices'] as Map)[name] as List?;
      if (p == null) return (500, 'null', '$uri');
      String? text(Object? cents) => cents == null ? null : '${((cents as int) / 100).toStringAsFixed(2)}€';
      return (200, json({'success': true, 'lowest_price': text(p[0]), 'median_price': text(p[1])}), '$uri');
    }
    if (path.contains('goovalue')) return (200, json({'success': 1, 'goo_value': '100'}), '$uri');
    if (path.contains('/badges')) return (200, fix['badges'] as String, '$uri');
    if (path.contains('/gamecards')) return (200, fix['cards'] as String, '$uri');
    if (path.contains('/boostercreator')) return (200, (fix['boosters'] as Map)['page'] as String, '$uri');
    return (200, (fix['wallet'] as Map)['page'] as String, '$uri');
  }

  List<String> get changes => sent.where((x) => x != 'price' && x != 'orders').toList();
}

void main() {
  late Directory dir;
  late FakeSteam steam;
  late Map<String, Object> opts;
  final waits = <double>[];

  Map<String, MarketOrders>? ordersOf(Map<dynamic, dynamic>? raw) => raw == null
      ? null
      : {
          for (final e in raw.entries)
            '${e.key}': MarketOrders(
                levels: [for (final x in (e.value as List)[0] as List) ((x as List)[0] as int, x[1] as int)],
                lowest: (e.value as List)[1] as int?),
        };

  setUp(() async {
    dir = Directory.systemTemp.createTempSync('sia_market_');
    steam = FakeSteam();
    opts = Map.of(kMarketDefaults);
    waits.clear();
    L10n.setLanguage('de');
  });
  tearDown(() {
    CacheStore.closeAll();
    dir.deleteSync(recursive: true);
  });

  MarketDesk makeDesk() => MarketDesk(
        () => opts,
        MarketClient('abc', 'x', 76561197960265729, send: steam.call),
        pricesPath: '${dir.path}/$kMarketPricesFile',
        logPath: '${dir.path}/$kMarketLogFile',
        sleep: (s) async => waits.add(s),
        trader: TradeClient(get: (uri, _) async => fail('not asked for: $uri')),
      );

  Future<MarketDesk> loaded() async {
    final desk = makeDesk();
    expect(desk.load(), isTrue);
    await desk.finished;
    expect(desk.problem, isFalse, reason: desk.status);
    return desk;
  }

  List<MarketItem> named(MarketDesk d, List<String> names) =>
      d.items.where((i) => names.contains(i.hashName)).toList();

  test('money, fees and wallet follow the shared fixture', () {
    for (final [text, cents] in (fix['money'] as List).cast<List<dynamic>>()) {
      expect(parseMoney(text), cents, reason: '$text');
    }
    for (final [net, price] in (fix['fees'] as List).cast<List<dynamic>>()) {
      expect(wallet.buyerPays(net as int), price);
    }
    for (final [price, net] in (fix['seller_gets'] as List).cast<List<dynamic>>()) {
      expect(wallet.sellerGets(price as int), net);
    }
    expect(wallet.known, isTrue);
    expect(wallet.currency, (fix['wallet'] as Map)['currency']);
    expect(MarketWallet.parse('<html>nothing</html>').known, isFalse);
    expect(MarketWallet.parse(r'x = JSON.parse("{\"wallet_currency\":1}")').known, isTrue);
    expect(moneyText(123, 3, comma: true), '1,23 EUR');
  });

  test('readers give the same as Python', () {
    final want = fix['parsed'] as Map;
    expect([
      for (final i in allItems())
        [i.hashName, i.name, i.game, i.gameAppid, i.kind, i.marketable, i.assets, i.count, //
          [i.gemType.$1, i.gemType.$2, i.gemType.$3], i.note]
    ], want['items']);
    expect([
      for (final b in MarketBadge.parse(fix['badges'] as String))
        [b.appid, b.name, b.foil, b.level, b.have, b.total, b.ready, b.drops]
    ], want['badges']);
    expect([for (final c in MarketSetCard.parse(fix['cards'] as String)) [c.name, c.owned]], want['cards']);
    expect([
      for (final x in ownListings())
        [x.id, x.name, x.game, x.price, x.net, x.waiting, x.hashName, x.held, x.currency, x.gamePart]
    ], want['listings']);
    expect(MarketListing.parse(null), isEmpty);
  });

  test('plans give the same as Python', () {
    final items = {for (final i in allItems()) i.hashName: i};
    final prices = {
      for (final e in (fix['prices'] as Map).entries)
        '${e.key}': MarketPrice(lowest: (e.value as List)[0] as int?, median: (e.value as List)[1] as int?),
    };
    for (final c in (fix['plans'] as List).cast<Map<dynamic, dynamic>>()) {
      final sold = c['sold'] as List;
      final plan = MarketPlan.make([for (final n in c['items'] as List) items[n]!], prices, wallet,
          marketOptions(c['options'] as Map),
          soldItems: sold[0] as int, soldValue: sold[1] as int, orders: ordersOf(c['orders'] as Map?));
      expect([for (final x in plan.lines) [x.item.hashName, x.assets, x.price, x.net]], c['lines'],
          reason: '${c['name']}');
      expect([for (final (i, why) in plan.skipped) [i.hashName, why]], c['skipped'], reason: '${c['name']}');
    }
  });

  test('order book, new prices and boosters give the same as Python', () {
    for (final c in (fix['order_book'] as List).cast<Map<dynamic, dynamic>>()) {
      if (c['error'] != null) {
        expect(() => MarketOrders.parse(c['in'], 3, 0), throwsA(isA<MarketError>().having((e) => e.code, 'code', c['error'])));
        continue;
      }
      final got = MarketOrders.parse(c['in'], 3, 0);
      expect([[for (final (p, n) in got.levels) [p, n]], got.count, got.lowest], [c['levels'], c['count'], c['lowest']],
          reason: '${c['name']}');
    }
    MarketListing listing(Object? row) {
      final r = row! as List;
      return MarketListing('${r[0]}', '${r[1]}', '', r[2] as int, r[3] as int,
          created: (r[4] as num).toDouble(), waiting: r[5] as bool, hashName: '${r[1]}', held: r[6] as bool,
          currency: r[7] as int, gamePart: r[8] as int);
    }

    for (final c in (fix['reprices'] as List).cast<Map<dynamic, dynamic>>()) {
      final plan = MarketPricePlan.make((c['listings'] as List).map(listing), (c['every'] as List).map(listing), {
        for (final e in (c['prices'] as Map).entries)
          '${e.key}': MarketPrice(lowest: (e.value as List)[0] as int?, median: (e.value as List)[1] as int?),
      }, wallet, marketOptions(c['options'] as Map), now: (c['now'] as num).toDouble());
      expect([for (final x in plan.lines) [x.listing.id, x.price, x.net]], c['lines'], reason: '${c['name']}');
      expect([for (final (x, why) in plan.skipped) [x.id, why]], c['skipped'], reason: '${c['name']}');
    }

    final want = fix['boosters'] as Map;
    final (games, purse) = MarketBooster.parsePage(want['page'] as String)!;
    expect([purse.total, purse.tradable, purse.untradable], want['purse']);
    expect([for (final b in games) [b.appid, b.name, b.series, b.gems, b.ready, b.when, b.hashName]], want['parsed']);
    for (final c in (want['plans'] as List).cast<Map<dynamic, dynamic>>()) {
      final (take, skipped) = MarketBooster.plan(games, purse, marketOptions(c['options'] as Map));
      expect([for (final b in take) b.appid], c['take'], reason: '$c');
      expect([for (final (b, why) in skipped) [b.appid, why]], c['skipped'], reason: '$c');
    }
    for (final broken in ['', '<html></html>', 'CBoosterCreatorPage.Init([{', 'CBoosterCreatorPage.Init([nope])']) {
      expect(MarketBooster.parsePage(broken), isNull);
    }
  });

  test('options are cleaned like in Python and everything has a text', () {
    for (final c in (fix['options'] as List).cast<Map<dynamic, dynamic>>()) {
      final got = marketOptions(c['in'] as Map);
      for (final e in (c['out'] as Map).entries) {
        expect(got[e.key], e.value, reason: '${e.key}');
      }
    }
    expect({for (final (k, _) in [...kMarketBasicOptions, ...kMarketMoreOptions]) k}, kMarketDefaults.keys.toSet());
    expect(kMarketDefaults['market_sell_enabled'], isFalse);
    expect(kMarketDefaults['market_destroy_enabled'], isFalse);
    expect(kMarketDe.keys, containsAll([
      for (final k in kMarketDefaults.keys) 'mk_opt_${k.substring(7)}',
      for (final k in kMarketKinds) 'mk_kind_$k',
      for (final o in CardFarming.orders) 'cards_order_$o',
    ]));
  });

  test('farming order and warm-up', () async {
    final far = fix['farming'] as Map;
    final games = [
      for (final [id, name, drops, hours] in (far['games'] as List).cast<List<dynamic>>())
        CardGame(appid: id as int, name: name as String, drops: drops as int, hours: (hours as num).toDouble()),
    ];
    expect((far['orders'] as Map).keys.toSet(), CardFarming.orders.toSet());
    for (final e in (far['orders'] as Map).entries) {
      final got = CardFarming.withDrops(games, order: e.key as String, seed: far['seed'] as int);
      expect([for (final g in got) g.appid], e.value, reason: '${e.key}');
    }
    for (final c in (far['rounds'] as List).cast<Map<dynamic, dynamic>>()) {
      final got = CardFarming.pickRound(CardFarming.withDrops(games), c['parallel'] as int,
          warmupHours: (c['hours'] as num).toDouble(), warmupParallel: c['side'] as int);
      expect([for (final g in got) g.appid], c['run']);
    }

    final hours = {1: 0.0, 2: 0.0, 3: 5.0};
    final started = <int>[], stopped = <int>[];
    final farmer = CardFarmer(
      fetch: () async => [
        for (final e in hours.entries) CardGame(appid: e.key, name: '${e.key}', drops: e.key, hours: e.value)
      ],
      startGame: (g) async {
        started.add(g.appid);
        return true;
      },
      stopGame: (id) async => stopped.add(id),
      isRunning: (_) => true,
      onEvent: (_, [_]) {},
      warmupHours: 2,
      warmupParallel: 8,
    );
    await farmer.runRound();
    expect(started, [1, 2]);
    hours.addAll({1: 2.5, 2: 2.5});
    await farmer.runRound();
    expect(stopped, [2]);
    expect(farmer.running.keys, [1]);
  });

  test('reading changes nothing', () async {
    final desk = await loaded();
    for (final work in [
      () => desk.loadPrices(desk.items),
      () => desk.loadGems(desk.items),
      desk.loadBadges,
      () => desk.loadSet(desk.badges.first),
      desk.loadListings,
      desk.loadListingPrices,
    ]) {
      expect(work(), isTrue);
      await desk.finished;
      expect(desk.problem, isFalse, reason: desk.status);
    }
    expect(steam.changes, isEmpty);
    final spy = named(desk, ['440-Red Spy']).single;
    expect(desk.netOf(spy), 4);
    expect(desk.better(spy), 'gems'); // 100 gems bring 5, the card 4
    final asked = steam.sent.length;
    desk.loadPrices(desk.items);
    await desk.finished;
    expect(steam.sent.length, asked); // still fresh
  });

  test('nothing is sent without a yes or with the switch off', () async {
    final desk = await loaded();
    final plan = await desk.plan(desk.items);
    final blocked = throwsA(isA<MarketNotAllowed>());
    expect(() => desk.sell(plan, confirmed: true), blocked);
    expect(() => desk.toGems([], confirmed: true), blocked);
    expect(() => desk.craft(const MarketBadge(1, 'x'), confirmed: true), blocked);
    expect(() => desk.cancel([]), blocked);
    opts.addAll({'market_sell_enabled': true, 'market_destroy_enabled': true});
    expect(() => desk.sell(plan), blocked);
    expect(() => desk.toGems([]), blocked);
    expect(() => desk.craft(const MarketBadge(1, 'x')), blocked);
    desk.allowed = () => false;
    expect(() => desk.sell(plan, confirmed: true), blocked);
    desk
      ..allowed = (() => true)
      ..wallet = const MarketWallet();
    expect(() => desk.sell(plan, confirmed: true), blocked);
    expect(steam.changes, isEmpty);
  });

  test('sale, daily log and a refused piece', () async {
    opts['market_sell_enabled'] = true;
    final desk = await loaded();
    desk.prepare(named(desk, ['440-Red Spy', '440-Red Spy (Foil)']));
    await desk.finished;
    final plan = desk.takePlan()! as MarketPlan;
    expect(desk.takePlan(), isNull);
    expect(desk.preview(plan).$2, contains('Glanzkarten bleiben'));
    desk.sell(plan, confirmed: true);
    await desk.finished;
    expect(steam.changes, ['sellitem 1 4', 'sellitem 2 4']);
    expect(desk.status, contains('Bitte bestätige 2'));
    expect(named(desk, ['440-Red Spy']).single.assets, ['3']);
    expect(await desk.log.today(desk.client.steamId), (2, 8));
    expect(await desk.log.today(1), (0, 0));

    steam.sent.clear();
    steam.fail['1'] = 400;
    opts['market_keep_copies'] = 0;
    final again = await loaded();
    again.prepare(named(again, ['440-Red Spy']));
    await again.finished;
    again.sell(again.takePlan()! as MarketPlan, confirmed: true);
    await again.finished;
    expect(steam.changes, ['sellitem 2 4', 'sellitem 3 4']);
  });

  test('a lost answer is never repeated', () async {
    opts.addAll({'market_sell_enabled': true, 'market_keep_copies': 0, 'market_daily_items': 0});
    for (final problem in <Object>[const SocketException('gone'), 502, 401]) {
      steam.sent.clear();
      steam.fail['2'] = problem is int && problem == 502 ? const HttpException('lost') : problem;
      final desk = await loaded();
      desk.prepare(named(desk, ['440-Red Spy']));
      await desk.finished;
      desk.sell(desk.takePlan()! as MarketPlan, confirmed: true);
      await desk.finished;
      expect(steam.changes, ['sellitem 1 4'], reason: '$problem');
      expect(desk.status, contains('nicht von selbst wiederholt'));
    }
  });

  test('too many requests waits', () async {
    opts['market_sell_enabled'] = true;
    final desk = await loaded();
    desk.prepare(named(desk, ['440-Red Spy']));
    await desk.finished;
    steam.fail['1'] = 429;
    waits.clear();
    desk.sell(desk.takePlan()! as MarketPlan, confirmed: true);
    await desk.finished;
    expect(waits, contains(300));
    expect(steam.changes, ['sellitem 1 4', 'sellitem 2 4']);
  });

  test('gems, craft and cancel', () async {
    opts['market_destroy_enabled'] = true;
    final desk = await loaded();
    desk.loadGems(desk.items);
    await desk.finished;
    final plan = desk.gemPlan(desk.items);
    expect([for (final (i, a, _) in plan) (i.hashName, a.join(','))], [('440-Red Spy', '1,2')]);
    desk.toGems(plan, confirmed: true);
    await desk.finished;
    expect(desk.status, contains('200 Edelsteine'));
    desk.craft(const MarketBadge(620, 'Portal', foil: true), confirmed: true);
    await desk.finished;
    desk.loadListings();
    await desk.finished;
    desk.cancel(desk.listings.take(1), confirmed: true);
    await desk.finished;
    expect(steam.changes, ['ajaxgrindintogoo 1', 'ajaxgrindintogoo 2', 'ajaxcraftbadge', 'cancel 12']);
  });

  test('buy orders: ask, sell to them, keep them', () async {
    opts['market_sell_enabled'] = true;
    final desk = await loaded();
    final spy = named(desk, ['440-Red Spy']);
    expect(desk.highestOrder('440-Red Spy'), isNull);
    desk.loadPrices(spy);
    await desk.finished;
    expect(steam.sent, ['price']);
    opts['market_orders_with_prices'] = true;
    desk.loadPrices(spy);
    await desk.finished;
    expect(desk.highestOrder('440-Red Spy'), 5);
    expect(desk.priceOf(spy.single)?.lowest, 6); // both live in one entry
    expect(MarketPriceBook(desk.book.path).orders('440-Red Spy', 3, 1)?.levels, [(5, 2)]);
    desk.prepareOrders(spy);
    await desk.finished;
    final plan = desk.takePlan()! as MarketPlan;
    expect(desk.preview(plan).$1, contains(marketT('mk_order_note')));
    desk.sell(plan, confirmed: true);
    await desk.finished;
    expect(steam.changes, ['sellitem 1 3', 'sellitem 2 3']);
  });

  test('a new price: preview, yes, cooldown, lost answer', () async {
    opts['market_min_price'] = 0.01;
    final desk = await loaded();
    Future<MarketPricePlan> make() async {
      desk.loadListings();
      await desk.finished;
      desk.listings = [desk.listings[0], desk.listings[1].withPrice(10, 8)];
      desk.prepareReprice(desk.listings);
      await desk.finished;
      return desk.takePlan()! as MarketPricePlan;
    }

    final plan = await make();
    expect([for (final x in plan.lines) (x.listing.id, x.price, x.net)], [('11', 6, 4)]);
    expect(desk.previewPrices(plan).$2, contains(marketT('mk_skip_waiting')));
    final blocked = throwsA(isA<MarketNotAllowed>());
    expect(() => desk.reprice(plan, confirmed: true), blocked);
    opts['market_sell_enabled'] = true;
    expect(() => desk.reprice(plan), blocked);
    desk.reprice(plan, confirmed: true);
    await desk.finished;
    expect(steam.changes, ['reprice 11 4 2003']);
    expect(desk.listings[1].price, 6);
    expect(await desk.log.today(desk.client.steamId), (0, 0));

    steam.sent.clear();
    steam.fail['11'] = 84;
    desk.reprice(await make(), confirmed: true);
    await desk.finished;
    expect(desk.status, contains('3 min'));
    steam.fail['11'] = const SocketException('gone');
    desk.reprice(await make(), confirmed: true);
    await desk.finished;
    expect(desk.status, contains('nicht von selbst wiederholt'));
    expect(steam.changes, isEmpty);
  });

  test('open and make booster packs', () async {
    opts['market_booster_keep'] = 1;
    final desk = await loaded();
    const pack = MarketItem(
        hashName: '440-X Booster Pack', name: 'X', game: 'X', gameAppid: 440, kind: 'booster', assets: ['7', '8', '9'], count: 3);
    desk.items = [...desk.items, pack];
    final plan = desk.unpackPlan(desk.items);
    expect([for (final (i, a) in plan) (i.name, a.join(','))], [('X', '7,8')]);
    desk.loadBoosters();
    await desk.finished;
    expect(desk.boosterState(desk.boosters.first), contains('24 Dec @ 1:00pm'));
    final (take, head, rows) = desk.boosterPreview(desk.boosters);
    expect([for (final b in take) b.appid], [570, 620]);
    expect(head, contains('1750'));
    expect(rows, contains(marketT('mk_skip_later')));
    final blocked = throwsA(isA<MarketNotAllowed>());
    expect(() => desk.unpack(plan, confirmed: true), blocked);
    expect(() => desk.createBoosters(take, confirmed: true), blocked);
    opts['market_destroy_enabled'] = true;
    expect(() => desk.unpack(plan), blocked);
    expect(() => desk.createBoosters(take), blocked);
    expect(steam.changes, isEmpty);

    steam.fail['8'] = const SocketException('gone');
    desk.unpack(plan, confirmed: true);
    await desk.finished;
    expect(steam.changes, ['open 7']);
    expect(desk.status, allOf(contains('Red Spy, Blue ★'), contains('nicht von selbst wiederholt')));

    steam.sent.clear();
    final dearer = MarketBooster(570, 'Dota', gems: 900); // Steam asks for more now: left alone
    desk.createBoosters([dearer, take[1]], confirmed: true);
    await desk.finished;
    expect(steam.changes, ['create 620 1 1']);
    expect(desk.status, contains('1150'));
    expect(desk.boosters[2].ready, isFalse);
  });

  testWidgets('dialog: switch, preview, yes', (tester) async {
    tester.view.physicalSize = const Size(1300, 900);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final desk = makeDesk();
    await tester.runAsync(() async {
      desk.load();
      await desk.finished;
    });
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: MarketDialog(
          palette: AppPalette.of(AppStylePreset.values.first),
          desk: desk,
          options: () => opts,
          onOption: (k, v) => opts[k] = v,
          openUrl: (_) {},
        ),
      ),
    ));
    Future<void> tap(String key) async {
      await tester.ensureVisible(find.byKey(ValueKey(key)));
      await tester.tap(find.byKey(ValueKey(key)));
      await tester.pump();
      for (var i = 0; i < 200 && desk.busy.isNotEmpty; i++) {
        await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 5))); // real file access
        await tester.pump();
      }
      expect(desk.busy, isEmpty);
      await tester.pumpAndSettle();
    }

    await tap('mk_row_440-Red Spy|11');
    await tap('mk_sell'); // switched off: leads to the options
    expect(find.byKey(const ValueKey('market_sell_enabled')), findsOneWidget);
    expect(steam.sent, isEmpty);
    await tap('market_sell_enabled');
    expect(opts['market_sell_enabled'], isTrue);
    await tap('mk_advanced');
    expect(find.byKey(const ValueKey('market_undercut')), findsOneWidget);
    await tap('mk_tab_items');
    await tap('mk_sell');
    expect(find.text('Diese Gegenstände anbieten?'), findsOneWidget);
    await tap('mk_no');
    expect(steam.changes, isEmpty);
    await tap('mk_sell');
    await tap('mk_yes');
    expect(steam.changes, ['sellitem 1 4', 'sellitem 2 4']);
    await tap('mk_tab_boosters');
    await tap('mk_row_620');
    await tap('mk_create'); // switched off: leads to the options
    expect(find.byKey(const ValueKey('market_sell_enabled')), findsOneWidget);
    opts['market_destroy_enabled'] = true;
    await tap('mk_tab_boosters');
    await tap('mk_create');
    await tap('mk_no');
    expect(steam.changes, hasLength(2));
    for (final t in ['badges', 'listings', 'options']) {
      await tap('mk_tab_$t');
    }
    tester.view.physicalSize = const Size(620, 560); // small window, long words
    for (final lang in ['ru', 'ar', 'de']) {
      L10n.setLanguage(lang);
      for (final t in ['items', 'badges', 'boosters', 'listings', 'options']) {
        await tap('mk_tab_$t');
      }
      expect(tester.takeException(), isNull, reason: lang);
    }
  });
}
