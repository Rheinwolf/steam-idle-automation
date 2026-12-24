import 'dart:math' as math;

import '../models.dart';
import 'config_store.dart';
import 'eta.dart';
import 'family.dart';
import 'playlists.dart' show RunConfig;
import 'l10n.dart';
import 'price_target.dart';
import 'licence.dart';
import 'refund_guard.dart';

/// What the playtime queue should do once it finds no more free work.
enum PlaytimeIdleDecision { keepRunning, standby, finished }

/// Pure, testable rules that drive the real run loops (playtime pump,
/// Free Packages pipeline, live library refresh). Kept free of Flutter so
/// they can be unit-tested without a widget tree.
class RunControl {
  RunControl._();

  /// Playtime orders, same codes as the Python app (`playtime_order`).
  static const playtimeOrders = ['least_left', 'most_left', 'name_asc', 'name_desc', 'random'];

  static String normalizePlaytimeOrder(String? raw) {
    final v = (raw ?? '').trim().toLowerCase();
    return playtimeOrders.contains(v) ? v : 'least_left';
  }

  /// Hours still missing to the target (`Ziel-Spielzeit`). Without a target
  /// (endless mode / only "max. per pass") this is the playtime itself, so
  /// "least left first" means "least played first" like in the Python app.
  static double playtimeLeftHours(PreviewGame g, AppConfig cfg) {
    final played = g.playtimeMinutes / 60.0;
    final target = PriceTarget.targetHoursFor(g.appid, cfg);
    if (target > 0) return math.max(0.0, target - played);
    return played;
  }

  /// Compares two games by the chosen playtime order.
  static int comparePlaytime(PreviewGame a, PreviewGame b, AppConfig cfg, String order, {int seed = 0}) {
    int byName() {
      final c = a.name.toLowerCase().compareTo(b.name.toLowerCase());
      return c != 0 ? c : a.appid.compareTo(b.appid);
    }

    if (cfg is RunConfig && cfg.ranks.isNotEmpty) {
      final c = (cfg.ranks[a.appid] ?? 1 << 20).compareTo(cfg.ranks[b.appid] ?? 1 << 20); // v4.5.1: as in the playlist
      if (c != 0) return c;
    }
    switch (normalizePlaytimeOrder(order)) {
      case 'name_asc':
        return byName();
      case 'name_desc':
        return -byName();
      case 'random':
        int h(int id) => ((id * 2654435761) ^ seed) & 0x7FFFFFFF;
        final c = h(a.appid).compareTo(h(b.appid));
        return c != 0 ? c : a.appid.compareTo(b.appid);
      case 'most_left':
        final c = playtimeLeftHours(b, cfg).compareTo(playtimeLeftHours(a, cfg));
        return c != 0 ? c : byName();
      default: // least_left
        final c = playtimeLeftHours(a, cfg).compareTo(playtimeLeftHours(b, cfg));
        return c != 0 ? c : byName();
    }
  }

  /// Table order for the Playtime view: running games first, then the waiting
  /// queue in start order, then everything else – each group in the chosen order.
  ///
  /// Running and queued games share ONE list in the chosen order, so the table
  /// reads top to bottom exactly in the order the games are started, and a
  /// running game climbs live as its hours grow (no separate block on top).
  static List<PreviewGame> sortPlaytimeView(List<PreviewGame> games, AppConfig cfg, String order, {int seed = 0}) {
    int bucket(PreviewGame g) => switch (g.state) {
          GameRunState.running || GameRunState.queued => g.isOpen ? 0 : 2,
          GameRunState.done => 1,
          _ => 2,
        };
    final list = List<PreviewGame>.from(games);
    list.sort((a, b) {
      final ba = bucket(a);
      final bb = bucket(b);
      if (ba != bb) return ba.compareTo(bb);
      return comparePlaytime(a, b, cfg, order, seed: seed);
    });
    return list;
  }

  /// Queued games that may start right now, at most [room]. With [cfg] the
  /// queue follows the chosen order (default: least time left to the target
  /// first); without it the list order is kept. [skip] stays queued, [first] goes in front (v4.0.9),
  /// at most [borrowed] games of the Steam family (v4.1.2, null = no limit).
  static List<PreviewGame> nextPlaytimeGames(
    List<PreviewGame> games,
    int room,
    bool Function(int appid) isRunning, {
    AppConfig? cfg,
    String order = 'least_left',
    int seed = 0,
    Set<int> skip = const {},
    Set<int> first = const {},
    int? borrowed,
  }) {
    if (room <= 0) return const [];
    final queued = games
        .where((g) =>
            g.state == GameRunState.queued &&
            g.ptHold.isEmpty &&
            !isRunning(g.appid) &&
            !skip.contains(g.appid) &&
            !RefundGuard.isHeld(g.appid) &&
            (cfg == null || !PriceTarget.lacksPrice(g.appid, cfg)))
        .toList();
    if (cfg != null) {
      queued.sort((a, b) => comparePlaytime(a, b, cfg, order, seed: seed));
    }
    final inOrder = first.isEmpty
        ? queued
        : [...queued.where((g) => first.contains(g.appid)), ...queued.where((g) => !first.contains(g.appid))];
    return Family.limit(inOrder, borrowed).take(room).toList();
  }

  /// Status tabs above the Achievements table (like the Free Packages tabs).
  static const achievementTabs = ['all', 'open', 'done', 'checked', 'skipped'];

  /// The Achievements tab a game belongs to: skipped (no achievements,
  /// excluded or held back by the family rules), done (100 %), checked (protected or no licence) or open.
  static String achievementTabOf(PreviewGame g) {
    if (g.state == GameRunState.excluded || g.achTotal == 0) return 'skipped';
    if (g.achTotal > 0 && g.achUnlocked >= g.achTotal) return 'done';
    if (g.achHold == Licence.noLicence) return 'checked'; // v4.1.8: Steam does not start it
    if (g.achHold.isNotEmpty) return 'skipped';
    if (g.achCheckedProtected) return 'checked';
    return 'open';
  }

  /// Number of games per Achievements tab ('all' counts every game).
  static Map<String, int> countAchievementTabs(Iterable<PreviewGame> games) {
    final counts = {for (final t in achievementTabs) t: 0};
    for (final g in games) {
      counts['all'] = counts['all']! + 1;
      final t = achievementTabOf(g);
      counts[t] = counts[t]! + 1;
    }
    return counts;
  }

  /// Whether a title counts as finished in Playtime mode. With a target playtime
  /// Steam's real hours decide (an old entry in done.json, e.g. from an earlier
  /// run or the other app, must not hide a game that is still below the
  /// target). Without a target the saved done list is used.
  static bool isPlaytimeDone(Set<int> doneIds, int appid, double playtimeMinutes, AppConfig cfg) {
    if (PriceTarget.perGame(cfg)) {
      final target = PriceTarget.targetHoursFor(appid, cfg);
      return target > 0 && playtimeMinutes >= target * 60.0;
    }
    if (cfg.skipAboveHours > 0) return playtimeMinutes >= cfg.skipAboveHours * 60.0;
    return doneIds.contains(appid);
  }

  /// Playtime a run has really added: the run started at [startMinutes] and
  /// lasted [elapsedSeconds]. Steam's own (possibly newer) number wins when it
  /// is higher, so nothing is counted twice. Used when a worker stops or fails
  /// early, so the next start only idles what is really still missing.
  static double creditedPlaytimeMinutes(double currentMinutes, double startMinutes, double elapsedSeconds) {
    final run = startMinutes + math.max(0.0, elapsedSeconds) / 60.0;
    return math.max(currentMinutes, run);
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
  /// appended (queued, or done when listed in [doneIds]); borrowed games that
  /// left the Steam family go. Returns how many
  /// games were added.
  static int mergeLibrary(
    List<PreviewGame> current,
    List<PreviewGame> fresh, {
    Set<int> doneIds = const {},
    Set<int> achDoneIds = const {},
    AppConfig? cfg,
  }) {
    final still = {for (final f in fresh) f.appid};
    current.removeWhere((g) => g.isFamily && g.state != GameRunState.running && !still.contains(g.appid));
    final byId = {for (final g in current) g.appid: g};
    var added = 0;
    for (final f in fresh) {
      final old = byId[f.appid];
      if (old == null) {
        final done = cfg != null
            ? isPlaytimeDone(doneIds, f.appid, f.playtimeMinutes.toDouble(), cfg)
            : doneIds.contains(f.appid);
        if (done && f.state != GameRunState.excluded) f.state = GameRunState.done;
        if (achDoneIds.contains(f.appid)) f.achCheckedProtected = true;
        current.add(f);
        byId[f.appid] = f;
        added++;
        continue;
      }
      old.isFamily = f.isFamily;
      old.isExtra = f.isExtra;
      old.onlyPlaylist = f.onlyPlaylist;
      // Steam is the source of truth for playtime and achievements.
      if (f.playtimeMinutes > old.playtimeMinutes) old.playtimeMinutes = f.playtimeMinutes;
      if (f.achTotal >= 0) {
        old.achTotal = f.achTotal;
        old.achUnlocked = achKnown(old, f.achUnlocked);
      }
      if (f.achProtected > 0) old.achProtected = f.achProtected;
    }
    return added;
  }

  /// Steam's number of unlocked achievements, but never less than a run here has already reached (v4.6.1).
  static int achKnown(PreviewGame g, int fromSteam) => fromSteam > g.achReached ? fromSteam : g.achReached;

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
  static String pacingPreview(int parallel, int maxPerGame, double delaySeconds,
      {double delayMaxSeconds = 0, bool natural = false}) {
    String sec(double v) => v == v.roundToDouble() ? v.toInt().toString() : v.toStringAsFixed(1);
    var text = _pacingBase(parallel, maxPerGame, delaySeconds, sec);
    if (delaySeconds > 0 && delayMaxSeconds > delaySeconds) {
      text += ' ${tr('Jede Pause ist zufällig zwischen {0} und {1} s lang.', [sec(delaySeconds), sec(delayMaxSeconds)])}';
    }
    if (natural) text += ' ${tr('Reihenfolge: häufigste Achievements zuerst.')}';
    return text;
  }

  static String _pacingBase(int parallel, int maxPerGame, double delaySeconds, String Function(double) sec) {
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
