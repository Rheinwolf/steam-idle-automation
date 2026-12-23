import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/free_live.dart';
import 'package:steam_idle_preview/core/free_live_texts.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/steam_stream.dart';
import 'package:steam_idle_preview/free_live_box.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/theme.dart';

/// New free packages from Steam's list of changes (v4.2.7). The cases are shared with the Python app.
final Map _cases = jsonDecode(File('../tests/fixtures/shared/free_live.json').readAsStringSync()) as Map;
final double _now = (_cases['now'] as num).toDouble();

Map<String, Object> _record(String hex) => readPackage(Uint8List.fromList(
    [for (var i = 0; i < hex.length; i += 2) int.parse(hex.substring(i, i + 2), radix: 16)]));

Map<int, Map> _store(Object? raw) => {for (final e in (raw as Map).entries) int.parse(e.key as String): e.value as Map};

/// Follows the numbers of a case; `free`: hex records, `paid`: ids that exist without details.
class _PretendSteam implements ChangeSource {
  _PretendSteam(this.steam)
      : free = {for (final e in (steam['free'] as Map).entries) int.parse(e.key as String): _record(e.value as String)};
  final Map steam;
  final Map<int, Map<String, Object>> free;
  final List<int> asked = [];

  @override
  Future<StreamChanges> changes(int since) async {
    asked.add(since);
    final gone = since < (steam['packages_from'] as int), appsGone = since < (steam['apps_from'] as int);
    return StreamChanges(steam['number'] as int, gone ? [] : List<int>.from(steam['packages'] as List),
        appsGone ? [] : List<int>.from(steam['apps'] as List),
        packagesLost: gone, appsLost: appsGone);
  }

  @override
  Stream<(List<Map<String, Object>>, int)> packages(Iterable<int> ids, bool Function() keepOn) async* {
    final all = ids.toList(), paid = steam['paid'] as List;
    for (var i = 0; i < all.length; i += 250) {
      if (!keepOn()) return;
      final part = all.skip(i).take(250);
      final found = [for (final p in part) if (free[p] != null) free[p]!];
      yield (found, found.length + part.where(paid.contains).length);
    }
  }

  @override
  Future<void> close() async {}
}

void main() {
  late Directory dir;
  late Map<String, Object> options;
  late double now;
  File file() => LiveState.file(dir.path);

  setUp(() {
    dir = Directory.systemTemp.createTempSync('free_live');
    options = liveNormalize(const {});
    now = _now;
  });
  tearDown(() => dir.deleteSync(recursive: true));

  LiveFinder finder(
          {ChangeSource? steam,
          Object store = const {},
          Future<ChangeSource> Function()? open,
          String Function()? where,
          bool Function()? rests,
          Future<Map<int, int>> Function(List<int>)? count}) =>
      LiveFinder(
        dataDir: where ?? () => dir.path,
        options: () => options,
        fetchItems: (ids) async => {
          for (final e in _store(store).entries)
            if (ids.contains(e.key)) e.key: e.value
        },
        openStream: open ?? () async => steam!,
        count: count,
        clock: () => now,
        rests: rests,
      );

  group('cases shared with the Python app', () {
    test('packages', () {
      for (final c in _cases['packages'] as List) {
        expect(offerFrom(_record(c['hex'] as String), _now)?.toJson(), c['offer'], reason: '${c['name']}');
      }
    });

    test('what the Store says', () {
      for (final c in _cases['judge'] as List) {
        final (verdict, find) = liveJudge(LiveOffer.fromJson(c['offer'])!, _store(c['store']), _now);
        expect(verdict.name, c['verdict'], reason: '${c['name']}');
        expect(find?.toJson(), c['find'], reason: '${c['name']}');
      }
    });

    test('options', () {
      for (final c in _cases['settings'] as List) {
        final got = liveNormalize(Map<String, dynamic>.from(c['in'] as Map));
        expect({for (final k in (c['out'] as Map).keys) k: got[k]}, c['out']);
      }
    });

    test('looks', () async {
      for (final c in _cases['looks'] as List) {
        file().writeAsStringSync(jsonEncode(c['state']));
        options = liveNormalize(Map<String, dynamic>.from(c['options'] as Map));
        final steam = _PretendSteam(c['steam'] as Map);
        final look = await finder(steam: steam, store: c['store'] as Map).look();
        final want = c['expect'] as Map;
        expect(steam.asked, c['asked_since'], reason: '${c['name']}');
        expect([for (final f in look.fresh) f.subid], want['fresh'], reason: '${c['name']}');
        expect([look.changed, look.free], [want['changed'], want['free']], reason: '${c['name']}');
        expect(jsonDecode(file().readAsStringSync()), want['state'], reason: '${c['name']}');
      }
    });
  });

  test('order of the finds', () async {
    final finds = [
      LiveFind(1, 11, name: 'Old', found: now - 50),
      LiveFind(2, 12, name: 'New', found: now - 5),
      LiveFind(3, 13, name: 'Ends', kind: 'demos', ends: now.toInt() + 60, found: now - 90),
      LiveFind(4, 14, ends: 1),
    ];
    file().writeAsStringSync(jsonEncode(LiveState(finds: {for (final f in finds) f.subid: f}).toJson()));
    final live = finder();
    await live.reread();
    expect([for (final f in live.finds()) f.subid], [3, 2, 1]); // what is over is gone
    expect(live.front().values, [0, 1, 2]);
    options['free_live_first'] = 'timed';
    expect(live.front().keys, [live.finds().first.package().key]);
    options['free_live_first'] = 'off';
    expect(live.front(), isEmpty);
  });

  test('finds first keeps the rest in order', () {
    PreviewFreePackage row(int id) => LiveFind(id, id).package();
    final rows = [for (var i = 1; i <= 5; i++) row(i)];
    final front = {row(4).key: 0, row(2).key: 1, 'app:99': 2};
    expect([for (final r in findsFirst(rows, front)) r.appid], [4, 2, 1, 3, 5]);
    rows[3].state = FreePkgState.claimed;
    expect([for (final r in findsFirst(rows, front)) r.appid], [2, 1, 3, 4, 5]);
    expect(findsFirst(rows, const {}), same(rows));
  });

  test('longer pauses after errors', () async {
    final live = finder(open: () async => throw StreamError('no answer'));
    expect(live.nextAt - now, LiveFinder.firstDelay); // not in the first seconds
    await live.lookNow();
    expect((live.error, live.busy, live.nextAt - now), ('no answer', false, 300.0));
    for (var i = 0; i < 9; i++) {
      now = live.nextAt;
      await live.lookNow();
    }
    expect(live.nextAt - now, LiveFinder.retryMax);
    options['free_live'] = false;
    now = live.nextAt;
    live.tick();
    expect(live.busy, isFalse);
  });

  test('no look by itself after "Stop everything"', () async {
    var resting = true;
    final live = finder(open: () async => throw StreamError('no answer'), rests: () => resting);
    now = live.nextAt;
    live.tick();
    expect(live.busy, isFalse);
    resting = false;
    live.tick();
    expect(live.busy, !LiveFinder.envDisabled);
    while (live.busy) {
      await Future<void>.delayed(Duration.zero);
    }
  });

  test('one look at a time', () async {
    final gate = Completer<ChangeSource>();
    var opened = 0;
    final live = finder(open: () {
      opened++;
      return gate.future;
    });
    final look = live.lookNow();
    await live.lookNow();
    while (opened == 0) {
      await Future<void>.delayed(Duration.zero);
    }
    gate.completeError(StreamError('x'));
    await look;
    expect(opened, 1);
  });

  test('closing or another data folder throws a half look away', () async {
    final c = (_cases['looks'] as List).first as Map;
    var live = finder(steam: _PretendSteam(c['steam'] as Map), store: c['store'] as Map)..close();
    expect((await live.look()).fresh, isEmpty);
    expect(file().existsSync(), isFalse);

    final other = Directory('${dir.path}${Platform.pathSeparator}other')..createSync();
    var where = dir.path;
    live = finder(
        open: () async {
          where = other.path;
          return _PretendSteam(c['steam'] as Map);
        },
        store: c['store'] as Map,
        where: () => where);
    await live.look();
    expect(file().existsSync() || LiveState.file(other.path).existsSync(), isFalse);
    await live.look();
    expect(LiveState.file(other.path).existsSync(), isTrue);
  });

  test('a damaged file is an empty one', () async {
    for (final text in ['', '[]', '{"number":"x","finds":[1,{"subid":3}],"waiting":[[1],null]}']) {
      file().writeAsStringSync(text);
      expect((await LiveState.load(dir.path)).toJson(), LiveState().toJson());
    }
  });

  test('achievements are counted', () async {
    final c = (_cases['looks'] as List).first as Map;
    final store = {
      '1010': {
        ...(c['store'] as Map)['1010'] as Map,
        'categories': {
          'feature_categoryids': [22]
        }
      }
    };
    final look = await finder(
        steam: _PretendSteam(c['steam'] as Map),
        store: store,
        count: (ids) async => {for (final i in ids) i: 24}).look();
    expect([for (final f in look.fresh) f.achievements], [24]);
  });

  test('changed apps go into the Steam catalog', () async {
    final asked = <int>[];
    final taken = <Map<int, Map>>[];
    var on = true, fail = false;
    // 450 changed apps, one of them unknown to the Store
    final steam = _PretendSteam({
      'number': 100, 'packages': <int>[], 'packages_from': 0, 'apps_from': 0, //
      'apps': [for (var i = 1; i <= 450; i++) i], 'free': <String, String>{}, 'paid': <int>[],
    });
    LiveFinder live() => LiveFinder(
          dataDir: () => file().parent.path,
          options: () => options,
          openStream: () async => steam,
          clock: () => now,
          appsPause: Duration.zero,
          catalogOn: () => on,
          takeApps: taken.add,
          fetchItems: (ids) async {
            asked.add(ids.length);
            if (fail) throw CatalogError('HTTP 429');
            return {for (final i in ids) if (i != 7) i: {'success': 1, 'name': 'App $i'}};
          },
        );
    file().writeAsStringSync(jsonEncode({'number': 50, 'top': 5}));
    var l = live();
    fail = true;
    await l.lookNow();
    expect((l.error, taken.length, l.appsKept), ('', 0, 0)); // the look itself is fine
    fail = false;
    asked.clear();
    await l.keepApps();
    expect(asked, [200, 200, 50]);
    expect(taken.first[7], {'success': 0});
    expect(l.appsKept, 450);
    taken.clear();
    on = false;
    l = live();
    await l.lookNow();
    expect(taken, isEmpty);
  });

  test('the catalog takes live changes', () {
    final cat = SteamCatalog(null)
      ..mergeApp(3, 'Old', 1)
      ..mergeApp(4, 'Gone', 1);
    const free = {
      'success': 1, 'type': 0, 'name': 'New', 'is_free': true, //
      'related_items': {'demo_appid': [900]},
    };
    expect(cat.takeLive({3: free, 4: {'success': 0}, 800: free, 801: {'success': 0}}, 9), isTrue);
    expect(cat.apps.keys, unorderedEquals([3, 4, 800, 900]));
    expect((cat.apps[3]!.name, cat.apps[4]!.kind), ('New', kCatKindNoStore));
    expect(cat.takeLive({3: free}, 10), isFalse); // free as before
  });

  test('every text is translated', () {
    for (final de in kFlDe.values) {
      expect(enTexts.containsKey(de), isTrue, reason: de);
    }
  });

  testWidgets('the box opens, takes numbers and choices', (t) async {
    t.view.physicalSize = const Size(1400, 900);
    t.view.devicePixelRatio = 1;
    addTearDown(t.view.reset);
    var looks = 0;
    await t.pumpWidget(MaterialApp(
      home: Scaffold(
        body: StatefulBuilder(
          builder: (_, set) => FreeLiveBox(
            palette: AppPalette.of(AppStylePreset.steamNeon),
            options: options,
            onChanged: (o) => set(() => options = o),
            onLook: () => looks++,
            status: 'status',
          ),
        ),
      ),
    ));
    expect(find.byKey(const ValueKey('free_live')), findsNothing);
    await t.tap(find.byKey(const ValueKey('live_now')));
    expect(looks, 1);
    await t.tap(find.byKey(const ValueKey('live_toggle')));
    await t.pump();
    await t.tap(find.byKey(const ValueKey('free_live_claim')));
    await t.pump();
    expect(options['free_live_claim'], isTrue);
    await t.enterText(find.byKey(const ValueKey('free_live_minutes')), '99999');
    await t.testTextInput.receiveAction(TextInputAction.done);
    await t.pump();
    expect(options['free_live_minutes'], kLiveMinutesMax);
    expect(find.text('$kLiveMinutesMax'), findsOneWidget);
    await t.tap(find.byKey(const ValueKey('free_live_first')));
    await t.pumpAndSettle();
    await t.tap(find.text(flT('fl_first_timed')).last);
    await t.pumpAndSettle();
    expect(options['free_live_first'], 'timed');
    expect(t.takeException(), isNull);
  });
}
