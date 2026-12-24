import 'dart:math' as math;

import 'catalog.dart' show CatalogApp;

/// The cache overview in the settings – the twin of `src/steam_idle/cache_manager.py`.
///
/// Every cache in `steam_cache.db` gets the same buttons (refresh, delete, export as JSON)
/// and its own refresh rule: `auto` (its own timer, as before), `never` (only by hand) or
/// every N `minutes` / `hours` / `days` once the cache is complete. Each cache has a floor
/// ([kCacheFloorMinutes]) so Steam is never hammered.
const List<String> kCaches = [
  'steam_catalog',
  'profile_features_cache',
  'free_cache',
  'appdetails_cache',
  'prices_cache',
  'beat_times', // v4.0.7: playthrough times
  'protondb_cache', // v4.3.3: how well games run on Linux
  'store_tags_cache',
  'license_kinds_cache',
  'ludusavi_manifest',
  kCachePackages,
  'store_bundles', // v4.5.4: every pack of the Steam store with its price per game
  'steam_tags', // v3.9.2: tag names of the Store search
  'workshop_details', // v4.0.6: names and newest versions of Workshop items
  'ach_extras_cache', // v4.0.8: unlock times and worldwide rates
  'changelog_cache', // v4.5.6: every change log of the program
  'library_cache', // v4.5.7: see kept.dart
  'family',
  'wishlist_cache',
  'inventory_cache',
  'market_prices',
  'trade_stock',
  'mod_releases',
];

/// v4.6.2: every package of Steam, see steam_packages.dart.
const String kCachePackages = 'steam_packages';

/// v4.5.7: a database of its own, shown and managed in the same table.
const String kCachePictures = 'store_pictures';
const List<String> kCacheTable = [...kCaches, kCachePictures];

const String kCacheActionCatalog = 'catalog';
const String kCacheActionProfile = 'profile';
const String kCacheActionFree = 'free';
const String kCacheActionEmpty = 'empty';
const String kCacheActionLudusavi = 'ludusavi'; // v3.8.2: new Ludusavi manifest? (ETag)
const String kCacheActionLibrary = 'library'; // v4.5.7: read the library from Steam again
const String kCacheActionWishlist = 'wishlist'; // v4.5.7: look at the wishlist and its prices again
const String kCacheActionPictures = 'pictures'; // v4.5.7: look for the pictures Steam did not have
const String kCacheActionPackages = 'packages'; // v4.6.2: a short walk through every package of Steam
const Map<String, String> kCacheAction = {
  'steam_catalog': kCacheActionCatalog,
  'profile_features_cache': kCacheActionProfile,
  'free_cache': kCacheActionFree,
  'appdetails_cache': kCacheActionEmpty,
  'prices_cache': kCacheActionEmpty,
  'beat_times': kCacheActionEmpty,
  'protondb_cache': kCacheActionEmpty,
  'store_tags_cache': kCacheActionEmpty,
  'license_kinds_cache': kCacheActionEmpty,
  'ludusavi_manifest': kCacheActionLudusavi,
  kCachePackages: kCacheActionPackages,
  'store_bundles': kCacheActionEmpty,
  'steam_tags': kCacheActionEmpty,
  'workshop_details': kCacheActionEmpty,
  'ach_extras_cache': kCacheActionEmpty,
  'changelog_cache': kCacheActionEmpty,
  'library_cache': kCacheActionLibrary,
  'family': kCacheActionEmpty,
  'wishlist_cache': kCacheActionWishlist,
  'inventory_cache': kCacheActionEmpty,
  'market_prices': kCacheActionEmpty,
  'trade_stock': kCacheActionEmpty,
  'mod_releases': kCacheActionEmpty,
  kCachePictures: kCacheActionPictures,
};

const String kCacheUnitAuto = 'auto';
const String kCacheUnitNever = 'never';
const List<String> kCacheUnits = [kCacheUnitAuto, kCacheUnitNever, 'minutes', 'hours', 'days'];
const Map<String, int> kCacheUnitSeconds = {'minutes': 60, 'hours': 3600, 'days': 86400};
const int kCacheEveryMax = 999;
const Map<String, int> kCacheFloorMinutes = {
  'steam_catalog': 60,
  // v3.8.9: the profile check keeps its answers at least a week – one run through the whole
  // catalog takes about two days, a shorter age made it start over at the library forever
  'profile_features_cache': 7 * 24 * 60,
  'free_cache': 60,
  'ludusavi_manifest': 60,
  'wishlist_cache': 60,
  kCachePackages: 6 * 60,
};
const int kCacheDefaultFloorMinutes = 15;
const int kCacheTickSeconds = 60;

const String kCacheStorageFile = 'file';
const String kCacheStorageMemory = 'memory';
const String kCacheMetaRefreshed = 'refreshed:';

const int kCatalogPriceChunk = 200;
const int kCatalogPricePauseMs = 2000;

class CacheRule {
  const CacheRule([this.unit = kCacheUnitAuto, this.every = 1]);
  final String unit;
  final int every;

  Map<String, dynamic> toJson() => {'unit': unit, 'every': every};

  static CacheRule from(Object? raw) {
    if (raw is CacheRule) return raw;
    if (raw is! Map) return const CacheRule();
    var unit = '${raw['unit'] ?? kCacheUnitAuto}'.trim().toLowerCase();
    if (!kCacheUnits.contains(unit)) unit = kCacheUnitAuto;
    final e = raw['every'];
    var every = e is num ? e.toInt() : (int.tryParse('$e') ?? double.tryParse('$e')?.toInt() ?? 1);
    every = math.max(1, math.min(kCacheEveryMax, every));
    return CacheRule(unit, every);
  }

  @override
  bool operator ==(Object other) => other is CacheRule && other.unit == unit && other.every == every;

  @override
  int get hashCode => Object.hash(unit, every);
}

String normalizeCacheStorage(Object? value) {
  final t = '${value ?? ''}'.trim().toLowerCase();
  return t == kCacheStorageMemory ? kCacheStorageMemory : kCacheStorageFile;
}

/// Only known caches, only valid rules; `auto` (the default) is left out.
Map<String, dynamic> normalizeCacheRules(Object? raw) {
  final out = <String, dynamic>{};
  if (raw is Map) {
    for (final doc in kCaches) {
      final r = CacheRule.from(raw[doc]);
      if (r.unit != kCacheUnitAuto) out[doc] = r.toJson();
    }
  }
  return out;
}

CacheRule cacheRuleFor(Map rules, String doc) => CacheRule.from(rules[doc]);

int cacheFloorSeconds(String doc) => (kCacheFloorMinutes[doc] ?? kCacheDefaultFloorMinutes) * 60;

/// Seconds between two refreshes by the rule; null for `auto` and `never`.
int? cacheIntervalSeconds(String doc, CacheRule rule) {
  final per = kCacheUnitSeconds[rule.unit];
  if (per == null) return null;
  return math.max(cacheFloorSeconds(doc), rule.every * per);
}

/// An answer's age limit by the rule: null = the cache's own timer, infinity = never too old.
/// With [doc] the cache's floor applies too (v3.8.9: profile answers stay at least 7 days).
double? cacheMaxAge(CacheRule rule, [String doc = '']) {
  if (rule.unit == kCacheUnitNever) return double.infinity;
  final per = kCacheUnitSeconds[rule.unit];
  if (per == null) return null;
  final age = (rule.every * per).toDouble();
  if (doc.isEmpty) return age;
  final floor = (kCacheFloorMinutes[doc] ?? kCacheDefaultFloorMinutes) * 60.0;
  return age > floor ? age : floor;
}

/// v3.8.9: profile answers count as fresh for at least this long, whatever the rule says.
const int kProfileMinAgeSeconds = 7 * 24 * 3600;

/// v3.8.9: caches that only fill when something needs them (no background scan of their own).
const Set<String> kCacheOnDemand = {'appdetails_cache', 'beat_times', 'protondb_cache', 'store_tags_cache', 'license_kinds_cache', 'workshop_details', 'ach_extras_cache', 'store_bundles', 'changelog_cache', 'family', 'inventory_cache', 'market_prices', 'trade_stock', 'mod_releases'};

/// v3.8.9: how far the Steam-profile check reaches (`profile_scan_scope` in config.json).
const List<String> kProfileScanScopes = ['library', 'catalog'];
const double kProfilePageDelayMin = 1.0;
const double kProfilePageDelayMax = 60.0;
String normalizeProfileScope(Object? raw) {
  final v = '${raw ?? ''}'.trim().toLowerCase();
  return kProfileScanScopes.contains(v) ? v : 'catalog';
}

double normalizeProfilePageDelay(Object? raw) {
  final v = raw is num ? raw.toDouble() : double.tryParse('${raw ?? ''}'.replaceAll(',', '.')) ?? 2.0;
  if (v.isNaN) return 2.0;
  return v < kProfilePageDelayMin ? kProfilePageDelayMin : (v > kProfilePageDelayMax ? kProfilePageDelayMax : v);
}

/// Seconds between two catalog updates: auto = once a day, never = only by hand (null).
double? catalogRefreshAfter(CacheRule rule, {double fallback = 24 * 3600.0}) {
  if (rule.unit == kCacheUnitNever) return null;
  final span = cacheIntervalSeconds('steam_catalog', rule);
  return span == null ? fallback : span.toDouble();
}

/// True when the rule asks for a refresh now (only complete, idle caches; 0 = never counted).
bool cacheIsDue(String doc, CacheRule rule, double lastRefreshed,
    {bool complete = true, bool busy = false, double? now}) {
  final span = cacheIntervalSeconds(doc, rule);
  if (span == null || busy || !complete || lastRefreshed <= 0) return false;
  final stamp = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
  return stamp - lastRefreshed >= span;
}

List<String> dueCaches(Map rules, Map<String, double> refreshed,
    {Map<String, bool> complete = const {}, Map<String, bool> busy = const {}, double? now}) {
  return [
    for (final doc in kCaches)
      if (cacheIsDue(doc, cacheRuleFor(rules, doc), refreshed[doc] ?? 0,
          complete: complete[doc] ?? true, busy: busy[doc] ?? false, now: now))
        doc
  ];
}

String describeBytes(int size) {
  if (size < 1024) return '${math.max(0, size)} B';
  const units = ['KB', 'MB', 'GB', 'TB'];
  var value = size.toDouble();
  for (final unit in units) {
    value /= 1024;
    if (value < 1024 || unit == units.last) {
      return value < 100 ? '${value.toStringAsFixed(1)} $unit' : '${value.round()} $unit';
    }
  }
  return '$size B';
}

/// "3 min", "5 h", "2 d" – short ages for the overview ("" = never written).
String cacheAgeText(double updatedAt, {double? now}) {
  if (updatedAt <= 0) return '';
  final stamp = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
  final secs = math.max(0.0, stamp - updatedAt);
  if (secs < 90) return '${secs.toInt()} s';
  if (secs < 90 * 60) return '${(secs / 60).round()} min';
  if (secs < 36 * 3600) return '${(secs / 3600).round()} h';
  return '${(secs / 86400).floor()} d';
}

/// Apps of the catalog that cost money (games, DLC, software …), those without a price first.
List<int> catalogPriceApps(Map<int, CatalogApp> apps, [Iterable<int> have = const []]) {
  final known = have.toSet();
  final paid = <int>[];
  apps.forEach((a, e) {
    final kind = e.kind;
    if (kind != null && kind >= 0 && !e.free && e.price > 0) paid.add(a);
  });
  paid.sort();
  return [...paid.where((a) => !known.contains(a)), ...paid.where(known.contains)];
}
