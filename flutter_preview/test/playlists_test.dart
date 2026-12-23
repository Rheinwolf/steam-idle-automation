import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/account_switch.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/playlists.dart';
import 'package:steam_idle_preview/core/price_target.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/playlists_dialog.dart';
import 'package:steam_idle_preview/theme.dart';

PreviewGame game(int id, {double hours = 0, bool free = false, GameRunState state = GameRunState.queued}) => PreviewGame(
    appid: id,
    name: 'Game $id',
    playtimeMinutes: hours * 60,
    targetMinutes: 0,
    achUnlocked: 0,
    achTotal: 0,
    isFree: free,
    state: state);

void main() {
  // The same file is checked by tests/test_playlists.py.
  final shared = jsonDecode(File('../tests/fixtures/shared/playlists.json').readAsStringSync()) as Map<String, dynamic>;
  List<int> ints(Object? v) => (v as List).cast<int>();
  setUp(() => PlaylistState.paidIds = null);

  test('lists and options are read like in the Python app', () {
    expect(kPlaylistMaxGames, shared['max_games']);
    expect(kPlaylistDefaults, shared['defaults']);
    expect(kPaidDefaults, shared['paid_defaults']);
    for (final c in shared['normalize'] as List) {
      expect([for (final p in Playlist.listFrom(c['in'])) p.toJson()], c['out'], reason: '${c['in']}');
    }
    for (final c in shared['normalize_paid'] as List) {
      expect(PlaylistState.from({'playlist_paid': c['in']}).paid, c['out']);
    }
    for (final c in shared['active'] as List) {
      final raw = {'playlist_active': c[0], 'playlists': [for (final id in c[1] as List) {'id': id, 'name': id}]};
      expect(PlaylistState.from(raw).active, c[2], reason: '$c');
    }
    expect(const PlaylistState().toPatch().keys, kPlaylistKeys);
    expect(kAccPartKeys.values.expand((k) => k), containsAll(kPlaylistKeys));
  });

  test('adding, moving and "costs money" match the Python app', () {
    for (final c in shared['add'] as List) {
      final (list, left) = Playlist('a', 'A', ints(c['games'])).add(ints(c['add']));
      expect(list.games, c['out']);
      expect(left, c['left']);
    }
    for (final c in shared['move'] as List) {
      expect(movePlaylistGames(ints(c['games']), ints(c['marked']).toSet(), c['step'] as int), c['out'], reason: '$c');
    }
    for (final c in shared['paid'] as List) {
      final s = c['store'] as Map?;
      final store = s == null
          ? null
          : StorePrice(regularCents: s['regular'] as int?, finalCents: s['final'] as int?, free: s['free'] as bool);
      expect(
          isPaidGame(
              free: c['kind'] == 'free',
              family: c['kind'] == 'family',
              extra: c['kind'] == 'app',
              store: store,
              own: (c['own'] as num).toDouble(),
              unsold: c['unsold'] as bool),
          c['out'],
          reason: '${c['name']}');
    }
  });

  test('a run sees the target, places and games of the list', () {
    PlaylistState.paidIds = ints(shared['paid_known']).toSet();
    final b = shared['base'] as Map;
    final base = AppConfig(
        targetMode: b['target_mode'] as String,
        skipAboveHours: b['skip_above_hours'] as double,
        hoursPerGame: b['hours_per_game'] as double,
        excluded: ints(b['excluded']).toSet());
    for (final c in shared['runs'] as List) {
      final state =
          PlaylistState.from({'playlists': c['lists'], 'playlist_active': c['active'], 'playlist_paid': c['paid']});
      final view = c['view'] as Map, run = state.run(base);
      expect((run.targetMode, run.skipAboveHours, run.hoursPerGame),
          (view['target_mode'], view['skip_above_hours'], view['hours_per_game']),
          reason: '${c['name']}');
      expect(state.slots(b['max_parallel'] as int), view['max_parallel'], reason: '${c['name']}');
      expect(state.sharedSlots(32), view['slot_share_total'], reason: '${c['name']}');
      final pool = c['pool'] as List?;
      for (var id = 1; id < 10; id++) {
        expect(state.takes(id), pool?.contains(id) ?? true, reason: '${c['name']} $id');
      }
    }
  });

  test('only the games of the list start, in its order, whatever is finished or excluded', () {
    const base = AppConfig(skipAboveHours: 50, excluded: {3});
    final games = [for (var i = 1; i <= 5; i++) game(i, hours: i == 5 ? 900 : 1)]..[2].state = GameRunState.excluded;
    var state = const PlaylistState().put(const Playlist('a', 'A', [5, 3, 2])).choose('a');
    List<int> next() => [
          for (final g in RunControl.nextPlaytimeGames(games, 32, (_) => false, cfg: state.run(base))) g.appid
        ];

    state.settle(games, base, {5}, {}, refresh: true);
    expect(next(), [5, 2]); // 5 is over 50 h and in done.json: a list until stopped does not care
    expect(games[0].ptHold, kPlaylistHold);
    expect(games[2].state, GameRunState.excluded);

    state = state.put(state.list!.change(options: {'excluded': true}));
    state.settle(games, base, {5}, {}, refresh: true);
    expect(next(), [5, 3, 2]);
    expect(games[2].achHold, kPlaylistHold); // allowed for Playtime only

    state.settle(games, base, {5}, {2});
    expect(next(), [5, 3]); // 2 ended in this run

    state = state.choose('');
    state.settle(games, base, {5}, {}, refresh: true);
    expect(games.every((g) => g.ptHold.isEmpty && g.achHold == (g.appid == 3 ? kPlaylistHold : '')), isTrue);
    expect(next(), isNot(contains(5)));
    expect(next(), isNot(contains(3)));
  });

  test('paid games only waits for the prices and leaves other reasons alone', () {
    const base = AppConfig();
    final games = [game(1), game(2), game(3)..ptHold = 'family'];
    final state = const PlaylistState().choose(kPaidId);
    expect(state.waitsForPrices, isTrue);
    PlaylistState.paidIds = {1, 3};
    expect(state.waitsForPrices, isFalse);
    state.settle(games, base, {}, {}, refresh: true);
    expect([for (final g in games) g.ptHold], ['', kPlaylistHold, 'family']);
  });

  testWidgets('a list is created, filled, sorted, started and deleted', (tester) async {
    tester.view.physicalSize = const Size(1280, 860);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    var state = const PlaylistState();
    var running = false;
    final log = <String>[];
    final games = [for (var i = 1; i <= 40; i++) game(i, hours: i.toDouble())];
    final host = PlaylistsHost(
      state: () => state,
      games: () => games,
      excluded: () => {40},
      running: () => running,
      change: (next) async => state = next,
      start: (id) async {
        state = state.choose(id);
        running = true;
        log.add('start $id');
      },
      stop: () async {
        running = false;
        log.add('stop');
      },
    );
    await tester.pumpWidget(MaterialApp(
        home: Scaffold(body: PlaylistsDialog(palette: AppPalette.of(AppStylePreset.values.first), host: host))));
    Future<void> tap(String key) async {
      await tester.tap(find.byKey(ValueKey(key)));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 400));
    }

    await tap('pl_new');
    await tester.enterText(find.byKey(const ValueKey('playlist_name')), 'Favourites');
    await tester.tap(find.text('OK'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 400));
    expect(state.lists.single.name, 'Favourites');

    await tester.enterText(find.byKey(const ValueKey('playlist_find')), 'game 7');
    await tester.pump();
    await tap('playlist_add_7');
    await tester.enterText(find.byKey(const ValueKey('playlist_find')), '');
    await tester.pump();
    await tap('pl_top');
    expect(state.lists.single.games.length, 32);
    expect(state.lists.single.games.take(3), [7, 39, 38]); // most played first, the excluded 40 stays out
    await tap('playlist_down_7');
    expect(state.lists.single.games.take(2), [39, 7]);
    await tap('playlist_remove_39');
    expect(state.lists.single.games.length, 31);

    await tap('playlist_start');
    expect(log, ['start pl1']);
    await tap('pl_delete');
    await tap('playlist_delete_yes');
    expect(log, ['start pl1', 'stop']); // the whole library never takes over
    expect(state.lists, isEmpty);
    expect(state.active, '');
    expect(tester.takeException(), isNull);
    await tester.pumpWidget(const SizedBox());
  });
}
