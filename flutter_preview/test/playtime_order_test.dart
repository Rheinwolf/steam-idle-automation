import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/eta.dart';
import 'package:steam_idle_preview/core/handoff.dart';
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

  test('table: one list by hours – a running game sits where its hours put it and climbs', () {
    final running = g(11, 'zz running', 15, state: GameRunState.running);
    final list = [g(10, 'done', 30, state: GameRunState.done), ...games(), running];
    // left: Bravo 1, Delta 6, charlie 16, running 11 -> between Delta and charlie
    expect(ids(RunControl.sortPlaytimeView(list, cfg, 'least_left')), [1, 3, 11, 4, 2, 10]);
    running.playtimeMinutes = 22 * 60; // gained hours live -> moves above Delta
    expect(ids(RunControl.sortPlaytimeView(list, cfg, 'least_left')), [1, 11, 3, 4, 2, 10]);
  });

  test('with a target only Steam hours decide, an old done.json entry does not', () {
    expect(RunControl.isPlaytimeDone({7}, 7, 25.8 * 60, cfg), isFalse);
    expect(RunControl.isPlaytimeDone({}, 7, 26 * 60, cfg), isTrue);
    const endless = AppConfig(skipAboveHours: 0, hoursPerGame: 0);
    expect(RunControl.isPlaytimeDone({7}, 7, 0, endless), isTrue);
    expect(RunControl.isPlaytimeDone({}, 7, 0, endless), isFalse);
    // merging a fresh library: a game in done.json below the target stays queued
    final current = <PreviewGame>[];
    RunControl.mergeLibrary(current, [g(7, 'x', 25.8)], doneIds: {7}, cfg: cfg);
    expect(current.single.state, GameRunState.queued);
  });

  test('a late Steam number does not take back what a run unlocked', () {
    PreviewGame a(int unlocked) => PreviewGame(
        appid: 508900, name: 'Zup! X', playtimeMinutes: 0, targetMinutes: 0, achUnlocked: unlocked, achTotal: 2880);
    final current = [a(628)..achReached = 628];
    RunControl.mergeLibrary(current, [a(465)]);
    expect(current.single.achUnlocked, 628);
    RunControl.mergeLibrary(current, [a(700)]);
    expect(current.single.achUnlocked, 700);
    current.single.achReached = 0; // Steam's client was asked: locked again by hand
    RunControl.mergeLibrary(current, [a(3)]);
    expect(current.single.achUnlocked, 3);
  });

  test('achievement tabs', () {
    PreviewGame a(int id, int un, int tot, {bool prot = false, GameRunState st = GameRunState.queued}) =>
        PreviewGame(appid: id, name: 'g$id', playtimeMinutes: 0, targetMinutes: 0, achUnlocked: un, achTotal: tot, state: st)
          ..achCheckedProtected = prot;
    final list = [a(1, 2, 10), a(2, 10, 10), a(3, 3, 10, prot: true), a(4, 0, 0), a(5, 0, 5, st: GameRunState.excluded)];
    expect(list.map(RunControl.achievementTabOf).toList(), ['open', 'done', 'checked', 'skipped', 'skipped']);
    expect(RunControl.countAchievementTabs(list), {'all': 5, 'open': 1, 'done': 1, 'checked': 1, 'skipped': 2});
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

  test('a game started at 0 h is counted once after an update took it over', () {
    // The hand-over file keeps the 0 minutes from the start of the run. Steam's library
    // already contains 7.5 h of it: that must not become the start and be added again.
    final rec = HandoffJob(
      mode: 'idle', appid: 1, name: 'x', pid: 1, created: '', stopFile: 's', seconds: 26 * 3600, startedWall: 1,
    ).withInfo(name: 'x', playtimeMinutes: 0);
    final back = HandoffJob.fromJson(jsonDecode(jsonEncode(rec.toJson())) as Map<String, dynamic>);
    expect(back!.playtimeMinutes, 0);
    expect(RunControl.creditedPlaytimeMinutes(450, back.playtimeMinutes, 8 * 3600), 8 * 60);
  });

  test('a game already at the target is never started again', () {
    final game = g(1, 'x', 26.2);
    expect(RunControl.alreadyAtTarget(game, cfg), isTrue);
  });
}
