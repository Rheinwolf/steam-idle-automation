import 'reach.dart';

/// One measured round trip. [ms] null = no answer; [problem] = why the letter box did not help.
class PingShot {
  const PingShot(this.ms, [this.reach, this.problem = '']);
  final double? ms;
  final Reach? reach;
  final String problem;
}

/// The round trips since the PC was opened (v4.6.8), oldest first. Same rules as `PingLog.swift` of the iPhone app.
class PingLog {
  static const keep = 30;
  final List<PingShot> shots = [];

  /// How many of the last shots belong to the last press of the button.
  int run = 0;

  /// What the PC measured on the last press (PC → phone → PC, v4.7.2), `null` = nothing.
  double? down;

  void begin() {
    run = 0;
    down = null;
  }

  void add(PingShot s) {
    shots.add(s);
    if (shots.length > keep) shots.removeAt(0);
    run++;
  }

  /// What the last press gave: the average, `null` when the PC did not answer.
  double? get result => run == 0 || shots.last.ms == null ? null : _average(shots.skip(shots.length - run));

  Iterable<double> get _times => shots.map((s) => s.ms).whereType<double>();
  double? get best => _times.isEmpty ? null : _times.reduce((a, b) => a < b ? a : b);
  double? get slowest => _times.isEmpty ? null : _times.reduce((a, b) => a > b ? a : b);
  double? get mean => _average(shots);

  static double? _average(Iterable<PingShot> shots) {
    final v = [for (final s in shots) ?s.ms];
    return v.isEmpty ? null : v.reduce((a, b) => a + b) / v.length;
  }

  /// The remark under the result: text `ping_j1` (very quick) to `ping_j6` (very slow).
  static int remark(double ms) => 1 + const [30, 100, 250, 600, 1500].where((limit) => ms >= limit).length;
}
