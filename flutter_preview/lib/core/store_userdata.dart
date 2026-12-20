import 'dart:convert';
import 'dart:io';
import 'readable_json.dart';
import 'safe_store.dart';

/// What the logged-in Steam account owns, wishes for and ignores, plus a cheap
/// pre-check per package. Same logic as `store_userdata.py` in the Python app.
///
/// * `/dynamicstore/userdata/` – every owned app and package, wishlist, ignore list.
/// * `/api/appdetails` – type (game, dlc, music …), base game (`fullgame`) and whether
///   the store page exists for this account at all. Cached for a week.
///
/// Packages Steam would refuse anyway (base game missing, no store page) are skipped
/// before a claim, so they cost neither an activation nor a request to the claim endpoint.
class StoreUserData {
  StoreUserData({
    Set<int>? ownedApps,
    Set<int>? ownedSubs,
    Set<int>? wishlist,
    Set<int>? ignoredApps,
    Set<int>? ignoredSubs,
    DateTime? fetchedAt,
  })  : ownedApps = ownedApps ?? <int>{},
        ownedSubs = ownedSubs ?? <int>{},
        wishlist = wishlist ?? <int>{},
        ignoredApps = ignoredApps ?? <int>{},
        ignoredSubs = ignoredSubs ?? <int>{},
        fetchedAt = fetchedAt ?? DateTime.now();

  final Set<int> ownedApps;
  final Set<int> ownedSubs;
  final Set<int> wishlist;
  final Set<int> ignoredApps;
  final Set<int> ignoredSubs;
  final DateTime fetchedAt;

  static const Duration ttl = Duration(minutes: 15);

  bool get isEmpty => ownedApps.isEmpty && ownedSubs.isEmpty && wishlist.isEmpty && ignoredApps.isEmpty;

  bool get isStale => DateTime.now().difference(fetchedAt) > ttl;
}

const kFilterIgnored = 'ignored';
const kFilterNotWishlist = 'not_wishlist';
const kFilterPermanentFree = 'permanent_free';
const kFilterDemo = 'demo';
const kPreBaseGame = 'base_game';
const kPreUnavailable = 'unavailable';
/// "mod" = community mods (e.g. "Turok 2: Rok Match"): `/api/appdetails` has no
/// `fullgame` for them, the base game is only named on the store page.
const Set<String> kNeedsBaseGameTypes = {'dlc', 'music', 'mod'};

/// `StoreAppInfo.parent` for "store page read, it names no base game" (asked once, cached).
const int kParentNone = -1;

Set<int> _intSet(Object? raw) {
  final out = <int>{};
  Iterable<Object?> values;
  if (raw is Map) {
    values = raw.keys;
  } else if (raw is List) {
    values = raw;
  } else {
    return out;
  }
  for (final v in values) {
    final n = v is int ? v : int.tryParse('$v');
    if (n != null && n > 0) out.add(n);
  }
  return out;
}

/// Parses the `/dynamicstore/userdata/` JSON. `null` when it is not that answer.
StoreUserData? parseStoreUserData(Object? data) {
  if (data is! Map || !data.containsKey('rgOwnedApps')) return null;
  return StoreUserData(
    ownedApps: _intSet(data['rgOwnedApps']),
    ownedSubs: _intSet(data['rgOwnedPackages']),
    wishlist: _intSet(data['rgWishlist']),
    ignoredApps: _intSet(data['rgIgnoredApps']),
    ignoredSubs: _intSet(data['rgIgnoredPackages']),
  );
}

String _cookie(String sessionId, String loginSecure) =>
    'sessionid=${sessionId.trim()}; steamLoginSecure=${loginSecure.trim()}';

/// Asks Steam what this account owns. `null` when logged out or on network errors.
Future<StoreUserData?> fetchStoreUserData({required String sessionId, required String steamLoginSecure}) async {
  if (sessionId.trim().isEmpty || steamLoginSecure.trim().isEmpty) return null;
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final req = await client.getUrl(Uri.https('store.steampowered.com', '/dynamicstore/userdata/',
        {'t': '${DateTime.now().millisecondsSinceEpoch ~/ 1000}'}));
    req.headers.set(HttpHeaders.cookieHeader, _cookie(sessionId, steamLoginSecure));
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 SteamIdleAutomation');
    req.headers.set(HttpHeaders.acceptHeader, 'application/json');
    final resp = await req.close().timeout(const Duration(seconds: 25));
    final body = await resp.transform(utf8.decoder).join();
    if (resp.statusCode != 200) return null;
    final parsed = parseStoreUserData(jsonDecode(body));
    if (parsed == null || parsed.isEmpty) return null;
    return parsed;
  } catch (_) {
    return null;
  } finally {
    client.close(force: true);
  }
}

/// Filters the user chose (never saved as a skip, so changing them brings packages back).
(String, String)? listFilterReason(int appid, int subid, StoreUserData? ud,
    {required bool skipIgnored, required bool onlyWishlist}) {
  if (ud == null) return null;
  if (skipIgnored && ((appid > 0 && ud.ignoredApps.contains(appid)) || (subid > 0 && ud.ignoredSubs.contains(subid)))) {
    return (kFilterIgnored, 'Auf deiner Steam-Ignorierliste');
  }
  if (onlyWishlist && (appid <= 0 || !ud.wishlist.contains(appid))) {
    return (kFilterNotWishlist, 'Nicht auf deiner Steam-Wunschliste');
  }
  return null;
}

class StoreAppInfo {
  const StoreAppInfo(
      {required this.ok,
      this.type = '',
      this.parent = 0,
      this.parentName = '',
      required this.checkedAt,
      this.isFree,
      this.discount = 0,
      this.priceFinal = -1,
      this.priceText = ''});
  final bool ok;
  /// true = always free (free to play); false = has a price (a -100 % giveaway); null = unknown.
  final bool? isFree;
  final int discount;
  /// Current price in cents (-1 = no price shown / unknown) and as the store writes it.
  final int priceFinal;
  final String priceText;
  final String type;
  final int parent;
  final String parentName;
  final int checkedAt; // seconds since epoch

  Map<String, Object> toJson() =>
      {'ok': ok, 'type': type, 'parent': parent, 'parent_name': parentName, 'checked_at': checkedAt,
       if (isFree != null) 'is_free': isFree!, 'discount': discount,
       'price_final': priceFinal, 'price_text': priceText};

  static StoreAppInfo fromJson(Map m) => StoreAppInfo(
        ok: m['ok'] == true,
        type: '${m['type'] ?? ''}',
        parent: m['parent'] is int ? m['parent'] as int : int.tryParse('${m['parent']}') ?? 0,
        parentName: '${m['parent_name'] ?? ''}',
        checkedAt: m['checked_at'] is num ? (m['checked_at'] as num).toInt() : 0,
        isFree: m['is_free'] is bool ? m['is_free'] as bool : null,
        discount: m['discount'] is num ? (m['discount'] as num).toInt() : 0,
        priceFinal: m['price_final'] is num ? (m['price_final'] as num).toInt() : -1,
        priceText: '${m['price_text'] ?? ''}',
      );
}

int _nowSec() => DateTime.now().millisecondsSinceEpoch ~/ 1000;

StoreAppInfo? parseAppDetails(int appid, Object? data, {int? now}) {
  final stamp = now ?? _nowSec();
  if (data is! Map) return null;
  final entry = data['$appid'];
  if (entry is! Map) return null;
  if (entry['success'] != true) return StoreAppInfo(ok: false, checkedAt: stamp);
  final body = entry['data'] is Map ? entry['data'] as Map : const {};
  final full = body['fullgame'] is Map ? body['fullgame'] as Map : const {};
  final parent = full['appid'] is int ? full['appid'] as int : int.tryParse('${full['appid'] ?? ''}') ?? 0;
  return StoreAppInfo(
    ok: true,
    type: '${body['type'] ?? ''}'.toLowerCase(),
    parent: parent,
    parentName: '${full['name'] ?? ''}',
    checkedAt: stamp,
    isFree: body['is_free'] is bool ? body['is_free'] as bool : null,
    discount: (body['price_overview'] is Map && body['price_overview']['discount_percent'] is num)
        ? (body['price_overview']['discount_percent'] as num).toInt()
        : 0,
    priceFinal: (body['price_overview'] is Map && body['price_overview']['final'] is num)
        ? (body['price_overview']['final'] as num).toInt()
        : -1,
    priceText: body['price_overview'] is Map ? '${body['price_overview']['final_formatted'] ?? ''}' : '',
  );
}

/// `appdetails_cache.json` (same file and format as the Python app), one week per app.
class AppDetailsCache {
  AppDetailsCache(this.path);
  final String? path;
  final Map<int, StoreAppInfo> _items = {};
  bool _dirty = false;
  static const int ttlSeconds = 7 * 24 * 3600;

  /// v3.6.3: the whole-Steam catalog answers first when its details are newer.
  StoreAppInfo? Function(int appid)? fallback;

  static AppDetailsCache load(String? path) {
    final c = AppDetailsCache(path);
    if (path == null) return c;
    try {
      final f = File(path);
      if (f.existsSync()) {
        final raw = jsonDecode(f.readAsStringSync());
        final apps = raw is Map && raw['apps'] is Map ? raw['apps'] as Map : const {};
        apps.forEach((k, v) {
          final id = int.tryParse('$k');
          if (id != null && v is Map) c._items[id] = StoreAppInfo.fromJson(v);
        });
      }
    } catch (_) {}
    return c;
  }

  StoreAppInfo? get(int appid, {int? now}) {
    var info = _items[appid];
    if (info != null && (now ?? _nowSec()) - info.checkedAt > ttlSeconds) info = null;
    final fb = fallback;
    if (fb != null) {
      StoreAppInfo? fresh;
      try {
        fresh = fb(appid);
      } catch (_) {
        fresh = null; // a catalog problem never blocks a claim
      }
      if (fresh != null && (info == null || fresh.checkedAt >= info.checkedAt)) {
        if (fresh.parent == 0 && info != null && info.parent != 0) {
          return StoreAppInfo(
              ok: fresh.ok,
              type: fresh.type,
              parent: info.parent, // read from the store page
              parentName: info.parentName,
              checkedAt: fresh.checkedAt,
              isFree: fresh.isFree,
              discount: fresh.discount,
              priceFinal: fresh.priceFinal,
              priceText: fresh.priceText);
        }
        return fresh;
      }
    }
    return info;
  }

  void put(int appid, StoreAppInfo info) {
    _items[appid] = info;
    _dirty = true;
  }

  void save() {
    final p = path;
    if (!_dirty || p == null) return;
    try {
      SafeStore.atomicWriteTextSync(p, readableJson({
        'apps': {for (final e in _items.entries) '${e.key}': e.value.toJson()}
      }));
      _dirty = false;
    } catch (_) {
      // Cache only: stays dirty and is written again next time (logged by SafeStore).
    }
  }
}

Future<StoreAppInfo?> fetchAppDetails(int appid) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final req = await client.getUrl(
        Uri.https('store.steampowered.com', '/api/appdetails', {'appids': '$appid', 'l': 'english'}));
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 SteamIdleAutomation');
    final resp = await req.close().timeout(const Duration(seconds: 20));
    final body = await resp.transform(utf8.decoder).join();
    if (resp.statusCode != 200) return null;
    return parseAppDetails(appid, jsonDecode(body));
  } catch (_) {
    return null;
  } finally {
    client.close(force: true);
  }
}

final RegExp _dlcBubbleRe =
    RegExp(r'requires the base game\s*<a[^>]*?/app/(\d+)[^>]*>([^<]*)</a>', caseSensitive: false, dotAll: true);
final RegExp _modBubbleRe = RegExp(
    r'game_area_mod_bubble.{0,1500}?requires that you own\s*<a[^>]*?app(?:/|%2F)(\d+)[^>]*>([^<]*)</a>',
    caseSensitive: false,
    dotAll: true);

String _unescapeHtml(String s) => s
    .replaceAll('&amp;', '&')
    .replaceAll('&quot;', '"')
    .replaceAll('&#39;', "'")
    .replaceAll('&apos;', "'")
    .replaceAll('&lt;', '<')
    .replaceAll('&gt;', '>');

/// Base game named on a store page: `(appid, name)`; `(0, '')` when the page names none.
/// Same as `parse_store_parent` in the Python app (DLC box and community-mod box).
(int, String) parseStoreParent(String html) {
  for (final rx in [_dlcBubbleRe, _modBubbleRe]) {
    final m = rx.firstMatch(html);
    if (m != null) {
      final id = int.tryParse(m.group(1)!) ?? 0;
      if (id > 0) return (id, _unescapeHtml(m.group(2)!).trim());
    }
  }
  return (0, '');
}

/// Reads the base game from the English store page. `null` on network errors.
Future<(int, String)?> fetchStoreParent(int appid) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final req = await client.getUrl(Uri.https('store.steampowered.com', '/app/$appid/', {'l': 'english'}));
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 SteamIdleAutomation');
    req.headers.set(HttpHeaders.cookieHeader, 'birthtime=0; lastagecheckage=1-0-1990; wants_mature_content=1');
    final resp = await req.close().timeout(const Duration(seconds: 20));
    final body = await resp.transform(utf8.decoder).join();
    if (resp.statusCode != 200) return null;
    return parseStoreParent(body);
  } catch (_) {
    return null;
  } finally {
    client.close(force: true);
  }
}

/// `(category, reason)` when Steam would refuse this package anyway, else `null`.
///
/// * DLC / soundtracks: base game from `fullgame` in `/api/appdetails`.
/// * Community mods (and DLC without `fullgame`): base game from the store page via
///   [fetchParent] – asked once, then cached with the app details.
/// * `/api/appdetails` is rate limited; when it answers nothing the store page is asked.
///
/// [after] words the reason for the check after Steam refused a claim (HTTP 500).
/// Unknown answers (network error, no AppID) never block a claim.
Future<(String, String)?> precheckReason(
  int appid,
  Set<int> ownedApps,
  AppDetailsCache cache,
  Future<StoreAppInfo?> Function(int appid) fetch, {
  Future<(int, String)?> Function(int appid)? fetchParent,
  bool after = false,
}) async {
  if (appid <= 0) return null;
  final suffix = after ? 'nach Steam-Fehler geprüft' : 'vorab geprüft';
  (String, String) baseGame(int id, String name) {
    final shown = name.isNotEmpty ? name : 'App $id';
    return (kPreBaseGame, 'Braucht das Basisspiel $shown (AppID $id) – $suffix');
  }

  var info = cache.get(appid);
  if (info == null) {
    info = await fetch(appid);
    if (info == null) {
      final found = fetchParent == null ? null : await fetchParent(appid);
      if (found != null && found.$1 > 0 && !ownedApps.contains(found.$1)) return baseGame(found.$1, found.$2);
      return null;
    }
    cache.put(appid, info);
  }
  if (!info.ok) {
    return (kPreUnavailable, 'Keine Store-Seite für deinen Account (Regionssperre oder entfernt) – $suffix');
  }
  if (kNeedsBaseGameTypes.contains(info.type) && info.parent == 0 && fetchParent != null) {
    final found = await fetchParent(appid);
    if (found != null) {
      info = StoreAppInfo(
        ok: info.ok,
        type: info.type,
        parent: found.$1 > 0 ? found.$1 : kParentNone,
        parentName: found.$1 > 0 ? found.$2 : '',
        checkedAt: info.checkedAt,
        isFree: info.isFree,
        discount: info.discount,
        priceFinal: info.priceFinal,
        priceText: info.priceText,
      );
      cache.put(appid, info);
    }
  }
  if (kNeedsBaseGameTypes.contains(info.type) && info.parent > 0 && !ownedApps.contains(info.parent)) {
    return baseGame(info.parent, info.parentName);
  }
  return null;
}

/// Filters that need the store details (#7): "only limited-time giveaways" and
/// "no demos". Never saved as a skip; unknown details never filter.
(String, String)? costFilterReason(StoreAppInfo? info, {required bool onlyPromos, required bool includeDemos}) {
  if (info == null || !info.ok) return null;
  if (!includeDemos && info.type == 'demo') return (kFilterDemo, 'Demo – Demos sind ausgeschaltet');
  if (onlyPromos && info.isFree == true) {
    return (kFilterPermanentFree, 'Dauerhaft kostenlos (Free to Play), keine zeitlich begrenzte Gratis-Aktion');
  }
  return null;
}


/// Why an app from the "free" store search is not free at all right now, else null (3.3.6).
/// Steam's search also lists games in a free weekend (Battlefield 6 for 17,49 €) – there is no
/// free licence to add. A -100 % giveaway, free to play and an unknown price are never paid.
String? paidReason(StoreAppInfo? info) {
  if (info == null || !info.ok || info.isFree == true) return null;
  if (info.discount >= 100 || info.priceFinal <= 0) return null;
  final price = info.priceText.isNotEmpty ? info.priceText : (info.priceFinal / 100).toStringAsFixed(2);
  return 'Kostet Geld ($price) – gerade nicht kostenlos, nichts zu holen';
}

/// True when a base game costs nothing itself: free to play or a -100 % giveaway.
bool baseGameIsFree(StoreAppInfo? info) =>
    info != null && info.ok && (info.isFree == true || info.discount >= 100);

/// The base game's AppID from a "… (AppID N) …" reason, else null.
int? baseAppIdFromReason(String reason) {
  final m = RegExp(r'\(AppID (\d+)\)').firstMatch(reason);
  return m == null ? null : int.tryParse(m.group(1)!);
}
