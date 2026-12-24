import 'dart:convert';
import 'dart:io';

import 'cache_store.dart';
import 'store_userdata.dart';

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
const int kCatalogVersion = 2;
const int kCatalogPageSize = 50000;
const int kCatalogCountBatch = 100;
const Duration kCatalogCountDelay = Duration(milliseconds: 300);
const int kCatalogRefreshAfterSec = 24 * 3600;
const int kCatalogOverlapSec = 3600;
// v3.6.3: store details from IStoreBrowseService/GetItems (no key, 200 apps per request)
const int kCatalogDetailsBatch = 200;
// v3.7.1: 500 ms drew an HTTP 429 every two minutes
const Duration kCatalogDetailsDelay = Duration(milliseconds: 1000);
// failed requests in a row before the details phase gives up
const int kCatalogDetailsMaxFailures = 8;
const int kCatalogDetailsTtlSec = 24 * 3600;
const int kCatalogDetailsFreshForFreeSec = 48 * 3600;
const int kCatCategoryAchievements = 22;
const int kCatCategoryCards = 29;
const int kCatKindNoStore = -1;
// v3.9.2: the Store search fields (reviews, release date, platforms, tags …). Entries
// answered before (dv < kCatDetailsVersion) are asked again once, after the never-asked ones.
// v3.9.4: 3 = with the supported languages
const int kCatDetailsVersion = 3;
const int kCatTagsKept = 20; // the store page shows 20 tags per app, ordered by votes
const int kCatPlatformWindows = 1;
const int kCatPlatformMac = 2;
const int kCatPlatformLinux = 4;
const int kCatPlatformVr = 8;
const Map<int, String> kCatKinds = {
  0: 'game',
  1: 'demo',
  2: 'mod',
  3: 'movie',
  4: 'dlc',
  5: 'guide',
  6: 'software',
  7: 'video',
  8: 'series',
  9: 'episode',
  10: 'hardware',
  11: 'music',
  12: 'beta',
  13: 'tool',
  14: 'advertising',
};

/// Free Packages' type filter -> EStoreAppType.
const Map<String, int> kCatFreeKinds = {
  'games': 0,
  'demos': 1,
  'mods': 2,
  'dlc': 4,
  'software': 6,
  'soundtracks': 11,
};

const String kCatPhaseIdle = 'idle';
const String kCatPhaseList = 'list';
const String kCatPhaseDetails = 'details';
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
  CatalogApp({
    this.name = '',
    this.modified = 0,
    this.achievements,
    this.kind,
    this.free = false,
    this.price = -1,
    this.discount = 0,
    this.package = 0,
    this.parent = 0,
    this.storeAch,
    this.cards = false,
    this.detailsAt = 0,
    this.comingSoon,
    this.orig = -1,
    this.released = 0,
    this.rvPct = -1,
    this.rvCount = 0,
    this.platforms = 0,
    this.deck = 0,
    this.tags = const [],
    this.cats = const [],
    this.dev = '',
    this.pub = '',
    this.dv = 0,
    this.langs = const [],
    this.audio = const [],
  });
  String name;
  int modified;
  int? achievements; // null = not asked yet, 0 = none
  // store details (v3.6.3), detailsAt 0 = not asked yet
  int? kind; // EStoreAppType, kCatKindNoStore = no store entry
  bool free;
  int price; // cheapest purchase option in cents, -1 = none shown
  int discount;
  int package;
  int parent;
  bool? storeAch;
  bool cards;
  double detailsAt;
  // v3.8.8: "Coming soon" (null = details from before v3.8.8, not asked yet). Steam calls
  // thousands of never-released games "free" – there is nothing to add to an account yet.
  bool? comingSoon;
  // v3.9.2: what the Store search filters on (dv = kCatDetailsVersion of the answer)
  int orig; // price before the discount in cents (-1 = none shown)
  int released; // Steam release date (Unix time, 0 = unknown)
  int rvPct; // positive reviews in percent (-1 = no reviews)
  int rvCount; // number of reviews
  int platforms; // kCatPlatform* bits
  int deck; // Steam Deck: 0 unknown, 1 unsupported, 2 playable, 3 verified
  List<int> tags; // tag IDs, most voted first
  List<int> cats; // store category IDs (players, features, controller)
  String dev; // developers, comma separated
  String pub; // publishers, comma separated
  int dv;
  List<int> langs; // v3.9.4: ELanguage numbers the app supports at all
  List<int> audio; // … and those with full audio

  String get kindName {
    final k = kind;
    if (k == null) return 'unknown';
    if (k == kCatKindNoStore) return 'no_store';
    return kCatKinds[k] ?? 'other';
  }

  /// Costs nothing right now: free to play or a purchase option at 0 (a -100 % giveaway).
  bool get freeNow =>
      kind != null && kind! >= 0 && (free || (package > 0 && price == 0));

  Map<String, Object?> toJson() {
    final out = <String, Object?>{
      'ach': achievements,
      'modified': modified,
      'name': name,
    };
    if (detailsAt > 0) {
      out['details_at'] = detailsAt.round();
      out['kind'] = kind;
      if (kind != null && kind! >= 0) {
        out['store_ach'] = storeAch;
        if (free) out['free'] = true;
        if (cards) out['cards'] = true;
        if (price >= 0) out['price'] = price;
        if (discount != 0) out['discount'] = discount;
        if (package != 0) out['package'] = package;
        if (parent != 0) out['parent'] = parent;
        if (comingSoon != null) out['soon'] = comingSoon;
        if (dv != 0) out['dv'] = dv;
        if (orig >= 0 && orig != price) out['orig'] = orig;
        if (released != 0) out['rel'] = released;
        if (rvPct >= 0) {
          out['rvp'] = rvPct;
          out['rvn'] = rvCount;
        }
        if (platforms != 0) out['plat'] = platforms;
        if (deck != 0) out['deck'] = deck;
        if (tags.isNotEmpty) out['tags'] = tags;
        if (cats.isNotEmpty) out['cats'] = cats;
        if (dev.isNotEmpty) out['dev'] = dev;
        if (pub.isNotEmpty) out['pub'] = pub;
        if (langs.isNotEmpty) out['langs'] = langs;
        if (audio.isNotEmpty) out['audio'] = audio;
      }
    }
    return out;
  }

  static CatalogApp fromJson(Map v) {
    int i(Object? x, [int d = 0]) => x is num ? x.toInt() : d;
    final ach = v['ach'];
    return CatalogApp(
      name: '${v['name'] ?? ''}',
      modified: i(v['modified']),
      achievements: ach is num ? (ach.toInt() < 0 ? 0 : ach.toInt()) : null,
      kind: v['kind'] is num ? (v['kind'] as num).toInt() : null,
      free: v['free'] == true,
      price: i(v['price'], -1),
      discount: i(v['discount']),
      package: i(v['package']),
      parent: i(v['parent']),
      storeAch: v['store_ach'] is bool ? v['store_ach'] as bool : null,
      cards: v['cards'] == true,
      detailsAt: v['details_at'] is num
          ? (v['details_at'] as num).toDouble()
          : 0,
      comingSoon: v['soon'] is bool ? v['soon'] as bool : null,
      orig: v['orig'] is int ? v['orig'] as int : -1,
      released: v['rel'] is int ? v['rel'] as int : 0,
      rvPct: v['rvp'] is int ? v['rvp'] as int : -1,
      rvCount: v['rvn'] is int ? v['rvn'] as int : 0,
      platforms: v['plat'] is int ? v['plat'] as int : 0,
      deck: v['deck'] is int ? v['deck'] as int : 0,
      tags: _ints(v['tags']),
      cats: _ints(v['cats']),
      dev: v['dev'] is String ? v['dev'] as String : '',
      pub: v['pub'] is String ? v['pub'] as String : '',
      dv: v['dv'] is int ? v['dv'] as int : 0,
      langs: _ints(v['langs']),
      audio: _ints(v['audio']),
    );
  }
}

List<int> _ints(Object? raw) => [
  if (raw is List)
    for (final v in raw)
      if (v is num) v.toInt() else if (int.tryParse('$v') != null) int.parse('$v'),
];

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
  // v4.1.0: what changed since the last save. Once the whole catalog is stored, only these
  // apps are written (before: all 316,000 compared again on every save, seconds each time).
  final Set<int> _changed = {};
  bool _stored = false;
  int _revision = 0;

  void _touch(int appid) {
    _changed.add(appid);
    _dirty = true;
    _revision++;
  }

  /// [load] without stopping the window (v4.1.0). The numbers the window shows come along.
  static Future<SteamCatalog> loadInBackground(String? path) => CacheStore.inBackground(() => load(path));

  static SteamCatalog load(String? path) {
    final c = SteamCatalog(path);
    if (path == null) return c;
    try {
      final raw = CacheStore.load(path); // v3.7.4: steam_cache.db
      if (raw == null) return c;
      c._stored = true;
      c.syncedAt = raw['synced_at'] is num
          ? (raw['synced_at'] as num).toDouble()
          : 0;
      c.complete = raw['complete'] == true;
      c.resumeAppid = raw['resume_appid'] is num
          ? (raw['resume_appid'] as num).toInt()
          : 0;
      final list = raw['apps'];
      if (list is Map) {
        list.forEach((k, v) {
          final id = int.tryParse('$k');
          if (id == null || v is! Map) return;
          c.apps[id] = CatalogApp.fromJson(v);
        });
      }
    } catch (_) {
      c.apps.clear();
      c.syncedAt = 0;
      c.complete = false;
      c.resumeAppid = 0;
      c._stored = false;
    }
    return c;
  }

  /// Every app on Steam with achievements -> how many.
  Map<int, int> achievementTotals() => {
    for (final e in apps.entries)
      if ((e.value.achievements ?? 0) > 0) e.key: e.value.achievements!,
  };

  /// How many apps have achievements (without building the whole map, v4.1.0).
  int get withAchievements {
    var n = 0;
    for (final e in apps.values) {
      if ((e.achievements ?? 0) > 0) n++;
    }
    return n;
  }

  /// Every app whose count is known (also 0) – for the Free Packages cache.
  Map<int, int> knownCounts() => {
    for (final e in apps.entries)
      if (e.value.achievements != null) e.key: e.value.achievements!,
  };

  /// Apps whose count is still unknown – except those the store says have none.
  List<int> needsCounts() => [
    for (final e in apps.entries)
      if (e.value.achievements == null && e.value.storeAch != false) e.key,
  ]..sort();

  /// Apps whose store details are missing (first) or older than a day (after them, oldest first).
  List<int> needsDetails({int? now}) {
    final stamp = now ?? _nowSec();
    final never = [
      for (final e in apps.entries)
        // v3.8.8: free apps whose release state is unknown count as never asked
        if (e.value.detailsAt <= 0 ||
            (e.value.freeNow && e.value.comingSoon == null))
          e.key,
    ]..sort();
    final old =
        [
          for (final e in apps.entries)
            if (e.value.detailsAt > 0 &&
                stamp - e.value.detailsAt > kCatalogDetailsTtlSec &&
                !(e.value.freeNow && e.value.comingSoon == null))
              e,
        ]..sort((x, y) {
          final c = x.value.detailsAt.compareTo(y.value.detailsAt);
          return c != 0 ? c : x.key.compareTo(y.key);
        });
    // v3.9.2: store apps answered before the Store search existed lack its fields
    final upgrade = [
      for (final e in apps.entries)
        if (e.value.detailsAt > 0 &&
            e.value.kind != null &&
            e.value.kind! >= 0 &&
            e.value.dv < kCatDetailsVersion &&
            !(e.value.freeNow && e.value.comingSoon == null) &&
            stamp - e.value.detailsAt <= kCatalogDetailsTtlSec)
          e.key,
    ]..sort();
    return [...never, ...upgrade, for (final e in old) e.key];
  }

  /// Apps the Steam-profile check should visit -> their achievement count.
  /// v3.7.1: also apps the store says have achievements whose count is not
  /// known yet (value 1 = "some"). Store apps without achievements stay out.
  Map<int, int> profileCandidates() {
    // v4.1.0: the settings ask for this on every redraw. A big catalog that changes all the
    // time (update running) is looked through at most every 10 s.
    final now = DateTime.now();
    final old = _candidates;
    if (old != null && (_candidatesRev == _revision && _candidatesApps == apps.length ||
        apps.length > 20000 && now.difference(_candidatesAt).inSeconds < 10)) {
      return old;
    }
    _candidatesRev = _revision;
    _candidatesApps = apps.length;
    _candidatesAt = now;
    return _candidates = Map.unmodifiable(_profileCandidates());
  }

  List<(int, int, String)>? _freeAll;
  DateTime _freeAllAt = DateTime.fromMillisecondsSinceEpoch(0);
  int _freeAllRev = -1;
  Map<int, int>? _candidates;
  int _candidatesRev = -1;
  int _candidatesApps = -1;
  DateTime _candidatesAt = DateTime.fromMillisecondsSinceEpoch(0);

  Map<int, int> _profileCandidates() => {
    for (final e in apps.entries.toList())
      if (e.value.storeAch != false &&
          ((e.value.achievements ?? 0) > 0 ||
              (e.value.achievements == null && e.value.storeAch == true)))
        e.key: (e.value.achievements ?? 0) > 0 ? e.value.achievements! : 1,
  };

  /// v3.7.4: [refreshAfter] comes from the cache rule in the settings (null = "never":
  /// a finished catalog is only updated by hand, an unfinished one is still completed).
  bool isDue({int? now, double? refreshAfter = kCatalogRefreshAfterSec * 1.0}) {
    final stamp = now ?? _nowSec();
    if (!complete) return true;
    for (final e in apps.values) {
      // same rules as needsCounts / needsDetails, but without sorting the whole catalog
      if (e.achievements == null && e.storeAch != false) return true;
      if (e.detailsAt <= 0 || stamp - e.detailsAt > kCatalogDetailsTtlSec) return true;
      if (e.freeNow && e.comingSoon == null) return true;
      if (e.kind != null && e.kind! >= 0 && e.dv < kCatDetailsVersion) return true;
    }
    return refreshAfter != null && stamp - syncedAt > refreshAfter;
  }

  /// Store one GetItems answer. Returns the demo AppIDs it names.
  List<int> setDetails(int appid, Map item, double now) {
    final e = apps[appid] ??= CatalogApp();
    e.detailsAt = now;
    _touch(appid);
    if ((item['success'] is num ? (item['success'] as num).toInt() : 0) != 1) {
      e.kind = kCatKindNoStore;
      e.comingSoon = null;
      e.dv = kCatDetailsVersion;
      return const [];
    }
    int i(Object? x, [int d = 0]) =>
        x is num ? x.toInt() : (int.tryParse('${x ?? ''}') ?? d);
    e.kind = i(item['type']);
    if (e.name.isEmpty && item['name'] != null) e.name = '${item['name']}';
    e.free = item['is_free'] == true;
    final release = item['release'] is Map ? item['release'] as Map : const {};
    e.comingSoon = release['is_coming_soon'] == true;
    final best = item['best_purchase_option'] is Map
        ? item['best_purchase_option'] as Map
        : const {};
    e.price = best.containsKey('final_price_in_cents')
        ? i(best['final_price_in_cents'], -1)
        : -1;
    e.discount = i(best['discount_pct']);
    e.orig = best.containsKey('original_price_in_cents')
        ? i(best['original_price_in_cents'], e.price)
        : e.price;
    e.package = i(best['packageid']);
    setSearchFields(e, item, release);
    final cats = item['categories'] is Map
        ? item['categories'] as Map
        : const {};
    final feature = <int>{
      for (final c
          in (cats['feature_categoryids'] is List
              ? cats['feature_categoryids'] as List
              : const []))
        if (c is num) c.toInt(),
    };
    e.storeAch = feature.contains(kCatCategoryAchievements);
    e.cards = feature.contains(kCatCategoryCards);
    if (e.storeAch == false && e.achievements == null) e.achievements = 0;
    final related = item['related_items'] is Map
        ? item['related_items'] as Map
        : const {};
    e.parent = i(related['parent_appid']);
    final demos = <int>{};
    for (final key in const ['demo_appid', 'standalone_demo_appid']) {
      final list = related[key];
      if (list is List) {
        for (final d in list) {
          final v = i(d);
          if (v > 0) demos.add(v);
        }
      }
    }
    return demos.toList()..sort();
  }

  /// v3.9.2: reviews, release date, platforms, tags, categories, developer and publisher.
  static void setSearchFields(CatalogApp e, Map item, Map release) {
    int i(Object? x, [int d = 0]) =>
        x is num ? x.toInt() : (int.tryParse('${x ?? ''}') ?? d);
    e.dv = kCatDetailsVersion;
    // v3.9.4: interface, full audio or subtitles in a language count as "supported"
    final langs = <int>{}, audio = <int>{};
    for (final row in item['supported_languages'] is List ? item['supported_languages'] as List : const []) {
      if (row is! Map || row['elanguage'] is! num) continue;
      final id = (row['elanguage'] as num).toInt();
      if (row['supported'] == true || row['full_audio'] == true || row['subtitles'] == true) langs.add(id);
      if (row['full_audio'] == true) audio.add(id);
    }
    e.langs = langs.toList()..sort();
    e.audio = audio.toList()..sort();
    e.released = i(release['steam_release_date'] ?? release['original_release_date']);
    final reviews = item['reviews'] is Map ? item['reviews'] as Map : const {};
    final summary = reviews['summary_filtered'] is Map
        ? reviews['summary_filtered'] as Map
        : const {};
    e.rvCount = i(summary['review_count']);
    e.rvPct = e.rvCount > 0 ? i(summary['percent_positive']) : -1;
    final plat = item['platforms'] is Map ? item['platforms'] as Map : const {};
    var bits = 0;
    if (plat['windows'] == true) bits |= kCatPlatformWindows;
    if (plat['mac'] == true) bits |= kCatPlatformMac;
    if (plat['steamos_linux'] == true) bits |= kCatPlatformLinux;
    final vr = plat['vr_support'];
    if (vr is Map && vr.isNotEmpty) bits |= kCatPlatformVr;
    e.platforms = bits;
    e.deck = i(plat['steam_deck_compat_category']);
    final tagList = item['tags'] is List
        ? [for (final t in item['tags'] as List) if (t is Map) t]
        : <Map>[];
    // most votes first; a stable sort keeps Steam's order for equal weights
    final indexed = [for (var n = 0; n < tagList.length; n++) MapEntry(n, tagList[n])];
    indexed.sort((a, b) {
      final c = i(b.value['weight']).compareTo(i(a.value['weight']));
      return c != 0 ? c : a.key.compareTo(b.key);
    });
    var ids = _ints([for (final t in indexed) t.value['tagid']]);
    if (ids.isEmpty) ids = _ints(item['tagids']);
    e.tags = ids.length > kCatTagsKept ? ids.sublist(0, kCatTagsKept) : ids;
    final cats = item['categories'] is Map ? item['categories'] as Map : const {};
    final all = <int>{};
    for (final key in const [
      'supported_player_categoryids',
      'feature_categoryids',
      'controller_categoryids',
    ]) {
      all.addAll(_ints(cats[key]));
    }
    e.cats = all.toList()..sort();
    final basic = item['basic_info'] is Map ? item['basic_info'] as Map : const {};
    String names(String key) {
      final seen = <String>[];
      final list = basic[key];
      if (list is List) {
        for (final who in list) {
          final name = who is Map ? '${who['name'] ?? ''}'.trim() : '';
          if (name.isNotEmpty && !seen.contains(name)) seen.add(name);
        }
      }
      return seen.join(', ');
    }

    e.dev = names('developers');
    e.pub = names('publishers');
  }

  bool addFound(int appid) {
    if (appid <= 0 || apps.containsKey(appid)) return false;
    apps[appid] = CatalogApp();
    _touch(appid);
    return true;
  }

  /// v4.2.7: store answers about apps Steam has just changed (free_live.dart). [save] writes them.
  /// True when the list of free apps is another one now.
  bool takeLive(Map<int, Map> items, double now) {
    Set<int> free() => {
          for (final a in items.keys)
            if (apps[a] case final e? when e.freeNow && e.comingSoon == false) a
        };
    final before = free();
    items.forEach((appid, item) {
      final there = item['success'] == 1;
      if (!there && !apps.containsKey(appid)) return; // tools, servers, depots: nothing the Store knows
      setDetails(appid, item, now).forEach(addFound);
      if (there && '${item['name'] ?? ''}'.isNotEmpty) apps[appid]!.name = '${item['name']}';
    });
    final after = free();
    return after.length != before.length || !after.containsAll(before);
  }

  bool mergeApp(int appid, String name, int modified) {
    final e = apps[appid];
    if (e != null && e.modified == modified && e.name == name) return false;
    if (e == null) {
      apps[appid] = CatalogApp(name: name, modified: modified);
    } else if (e.modified != modified) {
      e
        ..name = name
        ..modified = modified
        ..achievements = null
        ..detailsAt = 0;
    } else {
      e.name = name;
    }
    _touch(appid);
    return true;
  }

  void setCount(int appid, int count) {
    (apps[appid] ??= CatalogApp()).achievements = count < 0 ? 0 : count;
    _touch(appid);
  }

  void detach() {
    path = null;
    _dirty = false;
    _changed.clear();
  }

  void save({bool force = false}) {
    final p = path;
    if ((!_dirty && !force) || p == null) return;
    final top = <String, Object?>{
      'version': kCatalogVersion,
      'synced_at': (syncedAt * 10).round() / 10,
      'complete': complete,
      'resume_appid': resumeAppid,
    };
    try {
      final patched = _stored &&
          CacheStore.saveEntries(p, 'apps', {for (final k in _changed) '$k': apps[k]!.toJson()}, top: top);
      if (!patched) {
        final keys = apps.keys.toList()..sort();
        CacheStore.save(p, {...top, 'apps': {for (final k in keys) '$k': apps[k]!.toJson()}});
        _stored = true;
      }
      _changed.clear();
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

  bool get running =>
      phase == kCatPhaseList ||
      phase == kCatPhaseDetails ||
      phase == kCatPhaseCounts;

  CatalogProgress copy() => CatalogProgress(
    phase: phase,
    done: done,
    total: total,
    apps: apps,
    withAchievements: withAchievements,
    newOrChanged: newOrChanged,
    error: error,
  );
}

typedef CatalogGet = Future<Map> Function(Uri uri);

Future<Map> catalogHttpGet(Uri uri) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
  try {
    final req = await client.getUrl(uri);
    req.headers.set(
      HttpHeaders.userAgentHeader,
      'Mozilla/5.0 SteamIdleAutomation',
    );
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

Uri catalogAppListUri(String key, int lastAppid, int ifModifiedSince) =>
    Uri.https('api.steampowered.com', '/IStoreService/GetAppList/v1/', {
      'key': key,
      'include_games': 'true',
      'include_dlc': 'true',
      'include_software': 'true',
      'include_videos': 'true',
      'include_hardware': 'true',
      'max_results': '$kCatalogPageSize',
      'last_appid': '${lastAppid < 0 ? 0 : lastAppid}',
      if (ifModifiedSince > 0) 'if_modified_since': '$ifModifiedSince',
    });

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

Uri catalogStoreItemsUri(List<int> appids, {String country = 'DE'}) =>
    Uri.https('api.steampowered.com', '/IStoreBrowseService/GetItems/v1/', {
      'input_json': jsonEncode({
        'ids': [
          for (final a in appids) {'appid': a},
        ],
        'context': {'language': 'english', 'country_code': country},
        // v3.9.2: also what the Store search filters on (reviews, platforms, tags, developer)
        'data_request': {
          'include_basic_info': true,
          'include_release': true,
          'include_reviews': true,
          'include_platforms': true,
          'include_tag_count': kCatTagsKept,
          'include_supported_languages': true, // v3.9.4: fine filter
        },
      }),
    });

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
  Duration detailsDelay = kCatalogDetailsDelay,
  int? now,
}) async {
  final stop = shouldStop ?? () => false;
  final wait = sleep ?? (d) => Future<void>.delayed(d);
  final key = apiKey.trim();
  final sid = steamId.trim();
  final prog = CatalogProgress(
    apps: catalog.apps.length,
    withAchievements: catalog.withAchievements,
  );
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
  final since = catalog.complete && catalog.syncedAt > 0
      ? (catalog.syncedAt - kCatalogOverlapSec).toInt()
      : 0;
  var last = catalog.complete ? 0 : catalog.resumeAppid;
  try {
    while (!stop()) {
      final data = await get(catalogAppListUri(key, last, since));
      final resp = data['response'] is Map ? data['response'] as Map : const {};
      final rows = resp['apps'] is List
          ? (resp['apps'] as List).whereType<Map>().toList()
          : <Map>[];
      for (final r in rows) {
        final id = r['appid'];
        if (id is! num) continue;
        if (catalog.mergeApp(
          id.toInt(),
          '${r['name'] ?? ''}',
          r['last_modified'] is num ? (r['last_modified'] as num).toInt() : 0,
        )) {
          prog.newOrChanged++;
        }
        prog.done++;
      }
      final more = resp['have_more_results'] == true;
      final lastId = resp['last_appid'];
      last = lastId is num
          ? lastId.toInt()
          : (rows.isNotEmpty && rows.last['appid'] is num
                ? (rows.last['appid'] as num).toInt()
                : last);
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
  double clock() => (now ?? _nowSec()).toDouble();

  /// Achievement counts of every app not counted yet.
  Future<void> runCounts() async {
    final todo = catalog.needsCounts();
    if (todo.isEmpty) return;
    prog
      ..phase = kCatPhaseCounts
      ..done = 0
      ..total = todo.length;
    report();
    var failures = 0;
    var i = 0;
    while (i < todo.length && !stop()) {
      final end = i + kCatalogCountBatch > todo.length
          ? todo.length
          : i + kCatalogCountBatch;
      final chunk = todo.sublist(i, end);
      Map data;
      try {
        data = await get(catalogCountsUri(key, sid, chunk));
      } on CatalogError catch (e) {
        failures++;
        if (failures >= 5) {
          prog.error = kCatErrNetwork;
          break;
        }
        await wait(
          Duration(seconds: e.message.contains('429') ? 60 : 10 * failures),
        );
        continue; // same batch again
      }
      failures = 0;
      final counts = {for (final a in chunk) a: 0};
      final games = data['response'] is Map
          ? (data['response'] as Map)['games']
          : null;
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
      i = end;
      prog.done = i;
      if ((i ~/ kCatalogCountBatch) % 20 == 0) catalog.save();
      prog.withAchievements = catalog.withAchievements;
      report();
      await wait(countDelay);
    }
    catalog.save();
    prog.withAchievements = catalog.withAchievements;
  }

  // v3.7.1: achievement counts FIRST – the Steam-profile check waits for them. Before they
  // came after the store details of all ~300,000 apps, which HTTP 429 (or the daily refresh
  // of those details) kept from ever finishing.
  await runCounts();
  if (stop()) {
    prog.phase = kCatPhaseDone;
    report();
    return prog;
  }
  final countError = prog.error;
  prog.error = '';

  // store details: kind, price, base game, demos, achievements / cards (no key needed).
  // Apps never asked come before apps whose details are only old.
  final detailTodo = catalog.needsDetails(now: clock().toInt());
  prog
    ..phase = kCatPhaseDetails
    ..done = 0
    ..total = detailTodo.length;
  report();
  var dFailures = 0;
  var pos = 0;
  while (pos < detailTodo.length && !stop()) {
    final end = pos + kCatalogDetailsBatch > detailTodo.length
        ? detailTodo.length
        : pos + kCatalogDetailsBatch;
    final chunk = detailTodo.sublist(pos, end);
    Map data;
    try {
      data = await get(catalogStoreItemsUri(chunk));
    } on CatalogError catch (e) {
      dFailures++;
      if (dFailures >= kCatalogDetailsMaxFailures) {
        prog.error = kCatErrNetwork;
        break;
      }
      // v3.7.1: a 429 slows down (1, 2, 3 … minutes) instead of ending the run after five
      await wait(
        Duration(
          seconds: e.message.contains('429')
              ? (60 * dFailures > 300 ? 300 : 60 * dFailures)
              : 10 * dFailures,
        ),
      );
      continue;
    }
    dFailures = 0;
    final answers = <int, Map>{
      for (final a in chunk) a: const {'success': 0},
    };
    final items = data['response'] is Map
        ? (data['response'] as Map)['store_items']
        : null;
    if (items is List) {
      for (var k = 0; k < items.length; k++) {
        final it = items[k];
        if (it is! Map) continue;
        final rawId = it['appid'] ?? it['id'];
        final id = rawId is num && rawId > 0
            ? rawId.toInt()
            : (k < chunk.length ? chunk[k] : null);
        if (id != null && answers.containsKey(id)) answers[id] = it;
      }
    }
    final stamp = clock();
    answers.forEach((appid, item) {
      for (final demo in catalog.setDetails(appid, item, stamp)) {
        if (catalog.addFound(demo)) {
          detailTodo.add(demo);
          prog
            ..total += 1
            ..newOrChanged += 1;
        }
      }
    });
    pos = end;
    prog.done = pos;
    if ((pos ~/ kCatalogDetailsBatch) % 25 == 0) catalog.save();
    report();
    await wait(detailsDelay);
  }
  catalog.save();
  final detailsError = prog.error;
  if (stop()) {
    prog.phase = kCatPhaseDone;
    report();
    return prog;
  }

  // counts of the apps the details found (demos, store apps that changed)
  prog.error = '';
  await runCounts();
  if (prog.error.isEmpty) {
    prog.error = detailsError.isNotEmpty ? detailsError : countError;
  }
  prog.phase = kCatPhaseDone;
  report();
  return prog;
}

/// Copies known counts into the Free Packages cache map (only where it has none).
int catalogMergeIntoFreeCache(
  Map<int, int> counts,
  Map<int, int> achievements,
) {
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
  if (p.phase == kCatPhaseDetails) {
    return (p.total - p.done).clamp(0, 1 << 30) /
        kCatalogDetailsBatch *
        (kCatalogDetailsDelay.inMilliseconds / 1000 + 0.8);
  }
  if (p.phase == kCatPhaseCounts) {
    final batches = (p.total - p.done).clamp(0, 1 << 30) / kCatalogCountBatch;
    return batches * (kCatalogCountDelay.inMilliseconds / 1000 + 0.7);
  }
  return p.phase == kCatPhaseList ? 60 : 0;
}

/// [catalogFreeCandidates] of every kind, remembered for 10 s (v4.1.0): the achievement tab
/// asks on every redraw, and looking through 316,000 apps each time made it stutter.
List<(int, int, String)> catalogFreeOfEveryKind(SteamCatalog catalog) {
  final now = DateTime.now();
  final old = catalog._freeAll;
  if (old != null &&
      now.difference(catalog._freeAllAt).inSeconds < 10 &&
      (catalog.apps.length > 20000 || catalog._freeAllRev == catalog._revision)) {
    return old;
  }
  catalog._freeAllAt = now;
  catalog._freeAllRev = catalog._revision;
  return catalog._freeAll = catalogFreeCandidates(catalog, kCatFreeKinds.values.toSet());
}

/// Apps the catalog knows to cost nothing right now: (appid, package, name), sorted 0 to ∞.
List<(int, int, String)> catalogFreeCandidates(
  SteamCatalog catalog,
  Set<int> kinds, {
  bool onlyAchievements = false,
  bool onlyCards = false,
  String term = '',
  int? now,
}) {
  final stamp = now ?? _nowSec();
  final needle = term.trim().toLowerCase();
  final out = <(int, int, String)>[];
  for (final appid in catalog.apps.keys.toList()..sort()) {
    final e = catalog.apps[appid]!;
    if (!kinds.contains(e.kind) || !e.freeNow || e.detailsAt <= 0) continue;
    // v3.8.8: unreleased ("Coming soon") or release not known yet: nothing to add
    if (e.comingSoon != false) continue;
    if (stamp - e.detailsAt > kCatalogDetailsFreshForFreeSec) continue;
    if (onlyAchievements && e.storeAch != true) continue;
    if (onlyCards && !e.cards) continue;
    if (needle.isNotEmpty && !e.name.toLowerCase().contains(needle)) continue;
    out.add((appid, e.price == 0 ? e.package : 0, e.name));
  }
  return out;
}

class CatalogStats {
  int apps = 0;
  int withDetails = 0;
  final Map<String, int> byKind = {};
  int freeNow = 0;
  int freeToPlay = 0;
  int giveaways = 0;
  int discounted = 0;
  int withAchievements = 0;
  int achievementsTotal = 0;
  int withCards = 0;
  int owned = 0;
  int ownedWithAchievements = 0;
  double syncedAt = 0;
}

/// Numbers for the catalog statistics (same as `stats` in catalog.py).
CatalogStats catalogStats(SteamCatalog catalog, {Set<int> owned = const {}}) {
  final st = CatalogStats()
    ..apps = catalog.apps.length
    ..syncedAt = catalog.syncedAt;
  final kinds = <String, int>{};
  catalog.apps.forEach((appid, e) {
    kinds[e.kindName] = (kinds[e.kindName] ?? 0) + 1;
    if (e.detailsAt > 0) st.withDetails++;
    if (e.freeNow && e.comingSoon != true) st.freeNow++;
    if (e.free && e.kind != null && e.kind! >= 0) st.freeToPlay++;
    if (e.discount >= 100 && e.price == 0) {
      st.giveaways++;
    } else if (e.discount > 0) {
      st.discounted++;
    }
    final a = e.achievements ?? 0;
    if (a > 0) {
      st.withAchievements++;
      st.achievementsTotal += a;
    }
    if (e.cards) st.withCards++;
    if (owned.contains(appid)) {
      st.owned++;
      if (a > 0) st.ownedWithAchievements++;
    }
  });
  final sorted = kinds.entries.toList()
    ..sort(
      (x, y) => y.value != x.value
          ? y.value.compareTo(x.value)
          : x.key.compareTo(y.key),
    );
  for (final e in sorted) {
    st.byKind[e.key] = e.value;
  }
  return st;
}

/// German names of the app kinds (English in l10n_en.dart).
const Map<String, String> kCatKindNamesDe = {
  'game': 'Spiele',
  'demo': 'Demos',
  'mod': 'Mods',
  'movie': 'Filme',
  'dlc': 'DLCs',
  'guide': 'Anleitungen',
  'software': 'Software',
  'video': 'Videos',
  'series': 'Serien',
  'episode': 'Episoden',
  'hardware': 'Hardware',
  'music': 'Soundtracks',
  'beta': 'Betas / Playtests',
  'tool': 'Werkzeuge',
  'advertising': 'Werbung',
  'other': 'Sonstiges',
  'no_store': 'Ohne Store-Seite (versteckt, entfernt, regional gesperrt)',
  'unknown': 'Store-Details noch nicht gelesen',
};

/// The type words /api/appdetails uses (Free Packages' base-game check knows these).
const Map<int, String> kCatAppDetailsTypes = {
  0: 'game',
  1: 'demo',
  2: 'mod',
  3: 'video',
  4: 'dlc',
  6: 'application',
  7: 'video',
  8: 'series',
  9: 'episode',
  10: 'hardware',
  11: 'music',
  12: 'beta',
  13: 'tool',
  14: 'advertising',
};

/// One app's store details as Free Packages' [StoreAppInfo] (null = unknown or too old).
StoreAppInfo? catalogAppInfo(
  SteamCatalog catalog,
  int appid, {
  int? now,
  int maxAge = kCatalogDetailsFreshForFreeSec,
}) {
  final e = catalog.apps[appid];
  final stamp = now ?? _nowSec();
  if (e == null ||
      e.kind == null ||
      e.detailsAt <= 0 ||
      stamp - e.detailsAt > maxAge) {
    return null;
  }
  if (e.kind == kCatKindNoStore) return null;
  return StoreAppInfo(
    ok: true,
    type: kCatAppDetailsTypes[e.kind] ?? 'other',
    parent: e.parent,
    parentName: catalog.apps[e.parent]?.name ?? '',
    checkedAt: e.detailsAt.round(),
    isFree: e.free,
    discount: e.discount,
    priceFinal: e.price,
    priceText: e.price >= 0 ? (e.price / 100).toStringAsFixed(2) : '',
  );
}
