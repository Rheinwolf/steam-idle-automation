import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/ach_extras.dart';
import 'package:steam_idle_preview/core/ach_schema.dart';
import 'package:steam_idle_preview/core/beat_times.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/price_target.dart';
import 'package:steam_idle_preview/core/protondb.dart';
import 'package:steam_idle_preview/core/remote_details.dart';
import 'package:steam_idle_preview/core/schedule.dart';
import 'package:steam_idle_preview/models.dart';

/// Same cases as `tests/test_remote_details.py`.
PreviewGame game(int appid, String name, double minutes, {bool free = false, int unlocked = 0, int total = 0, double recent = 0}) =>
    PreviewGame(
      appid: appid,
      name: name,
      playtimeMinutes: minutes,
      targetMinutes: 1560,
      achUnlocked: unlocked,
      achTotal: total,
      isFree: free,
      recentMinutes: recent,
    );

List<int> text(String key, String value) => [1, ...utf8.encode(key), 0, ...utf8.encode(value), 0];
List<int> block(String key, List<List<int>> parts) => [0, ...utf8.encode(key), 0, for (final p in parts) ...p, 8];

final Uint8List schema = Uint8List.fromList([
  ...block('10', [
    block('stats', [
      block('1', [
        block('bits', [
          block('0', [
            text('name', 'WIN'),
            block('display', [
              block('name', [text('english', 'Win'), text('german', 'Sieg')]),
              block('desc', [text('english', 'Win once')]),
              text('hidden', '0'),
              text('icon', 'abc.jpg'),
              text('icon_gray', '../../evil/def.jpg'),
            ]),
          ]),
          block('1', [
            text('name', 'LOSE'),
            block('display', [
              block('name', [text('english', 'Lose')]),
              text('hidden', '1'),
              text('icon', 'https://example.org/x.png'),
            ]),
          ]),
        ]),
      ]),
    ]),
  ]),
  8,
]);

void main() {
  final games = [
    game(10, 'Alpha', 600, unlocked: 1, total: 2, recent: 90),
    game(20, 'Beta', 0),
    game(30, 'Gamma', 60, free: true),
  ];

  test('statistics', () {
    final s = detailStats(games, const {}, const {10: 20.0, 20: 5.0}, 'regular')!;
    expect((s['games'], s['played'], s['hours'], s['recent_hours']), (3, 2, 11.0, 1.5));
    expect(s['by_kind'], {'paid': 2, 'free': 1});
    expect([for (final b in s['buckets'] as List) (b as Map)['count'] as int].reduce((a, b) => a + b), 3);
    expect([for (final g in s['top'] as List) (g as Map)['appid']], [10, 30]);
    expect(((s['value'] as Map)['chosen'], (s['value'] as Map)['unplayed']), (25.0, 5.0));
    expect(((s['worst'] as List).first as Map)['per_hour'], 2.0);
    expect(detailStats(const [], const {}, const {}, 'regular'), isNull);
  });

  test('the schedule is empty while it is off', () {
    expect(detailSchedule(false, const [], DateTime(2026)), {'enabled': false, 'rules': 0, 'modes': <String, dynamic>{}});
    expect(kScheduleModes, contains('playtime'));
  });

  test('one game', () {
    Map<String, dynamic> of(PreviewGame g) => detailGame(g, {'hours': g.playtimeMinutes / 60, 'state': 'queued'}, const {},
        store: {10: StorePrice(finalCents: 1000, regularCents: 2000)},
        own: const {},
        beat: const {10: BeatTime(main: 12)},
        ownBeat: const {},
        proton: g.appid == 10 ? const ProtonRating('gold', 7) : null,
        cfg: const AppConfig());
    final g = of(games.first);
    expect((g['kind'], g['hours'], g['recent_hours']), ('paid', 10.0, 1.5));
    expect(((g['price'] as Map)['current'], (g['price'] as Map)['per_hour']), (10.0, 2.0));
    expect((g['beat'] as Map)['main'], 12);
    expect(g['proton'], {'tier': 'gold', 'reports': 7});
    expect(((g['playtime'] as Map)['run'], (g['achievements'] as Map)['mode']), (null, 'achievements'));
    final other = of(games[1]);
    expect([other['price'], other['beat'], other['proton'], other['achievements']], everyElement(isNull));
  });

  test("achievements in Steam's own file", () {
    final rows = detailSchema(AchSchema.parseKv(schema), 10, 'german');
    expect((rows[0]['display'], rows[0]['desc'], rows[0]['hidden']), ('Sieg', 'Win once', false));
    expect(rows[0]['icon'], endsWith('/apps/10/abc.jpg'));
    expect(rows[0]['icon_locked'], endsWith('/apps/10/def.jpg'));
    expect((rows[1]['display'], rows[1]['hidden'], rows[1]['icon']), ('Lose', true, ''));
  });

  test("the reader takes Steam's file, the worldwide rates only once, and the web if there is no file", () async {
    final dir = await Directory.systemTemp.createTemp('sia_details');
    addTearDown(() => dir.delete(recursive: true));
    final file = AchSchema.schemaFile(dir, 10);
    await file.create(recursive: true);
    await file.writeAsBytes(schema);
    var asked = 0;
    final reader = AchievementReader(get: (url) async {
      asked++;
      return {
        'achievementpercentages': {
          'achievements': [
            {'name': 'WIN', 'percent': 50},
            {'name': 'LOSE', 'percent': 3},
          ],
        },
      };
    });
    for (var i = 0; i < 2; i++) {
      final got = await reader.read(10, steam: dir, steamId: '', apiKey: '', language: 'german');
      expect([for (final a in got['items'] as List) ((a as Map)['name'], a['unlocked'], a['percent'])],
          [('WIN', null, 50.0), ('LOSE', null, 3.0)]);
      expect(got['error'], 'no_times');
    }
    expect(asked, 1);

    final web = AchievementReader(get: (url) async {
      if (!url.path.contains('GetSchemaForGame')) throw const SourceError('private');
      return {
        'game': {
          'availableGameStats': {
            'achievements': [
              {'name': 'A', 'displayName': 'Eins', 'hidden': 1, 'icon': 'https://x/y/1.jpg'},
            ],
          },
        },
      };
    });
    Future<Map<String, dynamic>> ask(String key) =>
        web.read(10, steam: null, steamId: '76561197960265729', apiKey: key, language: 'german');
    expect((await ask(''))['error'], 'no_data');
    final got = await ask('SECRET');
    expect((got['error'], ((got['items'] as List).single as Map)['display']), ('private', 'Eins'));
    expect('$got', isNot(contains('SECRET')));
  });
}
