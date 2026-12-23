// v4.5.5: cheap packs and the Steam cart – same rules as tests/test_bundles.py and tests/test_cart.py.
// Steam is never asked; the cart lives in this file.
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/bundles.dart';
import 'package:steam_idle_preview/core/bundles_texts.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/cart.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/packs_view.dart';
import 'package:steam_idle_preview/theme.dart';

final Map fix = jsonDecode(File('../tests/fixtures/shared/bundles.json').readAsStringSync()) as Map;

Map<String, BdPack> packs() => {
      for (final p in (fix['items'] as List).map(BdPack.parse)) if (p != null) p.key: p,
    };

class FakeStore {
  FakeStore(Iterable<int> bundles, [Iterable<int> packages = const []])
      : items = {for (final i in bundles) i: item(2, i)},
        packages = [for (final i in packages) item(1, i)];
  final Map<int, Map> items;
  List<Map> packages;
  final List<(int, int)> asked = []; // first number, how many; -1 = a page of packages
  final List<int> fail = [];

  static Map item(int kind, int id) => {
        'item_type': kind, 'id': id, 'success': 1, 'name': 'Pack $id', 'included_appids': [id, id + 1], //
        'best_purchase_option': {'final_price_in_cents': '100', 'included_game_count': 2},
      };

  Future<(int, String, int)> call(Uri uri, String? body) async {
    if (fail.isNotEmpty) return (fail.removeAt(0), 'SECRET', 0);
    final q = jsonDecode(uri.queryParameters['input_json']!) as Map;
    final Map data;
    if (uri.path.contains('IStoreQueryService')) {
      final start = (q['query'] as Map)['start'] as int;
      asked.add((-1, start));
      data = {
        'metadata': {'total_matching_records': packages.length},
        'store_items': packages.skip(start).take(kBdPage).toList(),
      };
    } else {
      final ids = [for (final i in q['ids'] as List) (i as Map)['bundleid'] as int];
      asked.add((ids.first, ids.length));
      data = {'store_items': [for (final i in ids) items[i] ?? {'item_type': 2, 'id': i, 'success': 15}]};
    }
    return (200, jsonEncode({'response': data}), 0);
  }
}

String login([int? expires]) {
  final claims = {'exp': expires ?? DateTime.now().millisecondsSinceEpoch ~/ 1000 + 3600};
  final middle = base64Url.encode(utf8.encode(jsonEncode(claims))).replaceAll('=', '');
  return '76561190000000000%7C%7Ch.$middle.SECRET';
}

class FakeCart {
  List<String> inside = [];
  Set<String> refuse = {};
  final List<List<String>> posts = [];
  final Set<String> addresses = {};
  int code = 200;
  bool gone = false;

  Future<(int, String, int)> call(Uri uri, String? body) async {
    addresses.add(uri.path);
    expect(uri.query, contains('SECRET'));
    if (uri.path.endsWith('/GetCart/v1/')) {
      if (code != 200) return (code, 'SECRET', 0);
      return (
        200,
        jsonEncode({
          'response': {
            'cart': {
              'line_items': [
                for (final k in inside) {k.startsWith('bundle') ? 'bundleid' : 'packageid': int.parse(k.split(':')[1])},
              ],
            },
          },
        }),
        1
      );
    }
    final sent = jsonDecode(Uri.splitQueryString(body!)['input_json']!) as Map;
    final keys = [
      for (final i in sent['items'] as List)
        (i as Map).containsKey('bundleid') ? 'bundle:${i['bundleid']}' : 'sub:${i['packageid']}',
    ];
    posts.add(keys);
    if (gone) throw const SocketException('SECRET');
    if (keys.any(refuse.contains)) return (200, '{"response":{}}', 8);
    inside = [...inside, ...keys];
    return (200, '{"response":{}}', 1);
  }
}

List<CartLine> lines(Iterable<String> keys) => [
      for (final k in keys)
        () {
          final [kind, id] = k.split(':');
          return CartLine(CartMark(kind, int.parse(id), 'Name $id', 49), kind, int.parse(id), 49);
        }(),
    ];

void main() {
  late Directory tmp;
  late String path;
  setUp(() {
    tmp = Directory.systemTemp.createTempSync('packs');
    path = '${tmp.path}${Platform.pathSeparator}$kBdCacheFile';
    L10n.setLanguage('de');
  });
  tearDown(() {
    CacheStore.closeAll();
    tmp.deleteSync(recursive: true);
  });

  group('rules', () {
    test('reads the answers of Steam and finds the same as Python', () {
      expect({for (final e in packs().entries) e.key: e.value.toRow()}, fix['packs']);
      for (final broken in [null, [], {}, {'success': 1}, {'success': 1, 'item_type': 2, 'best_purchase_option': []}]) {
        expect(BdPack.parse(broken), isNull);
      }
      for (final c in fix['searches'] as List) {
        final hits = bdSearch(packs(), BdQuery.fromJson(c['query']),
            owned: {for (final a in c['owned'] as List) a as int}, now: fix['now'] as int);
        expect([for (final h in hits) h.pack.key], c['keys'], reason: '${c['query']}');
      }
      expect({for (final e in kBdPresets.entries) e.key: BdQuery.fromJson(e.value).toJson()}, fix['presets']);
    });

    test('odd options become the recommended ones', () {
      final odd = packOptions({
        'bundles_cache_hours': 'x', 'bundles_full_days': 9999, 'bundles_pause_ms': 1, 'bundles_limit': -4, 'bundles_double': '?', //
        'bundles_query': [1], 'cart_max_items': 0, 'cart_open': '?', 'cart_warn_total': double.nan,
      });
      expect(odd, {
        ...packOptions(const {}),
        'bundles_full_days': 365, 'bundles_pause_ms': 250, 'bundles_limit': 0, 'cart_max_items': 1, //
      });
    });

    test('every text exists in all languages', () {
      for (final lang in L10n.tables.keys.where((l) => l != 'de')) {
        for (final text in kPacksDe.values) {
          expect(L10n.tables[lang], contains(text), reason: lang);
        }
      }
    });
  });

  group('walk through the store', () {
    final waits = <Duration>[];
    Future<String> go(BdShelf shelf, FakeStore store, {double now = 1000, bool force = false, bool Function()? stop}) =>
        shelf.refresh(path, const {},
            http: store.call, pause: (d) async => waits.add(d), clock: () => now, force: force, shouldStop: stop);
    setUp(waits.clear);

    test('first all numbers, the next day only known and new ones', () async {
      final store = FakeStore([5, 232, 1900], [469, 470]), shelf = BdShelf();
      expect(await go(shelf, store), '');
      expect(shelf.packs.keys.toSet(), {'bundle:5', 'bundle:232', 'bundle:1900', 'sub:469', 'sub:470'});
      expect(store.asked.where((a) => a.$1 > 0), [for (var i = 0; i < 10 + kBdEmptyStop; i++) (1 + 200 * i, 200)]);
      final again = BdShelf.load(path);
      expect((again.packs.length, again.fetched, again.full, again.walk), (5, 1000.0, 1000.0, ''));
      store.asked.clear();
      store.items
        ..remove(5)
        ..[1950] = FakeStore.item(2, 1950);
      store.packages = [FakeStore.item(1, 471)];
      await go(again, store, now: 1000 + 86400);
      expect(again.packs.keys.toSet(), {'bundle:232', 'bundle:1900', 'bundle:1950', 'sub:471'});
      expect(store.asked.sublist(1, 3), [(5, 3), (1901, 200)]);
      expect(again.full, 1000.0);
    });

    test('goes on where it was stopped, waits when asked to, loses nothing', () async {
      final store = FakeStore([5, 900, 1900]);
      var shelf = BdShelf();
      await go(shelf, store, stop: () => store.asked.length >= 4);
      expect((shelf.walk, shelf.due(24, 0)), ('full', true));
      shelf = BdShelf.load(path);
      store.fail.addAll([429, 502]);
      expect(await go(shelf, store), '');
      expect(waits, contains(const Duration(seconds: 60)));
      expect(shelf.packs.length, 3);
      store.fail.addAll(List.filled(kBdMaxFailures, 429));
      expect(await go(shelf, store, force: true), 'HTTP 429');
      expect(shelf.packs.length, 3);
    });

    test('an emptied cache is not written back', () async {
      final store = FakeStore([5]), shelf = BdShelf();
      await go(shelf, store, stop: () {
        if (store.asked.length == 2) BdShelf.forget();
        return false;
      });
      expect((shelf.current, store.asked.length), (false, 2));
      expect(BdShelf.load(path).packs, isEmpty);
    });
  });

  group('cart', () {
    late FakeCart steam;
    late CartClient client;
    Future<List<List<String>>> add(List<String> keys, {int batch = 10, bool Function()? stop}) async {
      final (done, missing) = await client.add(lines(keys), wait: Duration.zero, batch: batch, shouldStop: stop);
      return [[for (final x in done) x.key], [for (final x in missing) x.key]];
    }

    Matcher error(String kind) => throwsA(isA<CartError>().having((e) => e.kind, 'kind', kind).having((e) => '$e', 'text', isNot(contains('SECRET'))));
    setUp(() {
      steam = FakeCart();
      client = CartClient(login(), http: steam.call);
    });

    test('the plan with the prices of today', () async {
      final c = fix['cart'] as Map;
      final plan = await cartCheck([for (final m in c['marks'] as List) CartMark(m[0] as String, m[1] as int, m[2] as String, m[3] as int)],
          owned: {for (final a in c['owned'] as List) a as int},
          inCart: {for (final k in c['in_cart'] as List) k as String},
          limit: c['limit'] as int,
          http: (_, _) async => (200, jsonEncode({'response': {'store_items': c['answer']}}), 0));
      expect([for (final x in plan.lines) [x.mark.key, x.key, x.price]], c['lines']);
      expect([for (final (m, why) in plan.leftOut) [m.key, why]], c['left_out']);
      expect([plan.total, for (final x in plan.lines) if (x.dearer) x.mark.key], [c['total'], ...c['dearer'] as List]);
      expect(packPlanText(plan, 3), isNot(contains('cart_why')));
    });

    test('batches, a refused game, a lost connection, a stop', () async {
      final keys = [for (var i = 1; i < 24; i++) 'sub:$i', 'bundle:7'];
      expect(await add(keys), [keys, <String>[]]);
      expect([for (final p in steam.posts) p.length], [10, 10, 4]);
      steam
        ..inside = []
        ..refuse = {'sub:2'};
      expect(await add(['sub:1', 'sub:2', 'sub:3']), [['sub:1', 'sub:3'], ['sub:2']]);
      steam
        ..refuse = {}
        ..inside = []
        ..posts.clear();
      expect(await add(['sub:1', 'sub:2', 'sub:3'], batch: 1, stop: () => steam.posts.length >= 2), [['sub:1', 'sub:2'], <String>[]]);
      steam
        ..gone = true
        ..inside = ['sub:1']
        ..posts.clear();
      expect(await add(['sub:1', 'sub:2']), [['sub:1'], ['sub:2']]);
      expect(steam.posts.length, 1); // never sent twice
      steam.inside = [];
      await expectLater(add(['sub:1']), error('network'));
    });

    test('errors in words, nothing but the cart is ever called', () async {
      for (final secret in ['', login(5), '7656%7C%7Cbroken']) {
        await expectLater(CartClient(secret, http: steam.call).content(), error('login'));
      }
      for (final (code, kind) in [(401, 'login'), (429, 'busy'), (503, 'busy'), (404, 'changed')]) {
        steam.code = code;
        await expectLater(client.content(), error(kind));
      }
      steam.code = 200;
      await add(['sub:1']);
      expect(steam.addresses, {'/IAccountCartService/GetCart/v1/', '/IAccountCartService/AddItemsToCart/v1/'});
      final source = File('lib/core/cart.dart').readAsStringSync().toLowerCase();
      for (final word in ['checkout', 'finalizetransaction', 'inittransaction', 'purchase/']) {
        expect(source, isNot(contains(word)));
      }
    });
  });

  testWidgets('search, mark two packs, look at the list, fill the cart', (tester) async {
    tester.view.physicalSize = const Size(1500, 900);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final p = AppPalette.of(AppStylePreset.values.first);
    final steam = FakeCart(), saved = <String, Object?>{}, opened = <String>[];
    final desk = PackDesk(
      save: saved.addAll,
      cachePath: () => path,
      owned: () => const {},
      login: login,
      country: () => 'DE',
      cartHttp: steam.call,
      http: (uri, _) async => (
        200,
        jsonEncode({
          'response': {
            'store_items': [
              for (final i in (jsonDecode(uri.queryParameters['input_json']!) as Map)['ids'] as List)
                for (final x in fix['items'] as List)
                  if (x is Map && (x['id'] == (i as Map)['bundleid'] && x['item_type'] == 2 || x['id'] == i['packageid'] && x['item_type'] == 1)) x,
            ],
          },
        }),
        0
      ),
    );
    addTearDown(desk.dispose);
    desk
      ..set('bundles_auto', false)
      ..set('cart_pause_ms', 250)
      ..shelf = (BdShelf()..packs = packs());
    Widget page(double width) => MaterialApp(
          home: Scaffold(
            body: SizedBox(
              width: width,
              child: Column(children: [
                Expanded(child: PacksView(palette: p, desk: desk, openUrl: opened.add, copy: (_) {}, live: true, delayMs: 10)),
                CartBar(palette: p, desk: desk, openUrl: opened.add, shownMarks: () => [for (final h in desk.visible) CartMark.pack(h.pack)]),
              ]),
            ),
          ),
        );
    await tester.pumpWidget(page(1500));
    await tester.pumpAndSettle();
    expect(find.text('EDGE&TRIGGER'), findsOneWidget);
    expect(find.text('Zebra Minis'), findsOneWidget);

    await tester.enterText(find.byKey(const ValueKey('bd_text_0')), 'minis');
    await tester.pump(const Duration(milliseconds: 20));
    expect(find.text('EDGE&TRIGGER'), findsNothing);
    await tester.tap(find.byKey(const ValueKey('bd_reset')));
    await tester.pumpAndSettle();

    await tester.tap(find.byType(CartBox).at(0));
    await tester.tap(find.byType(CartBox).at(1));
    await tester.pump();
    expect(desk.marks.all.map((m) => m.key), ['sub:66335', 'bundle:301']);
    expect(find.textContaining('2 markiert'), findsOneWidget);

    await tester.tap(find.byKey(const ValueKey('cart_add')));
    await tester.pumpAndSettle();
    expect(find.textContaining('Bezahlen machst du selbst'), findsOneWidget);
    expect(steam.posts, isEmpty); // nothing before the yes
    await tester.tap(find.byKey(const ValueKey('cart_go')));
    await tester.pumpAndSettle();
    expect(steam.inside.toSet(), {'sub:66335', 'bundle:301'});
    expect(opened, [kCartUrl]);
    expect(desk.marks.length, 0);

    // the options fold out, and a narrow window has no overflow
    await tester.tap(find.byKey(const ValueKey('bd_options')));
    await tester.pumpAndSettle();
    expect(find.byKey(ValueKey('bd_cart_batch_${desk.formGen}')), findsOneWidget);
    for (final lang in ['de', 'ru', 'ar']) {
      L10n.setLanguage(lang);
      await tester.pumpWidget(page(640));
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull, reason: lang);
    }
    await tester.pump(const Duration(seconds: 4));
    expect(saved.keys, contains('bundles_query'));
  });
}
