import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/free_packages.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/core/l10n.dart';

PreviewGame _g(int id, {double minutes = 0, GameRunState state = GameRunState.queued, int ach = -1, int unl = 0}) =>
    PreviewGame(
      appid: id,
      name: 'Game $id',
      playtimeMinutes: minutes,
      targetMinutes: 600,
      achUnlocked: unl,
      achTotal: ach,
      state: state,
    );

void main() {
  // The UI is tested in German (source language); see l10n_test.dart for English.
  L10n.debugLocaleOverride = 'de_DE';
  L10n.setLanguage('');
  group('Playtime queue (v2.4.0)', () {
    test('next games: only queued, not already running, capped at room', () {
      final games = [
        _g(1, state: GameRunState.running),
        _g(2),
        _g(3, state: GameRunState.done),
        _g(4),
        _g(5),
      ];
      final next = RunControl.nextPlaytimeGames(games, 2, (id) => id == 4);
      expect(next.map((g) => g.appid), [2, 5]);
      expect(RunControl.nextPlaytimeGames(games, 0, (_) => false), isEmpty);
    });

    test('idle decision: keep running, standby or finished', () {
      expect(
        RunControl.playtimeIdle(queuedLeft: 3, activeWorkers: 0, watchForNewGames: false),
        PlaytimeIdleDecision.keepRunning,
      );
      expect(
        RunControl.playtimeIdle(queuedLeft: 0, activeWorkers: 2, watchForNewGames: false),
        PlaytimeIdleDecision.keepRunning,
      );
      expect(
        RunControl.playtimeIdle(queuedLeft: 0, activeWorkers: 0, watchForNewGames: true),
        PlaytimeIdleDecision.standby,
      );
      expect(
        RunControl.playtimeIdle(queuedLeft: 0, activeWorkers: 0, watchForNewGames: false),
        PlaytimeIdleDecision.finished,
      );
    });

    test('games already at the target never start an endless run', () {
      const cfg = AppConfig(skipAboveHours: 10, hoursPerGame: 2);
      expect(RunControl.alreadyAtTarget(_g(1, minutes: 11 * 60), cfg), isTrue);
      expect(RunControl.alreadyAtTarget(_g(2, minutes: 60), cfg), isFalse);
      const endless = AppConfig(skipAboveHours: 0, hoursPerGame: 0);
      expect(RunControl.alreadyAtTarget(_g(3, minutes: 99999), endless), isFalse);
    });
  });

  group('Free Packages pipeline settings (v2.4.0)', () {
    test('request delay uses the setting, never below 0.5 s', () {
      expect(RunControl.requestDelay(1.5), const Duration(milliseconds: 1500));
      expect(RunControl.requestDelay(0.2), const Duration(milliseconds: 500));
      expect(RunControl.requestDelay(double.nan), const Duration(milliseconds: 1500));
    });

    test('cooldown minutes are clamped to 1 … 1440', () {
      expect(RunControl.cooldown(61), const Duration(minutes: 61));
      expect(RunControl.cooldown(0), const Duration(minutes: 1));
      expect(RunControl.cooldown(99999), const Duration(minutes: 1440));
    });

    test('batch size 0 means non-stop, otherwise stop after N claims', () {
      expect(RunControl.batchReached(500, 0), isFalse);
      expect(RunControl.batchReached(9, 10), isFalse);
      expect(RunControl.batchReached(10, 10), isTrue);
    });
  });

  group('Live library refresh (v2.4.0)', () {
    test('merge keeps running state, updates numbers, appends new games', () {
      final current = [
        _g(1, minutes: 30, state: GameRunState.running, ach: 10, unl: 2),
        _g(2, state: GameRunState.excluded),
      ];
      final fresh = [
        _g(1, minutes: 45, ach: 10, unl: 5),
        _g(2, minutes: 5),
        _g(3),
        _g(4),
      ];
      final added = RunControl.mergeLibrary(current, fresh, doneIds: {4}, achDoneIds: {3});
      expect(added, 2);
      expect(current.length, 4);
      expect(current[0].state, GameRunState.running);
      expect(current[0].playtimeMinutes, 45);
      expect(current[0].achUnlocked, 5);
      expect(current[1].state, GameRunState.excluded);
      expect(current[2].achCheckedProtected, isTrue);
      expect(current[3].state, GameRunState.done);
    });

    test('duration formatting', () {
      expect(RunControl.formatDuration(0), '0 Min.');
      expect(RunControl.formatDuration(42 * 60), '42 Min.');
      expect(RunControl.formatDuration(3600 * 5 + 12 * 60), '5 Std. 12 Min.');
      expect(RunControl.formatDuration(3600 * 76), '3 T 4 Std.');
    });
  });

  group('Session test (v2.4.0)', () {
    test('parses logged-in licenses page', () {
      const html = '<div><span id="account_pulldown" class="x">Tobi &amp; Co</span></div>';
      final (ok, name) = FreePackagesService.parseSessionCheck(html);
      expect(ok, isTrue);
      expect(name, 'Tobi & Co');
    });

    test('detects expired cookies and login redirects', () {
      expect(FreePackagesService.parseSessionCheck('<html>Sign in</html>').$1, isFalse);
      expect(
        FreePackagesService.parseSessionCheck('account_pulldown', finalUrl: 'https://store.steampowered.com/login/').$1,
        isFalse,
      );
    });
  });
}
