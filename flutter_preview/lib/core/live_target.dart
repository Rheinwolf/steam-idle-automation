/// Changing the Playtime target while a run is going (v3.5.1).
///
/// The settings that decide how long each game runs are compared before and
/// after a save. When they differ during a run the app asks first; after a yes
/// the running games whose run time changes are stopped – their time is
/// credited, they go back to the queue and restart at once with the new time
/// left (or count as done when they already reached the new target).
library;

import 'beat_times.dart';
import 'config_store.dart';
import 'l10n.dart';
import 'price_target.dart';

class LiveTarget {
  LiveTarget._();

  static final keys = [
    'target_mode', 'skip_above_hours', 'hours_per_game', 'price_goal', 'price_source', 'price_max_hours',
    'price_country', ...kBeatDefaults.keys.where((k) => !kBeatNoTarget.contains(k)),
  ];

  static Map<String, Object?> ofConfig(AppConfig c) => {
        'target_mode': PriceTarget.normalizeMode(c.targetMode),
        'skip_above_hours': c.skipAboveHours,
        'hours_per_game': c.hoursPerGame,
        'price_goal': c.priceGoal,
        'price_source': c.priceSource,
        'price_max_hours': c.priceMaxHours,
        'price_country': c.priceCountry,
        for (final e in c.beatOptions.entries)
          if (!kBeatNoTarget.contains(e.key)) e.key: e.value,
      };

  /// The target settings a save would write: [patch] values, the rest from [current].
  static Map<String, Object?> ofPatch(Map<String, dynamic> patch, AppConfig current) {
    final base = ofConfig(current);
    for (final k in keys) {
      if (patch.containsKey(k)) {
        final v = patch[k];
        base[k] = k == 'target_mode' ? PriceTarget.normalizeMode(v) : (v is int ? v.toDouble() : v);
      }
    }
    return base;
  }

  static bool same(Map<String, Object?> a, Map<String, Object?> b) {
    for (final k in keys) {
      final x = a[k], y = b[k];
      if (x is num && y is num) {
        if ((x - y).abs() > 1e-9) return false;
      } else if (x != y) {
        return false;
      }
    }
    return true;
  }

  /// Whether a running game has to restart to follow the new target.
  static bool needsRestart({required double oldSeconds, required double newSeconds, required bool noTarget}) {
    if (noTarget) return true;
    if ((oldSeconds <= 0) != (newSeconds <= 0)) return true; // endless <-> timed
    return (newSeconds - oldSeconds).abs() > 60;
  }

  static String _num(Object? v) {
    final d = (v as num?)?.toDouble() ?? 0;
    return d == d.roundToDouble() ? d.toStringAsFixed(0) : d.toString();
  }

  /// One line that says what a target setting means.
  static String summary(Map<String, Object?> s) {
    final mode = s['target_mode'];
    if (mode == PriceTarget.modeBeat) {
      final kind = beatT('beat_kind_${s['beat_kind']}').split(' (').first;
      return beatT('retarget_sum_beat', {'kind': kind, 'factor': _num(s['beat_factor'])});
    }
    final goal = ((s['price_goal'] as num?)?.toDouble() ?? 0).toStringAsFixed(2);
    final target = (s['skip_above_hours'] as num?)?.toDouble() ?? 0;
    final perPass = (s['hours_per_game'] as num?)?.toDouble() ?? 0;
    if (mode == PriceTarget.modePrice) return tr('bis {0} €/h (Preis pro Stunde)', [goal]);
    if (mode == PriceTarget.modeCombo) {
      final rest = target > 0 ? '${_num(target)} h' : tr('gar nicht (Ziel-Spielzeit 0)');
      return tr('kombiniert – Kaufspiele bis {0} €/h, Gratisspiele, Apps und Tools bis {1}', [goal, rest]);
    }
    if (target <= 0 && perPass <= 0) return tr('endlos – bis du Stopp drückst');
    if (target <= 0) return tr('{0} h pro Spiel', [_num(perPass)]);
    final limit = perPass > 0 ? '${_num(perPass)} h' : tr('ohne Grenze');
    return tr('feste Ziel-Spielzeit {0} h (pro Durchgang: {1})', [_num(target), limit]);
  }
}
