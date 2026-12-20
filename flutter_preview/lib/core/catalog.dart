import 'dart:convert';
import 'dart:io';

import 'readable_json.dart';
import 'safe_store.dart';

/// v3.6.2: the whole Steam catalog, cached ahead of time. Same file, same format and same
/// steps as `catalog.py` in the Python app:
///
/// 1. `IStoreService/GetAppList` (API key, 50,000 apps per request): every game, DLC and
///    software title with name and `last_modified`.
/// 2. `IPlayerService/GetTopAchievementsForGames` (key + SteamID64, 100 apps per request):
///    how many achievements each app has (0 = none).
/// 3. The profile check (`profile_features.dart`) then reads the store page of every app with
///    achievements – own games first, then the rest of Steam.
///
/// "Update" asks only for new/changed apps (`if_modified_since`), "rebuild" deletes the
/// catalog and the profile cache and starts from zero.
const String kCatalogFile = 'steam_catalog.json';
const int kCatalogVersion = 1;
const int kCatalogPageSize = 50000;
const int kCatalogCountBatch = 100;
const Duration kCatalogCountDelay = Duration(milliseconds: 300);
const int kCatalogRefreshAfterSec = 24 * 3600;
const int kCatalogOverlapSec = 3600;

const String kCatPhaseIdle = 'idle';
const String kCatPhaseList = 'list';
const String kCatPhaseCounts = 'counts';
const String kCatPhaseDone = 'done';
const String kCatErrNoKey = 'no_key';
const String kCatErrNetwork = 'network';

/// German texts (English in l10n_en.dart).
const String kCatalogHintDe =
    'Was das macht: Statt jedes neue Spiel erst nachzuschlagen, wenn es ankommt, lernt die App die Antworten für ALLE Apps auf Steam einmal vorab – wie eine Inventur im ganzen Supermarkt, statt jeden Tag bei 30 neuen Dosen nach dem Preis zu fragen. Deine eigenen Spiele kommen immer zuerst dran. App-Liste und Achievement-Zahlen (nutzt auch Free Packages) dauern etwa eine halbe Stunde; die Profil-Prüfung liest eine Store-Seite alle 2,5 Sekunden, darum braucht der allererste komplette Durchlauf etwa zwei Tage im Hintergrund – danach kommen nur noch neue Spiele dazu. „Katalog aktualisieren“ fragt nur neue und geänderte Apps ab (auch automatisch einmal am Tag), „Katalog neu erstellen“ löscht die Dateien und fängt bei null an. Alles liegt sortiert (0 bis ∞) in deinem Cache-Ordner: {0}. App-Updates fassen diese Dateien nie an.';
const String kCatalogRebuildConfirmDe =
    'Das löscht steam_catalog.json und profile_features_cache.json komplett und lädt alles neu von Steam.\n\nApp-Liste und Achievement-Zahlen dauern etwa eine halbe Stunde, die Profil-Prüfung aller Spiele mit Achievements läuft etwa zwei Tage im Hintergrund (deine eigenen Spiele zuerst).\n\nMeist reicht „Katalog aktualisieren“: das fragt nur neue und geänderte Apps ab.\n\nJetzt neu erstellen?';
const String kCacheDirHintDe =
    'Hier liegen alle Caches (Free Packages, Profil-Prüfung, Steam-Katalog, Preise, Tags, Cover …), getrennt von deinen Einstellungen und deinem Fortschritt. Standard: der Ordner „cache“ im Datenordner. Wählst du einen anderen Ordner, ziehen die Dateien dorthin um – nichts muss neu geladen werden. Caches lassen sich jederzeit neu von Steam laden; Updates fassen sie nie an.';

int _nowSec() => DateTime.now().millisecondsSinceEpoch ~/ 1000;

class CatalogApp {
  CatalogApp({this.name = '', this.modified = 0, this.achievements});
  String name;
  int modified;
  int? achievements; // null = not asked yet, 0 = none
}

class CatalogError implements Exception {
  CatalogError(this.message);
  final String message;
  @override
  String toString() => message;
}

class SteamCatalog {
  SteamCatalog(this.path);
  String? path;
  final Map<int, CatalogApp> apps = {};
  double syncedAt = 0;
  bool complete = false;
  int resumeAppid = 0;
  bool _dirty = false;

  static SteamCatalog load(String? path) {
    final c = SteamCatalog(path);
    if (path == null) return c;
    try {
      final f = File(path);
      if (!f.existsSync()) return c;
      final raw = jsonDecode(f.readAsStringSync());
      if (raw is! Map) return c;
      c.syncedAt = raw['synced_at'] is num ? (raw['synced_at'] as num).toDouble() : 0;
      c.complete = raw['complete'] == true;
      c.resumeAppid = raw['resume_appid'] is num ? (raw['resume_appid'] as num).toInt() : 0;
      final list = raw['apps'];
      if (list is Map) {
        list.forEach((k, v) {
          final id = int.tryParse('$k');
          if (id == null || v is! Map) return;
          final ach = v['ach'];
          c.apps[id] = CatalogApp(
            name: '${v['name'] ?? ''}',
            modified: v['modified'] is num ? (v['modified'] as num).toInt() : 0,
            achievements: ach is num ? (ach.toInt() < 0 ? 0 : ach.toInt()) : null,
          );
        });
      }
    } catch (_) {
      c.apps.clear();
      c.syncedAt = 0;
      c.complete = false;
      c.resumeAppid = 0;
    }
    return c;
  }

  /// Every app on Steam with achievements -> how many.
  Map<int, int> achievementTotals() => {
        for (final e in apps.entries)
          if ((e.value.achievements ?? 0) > 0) e.key: e.value.achievements!
      };

  /// Every app whose count is known (also 0) – for the Free Packages cache.
  Map<int, int> knownCounts() => {
        for (final e in apps.entries)
          if (e.value.achievements != null) e.key: e.value.achievements!
      };

  List<int> needsCounts() =>
      [for (final e in apps.entries) if (e.value.achievements == null) e.key]..sort();

  bool isDue({int? now}) {
    final stamp = now ?? _nowSec();
    return !complete || needsCounts().isNotEmpty || stamp - syncedAt > kCatalogRefreshAfterSec;
  }

  bool mergeApp(int appid, String name, int modified) {
    final e = apps[appid];
    if (e != null && e.modified == modified && e.name == name) return false;
    if (e == null || e.modified != modified) {
      apps[appid] = CatalogApp(name: name, modified: modified);
    } else {
      e.name = name;
    }
    _dirty = true;
    return true;
  }

  void setCount(int appid, int count) {
    (apps[appid] ??= CatalogApp()).achievements = count < 0 ? 0 : count;
    _dirty = true;
  }

  void detach() {
    path = null;
    _dirty = false;
  }

  void save({bool force = false}) {
    final p = path;
    if ((!_dirty && !force) || p == null) return;
    try {
      Directory(File(p).parent.path).createSync(recursive: true);
      final keys = apps.keys.toList()..sort();
      SafeStore.atomicWriteTextSync(
          p,
          readableJson({
            'version': kCatalogVersion,
            'synced_at': (syncedAt * 10).round() / 10,
            'complete': complete,
            'resume_appid': resumeAppid,
            'apps': {
              for (final k in keys)
                '$k': {'ach': apps[k]!.achievements, 'modified': apps[k]!.modified, 'name': apps[k]!.name}
            },
          }));
      _dirty = false;
    } catch (_) {
      // cache only: written again with the next batch
    }
  }
}

class CatalogProgress {
  CatalogProgress({
    this.phase = kCatPhaseIdle,
    this.done = 0,
    this.total = 0,
    this.apps = 0,
    this.withAchievements = 0,
    this.newOrChanged = 0,
    this.error = '',
  });
  String phase;
  int done;
  int total;
  int apps;
  int withAchievements;
  int newOrChanged;
  String error;

  bool get running => phase == kCatPhaseList || phase == kCatPhaseCounts;

  CatalogProgress copy() => CatalogProgress(
      phase: phase,
      done: done,
      total: total,
      apps: apps,
      withAchievements: withAchievements,
      newOrChanged: newOrChanged,
      error: error);
}

typedef CatalogGet = Future<Map> Function(Uri uri);

Future<Map> catalogHttpGet(Uri uri) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
  try {
    final req = await client.getUrl(uri);
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 SteamIdleAutomation');
    req.headers.set(HttpHeaders.acceptHeader, 'application/json');
    final resp = await req.close().timeout(const Duration(seconds: 60));
    final body = await resp.transform(utf8.decoder).join();
    if (resp.statusCode != 200) throw CatalogError('HTTP ${resp.statusCode}');
    final data = jsonDecode(body);
    return data is Map ? data : {};
  } on CatalogError {
    rethrow;
  } catch (e) {
    throw CatalogError('$e');
  } finally {
    client.close(force: true);
  }
}

Uri catalogAppListUri(String key, int lastAppid, int ifModifiedSince) => Uri.https(
      'api.steampowered.com',
      '/IStoreService/GetAppList/v1/',
      {
        'key': key,
        'include_games': 'true',
        'include_dlc': 'true',
        'include_software': 'true',
        'max_results': '$kCatalogPageSize',
        'last_appid': '${lastAppid < 0 ? 0 : lastAppid}',
        if (ifModifiedSince > 0) 'if_modified_since': '$ifModifiedSince',
      },
    );

Uri catalogCountsUri(String key, String steamId, List<int> appids) => Uri.https(
      'api.steampowered.com',
      '/IPlayerService/GetTopAchievementsForGames/v1/',
      {
        'key': key,
        'steamid': steamId,
        'max_achievements': '1',
        for (var i = 0; i < appids.length; i++) 'appids[$i]': '${appids[i]}',
      },
    );

/// Brings the catalog up to date (new/changed apps, then their counts). Saves as it goes.
Future<CatalogProgress> catalogUpdate(
  SteamCatalog catalog,
  String apiKey,
  String steamId, {
  CatalogGet get = catalogHttpGet,
  void Function(CatalogProgress)? onProgress,
  bool Function()? shouldStop,
  Future<void> Function(Duration)? sleep,
  Duration countDelay = kCatalogCountDelay,
  int? now,
}) async {
  final stop = shouldStop ?? () => false;
  final wait = sleep ?? (d) => Future<void>.delayed(d);
  final key = apiKey.trim();
  final sid = steamId.trim();
  final prog = CatalogProgress(apps: catalog.apps.length, withAchievements: catalog.achievementTotals().length);
  void report() {
    prog.apps = catalog.apps.length;
    onProgress?.call(prog);
  }

  if (key.length != 32 || sid.isEmpty || int.tryParse(sid) == null) {
    prog.error = kCatErrNoKey;
    prog.phase = kCatPhaseDone;
    report();
    return prog;
  }
  final started = now ?? _nowSec();
  prog.phase = kCatPhaseList;
  report();
  final since = catalog.complete && catalog.syncedAt > 0 ? (catalog.syncedAt - kCatalogOverlapSec).toInt() : 0;
  var last = catalog.complete ? 0 : catalog.resumeAppid;
  try {
    while (!stop()) {
      final data = await get(catalogAppListUri(key, last, since));
      final resp = data['response'] is Map ? data['response'] as Map : const {};
      final rows = resp['apps'] is List ? (resp['apps'] as List).whereType<Map>().toList() : <Map>[];
      for (final r in rows) {
        final id = r['appid'];
        if (id is! num) continue;
        if (catalog.mergeApp(id.toInt(), '${r['name'] ?? ''}',
            r['last_modified'] is num ? (r['last_modified'] as num).toInt() : 0)) {
          prog.newOrChanged++;
        }
        prog.done++;
      }
      final more = resp['have_more_results'] == true;
      final lastId = resp['last_appid'];
      last = lastId is num ? lastId.toInt() : (rows.isNotEmpty && rows.last['appid'] is num ? (rows.last['appid'] as num).toInt() : last);
      if (!more || rows.isEmpty) {
        catalog.complete = true;
        catalog.syncedAt = started.toDouble();
        catalog.resumeAppid = 0;
        catalog.save(force: true);
        break;
      }
      if (!catalog.complete) catalog.resumeAppid = last;
      catalog.save();
      report();
    }
  } on CatalogError {
    catalog.save();
    prog.error = kCatErrNetwork;
    prog.phase = kCatPhaseDone;
    report();
    return prog;
  }
  if (stop()) {
    catalog.save();
    prog.phase = kCatPhaseDone;
    report();
    return prog;
  }
  final todo = catalog.needsCounts();
  prog
    ..phase = kCatPhaseCounts
    ..done = 0
    ..total = todo.length;
  report();
  var failures = 0;
  var batchNo = 0;
  for (var i = 0; i < todo.length; i += kCatalogCountBatch) {
    if (stop()) break;
    final chunk = todo.sublist(i, i + kCatalogCountBatch > todo.length ? todo.length : i + kCatalogCountBatch);
    Map data;
    try {
      data = await get(catalogCountsUri(key, sid, chunk));
    } on CatalogError {
      failures++;
      if (failures >= 5) {
        prog.error = kCatErrNetwork;
        break;
      }
      await wait(Duration(seconds: 10 * failures));
      i -= kCatalogCountBatch; // same batch again
      continue;
    }
    failures = 0;
    final counts = {for (final a in chunk) a: 0};
    final games = data['response'] is Map ? (data['response'] as Map)['games'] : null;
    if (games is List) {
      for (final g in games.whereType<Map>()) {
        final id = g['appid'];
        if (id is num && counts.containsKey(id.toInt())) {
          final t = g['total_achievements'];
          counts[id.toInt()] = t is num && t > 0 ? t.toInt() : 0;
        }
      }
    }
    counts.forEach(catalog.setCount);
    prog.done += chunk.length;
    batchNo++;
    if (batchNo % 20 == 0) catalog.save();
    prog.withAchievements = catalog.achievementTotals().length;
    report();
    await wait(countDelay);
  }
  catalog.save();
  prog
    ..withAchievements = catalog.achievementTotals().length
    ..phase = kCatPhaseDone;
  report();
  return prog;
}

/// Copies known counts into the Free Packages cache map (only where it has none).
int catalogMergeIntoFreeCache(Map<int, int> counts, Map<int, int> achievements) {
  var added = 0;
  counts.forEach((a, c) {
    if (!achievements.containsKey(a)) {
      achievements[a] = c;
      added++;
    }
  });
  return added;
}

/// Rough rest of the counting phase in seconds.
double catalogSecondsLeft(CatalogProgress p) {
  if (p.phase == kCatPhaseCounts) {
    final batches = (p.total - p.done).clamp(0, 1 << 30) / kCatalogCountBatch;
    return batches * (kCatalogCountDelay.inMilliseconds / 1000 + 0.7);
  }
  return p.phase == kCatPhaseList ? 60 : 0;
}
