import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/eta.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/models.dart';

PreviewGame g(int id, String name, double hours, {GameRunState state = GameRunState.queued}) => PreviewGame(
      appid: id,
      name: name,
      playtimeMinutes: hours * 60,
      targetMinutes: 26 * 60,
      achUnlocked: 0,
      achTotal: -1,
      state: state,
    );

// Target 26 h: time left = 1 h, 25 h, 6 h, 16 h
List<PreviewGame> games() => [g(1, 'Bravo', 25), g(2, 'alpha', 1), g(3, 'Delta', 20), g(4, 'charlie', 10)];

const cfg = AppConfig(skipAboveHours: 26, hoursPerGame: 0);

List<int> ids(List<PreviewGame> list) => list.map((e) => e.appid).toList();

void main() {
  test('start queue: least time left to the target first (default)', () {
    final next = RunControl.nextPlaytimeGames(games(), 30, (_) => false, cfg: cfg);
    expect(ids(next), [1, 3, 4, 2]);
    // Only the first N slots: the games that finish soonest.
    expect(ids(RunControl.nextPlaytimeGames(games(), 2, (_) => false, cfg: cfg)), [1, 3]);
  });

  test('other orders', () {
    List<int> order(String o) => ids(RunControl.nextPlaytimeGames(games(), 30, (_) => false, cfg: cfg, order: o));
    expect(order('most_left'), [2, 4, 3, 1]);
    expect(order('name_asc'), [2, 1, 4, 3]);
    expect(order('name_desc'), [3, 4, 1, 2]);
    final r1 = ids(RunControl.nextPlaytimeGames(games(), 30, (_) => false, cfg: cfg, order: 'random', seed: 5));
    final r2 = ids(RunControl.nextPlaytimeGames(games(), 30, (_) => false, cfg: cfg, order: 'random', seed: 5));
    expect(r1, r2);
    expect([...r1]..sort(), [1, 2, 3, 4]);
    expect(RunControl.normalizePlaytimeOrder('bogus'), 'least_left');
  });

  test('without a target: least played first', () {
    const endless = AppConfig(skipAboveHours: 0, hoursPerGame: 0);
    expect(ids(RunControl.nextPlaytimeGames(games(), 30, (_) => false, cfg: endless)), [2, 4, 3, 1]);
  });

  test('table: running, then queue in start order, then the rest', () {
    final list = [
      g(10, 'done', 30, state: GameRunState.done),
      ...games(),
      g(11, 'zz running', 5, state: GameRunState.running),
    ];
    expect(ids(RunControl.sortPlaytimeView(list, cfg, 'least_left')), [11, 1, 3, 4, 2, 10]);
  });

  test('a run that ended early is counted, Steam’s higher number wins', () {
    // Started at 10 h, ran 8 h, then failed: next start must only idle 26 - 18 h.
    final m = RunControl.creditedPlaytimeMinutes(600, 600, 8 * 3600);
    expect(m, 18 * 60);
    final game = g(1, 'x', 0)..playtimeMinutes = m;
    expect(EtaEngine.runSecondsForGame(game, cfg), closeTo((8 + 0.1) * 3600, 1));
    // Steam already reported more than our own count -> keep Steam's value.
    expect(RunControl.creditedPlaytimeMinutes(20 * 60, 600, 3600), 20 * 60);
  });

  test('a game already at the target is never started again', () {
    final game = g(1, 'x', 26.2);
    expect(RunControl.alreadyAtTarget(game, cfg), isTrue);
  });
}
