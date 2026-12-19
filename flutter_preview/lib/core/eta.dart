import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'config_store.dart';
import 'l10n.dart';
import 'price_target.dart';

class EtaResult {
  const EtaResult({
    required this.seconds,
    required this.label,
    required this.subLabel,
    this.endless = false,
  });

  final double seconds;
  final String label;
  final String subLabel;
  final bool endless;
}

/// Adaptive learning ETA engine across Playtime, Achievements & Free Packages.
/// Persists rhythm stats to `Documents/Steam Idle Automation/eta_stats.json`.
class EtaEngine {
  EtaEngine();

  int achGamesSampled = 0;
  double achAvgGameSec = 14.0;
  int freeClaimedTotal = 0;
  double freeActiveSeconds = 0.0;

  static Future<EtaEngine> load(String dataDir) async {
    final engine = EtaEngine();
    if (dataDir.isEmpty) return engine;
    final f = File('$dataDir${Platform.pathSeparator}eta_stats.json');
    if (!await f.exists()) return engine;
    try {
      final raw = jsonDecode(await f.readAsString());
      if (raw is Map<String, dynamic>) {
        engine.achGamesSampled = (raw['ach_games'] is num) ? (raw['ach_games'] as num).round() : 0;
        engine.achAvgGameSec =
            (raw['ach_avg_sec'] is num) ? (raw['ach_avg_sec'] as num).toDouble().clamp(4.0, 300.0) : 14.0;
        engine.freeClaimedTotal = (raw['free_claimed'] is num) ? (raw['free_claimed'] as num).round() : 0;
        engine.freeActiveSeconds =
            (raw['free_active_sec'] is num) ? (raw['free_active_sec'] as num).toDouble() : 0.0;
      }
    } catch (_) {}
    return engine;
  }

  Future<void> save(String dataDir) async {
    if (dataDir.isEmpty) return;
    final f = File('$dataDir${Platform.pathSeparator}eta_stats.json');
    try {
      final map = <String, dynamic>{};
      if (await f.exists()) {
        final raw = jsonDecode(await f.readAsString());
        if (raw is Map<String, dynamic>) map.addAll(raw);
      }
      map['ach_games'] = achGamesSampled;
      map['ach_avg_sec'] = achAvgGameSec;
      map['free_claimed'] = freeClaimedTotal;
      map['free_active_sec'] = freeActiveSeconds;
      await f.writeAsString('${const JsonEncoder.withIndent('  ').convert(map)}\n');
    } catch (_) {}
  }

  void recordAchGame(double durationSec) {
    final clamped = durationSec.clamp(3.0, 600.0);
    achGamesSampled++;
    final alpha = achGamesSampled < 5 ? 0.35 : 0.15;
    achAvgGameSec = achAvgGameSec * (1 - alpha) + clamped * alpha;
  }

  void recordFreeProgress({int claimed = 0, double activeSec = 0.0}) {
    freeClaimedTotal += claimed;
    freeActiveSeconds += activeSec;
  }

  static bool isEndlessPlaytime(AppConfig cfg) =>
      cfg.hoursPerGame <= 0 && cfg.skipAboveHours <= 0 && !PriceTarget.isPriceMode(cfg);

  static double runSecondsForGame(PreviewGame g, AppConfig cfg) {
    final limitH = cfg.hoursPerGame;
    final targetH = PriceTarget.targetHoursFor(g.appid, cfg);
    if (PriceTarget.isPriceMode(cfg) && targetH <= 0) return 0.0; // no price: not idled
    if (targetH > 0) {
      final neededH = (targetH - (g.playtimeMinutes / 60.0)) + 0.1;
      if (neededH <= 0) return 0.0;
      final h = limitH > 0 ? math.min(limitH, neededH) : neededH;
      return math.max(60.0, h * 3600.0);
    }
    if (limitH > 0) return limitH * 3600.0;
    return 0.0; // endless
  }

  EtaResult estimatePlaytime(List<PreviewGame> games, AppConfig cfg, int parallel) {
    if (isEndlessPlaytime(cfg)) {
      return EtaResult(
        seconds: 0,
        label: tr('∞ (Endlos)'),
        subLabel: tr('Beide Limits aus'),
        endless: true,
      );
    }
    final todo = games
        .where((g) => g.state == GameRunState.queued || g.state == GameRunState.running)
        .map((g) => runSecondsForGame(g, cfg))
        .where((s) => s > 0)
        .toList();
    if (todo.isEmpty) {
      return EtaResult(seconds: 0, label: tr('Fertig'), subLabel: tr('0 offen'));
    }
    // Greedy min-heap parallel lane scheduling simulation (exact!)
    final lanes = List<double>.filled(parallel.clamp(1, 32), 0.0);
    for (final dur in todo) {
      var minIdx = 0;
      for (var i = 1; i < lanes.length; i++) {
        if (lanes[i] < lanes[minIdx]) minIdx = i;
      }
      lanes[minIdx] += dur;
    }
    final totalSec = lanes.reduce(math.max);
    return EtaResult(
      seconds: totalSec,
      label: formatDuration(totalSec),
      subLabel: tr('Exakt ({0} Spiele)', [todo.length]),
    );
  }

  EtaResult estimateAchievements(List<PreviewGame> games, AppConfig cfg, int parallel) {
    final open = games
        .where((g) => g.hasOpenAchievements && g.state != GameRunState.excluded && g.state != GameRunState.done)
        .toList();
    if (open.isEmpty) {
      return EtaResult(seconds: 0, label: tr('Fertig'), subLabel: tr('0 offen'));
    }
    var totalWorkSec = 0.0;
    for (final g in open) {
      if (g.achTotal > 0) {
        final rem = math.max(1, g.achTotal - g.achUnlocked);
        final capped = cfg.achievementsMax > 0 ? math.min(rem, cfg.achievementsMax) : rem;
        totalWorkSec += 4.5 + capped * math.max(0.25, cfg.achievementsDelaySeconds);
      } else {
        totalWorkSec += achAvgGameSec;
      }
    }
    final sec = totalWorkSec / parallel.clamp(1, 32);
    final precision = achGamesSampled >= 5 ? tr('Kalibriert') : tr('Schätzung');
    return EtaResult(
      seconds: sec,
      label: '~${formatDuration(sec)}',
      subLabel: tr('{0} ({1} Spiele)', [precision, open.length]),
    );
  }

  EtaResult estimateFreePackages(int remainingWaiting) {
    if (remainingWaiting <= 0) {
      return EtaResult(seconds: 0, label: tr('Fertig'), subLabel: tr('0 offen'));
    }
    // Steam enforces a hard 50 free licenses / 60 min rolling cap (~45/h effective rhythm).
    // Blend observed rhythm once we have >= 1h of runtime, capped safely at 50/h.
    var perHour = 45.0;
    var precision = tr('Richtwert (~45/h)');
    if (freeActiveSeconds >= 3600 && freeClaimedTotal >= 15) {
      final observed = (freeClaimedTotal / (freeActiveSeconds / 3600.0)).clamp(5.0, 50.0);
      perHour = observed;
      precision = tr('Gelernt (~{0}/h)', [observed.toStringAsFixed(0)]);
    }
    final sec = (remainingWaiting / perHour) * 3600.0;
    return EtaResult(
      seconds: sec,
      label: '~${formatDuration(sec)}',
      subLabel: precision,
    );
  }

  static String formatDuration(double seconds) {
    final s = seconds.round();
    if (s <= 0) return '0 min';
    final mins = (s / 60).round();
    if (mins < 60) return '$mins min';
    final hours = mins ~/ 60;
    final remMin = mins % 60;
    if (hours < 24) return '${hours}h ${remMin}m';
    final days = hours ~/ 24;
    final remH = hours % 24;
    return '${days}d ${remH}h';
  }
}
