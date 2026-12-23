import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/inventory.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/market.dart';
import 'package:steam_idle_preview/core/market_desk.dart';
import 'package:steam_idle_preview/inventory_view.dart';
import 'package:steam_idle_preview/theme.dart';

/// The Inventory page (v4.3.6). Same fixture as tests/test_inventory.py; Steam is never asked.
Map<String, dynamic> _read(String name) =>
    jsonDecode(File('../tests/fixtures/shared/$name.json').readAsStringSync()) as Map<String, dynamic>;
final Map<String, dynamic> fix = _read('inventory');
final Map<String, dynamic> market = _read('market');
final Set<String> guard = (fix['protect'] as List).cast<String>().toSet();
final List<MarketItem> gameItems =
    MarketItem.parse(fix['game_inventory'] as List, app: 730, context: 2, owner: fix['owner'] as String);
final List<MarketItem> all = [...MarketItem.parse(market['inventory'] as List), ...gameItems];
int? net(MarketItem i) => i.marketable ? (fix['nets'] as Map)[i.marketKey] as int? : null;

/// Two inventories and a third that Steam does not hand out.
class FakeSteam {
  final List<String> sent = [];
  int closed = 500;
  String? page;

  Future<(int, String, String)> call(Uri uri, Map<String, String> headers, String? body) async {
    final path = uri.path;
    if (body != null) {
      final f = Uri.splitQueryString(body);
      sent.add('${path.split('/').where((x) => x.isNotEmpty).last} ${f['appid']}/${f['contextid']} ${f['assetid']}');
      return (200, jsonEncode({'success': true, 'needs_mobile_confirmation': true}), '$uri');
    }
    if (path.startsWith('/inventory/')) {
      final app = path.split('/')[3];
      sent.add('inventory $app');
      if (app == '440') return (closed, 'null', '$uri');
      final pages = (app == '730' ? fix['game_inventory'] : market['inventory']) as List;
      return (200, jsonEncode(pages[uri.queryParameters.containsKey('start_assetid') ? 1 : 0]), '$uri');
    }
    if (path.contains('priceoverview')) {
      sent.add('price ${uri.queryParameters['appid']} ${uri.queryParameters['market_hash_name']}');
      return (200, jsonEncode({'success': true, 'lowest_price': '0,50€', 'median_price': '0,50€'}), '$uri');
    }
    if (path.endsWith('orderbook')) {
      sent.add('orders ${uri.queryParameters['qp']}');
      return (200, jsonEncode({
          'data': {
            'success': true,
            'data': {'eCurrency': 3, 'amtMinSellOrder': 6, 'cBuyOrders': 2, 'rgCompactBuyOrders': [5, 2]},
          }
        }), '$uri');
    }
    final sources = ((fix['sources'] as List).first as Map)['page'];
    return (200, '${(market['wallet'] as Map)['page']}$sources', '$uri');
  }
}

void main() {
  late Directory dir;
  late FakeSteam steam;
  late Map<String, Object> opts;
  final waits = <double>[];

  setUp(() {
    dir = Directory.systemTemp.createTempSync('sia_inventory_');
    steam = FakeSteam();
    opts = {...kMarketDefaults, ...kInventoryDefaults};
    waits.clear();
    L10n.setLanguage('de');
  });
  tearDown(() {
    CacheStore.closeAll();
    dir.deleteSync(recursive: true);
  });

  InventoryDesk makeDesk() => InventoryDesk(
        () => opts,
        InventoryClient('abc', 'x', 76561197960265729, send: steam.call),
        pricesPath: '${dir.path}/$kMarketPricesFile',
        logPath: '${dir.path}/$kMarketLogFile',
        sleep: (s) async => waits.add(s),
      );

  Future<InventoryDesk> loaded() async {
    final desk = makeDesk()..load();
    await desk.finished;
    return desk;
  }

  void price(InventoryDesk desk, [int cents = 50]) {
    for (final i in desk.items.where((i) => i.marketable)) {
      desk.book.put(i.marketKey, desk.currency, MarketPrice(lowest: cents, median: cents, time: marketNow()));
    }
  }

  test('items of a game and their market names', () {
    expect([
      for (final i in gameItems)
        [i.key, i.marketKey, i.hashName, i.name, i.game, i.gameAppid, i.kind, i.app, i.context, i.type, i.assets, //
          i.count, i.marketable]
    ], fix['game_items']);
    for (final [app, name, key] in (fix['keys'] as List).cast<List<dynamic>>()) {
      expect(marketKeyOf(app as int, name as String), key);
      expect(splitMarketKey(key as String), (app, name));
    }
    expect(marketUrl('730:Glove Case'), 'https://steamcommunity.com/market/listings/730/Glove%20Case');
    for (final c in (fix['sources'] as List).cast<Map<dynamic, dynamic>>()) {
      expect([for (final s in InventorySource.parse(c['page'] as String)) [s.app, s.context, s.name, s.count]], c['out']);
    }
  });

  test('filter, bulk sale and options give the same as Python', () {
    for (final c in (fix['filters'] as List).cast<Map<dynamic, dynamic>>()) {
      final wanted = InventoryFilter.from(c['in']);
      expect(wanted.toMap(), c['saved'], reason: '${c['in']}');
      expect([for (final i in all) if (wanted.matches(i, net(i), guard.contains(i.marketKey))) i.key], c['out'],
          reason: '${c['in']}');
    }
    for (final c in (fix['for_sale'] as List).cast<Map<dynamic, dynamic>>()) {
      final own = inventoryOptions(c['options'] as Map);
      final o = {
        ...marketOptions(c['options'] as Map),
        for (final e in kInventoryRules.entries) e.key: own[e.value]!,
        'inventory_kinds': own['inventory_kinds']!,
      };
      expect([for (final i in inventoryForSale(all, o, guard)) i.key], c['out']);
    }
    for (final c in (fix['options'] as List).cast<Map<dynamic, dynamic>>()) {
      final got = inventoryOptions(c['in'] as Map);
      expect({for (final k in (c['out'] as Map).keys) k: got[k]}, c['out']);
    }
    expect(inventoryOptions(const {}), kInventoryDefaults);
    final shown = {for (final (k, _) in [...kInventorySellOptions, ...kInventoryMoreOptions]) k};
    expect(kInventoryDefaults.keys.toSet().difference(shown), {'inventory_filter', 'inventory_protect'});
    for (final k in shown) {
      expect(marketT(inventoryOptionKey(k)), isNot(inventoryOptionKey(k)));
    }
  });

  test('protection, totals, time and file give the same as Python', () {
    for (final c in (fix['toggle'] as List).cast<Map<dynamic, dynamic>>()) {
      final rows = all.where((i) => (c['items'] as List).contains(i.marketKey));
      expect(toggledProtection((c['protect'] as List).cast<String>(), rows), c['out']);
    }
    List<Object> row(InventoryTotals x) => [x.name, x.lines, x.pieces, x.sellable, x.value, x.unpriced];
    expect(row(InventoryTotals.of(all, net)), fix['totals']);
    expect([for (final x in InventoryTotals.byGame(all, net)) row(x)], fix['by_game']);
    for (final [steps, pause, out] in (fix['minutes'] as List).cast<List<dynamic>>()) {
      expect(inventoryMinutes(steps as int, pause as num), out);
    }
    final csv = fix['csv'] as Map;
    expect(
        inventoryCsv([for (final r in csv['rows'] as List) (r as List).cast<String>()],
            (csv['heads'] as List).cast<String>()),
        csv['out']);
  });

  test('loads every inventory, names the closed one and keeps the list without a login', () async {
    final desk = await loaded();
    expect({for (final i in desk.items) i.app}, {753, 730});
    expect(desk.failed, ['Team Fortress 2']);
    expect(desk.status, contains('Team Fortress 2'));
    expect(desk.problem, isFalse);
    final before = desk.items;
    steam.closed = 401;
    desk.load();
    await desk.finished;
    expect(desk.problem, isTrue);
    expect(desk.items, same(before));
    opts['inventory_skip_games'] = '440, 730';
    steam.sent.clear();
    desk.load();
    await desk.finished;
    expect(steam.sent.toSet(), {'inventory 753'});
  });

  test('sells a game item from its own inventory, only after a yes', () async {
    opts['market_sell_enabled'] = true;
    final desk = await loaded();
    price(desk);
    final cases = desk.items.where((i) => i.marketKey == '730:Glove Case').toList();
    desk.prepare(cases);
    await desk.finished;
    final plan = desk.takePlan()! as MarketPlan;
    expect(plan.pieces, 3);
    expect(desk.preview(plan).$1, contains('Steam-App'));
    expect(() => desk.sell(plan), throwsA(isA<MarketNotAllowed>()));
    steam.sent.clear();
    desk.sell(plan, confirmed: true);
    await desk.finished;
    expect(steam.sent, ['sellitem 730/2 901', 'sellitem 730/2 902', 'sellitem 730/2 903']);
    expect(desk.items.any((i) => i.marketKey == '730:Glove Case'), isFalse);
    await desk.readSales();
    expect([for (final e in desk.sales) e['hash_name']], List.filled(3, '730:Glove Case'));
    expect(desk.salesText(), contains('3'));
  });

  test('sells to the buy orders of the right game', () async {
    opts['market_sell_enabled'] = true;
    opts['market_order_min_percent'] = 0;
    final desk = await loaded();
    steam.sent.clear();
    final cases = desk.items.where((i) => i.marketKey == '730:Glove Case').toList();
    desk.prepareOrders(cases);
    await desk.finished;
    expect(steam.sent, ['orders [730,"Glove Case"]']);
    expect(desk.highestOrder('730:Glove Case'), 5);
    final plan = desk.takePlan()! as MarketPlan;
    expect(plan.toOrders, isTrue);
    expect(plan.lines.single.price, 5);
    expect(plan.lines.single.assets, ['901', '902']);
  });

  test('protected boosters stay closed', () async {
    final desk = await loaded();
    const pack = MarketItem(hashName: '440-Pack Booster Pack', name: 'Pack', kind: 'booster', marketable: true,
        assets: ['77'], count: 1);
    expect(desk.unpackPlan([pack]), hasLength(1));
    opts['inventory_protect'] = ['440-Pack Booster Pack'];
    expect(desk.unpackPlan([pack]), isEmpty);
  });

  test('protection holds for every way, own rules stay on this page', () async {
    opts['inventory_protect'] = ['440-Red Spy', '730:Glove Case'];
    opts['market_keep_copies'] = 5;
    final desk = await loaded();
    price(desk);
    expect(desk.forSale(desk.items).where((i) => desk.protected.contains(i.marketKey)), isEmpty);
    final plan = await desk.plan(desk.items);
    expect({for (final (i, why) in plan.skipped) if (why == 'protected') i.marketKey}, desk.protected);
    expect(desk.preview(plan).$2, contains('von dir geschützt'));
    final card = desk.items.where((i) => i.marketKey == '440-Red Spy').toList();
    desk.gems[card.first.gemType] = 20;
    expect(desk.gemPlan(card), isEmpty);
    opts['inventory_protect'] = const <String>[];
    expect(desk.gemPlan(card), isNotEmpty);
    final cases = desk.items.where((i) => i.marketKey == '730:Glove Case').toList();
    expect((await desk.plan(cases)).pieces, 3);
    desk.careful = true; // the market window is open: its rules count
    expect((await desk.plan(cases)).pieces, 0);
  });

  group('page', () {
    late List<String> told;
    late List<String> opened;

    Future<void> show(WidgetTester tester, InventoryDesk? desk, {Size size = const Size(1200, 800)}) async {
      told = [];
      opened = [];
      tester.view
        ..physicalSize = size
        ..devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: InventoryView(
            palette: AppPalette.of(AppStylePreset.steamNeon),
            desk: desk,
            options: () => opts,
            onOption: (k, v) => opts[k] = v,
            openUrl: opened.add,
            openMarket: (tab) => opened.add('market $tab'),
            toLogin: () => opened.add('login'),
            export: (rows, heads) => told.add('${rows.length}/${heads.length}'),
            tell: told.add,
          ),
        ),
      ));
      await tester.pump();
    }

    Future<InventoryDesk> ready(WidgetTester tester) async {
      final desk = (await tester.runAsync(loaded))!;
      price(desk);
      return desk;
    }

    /// Until the desk is idle: files are read outside of the test's own clock.
    Future<void> settle(WidgetTester tester, InventoryDesk desk) async {
      await tester.pump();
      for (var i = 0; i < 200 && desk.busy.isNotEmpty; i++) {
        await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 5)));
        await tester.pump();
      }
      expect(desk.busy, isEmpty);
      await tester.pumpAndSettle();
    }

    Finder key(String k) => find.byKey(ValueKey(k));

    testWidgets('sells everything shown after two questions', (tester) async {
      final desk = await ready(tester);
      await show(tester, desk);
      expect(key('inv_row_730:Glove Case|11'), findsOneWidget);
      await tester.enterText(key('inv_search'), 'glove');
      await tester.pump();
      expect(key('inv_row_440-Red Spy|11'), findsNothing);
      steam.sent.clear();
      await tester.tap(key('inv_sell_all'));
      await tester.pumpAndSettle();
      await tester.tap(key('inv_yes')); // switches selling on
      await settle(tester, desk);
      expect(opts['market_sell_enabled'], isTrue);
      expect(steam.sent.where((x) => x.startsWith('sellitem')), isEmpty);
      expect(find.textContaining('3 × Glove Case'), findsOneWidget);
      await tester.tap(key('inv_yes'));
      await settle(tester, desk);
      expect(steam.sent.where((x) => x.startsWith('sellitem')).length, 3);
      expect(key('inv_row_730:Glove Case|11'), findsNothing);
    });

    testWidgets('a no sells nothing', (tester) async {
      opts['market_sell_enabled'] = true;
      final desk = await ready(tester);
      await show(tester, desk);
      await tester.tap(key('inv_sell_all'));
      await settle(tester, desk);
      await tester.tap(key('inv_no'));
      await tester.pumpAndSettle();
      expect(steam.sent.where((x) => x.startsWith('sellitem')), isEmpty);
    });

    testWidgets('filter, protection, views and double click', (tester) async {
      final desk = await ready(tester);
      await show(tester, desk);
      await tester.tap(key('inv_row_440-Red Spy|11'));
      await tester.pump(const Duration(milliseconds: 500));
      await tester.tap(key('inv_protect'));
      await tester.pump();
      expect(opts['inventory_protect'], ['440-Red Spy']);
      await tester.tap(key('inv_f_twice'));
      await tester.pump();
      expect(opts['inventory_filter'], {'twice': true});
      expect(key('inv_row_730:Service Medal|00'), findsNothing);
      await tester.tap(key('inv_reset'));
      await tester.pump();
      expect(opts['inventory_filter'], isEmpty);
      await tester.tap(key('inv_view_games'));
      await tester.pump();
      expect(key('inv_row_game_Counter-Strike 2'), findsOneWidget);
      await tester.tap(key('inv_view_sold'));
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 100)));
      await tester.pump();
      await tester.tap(key('inv_view_items'));
      await tester.pump();
      await tester.tap(key('inv_row_730:Glove Case|11'));
      await tester.tap(key('inv_row_730:Glove Case|11'));
      await tester.pump();
      expect(opened, ['https://steamcommunity.com/market/listings/730/Glove%20Case']);
      await tester.tap(key('inv_export'));
      expect(told.last, '8/10');
    });

    testWidgets('no login shows the way to it', (tester) async {
      await show(tester, null);
      await tester.tap(key('inv_to_login'));
      expect(opened, ['login']);
    });

    testWidgets('fits in every language and size', (tester) async {
      final desk = await ready(tester);
      for (final lang in ['de', 'ru', 'ar', 'ja']) {
        L10n.setLanguage(lang);
        for (final size in const [Size(700, 560), Size(1000, 640), Size(1700, 1000)]) {
          await show(tester, desk, size: size);
          expect(tester.takeException(), isNull, reason: '$lang $size');
        }
      }
    });
  });
}
