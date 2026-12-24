import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/store_search.dart';
import 'package:steam_idle_preview/core/store_search_texts.dart';

/// v3.9.2: same behaviour as tests/test_store_search.py in the Python app.
void main() {
  final now = DateTime.now().millisecondsSinceEpoch ~/ 1000;
  const y2019 = 1560000000; // June 2019
  const y2023 = 1690000000; // July 2023

  CatalogApp app(
    String name, {
    int kind = 0,
    int? ach,
    int price = -1,
    int orig = -1,
    int discount = 0,
    int rvPct = -1,
    int rvCount = 0,
    List<int> tags = const [],
    List<int> cats = const [],
    int released = 0,
    String dev = '',
    String pub = '',
    int platforms = kCatPlatformWindows,
    int deck = 0,
    bool cards = false,
    bool free = false,
    bool soon = false,
    int dv = kCatDetailsVersion,
  }) =>
      CatalogApp(
        name: name,
        kind: kind,
        achievements: ach,
        price: price,
        orig: orig,
        discount: discount,
        rvPct: rvPct,
        rvCount: rvCount,
        tags: tags,
        cats: cats,
        released: released,
        dev: dev,
        pub: pub,
        platforms: platforms,
        deck: deck,
        cards: cards,
        free: free,
        comingSoon: soon,
        detailsAt: now.toDouble(),
        dv: dv,
      );

  SteamCatalog catalog() {
    final c = SteamCatalog(null);
    c.apps.addAll({
      10: app('Achievement Monster', ach: 5000, price: 99, orig: 499, discount: 80, rvPct: 60, rvCount: 900,
          tags: [1, 2], released: y2019, dev: 'Cheap Studio', pub: 'Cheap Pub'),
      20: app('Portal 2', ach: 51, price: 969, orig: 969, rvPct: 98, rvCount: 390000, tags: [3, 4], cats: [1, 9],
          released: 1303000000, dev: 'Valve', pub: 'Valve',
          platforms: kCatPlatformWindows | kCatPlatformMac | kCatPlatformLinux, deck: 3, cards: true),
      30: app('Tiny Puzzle', ach: 12, price: 49, orig: 49, rvPct: 85, rvCount: 40, tags: [2], released: y2023,
          cards: true),
      40: app('Free Shooter', ach: 100, free: true, rvPct: 70, rvCount: 5000, tags: [4], deck: 2),
      50: app('Future Game', soon: true, tags: [1]),
      60: app('Giveaway Tale', ach: 20, price: 0, orig: 1999, discount: 100, rvPct: 90, rvCount: 300),
      70: app('Old Entry', ach: 8, price: 199, orig: 199, dv: 1),
      80: app('Some DLC', kind: 4, ach: 3, price: 149, orig: 149),
      90: CatalogApp(name: 'Delisted Thing', kind: kCatKindNoStore, detailsAt: now.toDouble(), dv: kCatDetailsVersion),
    });
    return c;
  }

  SsTagNames tags() => SsTagNames(null)
    ..tags.addAll({1: 'Indie', 2: 'Puzzle', 3: 'Co-op', 4: 'Shooter', 5: 'Open World'});

  Future<List<int>> ids(SteamCatalog c, SsQuery q, {Set<int> owned = const {}}) async =>
      [for (final h in (await ssSearch(c, q, owned: owned, tags: tags(), yieldEvery: 3)).hits) h.appid];

  Future<List<int>> line(SteamCatalog c, String text, {Set<int> owned = const {}}) =>
      ids(c, SsQuery(text: text), owned: owned);

  test('Tobias example: 5000 trophies, in German and English', () async {
    final c = catalog();
    for (final t in ['ach>=5000', 'trophäen>=5000', 'erfolge>=5.000', 'achievements >= 5000']) {
      expect(await line(c, t), [10], reason: t);
    }
  });

  test('search line words', () async {
    final c = catalog();
    expect(await line(c, 'portal'), [20]);
    expect(await line(c, '20'), [20]);
    expect(await line(c, '"tiny puzzle"'), [30]);
    expect(await line(c, '-portal'), isNot(contains(20)));
    expect((await line(c, 'preis<=1'))..sort(), [10, 30, 60]);
    expect((await line(c, 'price:0..1,50'))..sort(), [10, 30, 60, 80]);
    expect(await line(c, 'preis:gratis'), [60]);
    expect(await line(c, 'bewertung>=95 stimmen>=100000'), [20]);
    expect(await line(c, 'jahr:2023'), [30]);
    expect(await line(c, 'released>=2019-01-01 released<2020'), [10]);
    expect(await line(c, 'erschienen:2019'), [10]);
    expect(await line(c, 'typ:dlc'), [80]);
    expect((await line(c, 'tag:puzzle'))..sort(), [10, 30]);
    expect((await line(c, 'tag:#4'))..sort(), [20, 40]);
    expect(await line(c, '-tag:Shooter'), isNot(contains(40)));
    expect(await line(c, 'cat:koop'), [20]);
    expect(await line(c, 'entwickler:valve'), [20]);
    expect(await line(c, 'os:linux'), [20]);
    expect(await line(c, 'deck:verified'), [20]);
    expect(await line(c, 'f2p:ja'), [40]);
    expect(await line(c, 'demnächst:ja'), [50]);
    expect(await line(c, 'besitz:ja', owned: {30}), [30]);
    expect(await line(c, 'owned:no', owned: {30}), isNot(contains(30)));
  });

  test('unknown words are reported', () async {
    final res = await ssSearch(catalog(), SsQuery(text: 'foo:bar typ:raumschiff portal'), tags: tags());
    expect(res.warnings, ['foo:bar', 'typ:raumschiff']);
    expect([for (final h in res.hits) h.appid], [20]);
  });

  test('form filters', () async {
    final c = catalog();
    expect(await ids(c, SsQuery(achMin: 1000)), [10]);
    expect((await ids(c, SsQuery(priceMin: 0.01, priceMax: 1.0)))..sort(), [10, 30]);
    expect((await ids(c, SsQuery(ppaMax: 0.05)))..sort(), [10, 30, 60]);
    expect(await ids(c, SsQuery(kinds: ['no_store'])), [90]);
    expect(await ids(c, SsQuery(platforms: ['mac', 'linux'])), [20]);
    expect(await ids(c, SsQuery(tagsAll: [1, 2])), [10]);
    expect(await ids(c, SsQuery(owned: 'hide'), owned: {10, 20}), isNot(anyOf(contains(10), contains(20))));
    expect(await ids(c, SsQuery(soon: 'only')), [50]);
    final res = await ssSearch(c, SsQuery(limit: 2));
    expect(res.hits.length, 2);
    expect(res.total, c.apps.length);
    expect(res.missingDetails, 1);
  });

  test('cheap games raise the game count', () async {
    final c = catalog();
    Future<List<int>> preset(String k, {Set<int> owned = const {}, double? cheap}) =>
        ids(c, ssPresetQuery(k, cheapMax: cheap), owned: owned);
    expect(await preset('cheap_games'), [30, 10]);
    expect(await preset('cheap_games', owned: {30}), [10]);
    expect(await preset('cheap_games', cheap: 2.5), [30, 10, 70]);
    expect(await preset('most_ach'), [10]);
    expect(await preset('giveaways'), [60]);
    for (final k in kSsPresets.keys) {
      final r = await ssSearch(c, ssPresetQuery(k), tags: tags());
      expect(r.warnings, isEmpty, reason: k);
    }
  });

  test('unknown values sort last', () async {
    final hits = (await ssSearch(catalog(), SsQuery(kinds: ['game']))).hits;
    for (final desc in [false, true]) {
      final order = [for (final h in ssSortHits(List.of(hits), 'price', desc)) h.appid];
      expect(order.sublist(order.length - 2).toSet(), {40, 50});
    }
    expect([for (final h in ssSortHits(List.of(hits), 'price', false)) h.appid].take(3), [60, 30, 10]);
  });

  test('query and options round-trip and cleaning', () {
    final q = SsQuery(text: 'x', kinds: ['game'], priceMax: 1.5, owned: 'hide', tagsAll: [3], limit: 7);
    expect(SsQuery.fromJson(q.toJson()).toJson(), q.toJson());
    final bad = SsQuery.fromJson({'kinds': ['game', 'rocket'], 'owned': 'maybe', 'sort': 'nope', 'price_max': 'abc',
      'limit': -5, 'tags_all': ['4', 'x'], 'deck': 'sure'});
    expect(bad.kinds, ['game']);
    expect(bad.owned, 'any');
    expect(bad.sort, 'relevance');
    expect(bad.priceMax, isNull);
    expect(bad.limit, 0);
    expect(bad.tagsAll, [4]);
    final o = SsOptions.fromConfig({
      'store_search_columns': ['price', 'bogus', 'price'], 'store_search_limit': -3, 'store_search_delay_ms': 99999,
      'store_search_double': 'explode', 'store_search_cheap_max': '0', 'store_search_tag_language': 'German!',
      'store_search_presets': [{'name': ' Mine ', 'query': {'text': 'ach>=1'}}, {'name': ''}],
    });
    expect(o.columns, ['name', 'price']);
    expect(o.limit, 0);
    expect(o.delayMs, 5000);
    expect(o.doubleAction, 'store');
    expect(o.cheapMax, 0.01);
    expect(o.tagLanguage, '');
    expect([for (final p in o.presets) p['name']], ['Mine']);
    expect(SsOptions.fromConfig({}).columns, kSsDefaultColumns);
  });

  test('formatting and CSV', () async {
    expect(ssFmtPrice(99), '0,99 €');
    expect(ssFmtPrice(123456, comma: false), '1,234.56 €');
    expect(ssFmtPpa(99 / 5000), '0,0002 €');
    expect(ssFmtDate(y2023), '2023-07-22');
    expect(ssPlatformsText(kCatPlatformWindows | kCatPlatformVr), 'Win VR');
    final hits = (await ssSearch(catalog(), SsQuery(text: 'ach>=5000'))).hits;
    final csv = ssCsv(hits, tags: tags(), tagCount: 2);
    expect(csv.startsWith('\uFEFFappid;name;type;achievements;price_eur'), isTrue);
    expect(csv, contains('10;Achievement Monster;game;5000;0.99;4.99;80;0.0002;60;900;2019-06-08'));
    expect(csv, contains('Indie, Puzzle'));
  });

  test('tag names: refresh, cache, find', () async {
    final dir = Directory.systemTemp.createTempSync('sstags');
    final t = SsTagNames('${dir.path}/$kSsTagsFile');
    expect(t.isDue('german'), isTrue);
    await t.refresh('german', now: 1000, get: (uri) async {
      if (uri.path.contains('GetTagList')) {
        expect(uri.queryParameters['language'], 'german');
        return {'response': {'tags': [{'tagid': 7, 'name': 'Rätsel'}]}};
      }
      return [{'categoryid': 9, 'name': 'Co-op'}];
    });
    final again = SsTagNames('${dir.path}/$kSsTagsFile');
    expect(again.tagName(7), 'Rätsel');
    expect(again.tagName(8), '#8');
    expect(again.isDue('german', now: 1000 + 3600), isFalse);
    expect(again.isDue('english', now: 1000 + 3600), isTrue);
    expect(again.findTags('rät'), {7});
    expect(again.findCats('co-op'), {9});
    expect(again.findCats('Einzelspieler'), {2});
    await expectLater(SsTagNames(null).refresh('english', get: (_) async => {'response': {}}), throwsFormatException);
    CacheStore.closeAll(); // Windows keeps an open steam_cache.db
    dir.deleteSync(recursive: true);
  });

  test('catalog keeps the search fields (shared file with the Python app)', () {
    final c = SteamCatalog(null);
    c.setDetails(620, {
      'success': 1, 'type': 0, 'name': 'Portal 2',
      'release': {'steam_release_date': 1303171200, 'is_coming_soon': false},
      'best_purchase_option': {'packageid': 7877, 'final_price_in_cents': 193, 'original_price_in_cents': 969,
        'discount_pct': 80},
      'reviews': {'summary_filtered': {'review_count': 394119, 'percent_positive': 98}},
      'platforms': {'windows': true, 'mac': true, 'steamos_linux': true, 'steam_deck_compat_category': 3,
        'vr_support': {}},
      'tags': [{'tagid': 3859, 'weight': 100}, {'tagid': 1664, 'weight': 900}],
      'categories': {'supported_player_categoryids': [2, 9], 'feature_categoryids': [22, 29],
        'controller_categoryids': [28]},
      'basic_info': {'developers': [{'name': 'Valve'}], 'publishers': [{'name': 'Valve'}, {'name': 'Valve'}]},
    }, now.toDouble());
    final e = c.apps[620]!;
    expect([e.price, e.orig, e.discount], [193, 969, 80]);
    expect([e.rvPct, e.rvCount], [98, 394119]);
    expect(e.platforms, kCatPlatformWindows | kCatPlatformMac | kCatPlatformLinux);
    expect(e.deck, 3);
    expect(e.tags, [1664, 3859]);
    expect(e.cats, [2, 9, 22, 28, 29]);
    expect([e.dev, e.pub], ['Valve', 'Valve']);
    expect(e.dv, kCatDetailsVersion);
    final json = e.toJson();
    // the same keys the Python app writes
    expect(json['orig'], 969);
    expect(json['rel'], 1303171200);
    expect([json['rvp'], json['rvn'], json['plat'], json['deck'], json['dv']], [98, 394119, 7, 3, kCatDetailsVersion]);
    final back = CatalogApp.fromJson(json);
    expect(back.toJson(), json);
    final old = CatalogApp.fromJson({'name': 'x', 'price': 100, 'details_at': now, 'kind': 0});
    expect([old.dv, old.orig, old.rvPct, old.tags.length], [0, -1, -1, 0]);
  });

  test('needsDetails: never asked first, then the search-field upgrade, then stale', () {
    final c = SteamCatalog(null);
    c.apps.addAll({
      1: CatalogApp(name: 'never'),
      2: app('old dv', dv: 1),
      3: app('fresh'),
      4: CatalogApp(name: 'stale', kind: 0, detailsAt: (now - kCatalogDetailsTtlSec - 10).toDouble(), dv: 2),
      5: CatalogApp(name: 'nostore', kind: kCatKindNoStore, detailsAt: now.toDouble()),
    });
    expect(c.needsDetails(now: now), [1, 2, 4]);
  });

  test('every Store-search text has an English translation', () {
    for (final e in kSsDe.entries) {
      expect(enTexts.containsKey(e.value), isTrue, reason: e.key);
    }
  });
}
