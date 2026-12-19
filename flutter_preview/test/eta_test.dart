import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/eta.dart';
import 'package:steam_idle_preview/models.dart';

/// Mirrors tests/test_eta.py so both apps compute the same numbers.
void main() {
  double ts(DateTime d) => d.millisecondsSinceEpoch / 1000.0;

  test('free packages: learns claim speed and outcome mix', () {
    final now = ts(DateTime(2026, 12, 19, 12));
    final eta = EtaEngine()..nowSeconds = () => now;
    const cfg = AppConfig(
        freeWindowLimit: 50, freeWindowMinutes: 60, pipelinePlaytime: false, pipelineAchievements: false);
    final first = eta.estimateFreePackages(4500, cfg: cfg, useRhythm: false);
    expect(first.ratePerHour, closeTo(20.0 * 0.92, 0.01)); // Steam's real pace, not the app's 50/h
    expect(first.lowSeconds!, lessThan(first.seconds));
    expect(first.highSeconds!, greaterThan(first.seconds));
    for (var h = 0; h < 48; h++) {
      eta.recordFreeProgress(activeSec: 3600, claimed: 28, processed: 30, nowTs: now - (47 - h) * 3600);
    }
    final res = eta.estimateFreePackages(3000, cfg: cfg, useRhythm: false);
    expect(res.ratePerHour!, closeTo(27.4, 1.0));
    expect(res.seconds / 3600.0, closeTo(102.5, 4.0));
  });

  test('free packages: daily rhythm stretches the wall-clock time', () {
    final now = ts(DateTime(2026, 12, 19, 12));
    final eta = EtaEngine()..nowSeconds = () => now;
    for (var h = 0; h < 168; h++) {
      final t = now - (168 - h) * 3600;
      if (DateTime.fromMillisecondsSinceEpoch((t * 1000).round()).hour < 12) {
        eta.recordFreeProgress(activeSec: 3600, claimed: 20, processed: 20, nowTs: t);
      }
    }
    final res = eta.estimateFreePackages(2000);
    expect(res.uptime!, closeTo(0.55, 0.08));
    expect(res.seconds, greaterThan(res.workSeconds! * 1.6));
    expect(res.seconds, lessThan(res.workSeconds! * 2.4));
  });

  test('calendar walk matches the Python app', () {
    final now = ts(DateTime(2026, 12, 19));
    final half = [for (var i = 0; i < 24; i++) i < 12 ? 1.0 : 0.15];
    expect(EtaEngine.calendarSeconds(12 * 3600, now, half), closeTo(12 * 3600, 1));
    const share = (12 + 12 * 0.15) / 24;
    expect(EtaEngine.calendarSeconds(100 * 86400, now, half) / 86400, closeTo(100 / share, 1.5));
  });

  test('achievement neuron learns start-up and per-achievement time', () {
    final eta = EtaEngine();
    for (var r = 0; r < 4; r++) {
      for (final u in [5, 10, 20, 40, 80, 3, 60, 25]) {
        eta.recordAchGame(12.0 + 1.5 * u, unlocked: u, delaySeconds: 1.0);
      }
    }
    final (a, b) = eta.achModel(1.0);
    expect(a, closeTo(12.0, 1.5));
    expect(b, closeTo(1.5, 0.08));
  });

  test('playtime adds the games Free Packages is still delivering', () {
    final eta = EtaEngine();
    final games = [
      for (var i = 0; i < 4; i++)
        PreviewGame(appid: i, name: 'G$i', playtimeMinutes: 0, targetMinutes: 600, achUnlocked: 0, achTotal: 0),
    ];
    const cfg = AppConfig(hoursPerGame: 10, skipAboveHours: 0);
    final base = eta.estimatePlaytime(games, cfg, 2);
    expect(base.inflowSeconds, isNull);
    final more = eta.estimatePlaytime(games, cfg, 2, inflow: const FreeInflow(count: 10, ratePerHour: 20));
    expect(more.inflowSeconds! / 3600, closeTo(70, 0.5));
  });

  test('stats file round-trips the shared schema', () {
    final eta = EtaEngine();
    eta.recordActivity(120);
    eta.recordAchGame(30, unlocked: 10);
    final again = EtaEngine()..loadMap(eta.toMap());
    expect(again.activity.values.fold<double>(0, (a, b) => a + b), closeTo(120, 0.1));
    expect(again.achFit[0], closeTo(1, 0.01));
    expect(again.toMap()['version'], 2);
  });
}
