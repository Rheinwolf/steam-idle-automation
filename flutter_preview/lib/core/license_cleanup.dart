import 'dart:convert';
import 'dart:io';

import 'config_store.dart';
import 'safe_store.dart';
import 'cache_dir.dart';

/// Clean up free licenses (#14 of the comparison checklist).
///
/// Same rules as the Python app's `license_cleanup.py`: read
/// https://store.steampowered.com/account/licenses/ (every free license there has a
/// `javascript:RemoveFreeLicense( <packageid>, '<name>' )` link) and remove the ones the
/// person picks via POST `/account/removelicense` (`sessionid` + `packageid`), one at a
/// time with a pause. Removed packages stay in `claimed_free.json`, so neither the Free
/// Packages run nor the watcher claims them again.
class FreeLicense {
  FreeLicense({required this.packageId, required this.name, this.acquired = '', this.claimedByApp = false});

  final int packageId;
  final String name;
  final String acquired;
  bool claimedByApp;

  /// game / demo / dlc / software / other ('' = not known yet), from the Steam store.
  String kind = '';

  /// A game in the package has Steam achievements (null = not known).
  bool? achievements;
  List<int> appIds = const [];

  bool isProtected(bool protectAchievements) => protectAchievements && achievements == true;
}

typedef StoreJsonGet = Future<Object?> Function(Uri url);

enum RemoveResult { removed, failed, authError }

class LicenseCleanup {
  LicenseCleanup._();

  static const String licensesUrl = 'https://store.steampowered.com/account/licenses/';
  static const String removeUrl = 'https://store.steampowered.com/account/removelicense';
  static const Duration removeDelay = Duration(seconds: 2);

  static final RegExp _rowRe = RegExp(r'<tr\b[^>]*>([\s\S]*?)</tr>', caseSensitive: false);
  static final RegExp _removeRe = RegExp(r'''RemoveFreeLicense\(\s*(\d+)\s*,\s*(['"])([\s\S]*?)\2\s*\)''');
  static final RegExp _tdRe = RegExp(r'<td\b([^>]*)>([\s\S]*?)</td>', caseSensitive: false);
  static final RegExp _tagRe = RegExp(r'<[^>]+>');
  static final RegExp _removeDivRe =
      RegExp(r'<div\b[^>]*free_license_remove_link[\s\S]*?</div>', caseSensitive: false);
  static final RegExp _sessionRe = RegExp(r'g_sessionID\s*=\s*"([0-9a-fA-F]+)"');

  static String _unescape(String s) => s
      .replaceAll('&amp;', '&')
      .replaceAll('&quot;', '"')
      .replaceAll('&#39;', "'")
      .replaceAll('&apos;', "'")
      .replaceAll('&lt;', '<')
      .replaceAll('&gt;', '>')
      .replaceAll('&nbsp;', ' ');

  static String _text(String fragment) =>
      _unescape(fragment.replaceAll(_tagRe, ' ')).split(RegExp(r'\s+')).where((w) => w.isNotEmpty).join(' ');

  /// All licenses on the page that Steam lets you remove (free ones).
  static List<FreeLicense> parsePage(String page) {
    final out = <FreeLicense>[];
    final seen = <int>{};
    for (final row in _rowRe.allMatches(page)) {
      final body = row.group(1) ?? '';
      final m = _removeRe.firstMatch(body);
      if (m == null) continue;
      final id = int.parse(m.group(1)!);
      if (!seen.add(id)) continue;
      final cells = _tdRe.allMatches(body).toList();
      final date = cells.isNotEmpty ? _text(cells.first.group(2) ?? '') : '';
      var name = '';
      for (final c in cells.skip(1)) {
        final inner = c.group(2) ?? '';
        if (inner.contains('RemoveFreeLicense')) {
          name = _text(inner.replaceAll(_removeDivRe, ' '));
          break;
        }
      }
      if (name.isEmpty) name = _unescape(m.group(3)!.replaceAll(r"\'", "'")).trim();
      out.add(FreeLicense(packageId: id, name: name.isEmpty ? 'Package $id' : name, acquired: date));
    }
    return out;
  }

  static List<FreeLicense> markClaimed(List<FreeLicense> list, Set<int> claimedSubIds) {
    for (final l in list) {
      l.claimedByApp = claimedSubIds.contains(l.packageId);
    }
    return list;
  }

  static List<FreeLicense> filter(List<FreeLicense> list,
      {String text = '', bool onlyClaimed = false, String kind = filterAll}) {
    final needle = text.trim().toLowerCase();
    return list
        .where((l) =>
            (!onlyClaimed || l.claimedByApp) &&
            (kind.isEmpty || kind == filterAll || l.kind == kind) &&
            (needle.isEmpty || l.name.toLowerCase().contains(needle) || needle == '${l.packageId}'))
        .toList();
  }

  // -- what a package contains (demo / game …), mirror of license_cleanup.py --
  static const String kindGame = 'game', kindDemo = 'demo', kindDlc = 'dlc', kindSoftware = 'software', kindOther = 'other';
  static const List<String> kinds = [kindGame, kindDemo, kindDlc, kindSoftware, kindOther];
  static const String filterAll = 'all';
  static const String kindCacheFile = 'license_kinds_cache.json';
  static const int kindTtlSeconds = 30 * 86400;
  static const int achievementsCategory = 22;
  static const Map<int, String> _storeTypes = {0: kindGame, 1: kindDemo, 4: kindDlc, 6: kindSoftware, 13: kindSoftware};

  static List<FreeLicense> removable(List<FreeLicense> list, bool protectAchievements) =>
      [for (final l in list) if (!l.isProtected(protectAchievements)) l];

  static (String, bool?, List<int>) classifyItem(Map item) {
    final inc = item['included_items'];
    final apps = inc is Map && inc['included_apps'] is List ? inc['included_apps'] as List : const [];
    final found = <String>[];
    final ids = <int>[];
    var ach = false;
    for (final a in apps) {
      if (a is! Map) continue;
      if (a['appid'] != null) ids.add(int.parse('${a['appid']}'));
      found.add(a['type'] == null ? kindOther : (_storeTypes[a['type']] ?? kindOther));
      final cats = a['categories'];
      final feats = cats is Map && cats['feature_categoryids'] is List ? cats['feature_categoryids'] as List : const [];
      if (feats.contains(achievementsCategory)) ach = true;
    }
    bool? achVal = ach;
    if (found.isEmpty) {
      final types = item['included_types'] is List ? item['included_types'] as List : const [];
      final incIds = [for (final a in (item['included_appids'] is List ? item['included_appids'] as List : const [])) int.parse('$a')];
      if (types.isEmpty) return ('', null, incIds);
      found.addAll(types.map((t) => _storeTypes[t] ?? kindOther));
      ids.addAll(incIds);
      achVal = null;
    }
    for (final k in [kindGame, kindSoftware, kindDlc, kindDemo]) {
      if (found.contains(k)) return (k, achVal, ids);
    }
    return (kindOther, achVal, ids);
  }

  static Future<Object?> _storeJson(Uri url) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await client.getUrl(url);
      req.headers.set('User-Agent', 'SteamIdleAutomation (licenses)');
      final resp = await req.close().timeout(const Duration(seconds: 30));
      return jsonDecode(await resp.transform(utf8.decoder).join());
    } finally {
      client.close(force: true);
    }
  }

  static Future<Map<int, (String, bool?, List<int>)>> fetchPackageKinds(List<int> ids,
      {StoreJsonGet? get, Future<void> Function()? pause}) async {
    final out = <int, (String, bool?, List<int>)>{};
    for (var i = 0; i < ids.length; i += 50) {
      final chunk = ids.sublist(i, (i + 50).clamp(0, ids.length));
      final body = {
        'ids': [for (final p in chunk) {'packageid': p}],
        'context': {'language': 'english', 'country_code': 'US'},
        'data_request': {'include_included_items': true, 'include_basic_info': true},
      };
      try {
        final data = await (get ?? _storeJson)(Uri.https(
            'api.steampowered.com', '/IStoreBrowseService/GetItems/v1/', {'input_json': jsonEncode(body)}));
        final items = data is Map && data['response'] is Map ? (data['response'] as Map)['store_items'] : null;
        for (final it in (items is List ? items : const [])) {
          if (it is Map && it['id'] != null && it['success'] == 1) out[int.parse('${it['id']}')] = classifyItem(it);
        }
      } catch (_) {}
      if (i + 50 < ids.length) await (pause ?? () => Future.delayed(const Duration(milliseconds: 400)))();
    }
    return out;
  }

  /// Fills kind/achievements, asking Steam only for packages not in the 30-day cache (same file as Python).
  static Future<List<FreeLicense>> applyKinds(List<FreeLicense> list, String dataDir,
      {StoreJsonGet? get, Future<void> Function()? pause, double? now}) async {
    final t = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    final file = File(CacheDir.file(dataDir, kindCacheFile));
    var cache = <String, dynamic>{};
    try {
      final raw = jsonDecode(await file.readAsString());
      if (raw is Map) cache = Map<String, dynamic>.from(raw);
    } catch (_) {}
    final fresh = <int, Map>{};
    cache.forEach((k, v) {
      final id = int.tryParse(k);
      if (id != null && v is Map && v['t'] is num && t - (v['t'] as num) < kindTtlSeconds) fresh[id] = v;
    });
    final missing = [for (final l in list) if (!fresh.containsKey(l.packageId)) l.packageId];
    if (missing.isNotEmpty) {
      final got = await fetchPackageKinds(missing, get: get, pause: pause);
      got.forEach((id, v) => fresh[id] = {'k': v.$1, 'a': v.$2, 'ids': v.$3, 't': t});
      try {
        await SafeStore.atomicWriteJson(file.path, {for (final e in fresh.entries) '${e.key}': e.value},
            indent: null, keepBackup: false);
      } catch (_) {
        // Cache only; refetched next time (logged by SafeStore).
      }
    }
    for (final l in list) {
      final v = fresh[l.packageId];
      if (v == null) continue;
      l.kind = '${v['k'] ?? ''}';
      l.achievements = v['a'] is bool ? v['a'] as bool : null;
      l.appIds = [for (final a in (v['ids'] is List ? v['ids'] as List : const [])) int.parse('$a')];
    }
    return list;
  }

  static (RemoveResult, String) interpretRemove(int status, String body) {
    if (status == 401 || status == 403) return (RemoveResult.authError, 'HTTP $status');
    if (status != 200) return (RemoveResult.failed, 'HTTP $status');
    Object? data;
    try {
      data = jsonDecode(body);
    } catch (_) {
      return body.toLowerCase().contains('login')
          ? (RemoveResult.authError, 'not logged in')
          : (RemoveResult.failed, 'unexpected answer');
    }
    if (data is Map && (data['success'] == true || data['success'] == 1)) return (RemoveResult.removed, '');
    return (RemoveResult.failed, 'Steam answered success=${data is Map ? data['success'] : null}');
  }

  static String _cookies(AppConfig cfg) =>
      'sessionid=${cfg.freeSessionId}; steamLoginSecure=${cfg.freeSteamLoginSecure}';

  /// Reads the licenses page; `null` when Steam does not see a login.
  static Future<List<FreeLicense>?> fetch(AppConfig cfg,
      {Future<(int, String, String)> Function(Uri uri, String cookies)? get}) async {
    final uri = Uri.parse('$licensesUrl?l=english');
    final (status, body, finalUrl) = await (get ?? _get)(uri, _cookies(cfg));
    if (status != 200 || finalUrl.contains('/login') || !_sessionRe.hasMatch(body)) return null;
    return parsePage(body);
  }

  static Future<(RemoveResult, String)> remove(AppConfig cfg, int packageId,
      {Future<(int, String)> Function(Uri uri, String cookies, String body)? post}) async {
    if (!cfg.hasFreeSession) return (RemoveResult.authError, 'sessionid / steamLoginSecure missing');
    final body = 'sessionid=${Uri.encodeQueryComponent(cfg.freeSessionId)}&packageid=$packageId';
    try {
      final (status, text) = await (post ?? _post)(Uri.parse(removeUrl), _cookies(cfg), body);
      return interpretRemove(status, text);
    } catch (e) {
      return (RemoveResult.failed, '$e');
    }
  }

  static Future<(int, String, String)> _get(Uri uri, String cookies) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.getUrl(uri);
      req.headers.set(HttpHeaders.cookieHeader, cookies);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      final resp = await req.close().timeout(const Duration(seconds: 30));
      final text = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
      final last = resp.redirects.isNotEmpty ? resp.redirects.last.location.toString() : uri.toString();
      return (resp.statusCode, text, last);
    } finally {
      client.close(force: true);
    }
  }

  static Future<(int, String)> _post(Uri uri, String cookies, String body) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.postUrl(uri);
      req.followRedirects = false;
      req.headers.set(HttpHeaders.cookieHeader, cookies);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      req.headers.set(HttpHeaders.refererHeader, licensesUrl);
      req.headers.set('Origin', 'https://store.steampowered.com');
      req.headers.set('X-Requested-With', 'XMLHttpRequest');
      req.headers.contentType = ContentType('application', 'x-www-form-urlencoded', charset: 'utf-8');
      req.write(body);
      final resp = await req.close().timeout(const Duration(seconds: 20));
      return (resp.statusCode, await resp.transform(const Utf8Decoder(allowMalformed: true)).join());
    } finally {
      client.close(force: true);
    }
  }
}
