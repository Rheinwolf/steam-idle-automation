import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/free_filter.dart';
import 'package:steam_idle_preview/core/free_filter_texts.dart';
import 'package:steam_idle_preview/core/free_packages.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/store_search.dart';
import 'package:steam_idle_preview/free_filter_box.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/theme.dart';

const _good = RefineFacts(rating: 95, reviews: 500, tags: {19, 1667}, languages: {0, 1}, audio: {0});

String? _why(Map<String, dynamic> o, {RefineFacts facts = _good, RefineFacts? base}) =>
    refineReason(facts, RefineOptions(o), base)?.$1;

Map _item(int appid, {int pct = 90, int count = 100, List<int> tags = const [19], int parent = 0, int type = 0}) => {
      'appid': appid, 'id': appid, 'success': 1, 'visible': true, 'name': 'App $appid', 'type': type,
      'is_free': true,
      if (parent > 0) 'related_items': {'parent_appid': parent},
      if (count > 0) 'reviews': {'summary_filtered': {'review_count': count, 'percent_positive': pct}},
      'tags': [for (final t in tags) {'tagid': t, 'weight': 1}],
      'supported_languages': [
        {'elanguage': 0, 'supported': true, 'full_audio': true},
        {'elanguage': 1, 'supported': true, 'full_audio': false},
      ],
    };

void main() {
  group('options', () {
    test('defaults do nothing, the pause is on', () {
      final o = RefineOptions(const {});
      expect(o.active, isFalse);
      expect(refineReason(const RefineFacts(), o), isNull);
      expect(kFfDefaults['free_pause_when_playing'], isTrue);
      expect(kFfDefaults['free_include_playtests'], isFalse);
    });

    test('wrong values are repaired', () {
      final o = ffNormalize({
        'free_min_rating': '150', 'free_min_reviews': 'abc', 'free_tags_include': ['19', 19, 'x', -4],
        'free_tags_mode': 'ALL', 'free_languages': [1, 999, '0'], 'free_languages_mode': null,
        'free_pause_resume_minutes': -3,
      });
      expect([o['free_min_rating'], o['free_min_reviews'], o['free_pause_resume_minutes']], [100, 0, 0]);
      expect([o['free_tags_include'], o['free_tags_mode']], [[19], 'all']);
      expect([o['free_languages'], o['free_languages_mode']], [[0, 1], 'any']);
      expect(o.keys, kFfDefaults.keys);
    });
  });

  test('reasons: rating, base game, tags, languages, no store page', () {
    expect(_why({'free_min_rating': 95}), isNull);
    expect(_why({'free_min_rating': 96}), contains('positiv'));
    expect(_why({'free_min_reviews': 501}), contains('Bewertungen'));
    const unrated = RefineFacts(tags: {19}, languages: {0});
    expect(_why({'free_min_rating': 50}, facts: unrated), 'noch keine Bewertungen');
    expect(_why({'free_min_rating': 50, 'free_keep_unrated': true}, facts: unrated), isNull);
    expect(_why({'free_min_rating': 50}, facts: unrated, base: _good), isNull);
    expect(_why({'free_min_rating': 96}, facts: unrated, base: _good), contains('Basisspiel'));
    expect(_why({'free_min_rating': 50, 'free_rating_from_base': false}, facts: unrated, base: _good),
        'noch keine Bewertungen');
    expect(_why({'free_tags_include': [19, 21]}), isNull);
    expect(_why({'free_tags_include': [19, 21], 'free_tags_mode': 'all'}), contains('Tags'));
    expect(_why({'free_tags_exclude': [1667]}), contains('Tag'));
    expect(_why({'free_languages': [1]}), isNull);
    expect(_why({'free_languages': [1], 'free_language_audio': true}), contains('Sprachausgabe'));
    expect(_why({'free_languages': [1, 2], 'free_languages_mode': 'all'}), contains('Sprachen'));
    const gone = RefineFacts(found: false);
    expect(_why({'free_min_rating': 50}, facts: gone), isNull);
    expect(_why({'free_min_rating': 50, 'free_keep_unknown': false}, facts: gone), isNotNull);
  });

  group('details from Steam', () {
    test('asks for the app, then for its base game, and never twice', () async {
      final asked = <List<int>>[];
      final f = RefineFilter(() => null, get: (uri) async {
        final body = jsonDecode(uri.queryParameters['input_json']!) as Map;
        final ids = [for (final x in body['ids'] as List) (x as Map)['appid'] as int];
        asked.add(ids);
        return {
          'response': {
            'store_items': [
              for (final id in ids)
                if (id == 10) _item(10, count: 0, parent: 20, type: 4) else if (id != 30) _item(id, pct: 60),
            ]
          }
        };
      })
        ..setOptions(RefineOptions({'free_min_rating': 80}));
      expect(f.known(10), isFalse);
      expect(f.reason(10), isNull);
      expect(await f.load([10, 30, 0], delay: Duration.zero), isTrue);
      expect(asked, [[10, 30], [20]]);
      expect(f.reason(10)!.$1, contains('Basisspiel'));
      expect(f.reason(30), isNull); // no store page: kept
      expect(f.missing([10, 20, 30]), isEmpty);
      expect(f.setOptions(RefineOptions({'free_min_rating': 50})), isTrue);
      expect(f.reason(10), isNull);
    });

    test('200 per request, offline is reported', () async {
      final sizes = <int>[];
      final f = RefineFilter(() => null, get: (uri) async {
        sizes.add(((jsonDecode(uri.queryParameters['input_json']!) as Map)['ids'] as List).length);
        if (sizes.length == 2) throw const SocketException('offline');
        return {'response': {'store_items': []}};
      })
        ..setOptions(RefineOptions({'free_languages': [1]}));
      expect(await f.load([for (var i = 1; i <= 250; i++) i], delay: Duration.zero), isFalse);
      expect(sizes, [200, 50]);
    });

    test('the catalog answers first and keeps languages', () {
      final cat = SteamCatalog(null)..setDetails(7, _item(7), 1000);
      expect(cat.apps[7]!.langs, [0, 1]);
      expect(cat.apps[7]!.audio, [0]);
      final f = RefineFilter(() => cat, get: (_) => throw StateError('not asked'))
        ..setOptions(RefineOptions({'free_languages': [1], 'free_language_audio': true}));
      expect(f.known(7), isTrue);
      expect(f.reason(7)!.$1, contains('Sprachausgabe'));
      cat.apps[7]!.dv = 2; // stored before the languages were read
      expect(RefineFacts.of(cat.apps[7]), isNull);
      expect(RefineFacts.of(cat.apps[7], needLanguages: false), isNotNull);
    });
  });

  group('playtests', () {
    late HttpServer server;
    late String page, answer;
    late int postStatus;
    final posts = <String>[];

    setUp(() async {
      posts.clear();
      postStatus = 200;
      answer = '{"granted":1,"success":1}';
      server = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
      server.listen((r) async {
        if (r.method == 'POST') {
          posts.add('${r.uri.path} ${await utf8.decodeStream(r)}');
          r.response.statusCode = postStatus;
          r.response.write(answer);
        } else {
          r.response.write(page);
        }
        await r.response.close();
      });
    });
    tearDown(() => server.close(force: true));

    Future<(ClaimOutcome, String)> join({bool request = false}) => FreePackagesService.joinPlaytest(440,
        sessionId: 'abc', steamLoginSecure: 'x', requestAccess: request,
        storeBase: Uri.parse('http://127.0.0.1:${server.port}'));

    String offer(bool open) => '<div id="account_pulldown"></div><a onclick="ConfirmRequestPlaytestAccess( $open )">'
        "x</a> 'https://store.steampowered.com/ajaxrequestplaytestaccess/440'";

    test('an open one is joined', () => HttpOverrides.runWithHttpOverrides(() async {
          page = offer(true);
          final (out, state) = await join();
          expect((out.status, state), ('ok', 'granted'));
          expect(posts, ['/ajaxrequestplaytestaccess/440 sessionid=abc']);
        }, _RealHttp()));

    test('a closed one only when requests are allowed', () => HttpOverrides.runWithHttpOverrides(() async {
          page = offer(false);
          var (out, state) = await join();
          expect((out.status, state, posts.length), ('skipped', '', 0));
          answer = '{"granted":0,"success":1}';
          (out, state) = await join(request: true);
          expect((out.status, state), ('ok', 'requested'));
        }, _RealHttp()));

    test('other pages and errors', () => HttpOverrides.runWithHttpOverrides(() async {
          page = '<div id="account_pulldown"></div> no box';
          expect((await join()).$1.status, 'skipped');
          page = '<a class="login_btn_signin">';
          expect((await join()).$1.status, 'auth_error');
          page = offer(true);
          postStatus = 429;
          expect((await join()).$1.status, 'rate_limited');
          postStatus = 200;
          answer = 'nonsense';
          expect((await join()).$1.status, 'error');
          expect(posts.length, 2);
        }, _RealHttp()));

    test('a kind of its own: shown only with its switch, searched without the price limit', () {
      const all = FreeScanOptions(onlyAchievements: false, skipOwned: false);
      const on = FreeScanOptions(onlyAchievements: false, skipOwned: false, includePlaytests: true);
      final pt = PreviewFreePackage(appid: 0, subid: 0, name: 'X Playtest', achievements: 0, isDemo: false, playtestOf: 440);
      List<PreviewFreePackage> shown(FreeScanOptions o) => FreePackagesService.filterAndSort([pt], options: o);
      expect(shown(all), isEmpty);
      expect(shown(on), [pt]);
      expect((pt.key, pt.filterAppid, pt.normalizedType), ('pt:440', 440, 'playtest'));
      final one = on.onlyKind('playtests');
      expect(one.playtestsOnly, isTrue);
      expect(one.toStoreQueryParams()['category1'], '989');
      expect(one.toStoreQueryParams().containsKey('maxprice'), isFalse);
    });

    test('history survives a restart and is no licence', () async {
      final dir = await Directory.systemTemp.createTemp('sia_pt');
      addTearDown(() => dir.delete(recursive: true));
      final pt = PreviewFreePackage(appid: 0, subid: 0, name: 'X Playtest', achievements: 0, isDemo: false, playtestOf: 440);
      await FreePackagesService.recordHistory(
          dataDir: dir.path, pkg: pt, claimed: false,
          reason: FreePackagesService.playtestRequestOnlyText, category: 'no_free_sub');
      expect(await FreePackagesService.loadRevivablePlaytests(dir.path), isEmpty);
      expect(await FreePackagesService.loadRevivablePlaytests(dir.path, requestAccess: true), {'pt:440'});
      await FreePackagesService.recordPlaytest(dir.path, pt, 'granted');
      final raw = jsonDecode(await File('${dir.path}/claimed_free.json').readAsString()) as Map;
      expect((raw['playtests'] as Map)['440']['state'], 'granted');
      expect(raw['appids'], isEmpty);
      expect(raw['skipped'], isEmpty);
    });

    test('closed playtests come back after a week', () {
      final skipped = {
        'pt:1': {'category': 'no_free_sub', 'reason': 'Gerade kein offener Playtest', 'timestamp': 1000},
        'pt:2': {'category': 'manual', 'reason': 'Manuell übersprungen', 'timestamp': 1000},
        'app:3': {'category': 'no_free_sub', 'reason': 'x', 'timestamp': 1000},
      };
      expect(FreePackagesService.revivablePlaytests(skipped, now: 1000 + 6 * 86400), isEmpty);
      expect(FreePackagesService.revivablePlaytests(skipped, now: 1000 + 8 * 86400), {'pt:1'});
    });
  });

  test('pause while you play: closes, waits the buffer, opens', () {
    var now = DateTime(2026);
    final g = PlayGate(() => now);
    expect(g.blocked, isFalse);
    expect(g.playing({440}), isTrue);
    expect(g.playing({440}), isFalse);
    expect((g.blocked, g.left), (true, Duration.zero));
    g.quiet(2);
    now = now.add(const Duration(minutes: 1));
    expect((g.blocked, g.left), (true, const Duration(minutes: 1)));
    expect(g.playing({440}), isTrue); // started again during the buffer
    g.quiet(0);
    expect(g.blocked, isFalse);
  });

  test('every text is translated', () {
    for (final e in kFfDe.entries) {
      expect(enTexts.containsKey(e.value), isTrue, reason: e.key);
    }
  });

  group('box', () {
    final tags = SsTagNames(null)..tags.addAll({19: 'Action', 1667: 'Horror', 21: 'Adventure', 3978: 'Survival Horror'});

    test('typed tags', () {
      expect(ffPickTag(tags, ' horror'), 1667);
      expect(ffPickTag(tags, 'surv'), 3978);
      expect(ffPickTag(tags, 'nope'), isNull);
    });

    testWidgets('opens, takes numbers, tags and languages, and resets', (t) async {
      t.view.physicalSize = const Size(1300, 900);
      t.view.devicePixelRatio = 1;
      addTearDown(t.view.reset);
      var o = ffNormalize(const {});
      var opened = 0;
      await t.pumpWidget(MaterialApp(
        home: Scaffold(
          body: StatefulBuilder(
            builder: (ctx, set) => FreeFilterBox(
              palette: AppPalette.of(AppStylePreset.steamNeon),
              options: o,
              tags: tags,
              onOpened: () => opened++,
              onChanged: (n) => set(() => o = n),
            ),
          ),
        ),
      ));
      Finder key(String k) => find.byKey(ValueKey('ff_$k'));
      expect(key('free_min_rating'), findsNothing);
      await t.tap(key('toggle'));
      await t.pump();
      expect((o['free_refine_open'], opened), (true, 1));

      Future<void> type(String k, String text) async {
        await t.enterText(key(k), text);
        await t.testTextInput.receiveAction(TextInputAction.done);
        await t.pump();
      }

      await type('free_min_rating', '250');
      expect(o['free_min_rating'], 100);
      await type('free_tags_exclude', 'horror, nope');
      expect(o['free_tags_exclude'], [1667]);
      expect(find.textContaining('nope'), findsOneWidget);
      await t.tap(key('pick_free_languages'));
      await t.pumpAndSettle();
      await t.tap(find.text('Deutsch').last);
      await t.pump();
      expect(o['free_languages'], [1]);
      await t.tapAt(const Offset(1290, 890));
      await t.pumpAndSettle();
      await t.tap(key('free_pause_when_playing'));
      await t.pump();
      expect(find.textContaining('100'), findsWidgets);
      await t.tap(key('reset'));
      await t.pump();
      expect((o['free_min_rating'], '${o['free_languages']}', '${o['free_tags_exclude']}'), (0, '[]', '[]'));
      expect(o['free_pause_when_playing'], isFalse); // not a filter: stays
      expect(t.takeException(), isNull);
    });
  });
}

class _RealHttp extends HttpOverrides {}
