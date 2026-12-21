import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'config_store.dart';
import 'l10n.dart';
import 'price_target.dart';
import 'safe_store.dart';
import 'unlock_pacing.dart';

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
    this.workLowSeconds,
    this.workHighSeconds,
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
  /// Free Packages: pure running time at the fast / slow end of the range (total ETA uses it).
  final double? workLowSeconds;
  final double? workHighSeconds;
}

/// Work one mode (Playtime or Achievements) still has to do (same as Python's `ModeLoad`).
class ModeLoad {
  ModeLoad({
    List<double>? running,
    List<double>? pending,
    this.slots = 1,
    this.perNew = 0.0,
    this.share = 1.0,
    this.endless = false,
  })  : running = running ?? <double>[],
        pending = pending ?? <double>[];

  /// Seconds left of each game running now.
  final List<double> running;
  /// Run time of each waiting game, queue order.
  final List<double> pending;
  final int slots;
  /// Seconds for one game Free Packages adds.
  final double perNew;
  /// Share of claimed packages that become a job here.
  final double share;
  /// Playtime without any limit: never finishes.
  final bool endless;

  int get games => running.length + pending.length;
}

/// What Free Packages still has to claim (pure running time, no daily rhythm).
class FreeLoad {
  const FreeLoad({required this.claims, required this.work, this.workLow, this.workHigh, this.ratePerHour = 0});
  final double claims;
  final double work;
  final double? workLow;
  final double? workHigh;
  final double ratePerHour;
}

/// Result of the side-by-side simulation: running-time seconds until each stage is done.
class TotalSim {
  const TotalSim(this.end, this.newAch, this.newPt);
  final Map<String, double> end;
  final double newAch;
  final double newPt;
}

/// Total ETA of all modes together.
class TotalEta {
  TotalEta({
    this.remainingSeconds = 0,
    this.workSeconds = 0,
    this.lowSeconds,
    this.highSeconds,
    this.uptime,
    this.done = false,
    this.endless = false,
    List<String>? modes,
    Map<String, double>? stageEnd,
    this.newAch = 0,
    this.newPt = 0,
    this.bottleneck,
    this.pool = 32,
    this.label = '–',
    this.subLabel = '',
    this.details = '',
  })  : modes = modes ?? <String>[],
        stageEnd = stageEnd ?? <String, double>{};
  final double remainingSeconds;
  final double workSeconds;
  final double? lowSeconds;
  final double? highSeconds;
  final double? uptime;
  final bool done;
  final bool endless;
  final List<String> modes;
  final Map<String, double> stageEnd;
  final double newAch;
  final double newPt;
  final String? bottleneck;
  final int pool;
  final String label;
  final String subLabel;
  final String details;
}

/// Tiny binary min-heap of running jobs ordered by (end time, start order) like Python's heapq.
class _JobHeap {
  final List<(double, int, int, bool)> _a = [];
  bool get isEmpty => _a.isEmpty;
  double get topTime => _a.first.$1;
  static bool _less((double, int, int, bool) x, (double, int, int, bool) y) =>
      x.$1 < y.$1 || (x.$1 == y.$1 && x.$2 < y.$2);
  void push((double, int, int, bool) v) {
    _a.add(v);
    var i = _a.length - 1;
    while (i > 0) {
      final p = (i - 1) >> 1;
      if (!_less(_a[i], _a[p])) break;
      final t = _a[i];
      _a[i] = _a[p];
      _a[p] = t;
      i = p;
    }
  }

  (double, int, int, bool) pop() {
    final top = _a.first;
    final last = _a.removeLast();
    if (_a.isNotEmpty) {
      _a[0] = last;
      var i = 0;
      while (true) {
        final l = 2 * i + 1, r = l + 1;
        var m = i;
        if (l < _a.length && _less(_a[l], _a[m])) m = l;
        if (r < _a.length && _less(_a[r], _a[m])) m = r;
        if (m == i) break;
        final t = _a[i];
        _a[i] = _a[m];
        _a[m] = t;
        i = m;
      }
    }
    return top;
  }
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

  /// v3.9.7: with an unlock pace the wanted pauses decide, not the measured ones.
  static double _pacedGameSeconds(double open, int total, double perGame, AppConfig cfg) => math.max(
      4.0, perGame + UnlockPacing.estimateSeconds(open.round(), total, cfg.paceOptions, cfg.achievementsMax));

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
      if (UnlockPacing.isActive(cfg.paceOptions)) return _pacedGameSeconds(rem, g.achTotal, perGame, cfg);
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
    final priorRate = math.min(appCap, steamRate) * 0.92;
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
      workLowSeconds: claims / fast * 3600.0 + skips * skipSec,
      workHighSeconds: claims / slow * 3600.0 + skips * skipSec,
    );
  }

  // -- total ETA: all three modes together (v3.5.0, same maths as Python's estimate_total_eta) --

  static const int totalPoolDefault = 32;
  static const int totalMaxArrivalEvents = 4000;
  static const int totalMaxJobs = 60000;

  static int _roundHalfUp(double x) => (x + 0.5).floor();

  /// Event simulation of every mode running side by side: Free Packages hands over its
  /// claims evenly over its running time; a claimed game with achievements is unlocked
  /// first and idled afterwards; Achievements and Playtime keep their own limits and
  /// share Steam's [pool] (Achievements grabs free places first).
  static TotalSim simulateTotal(FreeLoad? free, ModeLoad? ach, ModeLoad? pt,
      {int pool = totalPoolDefault, double? freeWork}) {
    pool = math.max(1, pool);
    final useAch = ach != null;
    final usePt = pt != null && !pt.endless;
    final claims = free != null ? _roundHalfUp(free.claims) : 0;
    final work = free != null ? (freeWork ?? free.work) : 0.0;
    final achSlots = useAch ? math.max(1, ach.slots) : 0;
    final ptSlots = usePt ? math.max(1, pt.slots) : 0;
    final achNew = useAch ? math.max(0.0, ach.perNew) : 0.0;
    final ptNew = usePt ? math.max(0.0, pt.perNew) : 0.0;
    final achShare = (useAch && achNew > 0) ? ach.share.clamp(0.0, 1.0).toDouble() : 0.0;
    final ptShare = (usePt && ptNew > 0) ? pt.share.clamp(0.0, 1.0).toDouble() : 0.0;

    final expectedJobs =
        claims * (achShare + ptShare) + (useAch ? ach.games : 0) + (usePt ? pt.games : 0);
    final batch = expectedJobs > totalMaxJobs ? math.max(1, (expectedJobs / totalMaxJobs).ceil()) : 1;

    var events = 0;
    var perEvent = 1.0;
    var interval = 0.0;
    if (claims > 0) {
      events = math.min(claims, totalMaxArrivalEvents);
      perEvent = claims / events;
      interval = math.max(0.0, work) / events;
    }

    const achId = 0, ptId = 1;
    final heap = _JobHeap();
    var seq = 0;
    final run = [0, 0];
    if (useAch) {
      for (final rem in ach.running) {
        heap.push((math.max(0.0, rem), seq++, achId, false));
        run[achId]++;
      }
    }
    if (usePt) {
      for (final rem in pt.running) {
        heap.push((math.max(0.0, rem), seq++, ptId, false));
        run[ptId]++;
      }
    }
    final qa = <(double, bool)>[for (final d in (useAch ? ach.pending : const <double>[])) (d, false)];
    var qaHead = 0;
    final qp = <double>[...(usePt ? pt.pending : const <double>[])];
    var qpHead = 0;
    double maxOf(List<double> xs) => xs.fold<double>(0.0, (a, b) => math.max(a, b));
    final end = <String, double>{
      'free': claims > 0 ? work : 0.0,
      'achievements': useAch ? maxOf(ach.running) : 0.0,
      'playtime': usePt ? maxOf(pt.running) : 0.0,
    };
    var accAch = 0.0, accPt = 0.0, newAch = 0.0, newPt = 0.0;

    void dispatch(double now) {
      while (qaHead < qa.length && run[achId] < achSlots && run[achId] + run[ptId] < pool) {
        final job = qa[qaHead++];
        heap.push((now + job.$1, seq++, achId, job.$2));
        run[achId]++;
      }
      while (qpHead < qp.length && run[ptId] < ptSlots && run[achId] + run[ptId] < pool) {
        heap.push((now + qp[qpHead++], seq++, ptId, false));
        run[ptId]++;
      }
    }

    var t = 0.0;
    var arrived = 0;
    var guard = 0;
    while (true) {
      dispatch(t);
      final nextEnd = heap.isEmpty ? double.infinity : heap.topTime;
      final nextArr = arrived < events ? (arrived + 1) * interval : double.infinity;
      if (nextEnd == double.infinity && nextArr == double.infinity) break;
      guard++;
      if (guard > 4 * (totalMaxJobs + totalMaxArrivalEvents) + 10000) break;
      if (nextArr <= nextEnd) {
        t = nextArr;
        arrived++;
        final nA = perEvent * achShare;
        final nP = perEvent * ptShare;
        accAch += nA;
        accPt += nP;
        newAch += nA;
        newPt += nP;
        int aJobs, pJobs;
        if (arrived >= events) {
          aJobs = _roundHalfUp(accAch / batch);
          pJobs = _roundHalfUp(accPt / batch);
        } else {
          aJobs = (accAch / batch).floor();
          pJobs = (accPt / batch).floor();
        }
        accAch -= aJobs * batch;
        accPt -= pJobs * batch;
        final chained = math.min(aJobs, pJobs);
        for (var i = 0; i < aJobs; i++) {
          qa.add((achNew * batch, i < chained));
        }
        for (var i = 0; i < pJobs - chained; i++) {
          qp.add(ptNew * batch);
        }
      } else {
        final job = heap.pop();
        t = job.$1;
        run[job.$3]--;
        final key = job.$3 == achId ? 'achievements' : 'playtime';
        end[key] = math.max(end[key]!, t);
        if (job.$4) qp.add(ptNew * batch);
      }
      // keep the queues from growing without bound in memory
      if (qaHead > 4096 && qaHead * 2 > qa.length) {
        qa.removeRange(0, qaHead);
        qaHead = 0;
      }
      if (qpHead > 4096 && qpHead * 2 > qp.length) {
        qp.removeRange(0, qpHead);
        qpHead = 0;
      }
    }
    return TotalSim(end, newAch, newPt);
  }

  /// Playtime's remaining work (all queued + running games, like [estimatePlaytime]).
  ModeLoad playtimeLoad(List<PreviewGame> games, AppConfig cfg, int parallel) {
    final ratio = playtimeOverheadRatio();
    final pending = games
        .where((g) => g.state == GameRunState.queued || g.state == GameRunState.running)
        .map((g) => runSecondsForGame(g, cfg) * ratio)
        .where((s) => s > 0)
        .toList();
    return ModeLoad(
      pending: pending,
      slots: parallel.clamp(1, 32),
      perNew: runSecondsFor(0, cfg) * ratio,
      endless: isEndlessPlaytime(cfg),
    );
  }

  /// Achievements' remaining work (open games, like [estimateAchievements]).
  ModeLoad achievementsLoad(List<PreviewGame> games, AppConfig cfg, int parallel, {FreeInflow? inflow}) {
    final open = games
        .where((g) => g.hasOpenAchievements && g.state != GameRunState.excluded && g.state != GameRunState.done)
        .toList();
    final (perGame, perAchBase) = achModel(cfg.achievementsDelaySeconds);
    final perAch = perAchBase + (cfg.achievementsNatural ? math.max(0.0, cfg.achievementsDelayMaxSeconds) / 2 : 0.0);
    final known = [for (final g in games) if (g.achTotal > g.achUnlocked) math.max(1, g.achTotal - g.achUnlocked)];
    final avgUnknown = known.isEmpty ? 12.0 : known.reduce((a, b) => a + b) / known.length;
    double secFor(double rem, [int total = 0]) {
      if (UnlockPacing.isActive(cfg.paceOptions)) return _pacedGameSeconds(rem, total, perGame, cfg);
      final capped = cfg.achievementsMax > 0 ? math.min(rem, cfg.achievementsMax.toDouble()) : rem;
      return math.max(4.0, perGame + capped * perAch);
    }

    final pending = [
      for (final g in open)
        secFor(g.achTotal > 0 ? math.max(1, g.achTotal - g.achUnlocked).toDouble() : avgUnknown, g.achTotal)
    ];
    final avgNew = inflow?.avgAchievements ?? avgUnknown;
    return ModeLoad(
      pending: pending,
      slots: parallel.clamp(1, 32),
      perNew: secFor(math.max(1, avgNew.round()).toDouble()),
      share: inflow?.achShare ?? 1.0,
    );
  }

  /// Free Packages card estimate -> input of the total ETA (null when nothing is left).
  static FreeLoad? freeLoadOf(EtaResult? est) {
    if (est == null || est.claims < 0.5 || (est.workSeconds ?? 0) <= 0) return null;
    return FreeLoad(
      claims: est.claims,
      work: est.workSeconds!,
      workLow: est.workLowSeconds,
      workHigh: est.workHighSeconds,
      ratePerHour: est.ratePerHour ?? 0,
    );
  }

  static String totalModeName(String m) => switch (m) {
        'free' => 'Free Packages',
        'achievements' => 'Achievements',
        _ => 'Playtime',
      };

  /// One finish time for Free Packages + Achievements + Playtime running side by side:
  /// not the sum of the three cards but the moment the slowest stage (the bottleneck)
  /// is done, turned into wall-clock time with the learned daily rhythm.
  TotalEta estimateTotal(FreeLoad? free, ModeLoad? ach, ModeLoad? pt,
      {int pool = totalPoolDefault, bool running = false, bool preview = false}) {
    if (free != null && free.claims < 0.5) free = null;
    final modes = <String>[
      if (free != null) 'free',
      if (ach != null) 'achievements',
      if (pt != null) 'playtime',
    ];
    pool = math.max(1, pool);
    if (modes.isEmpty) {
      return TotalEta(done: true, pool: pool, label: '–', subLabel: tr('Modus starten oder Free-Packages-Schritte anhaken'));
    }
    final endless = pt != null && pt.endless;
    final sim = simulateTotal(free, ach, pt, pool: pool);
    final stageEnd = <String, double>{
      for (final k in modes)
        if (!(k == 'playtime' && endless)) k: sim.end[k]!,
    };
    final work = stageEnd.values.fold<double>(0.0, math.max);
    String? bottleneck;
    for (final e in stageEnd.entries) {
      if (bottleneck == null || e.value > stageEnd[bottleneck]!) bottleneck = e.key;
    }
    final now = nowSeconds();
    final rhythm = _activityRhythm();
    final uptime = rhythmShare(rhythm);
    final wall = calendarSeconds(work, now, rhythm, runningNow: running);
    double? low, high;
    if (free != null && free.workLow != null && free.workHigh != null) {
      final lo = simulateTotal(free, ach, pt, pool: pool, freeWork: free.workLow);
      final hi = simulateTotal(free, ach, pt, pool: pool, freeWork: free.workHigh);
      low = calendarSeconds(stageEnd.keys.map((k) => lo.end[k]!).fold<double>(0.0, math.max), now, rhythm,
          runningNow: running);
      high = calendarSeconds(stageEnd.keys.map((k) => hi.end[k]!).fold<double>(0.0, math.max), now, rhythm,
          runningNow: running);
    }
    final done = work <= 0 && !endless;

    final lines = <String>[
      tr('So entsteht die Gesamt-Restzeit (alle Modi gleichzeitig, nicht addiert):'),
      preview
          ? tr('Gezählt: {0} (noch läuft nichts – Vorschau der angehakten Free-Packages-Schritte)',
              [modes.map(totalModeName).join(', ')])
          : tr('Gezählt: {0} (läuft gerade oder ist nächster Schritt der laufenden Pipeline)',
              [modes.map(totalModeName).join(', ')]),
    ];
    if (free != null && stageEnd.containsKey('free')) {
      lines.add(tr('① Free Packages: noch {0} Claims mit ~{1}/Std. → alles geholt nach {2}',
          [free.claims.round(), free.ratePerHour.toStringAsFixed(1), formatDuration(stageEnd['free']!)]));
    }
    if (ach != null && stageEnd.containsKey('achievements')) {
      lines.add(tr('② Achievements: {0} Spiele + {1} aus Free Packages auf {2} Plätzen → fertig nach {3}',
          [ach.games, sim.newAch.round(), ach.slots, formatDuration(stageEnd['achievements']!)]));
    }
    if (pt != null) {
      if (endless) {
        lines.add(tr('③ Playtime: Endlos-Modus (beide Grenzen aus) – wird von allein nie fertig'));
      } else if (stageEnd.containsKey('playtime')) {
        lines.add(tr('③ Playtime: {0} Spiele + {1} aus Free Packages (je {2} Std.) auf {3} Plätzen → fertig nach {4}', [
          pt.games,
          sim.newPt.round(),
          (pt.perNew / 3600.0).toStringAsFixed(1),
          pt.slots,
          formatDuration(stageEnd['playtime']!)
        ]));
      }
    }
    if (ach != null && pt != null) {
      lines.add(tr(
          '④ Steam lässt max. {0} Spiele gleichzeitig laufen: Achievements und Playtime teilen sich diese Plätze; ein geholtes Spiel wird erst freigeschaltet, dann geidlet',
          [pool]));
    }
    if (bottleneck != null && stageEnd.length > 1) {
      lines.add(tr('⑤ Engpass: {0} wird zuletzt fertig – nur das bestimmt die Gesamtzeit', [totalModeName(bottleneck)]));
    }
    if (!done && !endless) {
      lines.add(tr('⑥ Reine Laufzeit, wenn der PC durchgehend liefe: {0}', [formatDuration(work)]));
      lines.add(uptime != null
          ? tr('⑦ Dein Tagesrhythmus: irgendein Modus läuft ~{0} % der Zeit → fertig in etwa {1}',
              [(uptime * 100).round(), formatDuration(wall)])
          : tr('⑦ Tagesrhythmus: noch zu wenig Verlauf (braucht einen Tag), Annahme: durchgehend'));
      if (low != null && high != null && high - low > math.max(60.0, 0.01 * wall)) {
        lines.add(tr('⑧ Realistische Spanne (Tempo von Free Packages): {0} bis {1}',
            [formatDuration(low), formatDuration(high)]));
      }
    }

    String label, sub;
    if (endless) {
      label = tr('∞ (Endlos)');
      sub = tr('Playtime ist endlos · alles andere ≈ {0}', [formatDuration(work)]);
    } else if (done) {
      label = tr('Fertig');
      sub = '';
    } else {
      final exact = free == null && ach == null && rhythm == null;
      label = '${exact ? '' : '~'}${formatDuration(wall)}';
      sub = tr('{0} · Engpass: {1}', [_finishLabel(wall), totalModeName(bottleneck ?? modes.last)]);
    }
    return TotalEta(
      remainingSeconds: wall,
      workSeconds: work,
      lowSeconds: low,
      highSeconds: high,
      uptime: uptime,
      done: done,
      endless: endless,
      modes: modes,
      stageEnd: stageEnd,
      newAch: sim.newAch,
      newPt: sim.newPt,
      bottleneck: bottleneck,
      pool: pool,
      label: label,
      subLabel: sub,
      details: lines.join('\n'),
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
