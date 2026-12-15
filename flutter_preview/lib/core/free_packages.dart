import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'config_store.dart';
import 'debug_log.dart';

class FreeCacheLoadResult {
  const FreeCacheLoadResult({
    required this.packages,
    required this.skippedCount,
    required this.claimedHistoryCount,
  });

  final List<PreviewFreePackage> packages;
  final int skippedCount;
  final int claimedHistoryCount;
}

class ClaimOutcome {
  const ClaimOutcome(this.status, this.detail, {this.resolvedSubId});

  /// 'ok' | 'owned' | 'rate_limited' | 'auth_error' | 'skipped' | 'error'
  final String status;
  final String detail;
  final int? resolvedSubId;
}

/// Steam Store Free Packages scan, filter & sort options (100% compatible with v1.x).
class FreeScanOptions {
  const FreeScanOptions({
    this.includeGames = true,
    this.includeDemos = false,
    this.includeDlc = true,
    this.includeSoftware = true,
    this.includeSoundtracks = false,
    this.includeMods = false,
    this.onlyAchievements = true,
    this.onlyTradingCards = false,
    this.skipOwned = true,
    this.sortBy = 'achievements_desc',
    this.searchTerm = '',
  });

  final bool includeGames;
  final bool includeDemos;
  final bool includeDlc;
  final bool includeSoftware;
  final bool includeSoundtracks;
  final bool includeMods;
  final bool onlyAchievements;
  final bool onlyTradingCards;
  final bool skipOwned;
  final String sortBy;
  final String searchTerm;

  bool get allTypesSelected =>
      includeGames &&
      includeDemos &&
      includeDlc &&
      includeSoftware &&
      includeSoundtracks &&
      includeMods;

  List<int> selectedCategory1() {
    final cats = <int>[];
    if (includeGames) cats.add(998);
    if (includeDemos) cats.add(10);
    if (includeDlc) cats.add(21);
    if (includeSoftware) cats.add(994);
    if (includeSoundtracks) cats.add(990);
    if (includeMods) cats.add(997);
    return cats;
  }

  List<int> selectedCategory2() {
    final feats = <int>[];
    if (onlyAchievements) feats.add(22);
    if (onlyTradingCards) feats.add(29);
    return feats;
  }

  Map<String, String> toStoreQueryParams({int start = 0, int count = 100}) {
    final params = <String, String>{
      'query': '',
      'start': '${start < 0 ? 0 : start}',
      'count': '${count.clamp(1, 100)}',
      'maxprice': 'free',
      'infinite': '1',
    };
    if (searchTerm.trim().isNotEmpty) {
      params['term'] = searchTerm.trim();
    }
    final s = sortBy.trim();
    if (s == 'Released_DESC' || s == 'appid_desc') {
      params['sort_by'] = 'Released_DESC';
    } else if (s == 'Reviews_DESC') {
      params['sort_by'] = 'Reviews_DESC';
    }
    if (!allTypesSelected) {
      final cats = selectedCategory1();
      if (cats.isNotEmpty) {
        params['category1'] = cats.join(',');
      }
    }
    final feats = selectedCategory2();
    if (feats.isNotEmpty) {
      params['category2'] = feats.join(',');
    }
    return params;
  }

  /// Infers a default `itemType` for items returned by a single-type Store scan.
  String inferredScanItemType(String name) {
    final lower = name.toLowerCase();
    if (lower.contains(' demo')) return 'demo';
    if (lower.contains(' soundtrack') || lower.contains(' ost')) return 'soundtrack';
    final cats = selectedCategory1();
    if (cats.length == 1) {
      return switch (cats.first) {
        10 => 'demo',
        21 => 'dlc',
        994 => 'software',
        990 => 'soundtrack',
        997 => 'mod',
        _ => 'game',
      };
    }
    return 'game';
  }
}

/// Pure-Dart Free Packages cache loader & Steam Store `AddFreeLicense` client.
/// 100% compatible with v1.2.1's `free_cache.json` and `claimed_free.json`.
class FreePackagesService {
  /// Filters and sorts a Free Packages catalog by search text, status tab,
  /// scan type/feature toggles, and the chosen sort order.
  static List<PreviewFreePackage> filterAndSort(
    List<PreviewFreePackage> catalog, {
    required FreeScanOptions options,
    String statusFilter = 'all', // 'all' | 'waiting' | 'claimed' | 'skipped' | 'cooldown'
    String searchQuery = '',
    int randomSeed = 42,
  }) {
    final q = searchQuery.trim().toLowerCase();
    final anyTypeEnabled = options.includeGames ||
        options.includeDemos ||
        options.includeDlc ||
        options.includeSoftware ||
        options.includeSoundtracks ||
        options.includeMods;

    final filtered = <PreviewFreePackage>[];
    for (final p in catalog) {
      if (q.isNotEmpty &&
          !p.name.toLowerCase().contains(q) &&
          !p.appid.toString().contains(q) &&
          !p.subid.toString().contains(q)) {
        continue;
      }

      // Status tab filter
      if (statusFilter == 'waiting' && p.state != FreePkgState.waiting && p.state != FreePkgState.claiming) {
        continue;
      } else if (statusFilter == 'claimed' && p.state != FreePkgState.claimed) {
        continue;
      } else if (statusFilter == 'skipped' && p.state != FreePkgState.skipped) {
        continue;
      } else if (statusFilter == 'cooldown' && p.state != FreePkgState.cooldown) {
        continue;
      } else if (statusFilter == 'all' && options.skipOwned && p.state == FreePkgState.claimed) {
        continue;
      }

      // Type filters (apply when at least one type toggle is active)
      if (anyTypeEnabled && !options.allTypesSelected) {
        final t = p.normalizedType;
        final allowed = switch (t) {
          'demo' => options.includeDemos,
          'dlc' => options.includeDlc,
          'software' => options.includeSoftware,
          'soundtrack' => options.includeSoundtracks,
          'mod' => options.includeMods,
          _ => options.includeGames,
        };
        if (!allowed) continue;
      }

      if (options.onlyAchievements && p.achievements <= 0) continue;
      if (options.onlyTradingCards && !p.hasTradingCards) continue;

      filtered.add(p);
    }

    int hashId(int id) => ((id * 2654435761) ^ randomSeed) & 0x7fffffff;
    int stateRank(FreePkgState s) => switch (s) {
          FreePkgState.claiming => 0,
          FreePkgState.waiting => 1,
          FreePkgState.cooldown => 2,
          FreePkgState.claimed => 3,
          FreePkgState.skipped => 4,
        };

    final sortKey = options.sortBy.trim();
    filtered.sort((a, b) {
      // Keep waiting/active items ahead of already claimed/skipped when viewing all,
      // unless user explicitly sorts purely by Name, AppID, or Random.
      final prioritizeOpen = statusFilter == 'all' &&
          (sortKey == 'achievements_desc' ||
              sortKey == 'achievements_asc' ||
              sortKey == 'status' ||
              sortKey.isEmpty ||
              sortKey == 'Reviews_DESC');
      if (prioritizeOpen) {
        final ra = stateRank(a.state) <= 2 ? 0 : 1;
        final rb = stateRank(b.state) <= 2 ? 0 : 1;
        if (ra != rb) return ra.compareTo(rb);
      }

      switch (sortKey) {
        case 'achievements_asc':
          final c = a.achievements.compareTo(b.achievements);
          return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'name_asc':
          return a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'name_desc':
          return b.name.toLowerCase().compareTo(a.name.toLowerCase());
        case 'appid_desc':
        case 'Released_DESC':
          final c = b.appid.compareTo(a.appid);
          return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'appid_asc':
          final c = a.appid.compareTo(b.appid);
          return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'status':
          final sr = stateRank(a.state).compareTo(stateRank(b.state));
          if (sr != 0) return sr;
          final ac = b.achievements.compareTo(a.achievements);
          return ac != 0 ? ac : a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'random':
          return hashId(a.appid != 0 ? a.appid : a.subid)
              .compareTo(hashId(b.appid != 0 ? b.appid : b.subid));
        default: // 'achievements_desc', '', 'Reviews_DESC'
          final ac = b.achievements.compareTo(a.achievements);
          return ac != 0 ? ac : a.name.toLowerCase().compareTo(b.name.toLowerCase());
      }
    });

    return filtered;
  }
  static Future<FreeCacheLoadResult> loadCachedPackages(
    String dataDir,
    Set<int> ownedAppIds,
  ) async {
    final cacheFile = File('$dataDir${Platform.pathSeparator}free_cache.json');
    final claimedFile = File('$dataDir${Platform.pathSeparator}claimed_free.json');

    final claimedAppIds = <int>{};
    final claimedSubIds = <int>{};
    final skippedReasons = <String, String>{};

    if (await claimedFile.exists()) {
      try {
        final raw = jsonDecode(await claimedFile.readAsString());
        if (raw is Map<String, dynamic>) {
          for (final a in (raw['appids'] as List? ?? const [])) {
            final id = int.tryParse(a.toString());
            if (id != null) claimedAppIds.add(id);
          }
          for (final s in (raw['subids'] as List? ?? const [])) {
            final id = int.tryParse(s.toString());
            if (id != null) claimedSubIds.add(id);
          }
          final sk = raw['skipped'];
          if (sk is Map) {
            for (final e in sk.entries) {
              final val = e.value;
              if (val is Map && val['reason'] != null) {
                skippedReasons[e.key.toString()] = val['reason'].toString();
              } else {
                skippedReasons[e.key.toString()] = val.toString();
              }
            }
          }
        }
      } catch (_) {}
    }

    if (!await cacheFile.exists()) {
      return FreeCacheLoadResult(
        packages: const [],
        skippedCount: skippedReasons.length,
        claimedHistoryCount: claimedAppIds.length,
      );
    }

    final pkgs = <PreviewFreePackage>[];
    try {
      final raw = jsonDecode(await cacheFile.readAsString());
      final itemsMap = (raw is Map<String, dynamic>) ? raw['items'] : null;
      final achCounts = (raw is Map<String, dynamic> && raw['achievement_counts'] is Map)
          ? (raw['achievement_counts'] as Map)
          : const <String, dynamic>{};

      if (itemsMap is Map) {
        for (final entry in itemsMap.entries) {
          final v = entry.value;
          if (v is! Map) continue;
          final appid = int.tryParse((v['appid'] ?? '').toString()) ?? 0;
          final subid = int.tryParse((v['subid'] ?? '').toString()) ?? 0;
          if (appid <= 0 && subid <= 0) continue;

          final name = (v['name'] ?? 'App $appid').toString();
          var ach = int.tryParse((v['achievements'] ?? '').toString()) ?? 0;
          if (ach <= 0 && appid > 0 && achCounts['$appid'] != null) {
            ach = int.tryParse(achCounts['$appid'].toString()) ?? 0;
          }
          final itemTypeRaw = (v['item_type'] ?? '').toString().toLowerCase().trim();
          final isDemo = itemTypeRaw == 'demo' || name.toLowerCase().contains(' demo');
          final itemType = itemTypeRaw.isNotEmpty
              ? itemTypeRaw
              : (isDemo ? 'demo' : 'game');
          final hasCards = v['has_trading_cards'] == true || v['trading_cards'] == true;

          final key = appid > 0 ? 'app:$appid' : 'sub:$subid';
          var state = FreePkgState.waiting;
          var detail = ach > 0 ? '$ach Achievements • Steam Store' : 'Steam Store';

          if (skippedReasons.containsKey(key)) {
            state = FreePkgState.skipped;
            detail = skippedReasons[key]!;
          } else if ((appid > 0 && (ownedAppIds.contains(appid) || claimedAppIds.contains(appid))) ||
              (subid > 0 && claimedSubIds.contains(subid))) {
            state = FreePkgState.claimed;
            detail = 'Bereits in Bibliothek';
          }

          pkgs.add(PreviewFreePackage(
            appid: appid,
            subid: subid,
            name: name,
            achievements: ach,
            isDemo: isDemo,
            itemType: itemType,
            hasTradingCards: hasCards,
            state: state,
            detail: detail,
          ));
        }
      }
    } catch (_) {}

    // Sort: waiting items with most achievements first, then claimed/skipped below
    pkgs.sort((a, b) {
      final sa = a.state == FreePkgState.waiting ? 0 : 1;
      final sb = b.state == FreePkgState.waiting ? 0 : 1;
      if (sa != sb) return sa.compareTo(sb);
      final ac = b.achievements.compareTo(a.achievements);
      if (ac != 0) return ac;
      return a.name.toLowerCase().compareTo(b.name.toLowerCase());
    });

    return FreeCacheLoadResult(
      packages: pkgs,
      skippedCount: skippedReasons.length,
      claimedHistoryCount: claimedAppIds.length,
    );
  }

  /// Resolves a free SubID from the Steam Store page and sends `AddFreeLicense`.
  static Future<ClaimOutcome> claimPackage(
    PreviewFreePackage pkg,
    AppConfig cfg,
  ) async {
    if (!cfg.hasFreeSession) {
      return const ClaimOutcome('auth_error', 'Keine Steam-Web-Session konfiguriert');
    }

    final cookieHeader =
        'sessionid=${cfg.freeSessionId}; steamLoginSecure=${cfg.freeSteamLoginSecure}; birthtime=631152001; lastagecheckage=1-0-1990; wants_mature_content=1';

    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      var subid = pkg.subid;
      if (subid <= 0 && pkg.appid > 0) {
        final storeUri = Uri.https('store.steampowered.com', '/app/${pkg.appid}/');
        final sReq = await client.getUrl(storeUri);
        sReq.headers.set(HttpHeaders.cookieHeader, cookieHeader);
        sReq.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
        final sResp = await sReq.close().timeout(const Duration(seconds: 12));
        final html = await sResp.transform(utf8.decoder).join();
        if (sResp.statusCode == 429) {
          return const ClaimOutcome('rate_limited', 'HTTP 429 (Store-Rate-Limit)');
        }
        if (html.contains('game_area_already_owned')) {
          return const ClaimOutcome('owned', 'Bereits in Steam-Bibliothek');
        }
        final m = RegExp(r'AddFreeLicense\(\s*(\d+)').firstMatch(html);
        if (m == null) {
          return const ClaimOutcome('skipped', 'Kein kostenloser SubID auf Store-Seite');
        }
        subid = int.tryParse(m.group(1)!) ?? 0;
      }

      if (subid <= 0) {
        return const ClaimOutcome('skipped', 'Fehlende SubID');
      }

      final uri = Uri.https('store.steampowered.com', '/checkout/addfreelicense');
      final req = await client.postUrl(uri);
      req.headers.set(HttpHeaders.cookieHeader, cookieHeader);
      req.headers.set(HttpHeaders.contentTypeHeader, 'application/x-www-form-urlencoded');
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      req.write('action=add_to_cart&sessionid=${Uri.encodeQueryComponent(cfg.freeSessionId)}&subid=$subid');

      final resp = await req.close().timeout(const Duration(seconds: 12));
      final body = await resp.transform(utf8.decoder).join();
      DebugLogger.instance.debug(
        'free',
        'AddFreeLicense subid=$subid appid=${pkg.appid} http=${resp.statusCode} bodyLen=${body.length}',
      );

      if (resp.statusCode == 401 || resp.statusCode == 403 || body.contains('/login/')) {
        return const ClaimOutcome('auth_error', 'Steam-Web-Session abgelaufen');
      }
      if (resp.statusCode == 429 || resp.statusCode == 500) {
        return ClaimOutcome('rate_limited', 'HTTP ${resp.statusCode} (Cooldown / abgelehnt)', resolvedSubId: subid);
      }
      if (resp.statusCode == 200 &&
          (body.contains('add_free_content_success') || body.contains('added to your account'))) {
        return ClaimOutcome('ok', 'SubID $subid hinzugefügt', resolvedSubId: subid);
      }
      if (body.contains('already in your Steam library') || body.contains('bereits in Ihrer Steam-Bibliothek')) {
        return ClaimOutcome('owned', 'Bereits in Bibliothek', resolvedSubId: subid);
      }
      return ClaimOutcome('rate_limited', 'HTTP ${resp.statusCode} (Cooldown möglich)', resolvedSubId: subid);
    } catch (e) {
      return ClaimOutcome('error', 'Netzwerkfehler: $e');
    } finally {
      client.close(force: true);
    }
  }

  /// Persists a claimed or skipped package into `claimed_free.json` (compatible with v1.2.1).
  static Future<void> recordHistory({
    required String dataDir,
    required PreviewFreePackage pkg,
    required bool claimed,
    String reason = '',
    String category = 'manual',
  }) async {
    if (dataDir.isEmpty) return;
    final file = File('$dataDir${Platform.pathSeparator}claimed_free.json');
    try {
      final map = <String, dynamic>{'appids': <int>[], 'subids': <int>[], 'skipped': <String, dynamic>{}};
      if (await file.exists()) {
        final raw = jsonDecode(await file.readAsString());
        if (raw is Map<String, dynamic>) {
          map.addAll(raw);
        }
      }
      final key = pkg.appid > 0 ? 'app:${pkg.appid}' : 'sub:${pkg.subid}';
      if (claimed) {
        final appids = (map['appids'] as List? ?? []).map((e) => int.tryParse(e.toString())).whereType<int>().toSet();
        final subids = (map['subids'] as List? ?? []).map((e) => int.tryParse(e.toString())).whereType<int>().toSet();
        if (pkg.appid > 0) appids.add(pkg.appid);
        if (pkg.subid > 0) subids.add(pkg.subid);
        map['appids'] = appids.toList()..sort();
        map['subids'] = subids.toList()..sort();
        if (map['skipped'] is Map) {
          (map['skipped'] as Map).remove(key);
        }
      } else {
        final skipped = (map['skipped'] is Map)
            ? Map<String, dynamic>.from(map['skipped'] as Map)
            : <String, dynamic>{};
        skipped[key] = {
          'name': pkg.name,
          'appid': pkg.appid > 0 ? pkg.appid : null,
          'subid': pkg.subid > 0 ? pkg.subid : null,
          'reason': reason,
          'category': category,
          'ts': DateTime.now().millisecondsSinceEpoch ~/ 1000,
        };
        map['skipped'] = skipped;
      }
      const encoder = JsonEncoder.withIndent('  ');
      await file.writeAsString('${encoder.convert(map)}\n');
    } catch (_) {}
  }

  /// Removes a package from the persisted `skipped` list in `claimed_free.json` (Unskip).
  static Future<void> unskipPackage(String dataDir, PreviewFreePackage pkg) async {
    if (dataDir.isEmpty) return;
    final file = File('$dataDir${Platform.pathSeparator}claimed_free.json');
    if (!await file.exists()) return;
    try {
      final raw = jsonDecode(await file.readAsString());
      if (raw is! Map<String, dynamic>) return;
      final key = pkg.appid > 0 ? 'app:${pkg.appid}' : 'sub:${pkg.subid}';
      if (raw['skipped'] is Map) {
        (raw['skipped'] as Map).remove(key);
        await file.writeAsString('${const JsonEncoder.withIndent('  ').convert(raw)}\n');
      }
    } catch (_) {}
  }

  /// Parses SubIDs pasted from SteamDB's Free Packages script or plain comma/line lists.
  static List<int> parseSubIdImport(String rawText) {
    final seen = <int>{};
    final out = <int>[];
    for (final m in RegExp(r'\b(\d{3,9})\b').allMatches(rawText)) {
      final id = int.tryParse(m.group(1)!);
      if (id != null && id > 0 && seen.add(id)) {
        out.add(id);
      }
    }
    return out;
  }

  /// Picks a brand-new random waiting candidate from the full catalog (excluding [excludeKeys])
  /// for deep cooldown sanity probing, preventing clusters of broken/geo-locked packages at
  /// the top of the list from deadlocking cooldown detection.
  static PreviewFreePackage? pickRandomDeepProbe(
    List<PreviewFreePackage> catalog, {
    required Set<String> excludeKeys,
    required Map<String, int> failCounts,
    math.Random? rng,
  }) {
    final pool = <PreviewFreePackage>[];
    for (final p in catalog) {
      if (p.state != FreePkgState.waiting) continue;
      final key = p.appid > 0 ? 'app:${p.appid}' : 'sub:${p.subid}';
      if (excludeKeys.contains(key)) continue;
      pool.add(p);
    }
    if (pool.isEmpty) return null;
    final fresh = pool.where((p) {
      final key = p.appid > 0 ? 'app:${p.appid}' : 'sub:${p.subid}';
      return (failCounts[key] ?? 0) == 0;
    }).toList();
    final src = fresh.isNotEmpty ? fresh : pool;
    final r = rng ?? math.Random();
    return src[r.nextInt(src.length)];
  }

  /// Evaluates a failed claim with a random deep sanity probe:
  /// - If [probeOutcome.status] == `'ok'` or `'owned'`, the account is NOT in cooldown:
  ///   increment [failCounts] for [original] and auto-skip once `>= maxItemRejections`.
  /// - Otherwise we are genuinely in Steam's 50/h cooldown: keep [original] retryable and
  ///   reset [probeItem] immediately back to `FreePkgState.waiting` at its original rank!
  static ({bool isRealCooldown, bool autoSkippedOriginal}) resolveRejectionWithProbe({
    required PreviewFreePackage original,
    required PreviewFreePackage? probeItem,
    required ClaimOutcome? probeOutcome,
    required Map<String, int> failCounts,
    int maxItemRejections = 3,
  }) {
    final origKey = original.appid > 0 ? 'app:${original.appid}' : 'sub:${original.subid}';

    // If random probe succeeded (or was owned), we are NOT rate-limited -> original is broken/geo-locked!
    if (probeOutcome != null && (probeOutcome.status == 'ok' || probeOutcome.status == 'owned')) {
      final count = (failCounts[origKey] ?? 0) + 1;
      failCounts[origKey] = count;
      if (count >= maxItemRejections) {
        original.state = FreePkgState.skipped;
        original.detail = '$maxItemRejections× von Steam abgelehnt (Auto-Skip)';
        return (isRealCooldown: false, autoSkippedOriginal: true);
      }
      original.state = FreePkgState.waiting;
      original.detail = 'Abgelehnt ($count/$maxItemRejections) – erneut prüfen';
      return (isRealCooldown: false, autoSkippedOriginal: false);
    }

    // Genuine 50/h cooldown: NEVER bury original, and reset failed random probe back to waiting!
    if (probeItem != null) {
      probeItem.state = FreePkgState.waiting;
      probeItem.detail = probeItem.achievements > 0
          ? '${probeItem.achievements} Achievements • Steam Store'
          : 'Steam Store';
    }
    original.state = FreePkgState.cooldown;
    return (isRealCooldown: true, autoSkippedOriginal: false);
  }

  /// Streams ALL free packages from Steam Store search matching [options] with
  /// automatic HTTP 429 recovery (never cuts off artificially at 6 pages or 20,000 items)
  /// and saves incrementally to `free_cache.json`.
  static Future<int> scanAllStorePackages({
    required String dataDir,
    required Set<int> existingAppIds,
    required void Function(List<PreviewFreePackage> newItems, int scannedTotal) onBatch,
    void Function(int page, int scannedTotal, int addedTotal)? onProgress,
    FreeScanOptions? options,
    bool Function()? isCancelled,
    int maxPages = 0, // 0 = ALL pages until Steam returns empty results!
  }) async {
    final opts = options ?? const FreeScanOptions();
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    var addedTotal = 0;
    final pendingSave = <PreviewFreePackage>[];
    final rowRe = RegExp(
      r'data-ds-appid="(\d+)"[\s\S]*?<span class="title">([^<]+)</span>',
    );
    var start = 0;
    var emptyPages = 0;
    var page = 0;
    var backoffSec = 2;

    try {
      while (true) {
        if (isCancelled != null && isCancelled()) break;
        if (maxPages > 0 && page >= maxPages) break;

        final uri = Uri.https(
          'store.steampowered.com',
          '/search/results/',
          opts.toStoreQueryParams(start: start, count: 100),
        );
        final req = await client.getUrl(uri);
        req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
        final resp = await req.close().timeout(const Duration(seconds: 15));

        if (resp.statusCode == 429 || resp.statusCode >= 500) {
          await resp.drain<void>();
          DebugLogger.instance.debug(
            'free',
            'Store scan HTTP ${resp.statusCode} at page=$page start=$start – backoff ${backoffSec}s',
          );
          await Future<void>.delayed(Duration(seconds: backoffSec));
          backoffSec = (backoffSec * 2).clamp(2, 30);
          continue;
        }
        backoffSec = 2;
        if (resp.statusCode != 200) break;

        final body = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
        final decoded = jsonDecode(body);
        final html = (decoded is Map && decoded['results_html'] is String)
            ? decoded['results_html'] as String
            : '';
        if (html.trim().isEmpty) {
          emptyPages++;
          if (emptyPages >= 2) break;
          start += 100;
          continue;
        }
        emptyPages = 0;

        final batch = <PreviewFreePackage>[];
        for (final m in rowRe.allMatches(html)) {
          final appid = int.tryParse(m.group(1)!) ?? 0;
          if (appid <= 0 || existingAppIds.contains(appid)) continue;
          existingAppIds.add(appid);
          final name = m.group(2)!.trim();
          final inferredType = opts.inferredScanItemType(name);
          batch.add(PreviewFreePackage(
            appid: appid,
            subid: 0,
            name: name,
            achievements: opts.onlyAchievements ? 1 : 0,
            isDemo: inferredType == 'demo',
            itemType: inferredType,
            hasTradingCards: opts.onlyTradingCards,
            detail: 'Live Steam Store Scan',
          ));
        }
        page++;
        if (batch.isNotEmpty) {
          addedTotal += batch.length;
          pendingSave.addAll(batch);
          onBatch(batch, existingAppIds.length);
          if (page % 5 == 0) {
            await _appendToFreeCache(dataDir, pendingSave);
            pendingSave.clear();
          }
        }
        onProgress?.call(page, existingAppIds.length, addedTotal);
        start += 100;
        await Future<void>.delayed(const Duration(milliseconds: 280));
      }
      if (pendingSave.isNotEmpty) {
        await _appendToFreeCache(dataDir, pendingSave);
        pendingSave.clear();
      }
    } catch (e) {
      DebugLogger.instance.debug('free', 'Store scan interrupted: $e');
    } finally {
      client.close(force: true);
    }
    return addedTotal;
  }

  static Future<void> _appendToFreeCache(String dataDir, List<PreviewFreePackage> batch) async {
    if (dataDir.isEmpty || batch.isEmpty) return;
    final file = File('$dataDir${Platform.pathSeparator}free_cache.json');
    try {
      final root = <String, dynamic>{'items': <String, dynamic>{}};
      if (await file.exists()) {
        final decoded = jsonDecode(await file.readAsString());
        if (decoded is Map<String, dynamic>) root.addAll(decoded);
      }
      final items = (root['items'] is Map)
          ? Map<String, dynamic>.from(root['items'] as Map)
          : <String, dynamic>{};
      for (final p in batch) {
        final k = 'app:${p.appid}';
        items.putIfAbsent(k, () => {
              'appid': p.appid,
              'subid': p.subid > 0 ? p.subid : null,
              'name': p.name,
              'achievements': p.achievements > 0 ? p.achievements : null,
              'item_type': p.normalizedType,
              'has_trading_cards': p.hasTradingCards,
            });
      }
      root['items'] = items;
      await file.writeAsString(jsonEncode(root));
    } catch (_) {}
  }
}
