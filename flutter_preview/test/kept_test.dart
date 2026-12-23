import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/ach_extras_view.dart';
import 'package:steam_idle_preview/core/cache_dir.dart';
import 'package:steam_idle_preview/core/cache_manager.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/game_mods.dart';
import 'package:steam_idle_preview/core/inventory.dart';
import 'package:steam_idle_preview/core/kept.dart';
import 'package:steam_idle_preview/core/kept_texts.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/market.dart';
import 'package:steam_idle_preview/core/market_desk.dart';
import 'package:steam_idle_preview/core/steam_library.dart';
import 'package:steam_idle_preview/core/trade_stock.dart';
import 'package:steam_idle_preview/models.dart';

const me = '76561198000000001', other = '76561198000000002';

class FakeClient extends InventoryClient {
  FakeClient([String id = me]) : super('abc', 'x', int.parse(id));
  final List<String> calls = [];
  List<MarketItem> items = [item(const ['1', '2'])];

  static MarketItem item(List<String> assets) => MarketItem(
      hashName: '753-A', name: 'A', game: 'Game', gameAppid: 1, kind: 'card', //
      marketable: true, tradable: true, assets: assets, count: assets.length);

  @override
  Future<MarketWallet> wallet() async {
    calls.add('wallet');
    return const MarketWallet(currency: 3, known: true);
  }

  @override
  Future<List<MarketItem>> inventory(Future<void> Function() pause, {int app = kSteamApp, int context = kSteamContext, String owner = ''}) async {
    calls.add('inventory');
    return List.of(items);
  }

  @override
  Future<MarketPrice> price(String hash, int currency) async {
    calls.add('price');
    return MarketPrice(lowest: 100, median: 100, volume: 5, time: marketNow());
  }
}

void main() {
  // the same documents as the Python app writes and reads (tests/test_kept.py)
  final fixture = jsonDecode(File('../tests/fixtures/shared/kept.json').readAsStringSync()) as Map<String, dynamic>;
  late Directory dir;
  String path(String doc) => '${dir.path}/$doc.json';
  Object? plain(Object? v) => jsonDecode(jsonEncode(v));

  setUp(() {
    CacheStore.closeAll();
    dir = Directory.systemTemp.createTempSync('sia_kept_');
    fixture.forEach((doc, value) => CacheStore.save(path(doc), value as Map<String, dynamic>));
    L10n.setLanguage('en');
  });
  tearDown(() {
    L10n.setLanguage('de');
    CacheStore.closeAll();
    dir.deleteSync(recursive: true);
  });

  test('both apps read and write the same documents', () {
    final (games, fetched) = Kept.loadLibrary(dir.path, me);
    expect(fetched, 100);
    final tf2 = games.firstWhere((g) => g.appid == 440), portal = games.firstWhere((g) => g.appid == 620);
    expect([tf2.kind, tf2.total, portal.minutes, portal.recent, portal.unlocked, portal.total], ['free', null, 90, 5, 3, 51]);
    final (wishes, _) = Kept.loadWishlist(dir.path, me);
    final shelf = KeptShelf(me, dir.path);
    final lists = {
      'steam_items': [for (final x in shelf.list('steam_items', KeptShelf.item).$1) KeptShelf.itemRow(x)],
      'badges': [for (final x in shelf.list('badges', KeptShelf.badge).$1) KeptShelf.badgeRow(x)],
      'listings': [for (final x in shelf.list('listings', KeptShelf.listing).$1) KeptShelf.listingRow(x)],
      'boosters': [for (final x in shelf.list('boosters', KeptShelf.booster).$1) KeptShelf.boosterRow(x)],
    };
    final mod = Kept.loadMod(dir.path, 'm', 1, 60)!;
    for (final doc in fixture.keys) {
      CacheStore.delete(path(doc));
    }
    expect(Kept.saveLibrary(dir.path, me, games, 100), isTrue);
    expect(Kept.saveWishlist(dir.path, me, wishes, 50), isTrue);
    expect(shelf.put(lists, 7), isTrue);
    expect(Kept.saveMod(dir.path, 'm', mod, 60), isTrue);
    for (final doc in fixture.keys) {
      expect(plain(CacheStore.load(path(doc))), fixture[doc], reason: doc);
    }
  });

  test('every list belongs to one account', () {
    expect(Kept.loadLibrary(dir.path, other).$1, isEmpty);
    expect(Kept.loadWishlist(dir.path, other).$1, isEmpty);
    expect(KeptShelf(other, dir.path).list('badges', KeptShelf.badge).$1, isEmpty);
  });

  test('the last count stands until the new one is there, nothing is not saved over something', () {
    expect(Kept.saveLibrary(dir.path, me, const []), isFalse);
    Kept.saveLibrary(dir.path, me, const [KeptGame(620, 'Portal 2', minutes: 120)]);
    var g = Kept.loadLibrary(dir.path, me).$1.single;
    expect([g.minutes, g.unlocked, g.total], [120, 3, 51]);
    Kept.saveCounts(dir.path, me, {620: (9, 51), 1: (1, 1)});
    g = Kept.loadLibrary(dir.path, me).$1.single;
    expect([g.minutes, g.unlocked, g.total], [120, 9, 51]);
  });

  test('the lists get the library of the last time, seen through the settings of now', () async {
    Future<List<PreviewGame>> look(AppConfig cfg) async {
      final folder = CacheDir.of(cfg.dataDirPath);
      Directory(folder).createSync(recursive: true);
      CacheStore.save('$folder/library_cache.json', fixture['library_cache'] as Map<String, dynamic>);
      return (await SteamLibraryService.keptLibrary(LoadedUserState(config: cfg, doneAppIds: {}, achDoneAppIds: {}))).$1;
    }

    final all = await look(AppConfig(steamId: me, dataDirPath: dir.path, excluded: const {620}));
    expect([for (final g in all) (g.name, g.isFree, g.achUnlocked, g.achTotal, g.state)], [
      ('Portal 2', false, 3, 51, GameRunState.excluded),
      ('Team Fortress 2', true, 0, -1, GameRunState.queued),
    ]);
    expect([for (final g in await look(AppConfig(steamId: me, dataDirPath: dir.path, includeFree: false))) g.appid], [620]);
    expect(await look(AppConfig(steamId: other, dataDirPath: dir.path)), isEmpty);
  });

  test('a broken cache is an empty one', () {
    CacheStore.save(path(Kept.library), {'version': 1, 'steam_id': me, 'games': {'x': 1, '5': 3, '6': {'minutes': 'a'}}});
    expect(Kept.loadLibrary(dir.path, me).$1.length, lessThanOrEqualTo(1));
    CacheStore.save(path(Kept.inventory), {
      'version': 1,
      'steam_id': me,
      'lists': {
        'badges': {
          'fetched': 'x',
          'rows': [3, {'appid': 'five'}, {'appid': 5, 'name': 'G', 'news': 1}],
        },
      },
    });
    expect(KeptShelf(me, dir.path).list('badges', KeptShelf.badge).$1.single.appid, 5);
  });

  test('GitHub is asked once, and again after "Refresh"', () async {
    var asked = 0;
    Future<ModRelease> fetch(Map<String, dynamic> _) async {
      asked++;
      return const ModRelease('v2', 'n', 'u', 's', 'p');
    }

    Future<ModRelease> look([Map<String, dynamic> rules = const {}]) =>
        Kept.latestMod({'id': 'new'}, rules, fetch: fetch, folder: dir.path);
    await look();
    expect((await look()).version, 'v2');
    expect(asked, 1);
    CacheStore.expire(path(Kept.mods));
    expect((await look({Kept.mods: {'unit': 'never', 'every': 1}})).version, 'v2');
    expect(asked, 1);
    await look();
    expect(asked, 2);
  });

  MarketDesk desk(FakeClient client, {bool inventory = false}) {
    final opts = {...kMarketDefaults, ...kInventoryDefaults, 'market_sell_enabled': true, 'market_keep_copies': 0};
    final prices = '${dir.path}/$kMarketPricesFile', log = '${dir.path}/$kMarketLogFile';
    return inventory
        ? InventoryDesk(() => opts, client, pricesPath: prices, logPath: log, sleep: (_) async {})
        : MarketDesk(() => opts, client, pricesPath: prices, logPath: log, sleep: (_) async {});
  }

  test('the inventory is there at once next time, a sale looks at the one of now', () async {
    final first = desk(FakeClient())..load();
    await first.finished;
    expect(first.problem, isFalse, reason: first.status);

    final client = FakeClient();
    final next = desk(client);
    expect(next.items.single.assets, ['1', '2']);
    expect(next.young('items'), isTrue);
    expect(next.status, contains('from the cache'));
    expect(client.calls, isEmpty);
    expect(desk(FakeClient(other)).items, isEmpty);
    expect((desk(FakeClient(), inventory: true) as InventoryDesk).loaded, isFalse); // its list holds more games

    client.items = [FakeClient.item(const ['2'])]; // one was sold elsewhere
    next.prepare(next.items);
    await next.finished;
    expect(next.problem, isFalse, reason: next.status);
    expect(client.calls, contains('inventory'));
    expect((next.takePlan() as MarketPlan).lines.map((l) => l.assets), [['2']]);

    CacheStore.expire(path(Kept.inventory));
    expect(desk(FakeClient()).items, isNotEmpty);
    expect(desk(FakeClient()).young('items'), isFalse);
  });

  test('prices and stock deleted in the overview do not come back from memory', () {
    final book = MarketPriceBook(path('market_prices'))..put('a', 3, MarketPrice(lowest: 5, time: marketNow()));
    book.save();
    final stock = TradeStockBook(path('trade_stock'));
    expect(book.get('a', 3, 1)?.lowest, 5);
    CacheStore.expire(path('market_prices'));
    expect(book.get('a', 3, 1), isNull);
    CacheStore.deleteAll(dir.path);
    expect(book.get('a', 3, 1e9), isNull);
    expect(stock.fresh(1), isFalse);
  });

  test('achievement percentages are asked once a month', () async {
    var asked = 0;
    Future<Map<String, double>> fetch(int _) async {
      asked++;
      return {'A': 12.5};
    }

    for (var i = 0; i < 2; i++) {
      final runner = ExtrasRunner(() => path('ach_extras_cache'));
      expect(await runner.ratesOf(620, 30, fetch: fetch), {'A': 12.5});
      expect(await runner.ratesOf(620, 0, fetch: (_) async => {}), {'A': 12.5}); // no network: the old ones
    }
    expect(asked, 1);
  });

  test('every row of the overview has a name, words, an action and its real number of entries', () {
    for (final doc in kCacheTable) {
      expect(kCacheAction, contains(doc));
    }
    for (final doc in [...fixture.keys, 'family', 'market_prices', 'trade_stock', kCachePictures]) {
      expect(kKeptDe, contains('cache_name_$doc'));
      expect(kKeptDe, contains('cache_desc_$doc'));
      expect(keptT('cache_name_$doc'), isNot(kKeptDe['cache_desc_$doc']));
    }
    final info = CacheStore.info(dir.path);
    expect({for (final d in fixture.keys) d: info[d]!['rows']},
        {'library_cache': 2, 'wishlist_cache': 1, 'inventory_cache': 4, 'mod_releases': 1});
  });
}
