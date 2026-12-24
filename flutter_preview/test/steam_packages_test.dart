// v4.6.2: every package of Steam in the cache – same rules as tests/test_steam_packages.py. Steam is never asked.
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/bundles.dart';
import 'package:steam_idle_preview/core/cache_manager.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/folder_defaults.dart';
import 'package:steam_idle_preview/core/steam_packages.dart';
import 'package:steam_idle_preview/core/steam_stream.dart';
import 'package:steam_idle_preview/packages_card.dart';
import 'package:steam_idle_preview/packs_view.dart';
import 'package:steam_idle_preview/theme.dart';

/// The Store and the product database in one.
class Steam implements ChangeSource {
  Steam([Iterable<int> bundles = const [], Iterable<int> subs = const [], Iterable<int> hidden = const []])
      : bundles = {for (final i in bundles) i: item(2, i)},
        subs = {for (final i in subs) i: item(1, i)},
        hidden = {
          for (final i in hidden)
            i: {'packageid': i, 'billingtype': 10, 'licensetype': 1, 'status': 2, 'appids': <String, Object>{'0': i * 10}},
        };

  final Map<int, Map<String, Object>> bundles, subs, hidden;
  int top = 700;
  List<(String, int, int)> asked = [];
  List<int> fail = [];
  List<int> changed = [];
  bool noStream = false;
  void Function() onAsk = () {};

  static Map<String, Object> item(int kind, int id, {int price = 100, int games = 2}) => {
        'item_type': kind, 'id': id, 'success': 1, 'name': 'Pack $id', 'included_appids': [id, id + 1], //
        'best_purchase_option': {'final_price_in_cents': '$price', 'included_game_count': games},
      };

  Future<(int, String, int)> call(Uri uri, String? body) async {
    onAsk();
    if (fail.isNotEmpty) return (fail.removeAt(0), '', 0);
    final q = jsonDecode(uri.queryParameters['input_json']!) as Map;
    final Map data;
    if (uri.path.contains('IStoreQueryService')) {
      final start = (q['query'] as Map)['start'] as int, listed = subs.values.take(2).toList();
      asked.add(('listed', start, 0));
      data = {'metadata': {'total_matching_records': listed.length}, 'store_items': listed.skip(start).toList()};
    } else {
      final ids = [for (final i in q['ids'] as List) i as Map], name = ids.first.keys.first as String;
      final kind = name == 'bundleid' ? 2 : 1, have = kind == 2 ? bundles : subs;
      asked.add((name, ids.first[name] as int, ids.length));
      data = {
        'store_items': [
          for (final i in ids) have[i[name]] ?? {'item_type': kind, 'id': i[name], 'success': 15},
        ],
      };
    }
    return (200, jsonEncode({'response': data}), 0);
  }

  Future<ChangeSource> open() async => noStream ? throw StreamError('no server') : this;
  @override
  Future<void> close() async {}
  @override
  Future<StreamChanges> changes(int since) async =>
      StreamChanges(500, since <= 1 || changed.isEmpty ? [top] : changed, const [], packagesLost: false, appsLost: false);
  @override
  Stream<(List<Map<String, Object>>, int)> packages(Iterable<int> ids, bool Function() keepOn) async* {
    final all = ids.toList();
    asked.add(('db', all.first, all.length));
    yield ([for (final n in all) ?hidden[n]], all.where((n) => n <= top).length);
  }
}

void main() {
  late Directory dir;
  late String path, own;
  late Map<String, Object> options;
  late double now;
  late int? freeLive;
  late CacheRule rule;

  setUp(() {
    dir = Directory.systemTemp.createTempSync('packages_');
    path = '${dir.path}${Platform.pathSeparator}$kPkFile';
    own = '${dir.path}${Platform.pathSeparator}$kBdCacheFile';
    options = packageOptions({'pkgs_on': true});
    now = 10000;
    freeLive = null;
    rule = const CacheRule();
  });
  tearDown(() {
    CacheStore.useIsolates = false;
    CacheStore.closeAll();
    dir.deleteSync(recursive: true);
  });

  PackageCatalog make(Steam steam) => PackageCatalog(
        path: () => path,
        options: () => options,
        save: (patch) => options = packageOptions({...options, ...patch}),
        rule: () => rule,
        freeLiveMinutes: () => freeLive,
        http: steam.call,
        openStream: steam.open,
        clock: () => now,
        pause: (_) async {},
      );
  Map<String, Object?> rows(String part) =>
      {for (final (k, v) in CacheStore.rowsOf(path, part)) k: jsonDecode(v)};
  Map<String, Object?> head() => CacheStore.loadHead(path);

  Future<PkStatus> full(PackageCatalog c) async {
    expect(c.start(full: true), isTrue);
    await c.done;
    return c.status;
  }

  test('first walk writes down everything', () async {
    final s = await full(make(Steam([5, 232], [469, 470, 690], [3, 469, 600])));
    expect((s.state, s.error, s.bundles, s.subs, s.hidden, s.exist), (PkState.idle, '', 2, 3, 2, 700));
    expect(rows(kPkShop).keys.toSet(), {'bundle:5', 'bundle:232', 'sub:469', 'sub:470', 'sub:690'});
    expect(rows(kPkHidden), {
      'sub:3': ['', [30], 10, 1, 2],
      'sub:600': ['', [6000], 10, 1, 2],
    });
    final h = head();
    expect((h['walk'], h['full'], h['t'], '${h['blocks']}'), ('', 10000.0, 10000.0, '[250, 250, 200]'));
  });

  test('scopes', () async {
    for (final (scope, kinds) in [
      ('store', {'listed', 'bundleid'}),
      ('all', {'listed', 'bundleid', 'packageid'}),
      ('hidden', {'listed', 'bundleid', 'packageid', 'db'}),
    ]) {
      CacheStore.delete(path);
      options = packageOptions({...options, 'pkgs_scope': scope});
      final steam = Steam([5], [469], [3]);
      await full(make(steam));
      expect({for (final a in steam.asked) a.$1}, kinds, reason: scope);
    }
  });

  test('stops and goes on at the same place, also after a new start', () async {
    final steam = Steam([5], [469, 690], [3]), cat = make(steam);
    steam.onAsk = () {
      if (steam.asked.isNotEmpty && steam.asked.last.$1 == 'packageid' && steam.asked.last.$2 == 1) cat.halt();
    };
    await full(cat);
    expect((head()['walk'], head()['phase'], head()['pos']), (kPkFull, 'shop', 400));
    steam
      ..onAsk = (() {})
      ..asked = [];
    final again = make(steam)..lookUp();
    expect((again.status.walk, again.status.bundles), (kPkFull, 1));
    now += 100;
    again.tick();
    await again.done;
    expect(steam.asked.first, ('packageid', 401, 200));
    expect((again.status.subs, again.status.hidden, again.status.full), (2, 1, now));
  });

  test('short walk asks for the known ones and the newest', () async {
    final steam = Steam([5, 232], [3, 469, 690]), cat = make(steam);
    await full(cat);
    options = packageOptions({...options, 'pkgs_recent': 200});
    steam
      ..asked = []
      ..subs[3] = Steam.item(1, 3, price: 50);
    cat.start();
    await cat.done;
    expect(steam.asked.where((a) => a.$1 == 'packageid').take(2), [('packageid', 3, 1), ('packageid', 401, 200)]);
    expect((rows(kPkShop)['sub:3']! as List)[1], 50);
    expect(head()['full'], 10000.0);
  });

  test('what leaves the store is not lost', () async {
    final steam = Steam([5], [469]), cat = make(steam);
    await full(cat);
    steam
      ..subs.remove(469)
      ..bundles.remove(5);
    var s = await full(cat);
    expect((s.bundles, s.subs, s.hidden), (0, 0, 2));
    expect((rows(kPkHidden)['sub:469']! as List).take(2), ['Pack 469', [469, 470]]);
    steam.subs[469] = Steam.item(1, 469);
    s = await full(cat);
    expect((s.subs, s.hidden, rows(kPkHidden).containsKey('sub:469')), (1, 1, false));
  });

  test('trouble is waited out', () async {
    final steam = Steam([5], [469])..fail = [429, 500], cat = make(steam);
    expect((await full(cat)).error, '');
    steam.fail = List.filled(20, 429, growable: true);
    final s = await full(cat);
    expect((s.state, s.until > now), (PkState.waiting, true));
    expect(s.error, contains('429'));
  });

  test('without the stream the store part still works', () async {
    options = packageOptions({...options, 'pkgs_scope': 'all'});
    expect((await full(make(Steam([5], [469])..noStream = true))).subs, 1);
  });

  test('emptied while it runs: nothing is written any more', () async {
    final steam = Steam([5], [469], [3]), cat = make(steam);
    steam.onAsk = () {
      if (steam.asked.length != 5) return;
      cat.forget();
      CacheStore.delete(path);
    };
    await full(cat);
    expect(head(), isEmpty);
    expect(rows(kPkShop), isEmpty);
    expect(options['pkgs_paused'], isTrue); // it does not begin again by itself a minute later
  });

  test('which walk is due', () {
    const day = 86400.0;
    final cat = make(Steam());
    final fresh = <String, Object?>{'full': 99 * day, 't': 99.9 * day, 'scope': 'hidden'};
    String due(Map<String, Object?> more) => cat.nextWalk({...fresh, ...more}, 100 * day);
    expect(cat.nextWalk({}, 100 * day), kPkFull);
    expect(due({}), '');
    expect(due({'gap': true}), kPkQuick);
    expect(due({'t': 98 * day}), kPkQuick);
    expect(due({'full': 60 * day}), kPkFull);
    expect(due({'walk': kPkQuick}), kPkQuick);
    expect(due({'scope': 'store'}), kPkFull);
    rule = CacheRule.from({'unit': kCacheUnitNever, 'every': 1});
    expect(due({'t': 98 * day}), '');
    rule = CacheRule.from({'unit': 'days', 'every': 9});
    expect(due({'t': 98 * day}), '');
  });

  test('tick starts by itself and respects the switches', () async {
    final cat = make(Steam([5], [469]))..tick();
    expect(cat.running, isFalse); // not right after the start of the program
    now += 100;
    for (final (key, value) in [('pkgs_on', false), ('pkgs_paused', true)]) {
      options = packageOptions({...options, key: value});
      cat.tick();
      expect(cat.running, isFalse, reason: key);
      options = packageOptions({...options, key: !value});
    }
    cat
      ..held = true
      ..tick();
    expect(cat.running, isFalse);
    cat
      ..held = false
      ..tick();
    await cat.done;
    expect(cat.status.full, now);
  });

  test('a pause ends even a long wait at once', () async {
    final steam = Steam([5], [469])..fail = List.filled(20, 429, growable: true);
    final cat = PackageCatalog(
        path: () => path,
        options: () => options,
        save: (patch) => options = packageOptions({...options, ...patch}),
        http: steam.call,
        openStream: steam.open);
    cat.start();
    await Future<void>.delayed(const Duration(milliseconds: 100));
    expect(cat.running, isTrue);
    cat.pause();
    await cat.done.timeout(const Duration(seconds: 2));
    expect((cat.status.state, options['pkgs_paused']), (PkState.paused, true));
  });

  test('options: same defaults as the Python app', () {
    expect(
        packageOptions({'pkgs_scope': '?', 'pkgs_full_days': 'x', 'pkgs_recent': -5, 'pkgs_pause_ms': 1, 'pkgs_minutes': 99999}),
        {
          'pkgs_scope': 'hidden', 'pkgs_full_days': 30, 'pkgs_recent': 0, 'pkgs_pause_ms': 250, 'pkgs_minutes': 1440, //
          'pkgs_on': false, 'pkgs_paused': false, 'pkgs_stream': true, 'pkgs_single': false,
        });
    expect(packageOptions(const {}), {
      for (final e in kSettingsDefaults.entries)
        if (e.key.startsWith('pkgs_')) e.key: e.value,
    });
  });

  test('stream: changed packages are asked for at once', () async {
    final steam = Steam([5], [469], [3]), cat = make(steam);
    await full(cat);
    steam
      ..subs[701] = Steam.item(1, 701)
      ..asked = [];
    cat.take({3, 701}, {3: {...steam.hidden[3]!, 'appids': <String, Object>{'0': 77}}});
    expect(head()['due'], [3, 701]); // survives the end of the program
    now += 10;
    cat.tick();
    await cat.done;
    expect(steam.asked, [('packageid', 3, 2)]);
    expect((cat.status.live, cat.status.waiting, cat.status.subs), (2, 0, 2));
    expect((rows(kPkHidden)['sub:3']! as List)[1], [77]);
    expect(head()['due'], isEmpty);
  });

  test('stream: goes first while a walk runs', () async {
    final steam = Steam([5], [469, 650]), cat = make(steam);
    steam.onAsk = () {
      if (steam.asked.isNotEmpty && steam.asked.last.$1 == 'bundleid' && cat.status.live == 0) cat.take({650}, {});
    };
    await full(cat);
    expect(steam.asked.firstWhere((a) => a.$1 == 'packageid'), ('packageid', 650, 1));
  });

  test('stream: own look, a long break, switched off', () async {
    final steam = Steam([5], [469]), cat = make(steam);
    await full(cat);
    freeLive = 5;
    now += 1000;
    expect(cat.ownLookDue(), isFalse); // Free Packages reads the same list
    freeLive = null;
    if (Platform.environment['STEAM_IDLE_NO_STREAM'] != '1') {
      steam.changed = [469];
      cat.tick();
      await cat.done;
      expect((cat.status.live, head()['number']), (1, 500));
    }
    cat.take({}, {}, lost: true);
    expect(cat.nextWalk(head(), now), kPkQuick);
    options = packageOptions({...options, 'pkgs_stream': false});
    cat.take({1}, {});
    expect(head()['due'], isEmpty);
  });

  test('pack search uses the catalog and notices a new state', () async {
    CacheStore.save(own, {
      'version': 1, 't': 1.0, //
      'packs': {'sub:9': BdPack.parse(Steam.item(1, 9))!.toRow()},
    });
    expect((await pkShelf(own, path, options)).kept, isFalse); // nothing there yet: the own list
    final steam = Steam([5], [469])
      ..subs[470] = Steam.item(1, 470, games: 1)
      ..subs[471] = {'item_type': 1, 'id': 471, 'success': 1, 'name': 'Free', 'is_free': true}
      ..subs[472] = {'item_type': 1, 'id': 472, 'success': 1, 'name': 'No offer'};
    final cat = make(steam);
    await full(cat);
    CacheStore.useIsolates = true; // the reading isolate has its own counters
    final shelf = await pkShelf(own, path, options);
    expect(shelf.packs.keys.toSet(), {'bundle:5', 'sub:469'});
    expect((shelf.kept, shelf.due(1), shelf.current), (true, false, true));
    expect((await BdShelf.open(own)).current, isTrue);
    expect((await pkShelf(own, path, {...options, 'pkgs_single': true})).packs, contains('sub:470'));
    expect((await pkShelf(own, path, {...options, 'pkgs_on': false})).packs.keys, ['sub:9']);
    CacheStore.useIsolates = false;
    expect(((rows(kPkShop)['sub:471']! as List)[1], (rows(kPkShop)['sub:472']! as List)[1]), (0, -1));
    cat.take({469}, {});
    now += 100;
    cat.tick();
    await cat.done;
    expect(shelf.current, isFalse);
  });

  test('the desk of the pack search: list, button and state come from the catalog', () async {
    final steam = Steam([5], [469]), cat = make(steam);
    await full(cat);
    var started = 0;
    final desk = PackDesk(
      save: (_) {},
      cachePath: () => own,
      owned: () => {},
      login: () => '',
      country: () => '',
      http: (_, _) async => throw StateError('the catalog asks, not the pack search'),
      catalog: cat,
      startCatalog: () => started++,
    )..views = 1;
    await desk.shown();
    expect(desk.shelf!.packs, hasLength(2));
    expect(desk.loadLabel, 'Jetzt aktualisieren');
    expect(desk.status, contains('aus dem Paket-Katalog'));
    desk.loadClicked();
    expect(started, 1);
    steam.subs[600] = Steam.item(1, 600);
    await full(cat);
    await Future<void>.delayed(Duration.zero);
    expect(desk.shelf!.packs, hasLength(3)); // read again without a click
    desk.dispose();
  });

  testWidgets('card: starts, shows the stock, pauses, asks', (tester) async {
    tester.view.physicalSize = const Size(1000, 1600);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final cat = make(Steam([5], [469], [3]));
    options = packageOptions(const {});
    final asked = <String>[], started = <bool>[];
    var deleted = 0;
    Future<void> show() => tester.pumpWidget(MaterialApp(
          home: Scaffold(
            body: SingleChildScrollView(
              child: PackagesCard(
                palette: AppPalette.of(AppStylePreset.values.first),
                options: options,
                catalog: cat,
                confirm: (title, text, {danger = false}) async {
                  asked.add(text);
                  return true;
                },
                onStart: ({full = false}) => started.add(full),
                onDelete: () => deleted++,
                onChanged: (next) => options = next,
              ),
            ),
          ),
        ));
    await show();
    expect(find.text('Laden starten'), findsOneWidget);
    expect(find.text('Ausgeschaltet.'), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('pkgs_on')));
    expect(options['pkgs_on'], isTrue);
    await tester.runAsync(() => full(cat));
    await show();
    await tester.pump();
    expect(find.textContaining('1 Bundles · 1 Pakete im Store · 1 bekannte'), findsOneWidget);
    for (final key in ['pk_update', 'pk_full', 'pk_delete', 'pk_pause']) {
      await tester.tap(find.byKey(ValueKey(key)));
      await tester.pump();
    }
    expect(started, [false, true]);
    expect((asked.length, deleted, options['pkgs_paused']), (1, 1, true));
    await tester.tap(find.byKey(const ValueKey('pkgs_advanced')));
    await tester.pump();
    await tester.enterText(find.byKey(const ValueKey('pkgs_pause_ms')), '3');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    expect(options['pkgs_pause_ms'], 250);
    expect(tester.takeException(), isNull);
  });

  test('one line about what it does', () {
    expect(packagesState(const PkStatus(state: PkState.running, phase: 'shop', done: 1500, total: 6000, seconds: 7200)),
        startsWith('Pakete im Store: Frage 1.500 von 6.000 (25 %), noch etwa 2'));
    expect(packagesButtons(const PkStatus(state: PkState.running, walk: 'full', subs: 1), packageOptions({'pkgs_on': true})),
        ['pk_pause', 'pk_delete']);
  });
}
