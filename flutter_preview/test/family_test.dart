import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/account_switch.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/collections_tidy.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/debug_log.dart';
import 'package:steam_idle_preview/core/family.dart';
import 'package:steam_idle_preview/core/family_texts.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/family_card.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/theme.dart';

// The same file is checked by tests/test_family.py.
final Map<String, dynamic> fx =
    jsonDecode(File('../tests/fixtures/shared/family.json').readAsStringSync()) as Map<String, dynamic>;
final String me = fx['me'] as String;
final double now = (fx['now'] as num).toDouble();
const String token = 'eyJhIjoxfQ.e30.madeup'; // shaped like a login token, claims "{}", good for nothing
final String login = '$me%7C%7C$token';

Map<String, Object> opts([Object? raw]) => normalizeFamily(((raw ?? {}) as Map).cast<String, dynamic>());

FamilyShare share({bool playKnown = true}) {
  final (_, name, members) = familyParseGroup(fx['group'])!;
  final names = {for (final p in fx['names']['response']['players'] as List) p['steamid']: p['personaname'] as String};
  return FamilyShare(me,
      name: name,
      members: [for (final m in members) FamMember(m.steamId, name: names[m.steamId] ?? '', role: m.role)],
      apps: familyParseLibrary(fx['library']),
      play: playKnown ? familyParsePlaytime(fx['playtime']) : {},
      playKnown: playKnown,
      fetched: now);
}

PreviewGame game(int appid, {String kind = '', String? name, num minutes = 0}) {
  final app = share().apps[appid];
  return PreviewGame(
    appid: appid,
    name: name ?? app?.name ?? 'App $appid',
    playtimeMinutes: minutes.toDouble(),
    targetMinutes: 600,
    achUnlocked: 0,
    achTotal: 5,
    isFamily: kind.isEmpty ? app == null || share().isBorrowed(appid) : kind == 'family',
  );
}

/// Answers like Steam and writes down what was asked.
class FakeSteam {
  FakeSteam([Map<String, Object> other = const {}])
      : answers = {
          kFamGroup: fx['group'] as Object,
          kFamLibrary: fx['library'] as Object,
          kFamPlaytime: fx['playtime'] as Object,
          'GetPlayerSummaries': fx['names'] as Object,
          ...other,
        };

  final Map<String, Object> answers;
  final List<(String, String, Map<String, String>)> asked = [];
  int fresh = 0;

  Future<(int, String)> call(Uri uri, {Map<String, String>? post}) async {
    final method = uri.pathSegments[1];
    asked.add((method, post == null ? 'GET' : 'POST', uri.queryParameters));
    final a = answers[method]!;
    if (a is int) return (a, '');
    if (a is Exception) throw a;
    return (200, jsonEncode(a));
  }

  FamilyReader get reader => FamilyReader(
      http: call,
      freshToken: (_, _) async {
        fresh++;
        return 'fresh';
      });
}

void main() {
  setUp(Family.reset);
  tearDown(() {
    Family.reset();
    Family.reader = FamilyReader();
  });

  group('same results as the Python app', () {
    test('options', () {
      expect(kFamilyDefaults, fx['defaults']);
      expect(opts(), fx['defaults']);
      for (final c in fx['normalized'] as List) {
        expect(opts(c[0]), {...fx['defaults'] as Map, ...c[1] as Map}, reason: '${c[0]}');
      }
      expect(const AppConfig().familyOptions, kFamilyDefaults);
      expect(kAccPartKeys[kAccLibrary], containsAll(kFamilyDefaults.keys));
    });

    test('answers of Steam', () {
      for (final raw in fx['no_family'] as List) {
        expect(familyParseGroup(raw), isNull);
      }
      for (final raw in fx['bad_groups'] as List) {
        expect(() => familyParseGroup(raw), throwsFormatException, reason: '$raw');
      }
      final s = share();
      expect(s.apps.keys.where(s.isBorrowed).toList()..sort(), fx['borrowed']);
      (fx['owners'] as Map).forEach((id, names) => expect(s.owners(int.parse('$id')), names));
      (fx['last_other'] as Map).forEach((id, want) {
        final got = s.lastOther(int.parse('$id'));
        expect(got == null ? null : [got.$1, got.$2], want, reason: '$id');
      });
      for (final c in fx['reasons'] as List) {
        expect(familyWhyNotShared(c[0] as int), c[1], reason: '${c[0]}');
      }
    });

    test('member table and games that are not shared', () {
      final s = share();
      expect(s.notShared(), fx['not_shared']);
      final rows = [
        for (final r in s.rows()) [r.member.label, r.me, r.member.role, r.owned, r.shared, r.only, r.borrowed]
      ];
      expect(rows, unorderedEquals(fx['members'] as List));
      expect(rows.first[1], isTrue, reason: 'the own account comes first');
    });

    test('library', () {
      const user = LoadedUserState(config: AppConfig(), doneAppIds: {}, achDoneAppIds: {});
      final before = fx['library_before'] as List;
      final extras = [for (final g in before) if (g['kind'] == 'extra') g['appid'] as int];
      for (final (all, want) in [(true, 'library_after'), (false, 'library_after_played_only')]) {
        final byId = {
          for (final g in before)
            g['appid'] as int: game(g['appid'] as int, kind: 'game', name: '${g['name']}', minutes: g['minutes'] as num)
        };
        Family.applyToLibrary(byId, share(), opts({'family_show_all': all}),
            keep: {...(fx['library_licensed'] as List).cast<int>(), ...extras},
            isSystem: (_, name) => name.contains('Redistributable'),
            user: user);
        expect([for (final g in byId.values) [g.appid, g.isFamily, g.playtimeMinutes]],
            unorderedEquals([for (final w in fx[want] as List) [w[0], w[1] == 'family', w[2]]]));
      }
    });

    test('who stays out of the runs', () {
      for (final c in fx['holds'] as List) {
        final s = share(playKnown: c['play_known'] as bool? ?? true);
        for (final (ach, key) in [(false, 'held'), (true, 'achievements')]) {
          ((c[key] ?? {}) as Map).forEach((id, want) => expect(
              Family.holdReason(game(int.parse('$id')), s, opts(c['options']), achievements: ach, now: now), want,
              reason: '${c['why']} $id'));
        }
      }
    });
  });

  group('reading', () {
    Future<(String, FamilyShare?)> read(FakeSteam steam, {Object? options, String? steamId, String? secure}) =>
        steam.reader.read(opts(options), apiKey: '', steamId: steamId ?? me, loginSecure: secure ?? login, now: now);

    test('reads everything and only reads', () async {
      final steam = FakeSteam();
      final (state, s) = await read(steam);
      expect((state, jsonEncode(s!.toJson())), (FamState.member, jsonEncode(share().toJson())));
      expect([for (final a in steam.asked) (a.$1, a.$2)], [
        (kFamGroup, 'GET'),
        (kFamLibrary, 'GET'),
        (kFamPlaytime, 'POST'),
        ('GetPlayerSummaries', 'GET'),
      ]);
      expect(kFamilyMethods.keys.every((m) => m.startsWith('Get')), isTrue);
    });

    test('says what is wrong', () async {
      expect(await read(FakeSteam(), options: {'family_enabled': false}), (FamState.off, null));
      expect(await read(FakeSteam(), secure: ''), (FamState.noLogin, null));
      expect(await read(FakeSteam(), steamId: '76561198000000009'), (FamState.otherAccount, null));
      expect(await read(FakeSteam({kFamGroup: (fx['no_family'] as List).first as Object})), (FamState.none, null));
      expect(await read(FakeSteam({kFamGroup: 500})), (FamState.error, null));
      expect(await read(FakeSteam({kFamLibrary: const SocketException('offline')})), (FamState.error, null));
    });

    test('an old token is replaced once', () async {
      final steam = FakeSteam({kFamGroup: 401});
      expect(await read(steam), (FamState.denied, null));
      expect(steam.fresh, 1);
      expect([for (final a in steam.asked) a.$3['access_token']], [token, 'fresh']);
    });

    test('works without playtimes and names, and the token stays out of the log', () async {
      final seen = DebugLogger.instance.recentLines.length;
      final (state, s) = await read(FakeSteam({kFamPlaytime: 500, 'GetPlayerSummaries': 403}));
      expect([state, s!.playKnown, ...s.owners(20)], [FamState.member, false, '…0002']);
      await read(FakeSteam({kFamLibrary: HttpException('https://x/?access_token=$token')}));
      final lines = DebugLogger.instance.recentLines.skip(seen).join('\n');
      expect(lines, contains('Steam family'));
      expect(lines, isNot(anyOf(contains(token), contains(me))));
    });
  });

  group('cache', () {
    late Directory dir;
    setUp(() => dir = Directory.systemTemp.createTempSync('family'));
    tearDown(() {
      CacheStore.closeAll(); // Windows does not delete an open database
      dir.deleteSync(recursive: true);
    });

    Future<(String, FamilyShare?)> go(FakeSteam steam, [double after = 0, Object? options]) {
      Family.reader = steam.reader;
      return Family.refresh(opts(options), dir.path, steamId: me, loginSecure: login, now: now + after);
    }

    test('kept for a day, asked again on request, shared with the Python app', () async {
      final steam = FakeSteam();
      await go(steam);
      final once = steam.asked.length;
      final (state, s) = await go(steam, 3600);
      expect((state, jsonEncode(s!.toJson()), steam.asked.length), (FamState.member, jsonEncode(share().toJson()), once));
      Family.force = true;
      await go(steam, 3600);
      expect(steam.asked.length, once * 2);
      await go(steam, 25 * 3600);
      expect(steam.asked.length, once * 3);
      final kept = CacheStore.load('${dir.path}/$kFamilyFile');
      expect(kept, isNotNull);
      expect(jsonEncode(kept), isNot(contains(token)));
    });

    test('an error keeps the family and waits ten minutes', () async {
      await go(FakeSteam());
      final broken = FakeSteam({kFamGroup: 500});
      final (state, s) = await go(broken, 25 * 3600);
      expect((state, s!.members.length, broken.asked.length), (FamState.error, 4, 1));
      await go(broken, 25 * 3600 + 60);
      expect(broken.asked.length, 1);
      await go(broken, 25 * 3600 + 700);
      expect(broken.asked.length, 2);
    });

    test('leaving the family, switching off, a broken file', () async {
      await go(FakeSteam());
      final alone = FakeSteam({kFamGroup: (fx['no_family'] as List).first as Object});
      Family.force = true;
      expect(await go(alone), (FamState.none, null));
      expect(await go(alone, 60), (FamState.none, null));
      expect(alone.asked.length, 1);
      expect(await go(FakeSteam(), 0, {'family_enabled': false}), (FamState.off, null));
      for (final text in ['{', '[]', '{"version": 1, "steam_id": "$me", "fetched": ${now.toInt()}, "apps": 3}']) {
        CacheStore.delete('${dir.path}/$kFamilyFile');
        File('${dir.path}/$kFamilyFile').writeAsStringSync(text);
        expect((await go(FakeSteam())).$1, FamState.member, reason: text);
      }
    });
  });

  group('runs', () {
    List<PreviewGame> use(Object options) {
      Family.share = share();
      Family.state = FamState.member;
      final games = [for (final a in [10, 20, 30, 40, 110]) game(a)];
      Family.updateHeld(games, opts(options), now: now);
      return games;
    }

    List<int> next(List<PreviewGame> games, {int? borrowed}) =>
        [for (final g in RunControl.nextPlaytimeGames(games, 30, (_) => false, borrowed: borrowed)) g.appid];

    test('borrowed games wait until they are allowed', () {
      expect(next(use({})), [10]);
      expect(next(use({'family_idle': true})), [10, 20, 40, 110]);
      expect([for (final g in use({'family_idle': true})) if (!g.isOpen) g.appid], [30]);
      expect(RunControl.achievementTabOf(use({'family_idle': true})[1]), 'skipped');
      expect(RunControl.achievementTabOf(use({'family_achievements': true})[1]), 'open');
    });

    test('own limit for borrowed games', () {
      final games = use({'family_idle': true});
      expect(next(games, borrowed: 1), [10, 20]);
      expect(next(games, borrowed: 0), [10]);
      expect(Family.room([10, 20], opts({'family_max_parallel': 2})), 1);
      expect(Family.room([20, 40, 110], opts({'family_max_parallel': 2})), 0);
      expect(Family.room([20, 40], opts()), isNull);
    });

    test('a borrowed game leaves the list with the family, a running one stays', () {
      final games = [game(10), game(20), game(40)..state = GameRunState.running];
      RunControl.mergeLibrary(games, [game(10)]);
      expect([for (final g in games) g.appid], [10, 40]);
    });

    test('collections put borrowed games in their own group', () {
      final groups = CollectionsTidy.build(
          [for (final id in [20, 40]) TidyGame(id, isFamily: true), TidyGame(10)], [CollectionsTidy.ruleKind],
          prefix: '');
      expect(groups.length, 1);
    });
  });

  test('texts have no holes', () {
    Family.share = share();
    Family.state = FamState.member;
    for (final h in kFamilyHolds) {
      expect(kFamilyDe, contains('fam_hold_$h'));
    }
    for (final text in [Family.about([game(20)]), Family.notSharedText(), Family.tip(20), Family.ownerText(40)]) {
      expect(text, isNotEmpty);
      expect(text, isNot(anyOf(contains('fam_'), contains('{'))));
    }
    Family.reset();
    Family.state = FamState.none;
    expect(Family.statusLine(const []), '');
    expect(Family.about(const []), isNotEmpty);
  });

  testWidgets('the card shows the family and saves what is typed when it is done', (tester) async {
    tester.view.physicalSize = const Size(900, 2600);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    Family.share = share();
    Family.state = FamState.member;
    final saved = <Map<String, Object>>[];
    var asked = 0;
    var current = opts();
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: StatefulBuilder(
          builder: (context, setState) => SingleChildScrollView(
            child: FamilyCard(
              palette: AppPalette.of(AppStylePreset.values.first),
              options: current,
              games: [game(20)],
              busy: false,
              onChanged: (o) => setState(() => saved.add(current = o)),
              onRefresh: () => asked++,
            ),
          ),
        ),
      ),
    ));
    expect(find.text('Anna'), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('family_refresh')));
    expect(asked, 1);
    await tester.tap(find.byKey(const ValueKey('family_idle')));
    await tester.pump();
    expect(saved.single['family_idle'], isTrue);
    await tester.enterText(find.byKey(const ValueKey('family_quiet_days')), '999');
    expect(saved.length, 1, reason: 'not while typing');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await tester.pump();
    expect(saved.last['family_quiet_days'], 365);
    expect(find.text('365'), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('family_advanced')));
    await tester.pump();
    await tester.enterText(find.byKey(const ValueKey('family_skip_members')), 'Anna; Ben');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await tester.pump();
    expect(saved.last['family_skip_members'], ['Anna', 'Ben']);
    await tester.tap(find.byKey(const ValueKey('family_enabled')));
    await tester.pump();
    expect(find.byKey(const ValueKey('family_table')), findsNothing);
    expect(tester.takeException(), isNull);
  });
}
