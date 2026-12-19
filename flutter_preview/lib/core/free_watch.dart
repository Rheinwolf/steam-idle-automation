import 'dart:convert';
import 'dart:io';

import '../models.dart';
import 'free_packages.dart';
import 'safe_store.dart';

/// Watcher mode for limited-time free giveaways (#13 of the comparison checklist).
///
/// Same rules as the Python app's `free_watch.py`: every few hours ask the Steam Store
/// for paid items that are 100 % off right now (`maxprice=free` + `specials=1`, so
/// free-to-play titles stay out) and claim the ones the account does not own yet.
/// The state lives in `free_watch.json`, shared with the Python app.
class FreeWatch {
  FreeWatch._();

  static const int hoursMax = 168;
  static const int seenMax = 500;
  static const int historyMax = 50;

  static Map<String, String> queryParams({int start = 0, int count = 100}) => {
        'query': '',
        'start': '${start < 0 ? 0 : start}',
        'count': '${count.clamp(1, 100)}',
        'maxprice': 'free',
        'specials': '1',
        'infinite': '1',
      };

  static final RegExp _rowRe = RegExp(
    r'<a\b([^>]*\bclass="[^"]*\bsearch_result_row\b[^"]*"[^>]*)>([\s\S]*?)</a>',
    caseSensitive: false,
  );
  static final RegExp _appRe = RegExp(r'\bdata-ds-appid="([\d,]+)"');
  static final RegExp _pkgRe = RegExp(r'\bdata-ds-packageid="([\d,]+)"');
  static final RegExp _titleRe = RegExp(r'<span\s+class="title"[^>]*>([\s\S]*?)</span>', caseSensitive: false);

  /// Rows of one search page as packages (AppID, optional SubID, name).
  static List<PreviewFreePackage> parseResults(String html) {
    final out = <PreviewFreePackage>[];
    final seen = <String>{};
    for (final m in _rowRe.allMatches(html)) {
      final attrs = m.group(1) ?? '';
      final appid = int.tryParse((_appRe.firstMatch(attrs)?.group(1) ?? '').split(',').first.trim()) ?? 0;
      final subid = int.tryParse((_pkgRe.firstMatch(attrs)?.group(1) ?? '').split(',').first.trim()) ?? 0;
      if (appid <= 0 && subid <= 0) continue;
      final key = appid > 0 ? 'app:$appid' : 'sub:$subid';
      if (!seen.add(key)) continue;
      final title = _titleRe.firstMatch(m.group(2) ?? '')?.group(1);
      final name = title != null ? FreePackagesService.cleanHtmlName(title) : '';
      out.add(PreviewFreePackage(
        appid: appid,
        subid: subid,
        name: name.isNotEmpty ? name : 'App $appid',
        achievements: -1,
        isDemo: false,
        detail: 'Gratis-Aktion (−100 %)',
      ));
    }
    return out;
  }

  static String keyOf(PreviewFreePackage p) => p.appid > 0 ? 'app:${p.appid}' : 'sub:${p.subid}';

  /// Asks the Steam Store which giveaways run right now (usually a handful).
  static Future<List<PreviewFreePackage>> findGiveaways({
    Future<String> Function(Uri uri)? fetch,
    int maxPages = 3,
  }) async {
    final get = fetch ?? _httpGet;
    final found = <PreviewFreePackage>[];
    final seen = <String>{};
    var start = 0;
    for (var page = 0; page < (maxPages < 1 ? 1 : maxPages); page++) {
      final uri = Uri.https('store.steampowered.com', '/search/results/', queryParams(start: start));
      final decoded = jsonDecode(await get(uri));
      final html = decoded is Map && decoded['results_html'] is String ? decoded['results_html'] as String : '';
      final rows = parseResults(html);
      for (final p in rows) {
        if (seen.add(keyOf(p))) found.add(p);
      }
      final total = decoded is Map ? int.tryParse('${decoded['total_count'] ?? 0}') ?? 0 : 0;
      start += 100;
      if (rows.isEmpty || start >= total) break;
    }
    return found;
  }

  static Future<String> _httpGet(Uri uri) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.getUrl(uri);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      req.headers.set(HttpHeaders.acceptHeader, 'application/json');
      final resp = await req.close().timeout(const Duration(seconds: 20));
      final body = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
      if (resp.statusCode != 200) throw HttpException('HTTP ${resp.statusCode}', uri: uri);
      return body;
    } finally {
      client.close(force: true);
    }
  }

  /// Giveaways worth claiming: not owned, not claimed before, not skipped before.
  static List<PreviewFreePackage> selectNew(
    List<PreviewFreePackage> items, {
    required Set<int> claimedAppIds,
    required Set<int> claimedSubIds,
    required Set<String> skippedKeys,
    Set<int> ownedAppIds = const {},
  }) {
    return items.where((p) {
      if (p.appid > 0 && (ownedAppIds.contains(p.appid) || claimedAppIds.contains(p.appid))) return false;
      if (p.subid > 0 && claimedSubIds.contains(p.subid)) return false;
      if (skippedKeys.contains(keyOf(p))) return false;
      return true;
    }).toList();
  }

  /// Claimed AppIDs/SubIDs and skipped keys from `claimed_free.json`.
  static Future<({Set<int> apps, Set<int> subs, Set<String> skipped})> loadClaimed(String dataDir) async {
    final apps = <int>{};
    final subs = <int>{};
    final skipped = <String>{};
    try {
      final file = File('$dataDir${Platform.pathSeparator}claimed_free.json');
      if (await file.exists()) {
        final raw = jsonDecode(await file.readAsString());
        if (raw is Map) {
          for (final e in (raw['appids'] as List? ?? const [])) {
            final v = int.tryParse('$e');
            if (v != null) apps.add(v);
          }
          for (final e in (raw['subids'] as List? ?? const [])) {
            final v = int.tryParse('$e');
            if (v != null) subs.add(v);
          }
          if (raw['skipped'] is Map) skipped.addAll((raw['skipped'] as Map).keys.map((k) => '$k'));
        }
      }
    } catch (_) {}
    return (apps: apps, subs: subs, skipped: skipped);
  }

  static int normalizeHours(Object? value) {
    final v = value is num ? value.toInt() : int.tryParse('${value ?? ''}'.trim()) ?? 0;
    return v.clamp(0, hoursMax);
  }
}

class FreeWatchState {
  FreeWatchState({this.lastCheck = 0, List<String>? seen, List<Map<String, dynamic>>? history})
      : seen = seen ?? <String>[],
        history = history ?? <Map<String, dynamic>>[];

  /// Unix seconds of the last finished check.
  double lastCheck;
  final List<String> seen;
  final List<Map<String, dynamic>> history;

  static double nowSeconds() => DateTime.now().millisecondsSinceEpoch / 1000.0;

  bool isDue(int hours, {double? now}) => hours > 0 && (now ?? nowSeconds()) - lastCheck >= hours * 3600.0;

  double nextCheckAt(int hours) => hours > 0 ? lastCheck + hours * 3600.0 : 0;

  /// Stores a finished check; returns the packages not seen in earlier checks.
  List<PreviewFreePackage> remember(List<PreviewFreePackage> items, Map<String, String> results, {double? now}) {
    final n = now ?? nowSeconds();
    lastCheck = n;
    final known = seen.toSet();
    final fresh = <PreviewFreePackage>[];
    for (final p in items) {
      final k = FreeWatch.keyOf(p);
      if (known.add(k)) {
        fresh.add(p);
        seen.add(k);
      }
      final r = results[k];
      if (r != null) history.add({'key': k, 'name': p.name, 'time': n, 'result': r});
    }
    if (seen.length > FreeWatch.seenMax) seen.removeRange(0, seen.length - FreeWatch.seenMax);
    if (history.length > FreeWatch.historyMax) history.removeRange(0, history.length - FreeWatch.historyMax);
    return fresh;
  }

  Map<String, dynamic> toJson() => {'last_check': lastCheck, 'seen': seen, 'history': history};

  static FreeWatchState fromJson(Object? raw) {
    if (raw is! Map) return FreeWatchState();
    final last = raw['last_check'];
    return FreeWatchState(
      lastCheck: last is num ? last.toDouble() : double.tryParse('${last ?? ''}') ?? 0,
      seen: (raw['seen'] as List? ?? const []).map((e) => '$e').toList(),
      history: (raw['history'] as List? ?? const [])
          .whereType<Map>()
          .map((m) => Map<String, dynamic>.from(m))
          .toList(),
    );
  }

  static File _file(String dataDir) => File('$dataDir${Platform.pathSeparator}free_watch.json');

  static Future<FreeWatchState> load(String dataDir) async {
    try {
      final f = _file(dataDir);
      if (await f.exists()) return fromJson(jsonDecode(await f.readAsString()));
    } catch (_) {}
    return FreeWatchState();
  }

  Future<void> save(String dataDir) async {
    if (dataDir.isEmpty) return;
    try {
      await SafeStore.atomicWriteJson(_file(dataDir).path, toJson());
    } catch (_) {
      // Logged by SafeStore; the watcher state is saved again after the next check.
    }
  }
}
