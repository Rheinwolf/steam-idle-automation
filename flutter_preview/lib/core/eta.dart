import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'config_store.dart';
import 'l10n.dart';
import 'price_target.dart';
import 'safe_store.dart';

/// Result shown on an ETA card. [details] explains every stage (hover tooltip).
class EtaResult {
  const EtaResult({
    required this.seconds,
    required this.label,
    required this.subLabel,
    this.endless = false,
    this.details = '',
    this.workSeconds,
    this.lowSeconds,
    this.highSeconds,
    this.uptime,
    this.inflowSeconds,
    this.ratePerHour,
    this.claims = 0,
  });

  /// Wall-clock seconds until done (daily rhythm included).
  final double seconds;
  final String label;
  final String subLabel;
  final bool endless;
  final String details;
  final double? workSeconds;
  final double? lowSeconds;
  final double? highSeconds;
  final double? uptime;
  final double? inflowSeconds;
  final double? ratePerHour;
  final double claims;
}

/// Games the running Free Packages pipeline will still hand to Playtime / Achievements.
class FreeInflow {
  const FreeInflow({required this.count, required this.ratePerHour, this.achShare = 1.0, this.avgAchievements = 12.0});
  final double count;
  final double ratePerHour;
  final double achShare;
  final double avgAchievements;
}

class FreeHourBucket {
  FreeHourBucket(this.hourTs, {this.activeSec = 0, this.claimed = 0, this.processed = 0});
  final int hourTs;
  double activeSec;
  int claimed;
  int processed;
}

/// Multi-stage learning ETA engine, identical to the Python app's `eta.py`.
/// Both apps read and write the same `eta_stats.json` (schema version 2) and keep
/// each other's keys.
class EtaEngine {
  EtaEngine();

  static const int retentionSec = 21 * 24 * 3600;
  static const double appHourlyCap = 50.0;
  static const int steamFreeLimit = 30;
  static const int steamFreeWindowMinutes = 90;
  static const double recencyHalfLifeH = 72.0;
  static const double rhythmMinSpanH = 24.0;
  static const double rhythmPriorHours = 1.0;
  static const double rhythmFloor = 0.15;

  double playtimePlannedSec = 0;
  double playtimeActualSec = 0;
  int achGamesDone = 0;
  double achOverheadSec = 0;
  int achUnlockedObserved = 0;
  // "one neuron" least-squares sums: n, Σu, Σu², Σt, Σut
  List<double> achFit = [0, 0, 0, 0, 0];
  List<FreeHourBucket> freeBuckets = [];
  Map<int, double> activity = {};

  /// Clock used by the engine (tests replace it).
  double Function() nowSeconds = () => DateTime.now().millisecondsSinceEpoch / 1000.0;

  // -- persistence -----------------------------------------------------------

  static Future<EtaEngine> load(String dataDir) async {
    final engine = EtaEngine();
    if (dataDir.isEmpty) return engine;
    final f = File('$dataDir${Platform.pathSeparator}eta_stats.json');
    if (!await f.exists()) return engine;
    try {
      final raw = jsonDecode(await f.readAsString());
      if (raw is Map<String, dynamic>) engine.loadMap(raw);
    } catch (_) {}
    return engine;
  }

  void loadMap(Map<String, dynamic> raw) {
    double d(String k) => (raw[k] is num) ? math.max(0.0, (raw[k] as num).toDouble()) : 0.0;
    playtimePlannedSec = d('playtime_planned_sec');
    playtimeActualSec = d('playtime_actual_sec');
    achGamesDone = d('ach_games_done').round();
    achOverheadSec = d('ach_overhead_sec');
    achUnlockedObserved = d('ach_unlocked_observed').round();
    final fit = raw['ach_fit'];
    if (fit is List && fit.length == 5 && fit.every((x) => x is num)) {
      achFit = fit.map((x) => math.max(0.0, (x as num).toDouble())).toList();
    }
    freeBuckets = [];
    final fb = raw['free_buckets'];
    if (fb is List) {
      for (final e in fb) {
        if (e is! Map || e['hour_ts'] is! num) continue;
        freeBuckets.add(FreeHourBucket(
          (e['hour_ts'] as num).toInt(),
          activeSec: ((e['active_sec'] as num?) ?? 0).toDouble().clamp(0.0, 3600.0),
          claimed: math.max(0, ((e['claimed'] as num?) ?? 0).toInt()),
          processed: math.max(0, ((e['processed'] as num?) ?? 0).toInt()),
        ));
      }
      freeBuckets.sort((a, b) => a.hourTs.compareTo(b.hourTs));
    }
    activity = {};
    final act = raw['activity'];
    if (act is Map) {
      act.forEach((k, v) {
        final h = int.tryParse('$k');
        if (h != null && v is num) activity[h] = v.toDouble().clamp(0.0, 3600.0);
      });
    }
    prune();
  }

  Map<String, dynamic> toMap() {
    prune();
    double r(double x, [int p = 1]) => double.parse(x.toStringAsFixed(p));
    final keys = activity.keys.toList()..sort();
    return {
      'version': 2,
      'playtime_planned_sec': r(playtimePlannedSec),
      'playtime_actual_sec': r(playtimeActualSec),
      'ach_games_done': achGamesDone,
      'ach_overhead_sec': r(achOverheadSec, 2),
      'ach_unlocked_observed': achUnlockedObserved,
      'ach_fit': achFit.map((x) => r(x, 4)).toList(),
      'free_buckets': [
        for (final b in freeBuckets)
          {'hour_ts': b.hourTs, 'active_sec': r(b.activeSec), 'claimed': b.claimed, 'processed': b.processed},
      ],
      'activity': {for (final k in keys) '$k': r(activity[k]!)},
    };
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
      // drop the old v1 Flutter-only keys, everything else from the other app stays
      for (final k in ['ach_games', 'ach_avg_sec', 'free_claimed', 'free_active_sec']) {
        map.remove(k);
      }
      map.addAll(toMap());
      await SafeStore.atomicWriteJson(f.path, map);
    } catch (_) {
      // Statistics only; logged by SafeStore and saved again after the next finished game.
    }
  }

  void prune() {
    final now = nowSeconds();
    final cut = (now - retentionSec).toInt();
    freeBuckets.removeWhere((b) => b.hourTs < cut);
    activity.removeWhere((h, v) => h < cut || v <= 0);
  }

  // -- recording ---------------------------------------------------------------

  static int _hourOf(double ts) => (ts ~/ 3600) * 3600;

  /// One finished Achievements game: elapsed seconds and how many it unlocked.
  void recordAchGame(double durationSec, {int unlocked = 0, double delaySeconds = 1.0}) {
    if (durationSec <= 0) return;
    final expected = math.max(0, unlocked) * math.max(0.0, delaySeconds);
    final overhead = math.max(2.0, durationSec - expected);
    if (achGamesDone >= 100) {
      achGamesDone = (achGamesDone * 0.8).toInt();
      achOverheadSec *= 0.8;
      achUnlockedObserved = (achUnlockedObserved * 0.8).toInt();
    }
    achGamesDone++;
    achOverheadSec += overhead;
    achUnlockedObserved += math.max(0, unlocked);
    final u = math.max(0, unlocked).toDouble();
    final t = math.min(durationSec, 6 * 3600.0);
    const decay = 0.993;
    achFit = [
      achFit[0] * decay + 1,
      achFit[1] * decay + u,
      achFit[2] * decay + u * u,
      achFit[3] * decay + t,
      achFit[4] * decay + u * t,
    ];
  }

  void recordPlaytimeSample(double plannedSec, double actualSec) {
    if (plannedSec <= 0 || actualSec <= 0) return;
    if (playtimePlannedSec > 360000) {
      playtimePlannedSec *= 0.8;
      playtimeActualSec *= 0.8;
    }
    playtimePlannedSec += plannedSec;
    playtimeActualSec += actualSec;
  }

  /// Free Packages progress: running seconds, claims and processed packages (claims + skips).
  void recordFreeProgress({int claimed = 0, int processed = -1, double activeSec = 0.0, double? nowTs}) {
    final proc = processed < 0 ? claimed : processed;
    if (activeSec <= 0 && claimed <= 0 && proc <= 0) return;
    final h = _hourOf(nowTs ?? nowSeconds());
    FreeHourBucket? b;
    for (final x in freeBuckets) {
      if (x.hourTs == h) b = x;
    }
    if (b == null) {
      b = FreeHourBucket(h);
      freeBuckets.add(b);
      freeBuckets.sort((a, c) => a.hourTs.compareTo(c.hourTs));
    }
    b.activeSec = math.min(3600.0, b.activeSec + math.max(0.0, activeSec));
    b.claimed += math.max(0, claimed);
    b.processed += math.max(0, proc);
  }

  /// Seconds in which any mode was running (learns when the PC/app is on).
  void recordActivity(double activeSec, {double? nowTs}) {
    if (activeSec <= 0) return;
    final h = _hourOf(nowTs ?? nowSeconds());
    activity[h] = math.min(3600.0, (activity[h] ?? 0) + activeSec);
  }

  // -- learned values ------------------------------------------------------------

  double playtimeOverheadRatio() {
    const prior = 600.0;
    return ((prior + playtimeActualSec) / (prior + playtimePlannedSec)).clamp(0.85, 1.35).toDouble();
  }

  double achPerGameOverhead() => (3.0 * 9.0 + achOverheadSec) / (3.0 + achGamesDone);

  /// Learned (seconds per game, seconds per achievement): a single artificial neuron
  /// (linear regression) with a gentle prior of three virtual games.
  (double, double) achModel(double delaySeconds) {
    final priorA = achPerGameOverhead();
    final priorB = math.max(0.05, delaySeconds + 0.04);
    final n = 3.0 + achFit[0];
    final su = 60.0 + achFit[1];
    final suu = 2000.0 + achFit[2];
    final st = 3 * priorA + 60.0 * priorB + achFit[3];
    final sut = 60.0 * priorA + 2000.0 * priorB + achFit[4];
    final den = n * suu - su * su;
    if (den <= 1e-9) return (priorA, priorB);
    var b = (n * sut - su * st) / den;
    var a = (st - b * su) / n;
    b = b.clamp(math.max(0.02, delaySeconds * 0.9), delaySeconds + 30.0).toDouble();
    a = a.clamp(2.0, 600.0).toDouble();
    return (a, b);
  }

  // -- daily rhythm & calendar ------------------------------------------------------

  /// Share of each local hour of the day (0-23) in which the mode ran; null with < 1 day of history.
  List<double>? learnRhythm(Map<int, double> activeByHour, double now) {
    if (activeByHour.isEmpty) return null;
    final first = activeByHour.keys.reduce(math.min);
    final lastFull = _hourOf(now);
    if ((lastFull - first) / 3600.0 < rhythmMinSpanH) return null;
    final seen = List<double>.filled(24, 0);
    final on = List<double>.filled(24, 0);
    for (var h = first; h <= lastFull; h += 3600) {
      final slot = DateTime.fromMillisecondsSinceEpoch(h * 1000).hour;
      final w = h < lastFull ? 1.0 : math.max(0.05, (now - h) / 3600.0);
      seen[slot] += w;
      on[slot] += math.min(w, (activeByHour[h] ?? 0) / 3600.0);
    }
    return [
      for (var i = 0; i < 24; i++)
        ((rhythmPriorHours + on[i]) / (rhythmPriorHours + seen[i])).clamp(rhythmFloor, 1.0).toDouble(),
    ];
  }

  static double? rhythmShare(List<double>? r) => r == null ? null : r.reduce((a, b) => a + b) / 24.0;

  static int _hourOfDay(double ts) => DateTime.fromMillisecondsSinceEpoch((ts * 1000).round()).hour;

  /// Pure running time -> wall-clock time, walking the learned daily rhythm.
  static double calendarSeconds(double workSec, double now, List<double>? rhythm, {bool runningNow = false}) {
    if (workSec <= 0) return 0;
    if (rhythm == null) return workSec;
    var left = workSec;
    var t = now;
    final hourEnd = ((t ~/ 3600) + 1) * 3600.0;
    final span = hourEnd - t;
    var share = runningNow ? 1.0 : rhythm[_hourOfDay(t)];
    if (left <= span * share) return left / share;
    left -= span * share;
    t = hourEnd;
    final dayCap = 3600.0 * rhythm.reduce((a, b) => a + b);
    if (dayCap > 0 && left > dayCap) {
      final days = math.min((left / dayCap).floor(), 365 * 5);
      left -= days * dayCap;
      t += days * 86400.0;
    }
    for (var i = 0; i < 48 && left > 0; i++) {
      share = rhythm[_hourOfDay(t)];
      final cap = 3600.0 * share;
      if (left <= cap) return (t - now) + left / share;
      left -= cap;
      t += 3600;
    }
    return t - now;
  }

  static double? _withInflow(double baseRem, double totalWork, int slots, double perGameSec, FreeInflow? inflow,
      [double share = 1.0]) {
    if (inflow == null || inflow.count <= 0 || perGameSec <= 0) return null;
    final n = inflow.count * share.clamp(0.0, 1.0);
    if (n < 1) return null;
    final arrive = inflow.count / math.max(0.1, inflow.ratePerHour) * 3600.0;
    final byCapacity = (totalWork + n * perGameSec) / math.max(1, slots);
    return [baseRem, byCapacity, arrive + perGameSec].reduce(math.max);
  }

  String _commonDetails(double wall, double? uptime, double? low, double? high, double? inflow) {
    final lines = <String>[];
    lines.add(uptime != null
        ? tr('⑥ Dein Tagesrhythmus: läuft ~{0} % der Zeit → fertig in etwa {1}',
            [(uptime * 100).round(), formatDuration(wall)])
        : tr('⑥ Tagesrhythmus: noch zu wenig Verlauf (braucht einen Tag), Annahme: durchgehend'));
    if (low != null && high != null) {
      lines.add(tr('⑦ Realistische Spanne: {0} bis {1}', [formatDuration(low), formatDuration(high)]));
    }
    if (inflow != null) {
      lines.add(tr('⑧ Inklusive Spiele, die Free Packages noch hinzufügt: ≈ {0}', [formatDuration(inflow)]));
    }
    return lines.join('\n');
  }

  String _finishLabel(double wall) {
    final fin = DateTime.fromMillisecondsSinceEpoch(((nowSeconds() + wall) * 1000).round());
    final hm = '${fin.hour.toString().padLeft(2, '0')}:${fin.minute.toString().padLeft(2, '0')}';
    final now = DateTime.fromMillisecondsSinceEpoch((nowSeconds() * 1000).round());
    final days = DateTime(fin.year, fin.month, fin.day).difference(DateTime(now.year, now.month, now.day)).inDays;
    if (days == 0) return tr('Heute {0}', [hm]);
    if (days == 1) return tr('Morgen {0}', [hm]);
    return '${fin.day.toString().padLeft(2, '0')}.${fin.month.toString().padLeft(2, '0')}.${fin.year} $hm';
  }

  // -- estimators ------------------------------------------------------------------

  static bool isEndlessPlaytime(AppConfig cfg) =>
      cfg.hoursPerGame <= 0 && cfg.skipAboveHours <= 0 && !PriceTarget.isPriceMode(cfg);

  static double runSecondsForGame(PreviewGame g, AppConfig cfg) => runSecondsFor(g.playtimeMinutes, cfg, appid: g.appid);

  /// Run time for a game with [playtimeMinutes]; with [appid] the per-game price target applies.
  static double runSecondsFor(double playtimeMinutes, AppConfig cfg, {int? appid}) {
    final limitH = cfg.hoursPerGame;
    final targetH = appid == null ? (cfg.skipAboveHours > 0 ? cfg.skipAboveHours : 0.0) : PriceTarget.targetHoursFor(appid, cfg);
    if (appid != null && PriceTarget.isPriceMode(cfg) && targetH <= 0) return 0.0; // no price: not idled
    if (targetH > 0) {
      final neededH = (targetH - (playtimeMinutes / 60.0)) + 0.1;
      if (neededH <= 0) return 0.0;
      final h = limitH > 0 ? math.min(limitH, neededH) : neededH;
      return math.max(60.0, h * 3600.0);
    }
    if (limitH > 0) return limitH * 3600.0;
    return 0.0; // endless
  }

  static double _laneFinish(List<double> durations, int parallel) {
    final lanes = List<double>.filled(parallel.clamp(1, 32), 0.0);
    for (final dur in durations) {
      var minIdx = 0;
      for (var i = 1; i < lanes.length; i++) {
        if (lanes[i] < lanes[minIdx]) minIdx = i;
      }
      lanes[minIdx] += dur;
    }
    return lanes.reduce(math.max);
  }

  List<double>? _activityRhythm() => learnRhythm(activity, nowSeconds());

  EtaResult estimatePlaytime(List<PreviewGame> games, AppConfig cfg, int parallel,
      {bool running = false, FreeInflow? inflow}) {
    if (isEndlessPlaytime(cfg)) {
      return EtaResult(seconds: 0, label: tr('∞ (Endlos)'), subLabel: tr('Beide Limits aus'), endless: true);
    }
    final ratio = playtimeOverheadRatio();
    final todo = games
        .where((g) => g.state == GameRunState.queued || g.state == GameRunState.running)
        .map((g) => runSecondsForGame(g, cfg) * ratio)
        .where((s) => s > 0)
        .toList();
    final now = nowSeconds();
    final rhythm = _activityRhythm();
    final slots = parallel.clamp(1, 32);
    final newGame = runSecondsFor(0, cfg) * ratio;
    if (todo.isEmpty && (inflow == null || inflow.count < 1)) {
      return EtaResult(seconds: 0, label: tr('Fertig'), subLabel: tr('0 offen'));
    }
    final work = todo.isEmpty ? 0.0 : _laneFinish(todo, slots);
    final totalWork = todo.fold<double>(0, (a, b) => a + b);
    final wall = calendarSeconds(work, now, rhythm, runningNow: running);
    final infl = _withInflow(work, totalWork, slots, newGame, inflow);
    final inflWall = (infl != null && infl > work + 60) ? calendarSeconds(infl, now, rhythm, runningNow: running) : null;
    final uptime = rhythmShare(rhythm);
    final sub = StringBuffer(tr('Exakt ({0} Spiele)', [todo.length]));
    if (rhythm != null) sub.write(' · ${_finishLabel(wall)}');
    if (inflWall != null) sub.write(' · ${tr('mit Free-Nachschub ≈ {0}', [formatDuration(inflWall)])}');
    final details = [
      tr('So entsteht die Spielzeit-Schätzung:'),
      tr('② {0} Spiele verteilt auf {1} parallele Plätze (exakte Simulation)', [todo.length, slots]),
      tr('⑤ Reine Laufzeit, wenn die App durchgehend liefe: {0}', [formatDuration(work)]),
      _commonDetails(wall, uptime, null, null, inflWall),
    ].join('\n');
    return EtaResult(
      seconds: wall,
      label: formatDuration(wall),
      subLabel: sub.toString(),
      details: details,
      workSeconds: work,
      uptime: uptime,
      inflowSeconds: inflWall,
    );
  }

  EtaResult estimateAchievements(List<PreviewGame> games, AppConfig cfg, int parallel,
      {bool running = false, FreeInflow? inflow}) {
    final open = games
        .where((g) => g.hasOpenAchievements && g.state != GameRunState.excluded && g.state != GameRunState.done)
        .toList();
    if (open.isEmpty && (inflow == null || inflow.count < 1)) {
      return EtaResult(seconds: 0, label: tr('Fertig'), subLabel: tr('0 offen'));
    }
    final (perGame, perAchBase) = achModel(cfg.achievementsDelaySeconds);
    final perAch = perAchBase + (cfg.achievementsNatural ? math.max(0.0, cfg.achievementsDelayMaxSeconds) / 2 : 0.0);
    final known = [for (final g in games) if (g.achTotal > g.achUnlocked) math.max(1, g.achTotal - g.achUnlocked)];
    final avgUnknown = known.isEmpty ? 12.0 : known.reduce((a, b) => a + b) / known.length;
    double gameSec(PreviewGame g) {
      final rem = g.achTotal > 0 ? math.max(1, g.achTotal - g.achUnlocked).toDouble() : avgUnknown;
      final capped = cfg.achievementsMax > 0 ? math.min(rem, cfg.achievementsMax.toDouble()) : rem;
      return math.max(4.0, perGame + capped * perAch);
    }

    final durations = open.map(gameSec).toList();
    final slots = parallel.clamp(1, 32);
    final work = durations.isEmpty ? 0.0 : _laneFinish(durations, slots);
    final totalWork = durations.fold<double>(0, (a, b) => a + b);
    final now = nowSeconds();
    final rhythm = _activityRhythm();
    final wall = calendarSeconds(work, now, rhythm, runningNow: running);
    final rel = math.max(0.05, 0.6 / math.sqrt(1.0 + achGamesDone));
    final low = calendarSeconds(work * (1 - rel / 2), now, rhythm, runningNow: running);
    final high = calendarSeconds(work * (1 + rel), now, rhythm, runningNow: running);
    double? inflWall;
    if (inflow != null) {
      final infl =
          _withInflow(work, totalWork, slots, perGame + inflow.avgAchievements * perAch, inflow, inflow.achShare);
      if (infl != null && infl > work + 60) inflWall = calendarSeconds(infl, now, rhythm, runningNow: running);
    }
    final precision = achGamesDone >= 8 ? tr('Kalibriert') : (achGamesDone >= 2 ? tr('Lernend') : tr('Schätzung'));
    final sub = StringBuffer(tr('{0} ({1} Spiele)', [precision, open.length]));
    if (rhythm != null) sub.write(' · ${_finishLabel(wall)}');
    if (inflWall != null) sub.write(' · ${tr('mit Free-Nachschub ≈ {0}', [formatDuration(inflWall)])}');
    final uptime = rhythmShare(rhythm);
    final details = [
      tr('So entsteht die Achievement-Schätzung:'),
      tr('① Gelernt pro Spiel: {0} s Start + {1} s pro Achievement',
          [perGame.toStringAsFixed(1), perAch.toStringAsFixed(2)]),
      tr('② {0} Spiele verteilt auf {1} parallele Plätze (exakte Simulation)', [open.length, slots]),
      tr('⑤ Reine Laufzeit, wenn die App durchgehend liefe: {0}', [formatDuration(work)]),
      _commonDetails(wall, uptime, low, high, inflWall),
    ].join('\n');
    return EtaResult(
      seconds: wall,
      label: '~${formatDuration(wall)}',
      subLabel: sub.toString(),
      details: details,
      workSeconds: work,
      lowSeconds: low,
      highSeconds: high,
      uptime: uptime,
      inflowSeconds: inflWall,
    );
  }

  static double _quantile(List<double> values, double q) {
    if (values.isEmpty) return 0;
    final v = [...values]..sort();
    final pos = (v.length - 1) * q;
    final lo = pos.floor();
    final hi = math.min(v.length - 1, lo + 1);
    return v[lo] + (v[hi] - v[lo]) * (pos - lo);
  }

  /// Multi-stage Free Packages ETA (same maths as Python's `estimate_free_eta`):
  /// 1 outcome mix (claims vs. quick skips, learned), 2 claim speed (Steam's limit as
  /// start, then measured, recent days weigh more, burst-guarded), 3 skip cost,
  /// 4 daily rhythm (wall clock), 5 range from the measured 6-hour blocks.
  EtaResult estimateFreePackages(int remainingWaiting,
      {AppConfig? cfg, bool running = false, bool useRhythm = true}) {
    if (remainingWaiting <= 0) {
      return EtaResult(seconds: 0, label: tr('Fertig'), subLabel: tr('0 offen'));
    }
    final c = cfg ?? const AppConfig();
    final now = nowSeconds();
    prune();
    const steamRate = steamFreeLimit * 60.0 / steamFreeWindowMinutes;
    final appCap = c.freeWindowLimit > 0
        ? math.min(appHourlyCap, c.freeWindowLimit * 60.0 / math.max(1, c.freeWindowMinutes))
        : appHourlyCap;
    var priorRate = math.min(appCap, steamRate) * 0.92;
    if (c.pipelinePlaytime) {
      priorRate = math.max(8.0, priorRate * 0.55);
    } else if (c.pipelineAchievements) {
      priorRate = math.max(10.0, priorRate * 0.78);
    }
    var wHours = 0.0, wCap = 0.0, wClaimed = 0.0, wProc = 0.0, rawHours = 0.0;
    final blocks = <int, List<double>>{};
    final activeByHour = <int, double>{};
    for (final b in freeBuckets) {
      final age = (now - b.hourTs) / 3600.0;
      final w = math.pow(0.5, math.max(0.0, age) / recencyHalfLifeH).toDouble();
      final h = b.activeSec / 3600.0;
      wHours += w * h;
      wCap += w * b.claimed / math.max(1.0, appCap);
      wClaimed += w * b.claimed;
      wProc += w * b.processed;
      rawHours += h;
      final blk = blocks.putIfAbsent(b.hourTs ~/ (6 * 3600), () => [0.0, 0.0]);
      blk[0] += h;
      blk[1] += b.claimed;
      if (b.activeSec > 0) activeByHour[b.hourTs] = b.activeSec;
    }
    wHours = math.max(wHours, wCap); // burst guard
    final claimRate = math.max(1.0, (3.0 * priorRate + wClaimed) / (3.0 + wHours));
    final skipShare = ((4 * 0.05 + math.max(0.0, wProc - wClaimed)) / (4 + wProc)).clamp(0.0, 0.95).toDouble();
    final claims = remainingWaiting * (1 - skipShare);
    final skips = remainingWaiting - claims;
    final skipSec = math.max(0.5, c.freeRequestDelay) + 1.0;
    final work = claims / claimRate * 3600.0 + skips * skipSec;
    final rhythm = useRhythm ? learnRhythm(activeByHour, now) : null;
    final wall = calendarSeconds(work, now, rhythm, runningNow: running);

    final blockRates = [for (final b in blocks.values) if (b[0] >= 2.0) b[1] / b[0]];
    double fast, slow;
    if (blockRates.length >= 4) {
      fast = math.max(_quantile(blockRates, 0.75), claimRate * 1.02);
      slow = math.max(1.0, math.min(_quantile(blockRates, 0.25), claimRate * 0.98));
    } else {
      final rel = 0.35 / math.sqrt(1.0 + rawHours / 6.0);
      fast = claimRate * (1 + rel);
      slow = math.max(1.0, claimRate * (1 - rel));
    }
    final low = calendarSeconds(claims / fast * 3600.0 + skips * skipSec, now, rhythm, runningNow: running);
    final high = calendarSeconds(claims / slow * 3600.0 + skips * skipSec, now, rhythm, runningNow: running);
    final precision = (rawHours >= 6 && wProc >= 50)
        ? tr('präzise')
        : ((rawHours >= 1 || wProc >= 25) ? tr('lernend') : tr('grob'));
    final uptime = rhythmShare(rhythm);
    final details = [
      tr('So entsteht die Schätzung (sie lernt beim Laufen dazu):'),
      tr('① Offene Pakete: {0}', [remainingWaiting]),
      tr('② Erwartetes Ergebnis: {0} Claims, {1} schnelle Übersprünge ({2} % Übersprünge, gelernt)',
          [claims.round(), skips.round(), (skipShare * 100).toStringAsFixed(1)]),
      tr('③ Tempo: Steam erlaubt ~{0}/Std.; gemessen {1}/Std. in {2} Std. Laufzeit',
          [steamRate.round(), claimRate.toStringAsFixed(1), rawHours.round()]),
      tr('④ Ein Übersprung kostet nur ~{0} s (Pause zwischen Anfragen)', [skipSec.toStringAsFixed(1)]),
      tr('⑤ Reine Laufzeit, wenn die App durchgehend liefe: {0}', [formatDuration(work)]),
      _commonDetails(wall, uptime, low, high, null),
    ].join('\n');
    return EtaResult(
      seconds: wall,
      label: '~${formatDuration(wall)}',
      subLabel: '${_finishLabel(wall)} · ${claimRate.toStringAsFixed(0)}/h ($precision)',
      details: details,
      workSeconds: work,
      lowSeconds: low,
      highSeconds: high,
      uptime: uptime,
      ratePerHour: claimRate,
      claims: claims,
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
