/// Steam's free-license limit as a rolling window (same logic as the Python app's
/// ClaimedHistory.window_*): the app counts its own activations (stored as Unix seconds in
/// `claimed_free.json` › `activations`, shared with the Python app) and pauses by itself
/// before Steam starts refusing.
class ClaimWindow {
  ClaimWindow._();

  static double nowSeconds() => DateTime.now().millisecondsSinceEpoch / 1000.0;

  /// Keeps one day (or the window, if longer) of history, sorted.
  static List<double> prune(List<double> activations, {double windowMinutes = 1440, double? now}) {
    final n = now ?? nowSeconds();
    final keep = (windowMinutes > 1440 ? windowMinutes : 1440) * 60.0;
    final out = activations.where((t) => t >= n - keep).toList()..sort();
    return out;
  }

  /// Activations inside the last [windowMinutes].
  static int count(List<double> activations, double windowMinutes, {double? now}) {
    final cutoff = (now ?? nowSeconds()) - windowMinutes * 60.0;
    return activations.where((t) => t > cutoff).length;
  }

  /// Unix seconds when the window has room again (= [now] if there is room already).
  static double resumeAt(List<double> activations, int limit, double windowMinutes, {double? now}) {
    final n = now ?? nowSeconds();
    if (limit <= 0) return n;
    final cutoff = n - windowMinutes * 60.0;
    final inside = activations.where((t) => t > cutoff).toList()..sort();
    if (inside.length < limit) return n;
    final freeing = inside[inside.length - limit];
    return freeing + windowMinutes * 60.0;
  }

  /// Steam said "rate limited" although we counted fewer: treat the window as full now.
  static List<double> fill(List<double> activations, int limit, double windowMinutes, {double? now}) {
    final n = now ?? nowSeconds();
    final missing = limit - count(activations, windowMinutes, now: n);
    final out = List<double>.from(activations);
    for (var i = 0; i < missing; i++) {
      out.add(n);
    }
    out.sort();
    return out;
  }

  static List<double> parse(Object? raw) {
    if (raw is! List) return <double>[];
    return raw
        .map((e) => e is num ? e.toDouble() : double.tryParse(e.toString()))
        .whereType<double>()
        .toList()
      ..sort();
  }
}
