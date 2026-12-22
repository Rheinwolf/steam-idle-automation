import 'dart:convert';
import 'dart:io';

import '../models.dart';
import 'debug_log.dart';
import 'safe_store.dart';

/// Refund protection: games that may still be refunded are not idled.
///
/// Steam refunds a game bought less than 14 days ago with less than 2 hours
/// played. Apps cannot read the purchase date, so both apps remember when they
/// first saw each game (`first_seen.json`, shared with the Python app). The
/// very first scan marks everything as old, so a fresh install blocks nothing.
/// Only bought games count (no free licenses or extra AppIDs). Same rules as
/// `refund_guard.py`.
class RefundGuard {
  static const fileName = 'first_seen.json';
  static final Map<int, double> _held = {};

  /// `appid -> first seen (unix seconds)`; `null` when the file does not exist yet.
  static Map<int, double>? decode(String? text) {
    if (text == null) return null;
    try {
      final raw = jsonDecode(text);
      final apps = raw is Map ? raw['apps'] : null;
      final out = <int, double>{};
      if (apps is Map) {
        apps.forEach((k, v) {
          final id = int.tryParse('$k');
          final ts = v is num ? v.toDouble() : double.tryParse('$v');
          if (id != null && ts != null) out[id] = ts;
        });
      }
      return out;
    } catch (_) {
      return <int, double>{};
    }
  }

  static String encode(Map<int, double> firstSeen) {
    final keys = firstSeen.keys.toList()..sort();
    return const JsonEncoder.withIndent(' ').convert({
      'version': 1,
      'apps': {for (final k in keys) '$k': firstSeen[k]},
    });
  }

  /// Adds games that are new since the last scan. Returns `(map, changed)`.
  static (Map<int, double>, bool) updateFirstSeen(Map<int, double>? existing, Iterable<int> appids, double now) {
    final firstRun = existing == null;
    final out = Map<int, double>.from(existing ?? const {});
    var changed = firstRun;
    for (final id in appids) {
      if (!out.containsKey(id)) {
        out[id] = firstRun ? 0.0 : now;
        changed = true;
      }
    }
    return (out, changed);
  }

  /// Unix time until which a game is held back, or `null`.
  static double? heldUntil(double firstSeenAt, double playtimeMinutes,
      {int days = 14, double hours = 2.0, required double now}) {
    if (firstSeenAt <= 0 || days <= 0 || hours <= 0) return null;
    final until = firstSeenAt + days * 86400.0;
    if (now >= until || playtimeMinutes >= hours * 60.0) return null;
    return until;
  }

  static Map<int, double> computeHeld(Iterable<PreviewGame> games, Map<int, double> firstSeen,
      {int days = 14, double hours = 2.0, required double now}) {
    final out = <int, double>{};
    for (final g in games) {
      if (g.isFree || g.isFamily) continue; // nothing bought, nothing to give back
      final u = heldUntil(firstSeen[g.appid] ?? 0.0, g.playtimeMinutes, days: days, hours: hours, now: now);
      if (u != null) out[g.appid] = u;
    }
    return out;
  }

  static void setHeld(Map<int, double> held) {
    _held
      ..clear()
      ..addAll(held);
  }

  static bool isHeld(int appid, {double? now}) {
    final u = _held[appid];
    if (u == null) return false;
    return (now ?? DateTime.now().millisecondsSinceEpoch / 1000.0) < u;
  }

  static int get heldCount => _held.length;

  /// Loads `first_seen.json`, adds new games, saves it and sets the held list.
  /// Returns the held games (empty when [enabled] is false).
  static Future<Map<int, double>> refresh(String dataDir, List<PreviewGame> games,
      {required bool enabled, int days = 14, double hours = 2.0}) async {
    final now = DateTime.now().millisecondsSinceEpoch / 1000.0;
    var firstSeen = <int, double>{};
    try {
      final f = File('$dataDir${Platform.pathSeparator}$fileName');
      final existing = decode(await f.exists() ? await f.readAsString() : null);
      final upd = updateFirstSeen(existing, games.map((g) => g.appid), now);
      firstSeen = upd.$1;
      if (upd.$2) {
        await SafeStore.atomicWriteJson(f.path, null, text: encode(firstSeen));
      }
    } catch (e) {
      DebugLogger.instance.warn('refund', 'first_seen.json not updated: ${e.runtimeType}');
    }
    final held = enabled ? computeHeld(games, firstSeen, days: days, hours: hours, now: now) : <int, double>{};
    setHeld(held);
    return held;
  }
}
