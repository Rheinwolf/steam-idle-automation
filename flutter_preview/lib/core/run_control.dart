import 'dart:math' as math;

import '../models.dart';
import 'config_store.dart';
import 'eta.dart';
import 'l10n.dart';

/// What the playtime queue should do once it finds no more free work.
enum PlaytimeIdleDecision { keepRunning, standby, finished }

/// Pure, testable rules that drive the real run loops (playtime pump,
/// Free Packages pipeline, live library refresh). Kept free of Flutter so
/// they can be unit-tested without a widget tree.
class RunControl {
  RunControl._();

  /// Queued games that may start right now, in queue order, at most [room].
  static List<PreviewGame> nextPlaytimeGames(
    List<PreviewGame> games,
    int room,
    bool Function(int appid) isRunning,
  ) {
    if (room <= 0) return const [];
    return games
        .where((g) => g.state == GameRunState.queued && !isRunning(g.appid))
        .take(room)
        .toList();
  }

  /// Decides what happens when the playtime queue is empty.
  ///
  /// * Games still running → keep running (wait for them).
  /// * Nothing running and "wait for new games" on → standby.
  /// * Nothing running and the option off → the run is finished.
  static PlaytimeIdleDecision playtimeIdle({
    required int queuedLeft,
    required int activeWorkers,
    required bool watchForNewGames,
  }) {
    if (queuedLeft > 0 || activeWorkers > 0) return PlaytimeIdleDecision.keepRunning;
    return watchForNewGames ? PlaytimeIdleDecision.standby : PlaytimeIdleDecision.finished;
  }

  /// True when a game has nothing left to idle (target already reached) and
  /// starting it would only begin an accidental endless run.
  static bool alreadyAtTarget(PreviewGame g, AppConfig cfg) =>
      !EtaEngine.isEndlessPlaytime(cfg) && EtaEngine.runSecondsForGame(g, cfg) <= 0;

  /// Pause between two claim requests (setting "Pause zwischen Anfragen").
  /// Never faster than 0.5 s, like the Python app.
  static Duration requestDelay(double seconds) {
    final s = seconds.isFinite ? seconds : 1.5;
    return Duration(milliseconds: (math.max(0.5, s) * 1000).round());
  }

  /// Wait after Steam's ~50/hour limit or between two pipeline rounds
  /// (setting "Cooldown (Min.)"), clamped to 1 … 1440 minutes.
  static Duration cooldown(int minutes) => Duration(minutes: minutes.clamp(1, 1440));

  /// True when this claim round reached the batch size ("Batch-Größe").
  /// A batch size of 0 means "no batch limit, claim non-stop".
  static bool batchReached(int claimedThisBatch, int batchSize) =>
      batchSize > 0 && claimedThisBatch >= batchSize;

  /// Merges a freshly loaded library into the running list without touching
  /// the state of games that are running, done or excluded. New games are
  /// appended (queued, or done when listed in [doneIds]). Returns how many
  /// games were added.
  static int mergeLibrary(
    List<PreviewGame> current,
    List<PreviewGame> fresh, {
    Set<int> doneIds = const {},
    Set<int> achDoneIds = const {},
  }) {
    final byId = {for (final g in current) g.appid: g};
    var added = 0;
    for (final f in fresh) {
      final old = byId[f.appid];
      if (old == null) {
        if (doneIds.contains(f.appid)) f.state = GameRunState.done;
        if (achDoneIds.contains(f.appid)) f.achCheckedProtected = true;
        current.add(f);
        byId[f.appid] = f;
        added++;
        continue;
      }
      // Steam is the source of truth for playtime and achievements.
      if (f.playtimeMinutes > old.playtimeMinutes) old.playtimeMinutes = f.playtimeMinutes;
      if (f.achTotal >= 0) {
        old.achTotal = f.achTotal;
        old.achUnlocked = f.achUnlocked;
      }
    }
    return added;
  }

  /// Human readable duration, e.g. "3 T 4 Std." / "5 Std. 12 Min." / "42 Min.".
  static String formatDuration(double seconds) {
    if (seconds <= 0) return tr('0 Min.');
    final totalMin = (seconds / 60).ceil();
    final d = totalMin ~/ (60 * 24);
    final h = (totalMin % (60 * 24)) ~/ 60;
    final m = totalMin % 60;
    if (d > 0) return tr('{0} T {1} Std.', [d, h]);
    if (h > 0) return tr('{0} Std. {1} Min.', [h, m]);
    return tr('{0} Min.', [m]);
  }

  /// Live explanation under "Ziel-Spielzeit" / "Max. Std./Durchgang"
  /// (same four cases as the Python app).
  static String playtimeModeText(double targetHours, double maxHours) {
    String h(double v) => v == v.roundToDouble() ? v.toInt().toString() : v.toStringAsFixed(1);
    if (targetHours > 0 && maxHours > 0) {
      return tr('Läuft bis {0} Std. (+6 Min.), max. {1} Std. pro Durchgang.', [h(targetHours), h(maxHours)]);
    }
    if (targetHours > 0) {
      return tr('✔ Nur Ziel-Spielzeit aktiv: jedes Spiel läuft am Stück bis {0} Std. (+6 Min.).', [h(targetHours)]);
    }
    if (maxHours > 0) {
      return tr('Jedes Spiel läuft {0} Std. und wechselt dann zum nächsten.', [h(maxHours)]);
    }
    return tr('⚠ Beides auf 0 (aus): Endlos-Modus – laufende Spiele laufen unendlich bis Stop und wechseln nicht automatisch!');
  }

  /// Live pacing preview for the achievement settings.
  static String pacingPreview(int parallel, int maxPerGame, double delaySeconds) {
    String sec(double v) => v == v.roundToDouble() ? v.toInt().toString() : v.toStringAsFixed(1);
    final instant = delaySeconds <= 0;
    if (maxPerGame <= 0) {
      return instant
          ? tr('Vorschau: {0} gleichzeitig · alle offenen Erfolge pro Spiel sofort.', [parallel])
          : tr('Vorschau: {0} gleichzeitig · alle offenen Erfolge pro Spiel · 1 alle {1} Sek.', [parallel, sec(delaySeconds)]);
    }
    return instant
        ? tr('Vorschau: {0} gleichzeitig · stoppt nach {1} pro Spiel sofort.', [parallel, maxPerGame])
        : tr('Vorschau: {0} gleichzeitig · stoppt nach {1} pro Spiel · 1 alle {2} Sek.', [parallel, maxPerGame, sec(delaySeconds)]);
  }

  /// Which library mode is active for the entered API key.
  static String apiModeText(String apiKey) {
    final k = apiKey.trim();
    if (k.isEmpty) return tr('⚡ Nur lokaler Steam-Client (kein API-Key nötig)');
    if (k.length == 32) return tr('✔ Steam Web API + lokaler Cache (am genauesten – empfohlen)');
    return tr('⚠ API-Key muss 32 Zeichen haben (oder leer lassen für Lokal-Modus)');
  }

  static String get compareModesText =>
      tr('1. Mit Steam Web API-Key + lokalem Cache (empfohlen, wenn vorhanden)\n  + Höchste Genauigkeit: echte Cloud-Spielzeiten über alle PCs / Steam Deck direkt von Valve.\n  + Vollständiger Achievement-Stand (freigeschaltet / gesamt) für ALLE Spiele vorab in ~3 Sek.\n  + Bereits zu 100 % fertige Spiele werden automatisch übersprungen.\n  + Wird zusätzlich mit dem lokalen Steam-Cache kombiniert – kein Titel geht verloren.\n  − Kostenloser API-Key unter steamcommunity.com/dev/apikey nötig (kein eingeschränktes Konto).\n  − Steam-Datenschutz „Spieldetails“ muss auf Öffentlich stehen.\n\n2. Ohne API-Key – nur lokaler Steam-Client\n  + Keine Einrichtung: startet sofort ohne API-Key und ohne SteamID64.\n  + Funktioniert auch bei privatem Steam-Profil.\n  + Liest Account, Bibliothek, lokale Spielzeiten und gecachte Erfolge direkt aus dem Steam-Ordner.\n  + Spielzeit-Idlen und Achievements-Freischalten funktionieren identisch.\n  − Spielzeiten zeigen nur den Stand, den Steam auf diesem PC kennt.\n  − Achievement-Zahlen vorab nur für Spiele, die Steam schon zwischengespeichert hat; andere zeigen „?“.\n\nWichtig für BEIDE Modi:\n  • Der Steam-Client muss laufen und angemeldet sein.\n  • Dein Steam-Passwort oder Steam-Guard-Code wird NIEMALS benötigt.');
}
