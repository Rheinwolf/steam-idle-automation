import 'dart:convert';
import 'dart:io';

import 'cache_store.dart';

/// Which games count towards the achievement numbers on the Steam profile (v3.5.2).
/// Same logic, same cache file as `profile_features.py` in the Python app.
///
/// The app adds up every achievement of every game. The Steam profile leaves out games
/// whose store page says "Steam is learning about this game" (formerly "Profile Features
/// Limited"); Steam's tooltip: "does not contribute to global Achievement or game
/// collector counts". Steam has no API field for it, so, cheapest first:
///
/// 1. `IStoreBrowseService/GetItems`: not on the store -> unknown,
/// 2. every other store page is read (one every 2 seconds).
///
/// v3.5.6: the v3.5.2 shortcuts (>100 achievements or trading cards -> counts) were wrong:
/// "18+" has 5,000 achievements and "Deuterium Wars" has cards, both are limited.
///
/// Cached in `profile_features_cache.json`: counts 60 days, limited 7, unknown 14.

/// German explanation shown behind "Warum zwei Zahlen?" (English in l10n_en.dart).
const String kAchCountExplainDe =
    'Keine der beiden Zahlen ist falsch – sie zählen verschiedene Dinge.\n\nGANZE BIBLIOTHEK\nDie App fragt Steam bei jedem Spiel, das du besitzt: Wie viele Achievements gibt es, wie viele hast du? Das wird alles addiert. Jedes Achievement zählt, aus jedem Spiel.\n\nWIE DAS STEAM-PROFIL\nDein Profil (Achievement-Vitrine, Achievement-Sammler, abgeschlossene Spiele) ist strenger. Spiele, auf deren Store-Seite „Steam is learning about this game“ steht (früher „Profile Features Limited“), werden weggelassen. Steams eigener Hinweis dazu: „does not contribute to global Achievement or game collector counts“ – zählt nicht zu den Achievement- und Sammler-Zahlen. Steam hebt die Sperre automatisch auf, sobald ein Spiel genug Verkäufe und echte Spieler hat. Billigspiele mit vielen Achievements fallen deshalb oft raus.\n\nSO FINDET DIE APP ES HERAUS\nDie App liest die Store-Seite jedes Spiels, eine Seite alle 2 Sekunden, damit Steam nicht blockt. Abkürzungen gibt es nicht: Ältere Spiele behalten ihre tausenden Achievements und ihre Sammelkarten und können trotzdem gesperrt sein („18+“ hat 5.000 Achievements, „Deuterium Wars“ hat Karten – beide zählen nicht).\nDie Antworten stehen in profile_features_cache.json: „zählt“ 60 Tage, „zählt nicht“ 7 Tage, „keine Store-Seite“ 14 Tage. Unter Einstellungen siehst du, wie weit die Prüfung ist, und kannst sie neu starten.\n\nWARUM ES TROTZDEM LEICHT ABWEICHEN KANN\n• Spiele ohne Store-Seite (entfernt, in Deutschland gesperrt) lassen sich nicht prüfen. Die App zählt sie mit.\n• Steam speichert die Profil-Zahl und aktualisiert sie verzögert. Ein neues Achievement löst oft eine Neuzählung aus.\n• Steam zählt alle Spiele deines Kontos, auch die, die die App überspringt (Ausschlussliste, Filter). Diese Zahl tut das auch.\n\nFun Fact: Valve hat die Sperre 2019 eingeführt – wegen Spielen, die nur gebaut wurden, um tausende Achievements zu verteilen.';

/// v3.5.6: what the check does, shown under the switches in the settings (English in l10n_en.dart).
const String kPfScanHintDe =
    'Was diese Prüfung macht: Steam hat keine Liste der Spiele, die es fürs Profil nicht mitzählt. Deshalb fragt die App den Steam-Store Spiel für Spiel – höflich langsam, eine Store-Seite alle 2 Sekunden, damit Steam sie nicht blockt. Darum ist die Profil-Zahl am Anfang eine Schätzung und wird mit jedem geprüften Spiel genauer, wie eine Hochrechnung am Wahlabend, aus der das Endergebnis wird. Die Antworten merkt sich die App in profile_features_cache.json („zählt“ 60 Tage, „zählt nicht“ 7 Tage, „keine Store-Seite“ 14 Tage). Beim nächsten Start ist die Zahl deshalb sofort genau, geprüft werden nur neue oder abgelaufene Spiele. „Prüfung neu starten“ löscht diese Datei komplett und prüft alle Spiele noch einmal – sinnvoll, wenn die Zahl komisch aussieht, die Prüfung mit Fehlern abgebrochen ist oder Steam viele Spiele geändert hat.';

/// v3.5.6: question before "start over" (English in l10n_en.dart).
const String kPfRestartConfirmDe =
    'Damit wird profile_features_cache.json komplett gelöscht – alle gemerkten Antworten sind weg.\n\nDanach prüft die App alle Spiele mit Achievements neu, eine Store-Seite alle 2 Sekunden. Bei einer großen Bibliothek kann das eine Stunde oder länger dauern. Bis dahin ist die Zahl „Steam-Profil“ wieder eine Schätzung.\n\nNeu starten?';

const kPfFull = 'full';
const kPfLimited = 'limited';
const kPfUnknown = 'unknown';

const Map<String, int> kPfTtlSeconds = {
  kPfFull: 60 * 24 * 3600,
  kPfLimited: 7 * 24 * 3600,
  kPfUnknown: 14 * 24 * 3600,
};
/// v3.5.6: "counts" answers of version 1 may come from the wrong shortcuts
/// (>100 achievements, trading cards) and are forgotten once.
const int kPfCacheVersion = 2;
const Duration kPfPageDelay = Duration(seconds: 2);
const Duration kPfThrottlePause = Duration(seconds: 60);
const String kPfCacheFile = 'profile_features_cache.json';

const _limitedMarkers = ['ico_learning_about_game', 'learning about this game', 'profile features limited'];
const _pageMarkers = ['category_block', 'game_area_purchase', 'apphub_appname'];

int _nowSec() => DateTime.now().millisecondsSinceEpoch ~/ 1000;

class _PfEntry {
  _PfEntry(this.status, this.checkedAt);
  final String status;
  final int checkedAt;
}

class ProfileFeaturesCache {
  ProfileFeaturesCache(this.path);
  String? path;
  final Map<int, _PfEntry> _items = {};
  bool _dirty = false;
  final Set<int> _changed = {}; // v4.1.0: only these are written once the rest is stored
  bool _stored = false;
  /// v3.7.4: the user's refresh rule (seconds); null = each answer's own age limit.
  double? maxAge;

  /// [load] without stopping the window (v4.1.0): it can hold every game on Steam.
  static Future<ProfileFeaturesCache> loadInBackground(String? path) => CacheStore.inBackground(() => load(path));

  static ProfileFeaturesCache load(String? path) {
    final c = ProfileFeaturesCache(path);
    if (path == null) return c;
    try {
      final raw = CacheStore.load(path); // v3.7.4: steam_cache.db
      if (raw != null) {
        final apps = raw['apps'] is Map ? raw['apps'] as Map : const {};
        final version = raw['version'] is num ? (raw['version'] as num).toInt() : 1;
        apps.forEach((k, v) {
          final id = int.tryParse('$k');
          if (id == null || v is! Map) return;
          final status = '${v['status'] ?? ''}';
          if (!kPfTtlSeconds.containsKey(status)) return;
          if (version < kPfCacheVersion && status == kPfFull) {
            c._dirty = true; // maybe guessed from >100 achievements or cards: ask again
            return;
          }
          final at = v['checked_at'] is num ? (v['checked_at'] as num).toInt() : 0;
          c._items[id] = _PfEntry(status, at);
        });
        c._stored = !c._dirty; // dropped answers: write the whole document once
      }
    } catch (_) {}
    return c;
  }

  String? peek(int appid) => _items[appid]?.status;

  bool isFresh(int appid, {int? now}) {
    final e = _items[appid];
    if (e == null) return false;
    final ttl = maxAge ?? (kPfTtlSeconds[e.status] ?? 0).toDouble();
    return (now ?? _nowSec()) - e.checkedAt <= ttl;
  }

  /// v3.7.4 "Refresh": every answer is asked again, but stays known until the new one arrives.
  int expireAll() {
    for (final k in _items.keys.toList()) {
      _items[k] = _PfEntry(_items[k]!.status, 0);
    }
    _dirty = _items.isNotEmpty;
    _changed.addAll(_items.keys);
    return _items.length;
  }

  void put(int appid, String status, {int? now}) {
    _items[appid] = _PfEntry(status, now ?? _nowSec());
    _changed.add(appid);
    _dirty = true;
  }

  Map<int, String> statuses() => {for (final e in _items.entries) e.key: e.value.status};

  /// Never write this object to disk again (v3.5.6: a scan still running after "start over").
  void detach() {
    path = null;
    _dirty = false;
    _changed.clear();
  }

  void save() {
    final p = path;
    if (!_dirty || p == null) return;
    try {
      Map<String, Object?> rows(Iterable<int> ids) =>
          {for (final k in ids) '$k': {'status': _items[k]!.status, 'checked_at': _items[k]!.checkedAt}};
      if (!_stored || !CacheStore.saveEntries(p, 'apps', rows(_changed), top: {'version': kPfCacheVersion})) {
        CacheStore.save(p, {'version': kPfCacheVersion, 'apps': rows(_items.keys.toList()..sort())});
        _stored = true;
      }
      _changed.clear();
      _dirty = false;
    } catch (_) {
      // cache only
    }
  }
}


String? pfStatusFromStoreItem(Map? item) {
  if (item == null || item.isEmpty) return kPfUnknown;
  final success = item['success'] is num ? (item['success'] as num).toInt() : 0;
  if (success != 1 || item['visible'] == false) return kPfUnknown;
  return null; // trading cards do NOT mean "counts" (v3.5.6)
}

String pfParseStorePage(String html, {String finalUrl = '', int appid = 0}) {
  final text = html.toLowerCase();
  if (_limitedMarkers.any(text.contains)) return kPfLimited;
  if (appid != 0 && finalUrl.isNotEmpty && !finalUrl.contains('/app/$appid')) return kPfUnknown;
  if (_pageMarkers.any(text.contains)) return kPfFull;
  return kPfUnknown;
}

class PfThrottled implements Exception {}

/// `GetItems` for up to 100 apps; `null` on network errors.
Future<Map<int, Map>?> pfFetchStoreItems(List<int> appids) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final payload = jsonEncode({
      'ids': [for (final a in appids) {'appid': a}],
      'context': {'language': 'english', 'country_code': 'US'},
      'data_request': {'include_basic_info': false},
    });
    final req = await client.getUrl(
        Uri.https('api.steampowered.com', '/IStoreBrowseService/GetItems/v1/', {'input_json': payload}));
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 SteamIdleAutomation');
    final resp = await req.close().timeout(const Duration(seconds: 30));
    final body = await resp.transform(utf8.decoder).join();
    if (resp.statusCode != 200) return null;
    final data = jsonDecode(body);
    final items = data is Map && data['response'] is Map ? (data['response'] as Map)['store_items'] : null;
    final out = <int, Map>{};
    if (items is List) {
      for (final it in items) {
        if (it is! Map) continue;
        final id = it['id'] ?? it['appid'];
        if (id is num) out[id.toInt()] = it;
      }
    }
    return out;
  } catch (_) {
    return null;
  } finally {
    client.close(force: true);
  }
}

/// One store page; `null` on network errors, throws [PfThrottled] on 403/429.
Future<String?> pfFetchStorePageStatus(int appid) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final req = await client.getUrl(Uri.https('store.steampowered.com', '/app/$appid/', {'l': 'english'}));
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 SteamIdleAutomation');
    req.headers.set(HttpHeaders.cookieHeader,
        'birthtime=0; lastagecheckage=1-0-1990; wants_mature_content=1; Steam_Language=english');
    final resp = await req.close().timeout(const Duration(seconds: 25));
    if (resp.statusCode == 403 || resp.statusCode == 429) throw PfThrottled();
    if (resp.statusCode == 404) return kPfUnknown;
    final body = await resp.transform(utf8.decoder).join();
    if (resp.statusCode != 200) return null;
    final finalUrl = resp.redirects.isNotEmpty ? resp.redirects.last.location.toString() : '/app/$appid/';
    return pfParseStorePage(body, finalUrl: finalUrl, appid: appid);
  } on PfThrottled {
    rethrow;
  } catch (_) {
    return null;
  } finally {
    client.close(force: true);
  }
}

class PfScanProgress {
  PfScanProgress({this.checked = 0, this.total = 0, this.running = false});
  int checked;
  int total;
  bool running;
}

/// Apps still to ask, and how many need a status at all. Free answers go to the cache here.
(List<int>, int) pfPlan(Map<int, int?> totals, ProfileFeaturesCache cache, {int? now}) {
  final stamp = now ?? _nowSec();
  final todo = <int>[];
  var needed = 0;
  totals.forEach((appid, total) {
    if (total == null || total <= 0) return;
    needed++;
    if (cache.isFresh(appid, now: stamp)) return;
    todo.add(appid);
  });
  return (todo, needed);
}

Future<PfScanProgress> pfScan(
  Map<int, int?> totals,
  ProfileFeaturesCache cache, {
  Future<Map<int, Map>?> Function(List<int>) fetchItems = pfFetchStoreItems,
  Future<String?> Function(int) fetchPage = pfFetchStorePageStatus,
  void Function(PfScanProgress)? onProgress,
  bool Function()? shouldStop,
  Future<void> Function(Duration)? sleep,
  Duration pageDelay = kPfPageDelay,
}) async {
  final stop = shouldStop ?? () => false;
  final wait = sleep ?? (d) => Future<void>.delayed(d);
  final (todo, needed) = pfPlan(totals, cache);
  final prog = PfScanProgress(checked: needed - todo.length, total: needed, running: todo.isNotEmpty);
  cache.save();
  onProgress?.call(prog);
  final pages = <int>[];
  for (var i = 0; i < todo.length; i += 100) {
    if (stop()) break;
    final chunk = todo.sublist(i, i + 100 > todo.length ? todo.length : i + 100);
    final items = await fetchItems(chunk);
    for (final appid in chunk) {
      final status = items == null ? null : pfStatusFromStoreItem(items[appid]);
      if (status != null) {
        cache.put(appid, status);
        prog.checked++;
      } else {
        pages.add(appid);
      }
    }
    cache.save();
    onProgress?.call(prog);
  }
  final saveEvery = pages.length < 2000 ? 10 : 50; // v3.6.2: whole catalog -> big file, write less often
  for (final appid in pages) {
    if (stop()) break;
    String? status;
    while (true) {
      try {
        status = await fetchPage(appid);
        break;
      } on PfThrottled {
        await wait(kPfThrottlePause);
        if (stop()) break;
      }
    }
    if (status != null) {
      cache.put(appid, status);
      prog.checked++;
      if (prog.checked % saveEvery == 0) cache.save();
    }
    onProgress?.call(prog);
    await wait(pageDelay);
  }
  prog.running = false;
  cache.save();
  onProgress?.call(prog);
  return prog;
}

/// v3.5.6 "start over": deletes the cache file and every side file SafeStore may leave
/// (`.bak`, `.corrupt`, `.lock`, `.tmp`). Returns how many files were removed.
int pfDeleteCache(String path) {
  var removed = 0;
  try {
    if (CacheStore.delete(path)) removed++; // v3.7.4: the cache lives in steam_cache.db
  } catch (_) {}
  final file = File(path);
  final targets = <File>[file];
  try {
    final dir = file.parent;
    final name = file.uri.pathSegments.isNotEmpty ? file.uri.pathSegments.last : path;
    if (dir.existsSync()) {
      for (final e in dir.listSync(followLinks: false)) {
        if (e is File && e.uri.pathSegments.last.startsWith('$name.')) targets.add(e);
      }
    }
  } catch (_) {}
  for (final t in targets) {
    try {
      if (t.existsSync()) {
        t.deleteSync();
        removed++;
      }
    } catch (_) {
      try {
        t.writeAsStringSync('{"apps": {}}');
      } catch (_) {}
    }
  }
  return removed;
}

/// How far the check is, for the settings (v3.5.6).
class PfSummary {
  int full = 0;
  int limited = 0;
  int unknown = 0;
  int open = 0;
  int get checked => full + limited + unknown;
  int get total => checked + open;
}

PfSummary pfSummarize(Map<int, int?> totals, Map<int, String> statuses) {
  final out = PfSummary();
  totals.forEach((appid, total) {
    if (total == null || total <= 0) return;
    final status = statuses[appid];
    if (status == kPfFull) {
      out.full++;
    } else if (status == kPfLimited) {
      out.limited++;
    } else if (status == kPfUnknown) {
      out.unknown++;
    } else {
      out.open++;
    }
  });
  return out;
}

/// Upper estimate in seconds: every open game needs its store page.
double pfRemainingSeconds(int openGames, {Duration pageDelay = kPfPageDelay}) =>
    (openGames < 0 ? 0 : openGames) * (pageDelay.inMilliseconds / 1000 + 0.5);

class PfSteamCounts {
  int unlocked = 0;
  int total = 0;
  int perfect = 0;
  int games = 0;
  int limited = 0;
  int unknown = 0;
  int unchecked = 0;
}

/// Adds up like the Steam profile: `(appid, unlocked, total)` of the WHOLE library.
PfSteamCounts pfSteamCounts(Iterable<(int, int, int)> rows, Map<int, String> statuses) {
  final out = PfSteamCounts();
  for (final (appid, unlocked, total) in rows) {
    if (total <= 0) continue;
    final status = statuses[appid];
    if (status == kPfLimited) {
      out.limited++;
      continue;
    }
    if (status == kPfUnknown) {
      out.unknown++;
    } else if (status == null) {
      out.unchecked++;
    }
    final got = unlocked < 0 ? 0 : (unlocked > total ? total : unlocked);
    out.games++;
    out.unlocked += got;
    out.total += total;
    if (got >= total) out.perfect++;
  }
  return out;
}
