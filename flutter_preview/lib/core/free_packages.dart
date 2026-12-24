import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'claim_window.dart';
import 'config_store.dart';
import 'debug_log.dart';
import 'free_filter.dart';
import 'play_history.dart';
import 'purchase_result.dart';
import 'cache_store.dart';
import 'safe_store.dart';
import 'cache_dir.dart';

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
  /// | 'offline' (Steam was never reached: no internet – retry the same package later)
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
    this.includePlaytests = false,
    this.onlyAchievements = true,
    this.onlyTradingCards = false,
    this.skipOwned = true,
    this.sortBy = 'achievements_desc',
    this.searchTerm = '',
    this.storeSortBy = '',
  });

  final bool includeGames;
  final bool includeDemos;
  final bool includeDlc;
  final bool includeSoftware;
  final bool includeSoundtracks;
  final bool includeMods;
  /// v3.9.4: a kind of its own; never part of "all types", because joining is no licence claim.
  final bool includePlaytests;
  final bool onlyAchievements;
  final bool onlyTradingCards;
  final bool skipOwned;
  final String sortBy;
  final String searchTerm;
  /// Explicit Store order ('' = derive from the list sort / relevance).
  final String storeSortBy;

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
    if (includePlaytests) cats.add(989);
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
    final s = storeSortBy.trim().isNotEmpty ? storeSortBy.trim() : sortBy.trim();
    if (s == 'Released_DESC' || s == 'appid_desc') {
      params['sort_by'] = 'Released_DESC';
    } else if (s == 'Reviews_DESC') {
      params['sort_by'] = 'Reviews_DESC';
    }
    // Playtests hang on their base game, and most of those cost money: 4,180 instead of 479.
    if (includePlaytests) params.remove('maxprice');
    if (includePlaytests || !allTypesSelected) {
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

  /// v3.7.7: every kind, the ones this filter shows first. The Free Packages cache scans
  /// each kind on its own (so every item knows its kind) and the filter only picks what is
  /// shown – switching demos on shows them at once, no new Store scan.
  static const kinds = ['games', 'dlc', 'software', 'mods', 'soundtracks', 'demos', 'playtests'];

  bool includesKind(String kind) => switch (kind) {
        'games' => includeGames,
        'dlc' => includeDlc,
        'software' => includeSoftware,
        'mods' => includeMods,
        'soundtracks' => includeSoundtracks,
        'playtests' => includePlaytests,
        _ => includeDemos,
      };

  List<String> kindScanOrder() => [
        for (final k in kinds) if (includesKind(k)) k,
        for (final k in kinds) if (!includesKind(k)) k,
      ];

  /// This filter with exactly one content kind switched on.
  FreeScanOptions onlyKind(String kind) => FreeScanOptions(
        includeGames: kind == 'games',
        includeDemos: kind == 'demos',
        includeDlc: kind == 'dlc',
        includeSoftware: kind == 'software',
        includeSoundtracks: kind == 'soundtracks',
        includeMods: kind == 'mods',
        includePlaytests: kind == 'playtests',
        onlyAchievements: onlyAchievements,
        onlyTradingCards: onlyTradingCards,
        skipOwned: skipOwned,
        sortBy: sortBy,
        searchTerm: searchTerm,
        storeSortBy: storeSortBy,
      );

  /// This scan lists playtests: the store rows name their base games.
  bool get playtestsOnly => includePlaytests && selectedCategory1().length == 1;

  /// Infers a default `itemType` for items returned by a single-type Store scan.
  String inferredScanItemType(String name) {
    if (playtestsOnly) return 'playtest';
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
  static final RegExp _htmlTagRe = RegExp(r'<[^>]+>');
  static final RegExp _numEntityRe = RegExp(r'&#(?:x([0-9a-fA-F]+)|(\d+));');
  static final RegExp _multiWsRe = RegExp(r'[\s\u00A0]+');
  static const Map<String, String> _namedEntities = {
    '&amp;': '&',
    '&quot;': '"',
    '&apos;': "'",
    '&lt;': '<',
    '&gt;': '>',
    '&nbsp;': ' ',
    '&ndash;': '–',
    '&mdash;': '—',
    '&trade;': '™',
    '&reg;': '®',
    '&copy;': '©',
    '&hellip;': '…',
    '&lsquo;': '‘',
    '&rsquo;': '’',
    '&ldquo;': '“',
    '&rdquo;': '”',
    '&times;': '×',
    '&middot;': '·',
    '&bull;': '•',
  };

  /// Decodes HTML entities (`&amp;`, `&quot;`, `&#39;`, `&#x2019;`, …), strips
  /// stray tags, and normalizes non-breaking/control whitespace in Steam titles.
  static String cleanHtmlName(String raw) {
    var s = raw.replaceAll(_htmlTagRe, '');
    // Run twice to catch double-encoded entities like `&amp;quot;`
    for (var pass = 0; pass < 2; pass++) {
      var changed = false;
      _namedEntities.forEach((entity, replacement) {
        if (s.contains(entity)) {
          s = s.replaceAll(entity, replacement);
          changed = true;
        }
      });
      final decodedNum = s.replaceAllMapped(_numEntityRe, (m) {
        final code = m.group(1) != null
            ? int.tryParse(m.group(1)!, radix: 16)
            : int.tryParse(m.group(2)!);
        if (code == null || code <= 0 || code > 0x10FFFF) return m.group(0)!;
        return String.fromCharCode(code);
      });
      if (decodedNum != s) {
        s = decodedNum;
        changed = true;
      }
      if (!changed) break;
    }
    return s.replaceAll(_multiWsRe, ' ').trim();
  }

  static final RegExp _leadingJunkRe = RegExp(r'^[^\p{L}\p{N}]+', unicode: true);

  /// Sort key for titles: case-insensitive and without leading quotes, symbols
  /// or emoji, so `"Dota 2"` sorts under D and not before A.
  static String sortableName(String name) {
    final lower = name.toLowerCase().trim();
    final stripped = lower.replaceFirst(_leadingJunkRe, '');
    return stripped.isEmpty ? lower : stripped;
  }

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
        options.includeMods ||
        options.includePlaytests;

    final filtered = <PreviewFreePackage>[];
    for (final p in catalog) {
      if (q.isNotEmpty &&
          !p.name.toLowerCase().contains(q) &&
          !p.filterAppid.toString().contains(q) &&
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

      // Playtests are never part of "all types": only their own switch shows them.
      if (p.isPlaytest && !options.includePlaytests) continue;

      // Type filters (apply when at least one type toggle is active)
      if (anyTypeEnabled && !options.allTypesSelected) {
        final t = p.normalizedType;
        final allowed = switch (t) {
          'demo' => options.includeDemos,
          'dlc' => options.includeDlc,
          'software' => options.includeSoftware,
          'soundtrack' => options.includeSoundtracks,
          'mod' => options.includeMods,
          'playtest' => options.includePlaytests,
          _ => options.includeGames,
        };
        if (!allowed) continue;
      }

      // (the store search already applied both to a playtest's base game)
      if (options.onlyAchievements && p.achievements <= 0 && !p.isPlaytest) continue;
      if (options.onlyTradingCards && !p.hasTradingCards && !p.isPlaytest) continue;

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
    // Pre-compute name keys once (sorting 60k+ rows calls compare ~1M times).
    final nameKeys = <PreviewFreePackage, String>{
      for (final p in filtered) p: sortableName(p.name),
    };
    int byName(PreviewFreePackage a, PreviewFreePackage b) {
      final c = nameKeys[a]!.compareTo(nameKeys[b]!);
      return c != 0 ? c : a.filterAppid.compareTo(b.filterAppid);
    }

    // Unknown achievement counts (-1, still loading) always sort below known ones.
    int achDesc(PreviewFreePackage a, PreviewFreePackage b) {
      final c = b.achievements.compareTo(a.achievements);
      return c != 0 ? c : byName(a, b);
    }

    filtered.sort((a, b) {
      switch (sortKey) {
        case 'achievements_asc':
          // Known counts > 0 ascending (1, 2, 3 …), then 0, then still unknown.
          int bucket(int n) => n > 0 ? 0 : (n == 0 ? 1 : 2);
          final bc = bucket(a.achievements).compareTo(bucket(b.achievements));
          if (bc != 0) return bc;
          final c = a.achievements.compareTo(b.achievements);
          return c != 0 ? c : byName(a, b);
        case 'name_asc':
          return byName(a, b);
        case 'name_desc':
          return byName(b, a);
        case 'appid_desc':
        case 'Released_DESC':
          return b.filterAppid.compareTo(a.filterAppid);
        case 'appid_asc':
          return a.filterAppid.compareTo(b.filterAppid);
        case 'status':
          final sr = stateRank(a.state).compareTo(stateRank(b.state));
          return sr != 0 ? sr : achDesc(a, b);
        case 'random':
          final r = hashId(a.filterAppid != 0 ? a.filterAppid : a.subid)
              .compareTo(hashId(b.filterAppid != 0 ? b.filterAppid : b.subid));
          return r != 0 ? r : a.subid.compareTo(b.subid);
        default: // 'achievements_desc', '', 'Reviews_DESC'
          return achDesc(a, b);
      }
    });

    return filtered;
  }
  /// v4.1.0: read in the background, tens of thousands of entries stopped the window.
  static Future<FreeCacheLoadResult> loadCachedPackages(String dataDir, Set<int> ownedAppIds) =>
      _loadCachedInBackground(dataDir, CacheDir.file(dataDir, 'free_cache.json'), ownedAppIds);

  static Future<FreeCacheLoadResult> _loadCachedInBackground(String dataDir, String cachePath, Set<int> owned) =>
      CacheStore.inBackground(() => _loadCachedPackages(dataDir, cachePath, owned));

  static Future<FreeCacheLoadResult> _loadCachedPackages(
    String dataDir,
    String cachePath,
    Set<int> ownedAppIds,
  ) async {
    final cacheFile = File(cachePath);
    final claimedFile = File('$dataDir${Platform.pathSeparator}claimed_free.json');

    final claimedAppIds = <int>{};
    final claimedSubIds = <int>{};
    final skippedReasons = <String, String>{};
    final playtests = <int, String>{};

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
          final pt = raw['playtests'];
          if (pt is Map) {
            for (final e in pt.entries) {
              final id = int.tryParse('${e.key}');
              if (id != null && e.value is Map) playtests[id] = '${(e.value as Map)['state']}';
            }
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

    if (!CacheStore.exists(cacheFile.path) && !await cacheFile.exists()) {
      return FreeCacheLoadResult(
        packages: const [],
        skippedCount: skippedReasons.length,
        claimedHistoryCount: claimedAppIds.length,
      );
    }

    final pkgs = <PreviewFreePackage>[];
    var repairedCacheNames = false;
    try {
      final raw = CacheStore.load(cacheFile.path); // v3.7.4: steam_cache.db
      if (raw == null) throw const FormatException('no free cache');
      final itemsMap = raw['items'];
      // v1.x stores achievement counts under `achievements`; support legacy `achievement_counts` too!
      final achMap = <String, dynamic>{};
      {
        if (raw['achievement_counts'] is Map) {
          achMap.addAll(Map<String, dynamic>.from(raw['achievement_counts'] as Map));
        }
        if (raw['achievements'] is Map) {
          achMap.addAll(Map<String, dynamic>.from(raw['achievements'] as Map));
        }
      }

      if (itemsMap is Map) {
        for (final entry in itemsMap.entries) {
          final v = entry.value;
          if (v is! Map) continue;
          final appid = int.tryParse((v['appid'] ?? '').toString()) ?? 0;
          final subid = int.tryParse((v['subid'] ?? '').toString()) ?? 0;
          final playtestOf = int.tryParse('${v['playtest_of'] ?? ''}') ?? 0;
          if (appid <= 0 && subid <= 0 && playtestOf <= 0) continue;

          final shownId = appid > 0 ? appid : playtestOf;
          final rawName = (v['name'] ?? 'App $shownId').toString();
          final name = cleanHtmlName(rawName);
          if (name.isNotEmpty && name != rawName) {
            v['name'] = name;
            repairedCacheNames = true;
          }
          final finalName = name.isNotEmpty ? name : 'App $shownId';

          // Distinguish known count (>= 0) from unchecked (-1)
          var ach = -1;
          final itemAch = v['achievements'];
          if (itemAch != null) {
            final parsed = int.tryParse(itemAch.toString());
            if (parsed != null && parsed >= 0) ach = parsed;
          }
          if (ach < 0 && appid > 0 && achMap['$appid'] != null) {
            final parsed = int.tryParse(achMap['$appid'].toString());
            if (parsed != null && parsed >= 0) ach = parsed;
          }
          final itemTypeRaw = (v['item_type'] ?? '').toString().toLowerCase().trim();
          final isDemo = itemTypeRaw == 'demo' || finalName.toLowerCase().contains(' demo');
          final itemType = itemTypeRaw.isNotEmpty
              ? itemTypeRaw
              : (isDemo ? 'demo' : 'game');
          final hasCards = v['has_trading_cards'] == true || v['trading_cards'] == true;

          final key = appid > 0 ? 'app:$appid' : (playtestOf > 0 ? 'pt:$playtestOf' : 'sub:$subid');
          var state = FreePkgState.waiting;
          var detail = ach > 0
              ? '$ach Achievements • Steam Store'
              : (ach == 0 ? 'Ohne Achievements • Steam Store' : 'Steam Store');

          if (skippedReasons.containsKey(key)) {
            state = FreePkgState.skipped;
            detail = skippedReasons[key]!;
          } else if (playtestOf > 0 && playtests.containsKey(playtestOf)) {
            state = FreePkgState.claimed;
            detail = playtests[playtestOf] == 'granted' ? playtestGrantedText : playtestRequestedText;
          } else if ((appid > 0 && (ownedAppIds.contains(appid) || claimedAppIds.contains(appid))) ||
              (subid > 0 && claimedSubIds.contains(subid))) {
            state = FreePkgState.claimed;
            detail = 'Bereits in Bibliothek';
          }

          pkgs.add(PreviewFreePackage(
            appid: appid,
            subid: subid,
            name: finalName,
            achievements: ach,
            isDemo: isDemo,
            itemType: itemType,
            hasTradingCards: hasCards,
            playtestOf: appid > 0 ? 0 : playtestOf,
            state: state,
            detail: detail,
          ));
        }
      }
      // Persist repaired HTML-entity names back to free_cache.json cleanly once
      if (repairedCacheNames) {
        try {
          CacheStore.save(cacheFile.path, raw);
        } catch (_) {
          // Cache only: the repaired names are simply repaired again on the next load (logged by SafeStore).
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

  /// Parses the licenses page fetched with the session cookies.
  /// Returns `(ok, accountNameOrReason)` like the Python app's `verify_session`.
  static (bool, String) parseSessionCheck(String html, {String finalUrl = ''}) {
    if (finalUrl.toLowerCase().contains('/login')) {
      return (false, 'zur Login-Seite umgeleitet (Cookies abgelaufen)');
    }
    if (!html.contains('account_pulldown')) {
      return (false, 'nicht eingeloggt (Cookies abgelaufen oder ungültig)');
    }
    final m = RegExp(r'id="account_pulldown"[^>]*>([^<]+)<').firstMatch(html);
    final name = m == null ? 'Steam' : cleanHtmlName(m.group(1)!.trim());
    return (true, name.isEmpty ? 'Steam' : name);
  }

  /// Hosts probed to tell "my internet is down" apart from "this one request failed".
  /// Only Steam's own servers: if none of them answers, claiming is impossible anyway.
  static const List<String> connectivityUrls = [
    'https://store.steampowered.com/favicon.ico',
    'https://api.steampowered.com/',
    'https://steamcommunity.com/favicon.ico',
  ];

  /// True for errors where Steam was never reached (DNS, timeout, connection refused/reset, TLS).
  static bool isNetworkError(Object e) =>
      e is SocketException || e is TimeoutException || e is HttpException || e is TlsException;

  /// True when at least one Steam host answers at all (any HTTP status counts).
  static Future<bool> internetAvailable({Duration timeout = const Duration(seconds: 6)}) async {
    for (final url in connectivityUrls) {
      final client = HttpClient()..connectionTimeout = timeout;
      try {
        final req = await client.getUrl(Uri.parse(url)).timeout(timeout);
        req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
        final resp = await req.close().timeout(timeout);
        await resp.drain<void>().timeout(timeout, onTimeout: () {});
        return true;
      } catch (_) {
        continue;
      } finally {
        client.close(force: true);
      }
    }
    DebugLogger.instance.debug('free', 'internetAvailable: no Steam host reachable -> offline');
    return false;
  }

  /// "Session prüfen": checks whether the stored `sessionid` +
  /// `steamLoginSecure` cookies are still logged in at the Steam Store.
  static Future<(bool, String)> verifySession({
    required String sessionId,
    required String steamLoginSecure,
  }) async {
    if (sessionId.trim().isEmpty || steamLoginSecure.trim().isEmpty) {
      return (false, 'sessionid / steamLoginSecure fehlen – bitte Steam-Login nutzen');
    }
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.getUrl(Uri.https('store.steampowered.com', '/account/licenses/'));
      req.followRedirects = true;
      req.headers.set(HttpHeaders.cookieHeader,
          'sessionid=${sessionId.trim()}; steamLoginSecure=${steamLoginSecure.trim()}');
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      req.headers.set(HttpHeaders.refererHeader, 'https://store.steampowered.com/');
      final resp = await req.close().timeout(const Duration(seconds: 20));
      final html = await resp.transform(utf8.decoder).join();
      final finalUrl = resp.redirects.isEmpty ? '' : resp.redirects.last.location.toString();
      if (resp.statusCode >= 400) return (false, 'HTTP ${resp.statusCode}');
      return parseSessionCheck(html, finalUrl: finalUrl);
    } catch (e) {
      return (false, 'Netzwerkfehler: $e');
    } finally {
      client.close(force: true);
    }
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
          return ClaimOutcome('skipped', describeStorePageWithoutFreeSub(html));
        }
        subid = int.tryParse(m.group(1)!) ?? 0;
      }

      if (subid <= 0) {
        return const ClaimOutcome('skipped', 'Fehlende SubID');
      }

      final lang = steamLanguageParam();
      final sid = Uri.encodeQueryComponent(cfg.freeSessionId);

      Future<ClaimOutcome> post(Uri uri, String body) async {
        final req = await client.postUrl(uri);
        req.followRedirects = false;
        req.headers.set(HttpHeaders.cookieHeader, cookieHeader);
        req.headers.set(HttpHeaders.contentTypeHeader, 'application/x-www-form-urlencoded; charset=UTF-8');
        req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
        req.headers.set(HttpHeaders.refererHeader, 'https://store.steampowered.com/account/licenses/');
        req.headers.set('Origin', 'https://store.steampowered.com');
        req.headers.set('X-Requested-With', 'XMLHttpRequest');
        req.write(body);
        final resp = await req.close().timeout(const Duration(seconds: 15));
        final text = await resp.transform(utf8.decoder).join();
        final location = resp.headers.value(HttpHeaders.locationHeader) ?? '';
        DebugLogger.instance.debug(
          'free',
          'AddFreeLicense ${uri.path} subid=$subid appid=${pkg.appid} http=${resp.statusCode} bodyLen=${text.length}',
        );
        return interpretClaimResponse(resp.statusCode, text, finalUrl: location, subid: subid);
      }

      // 1) Same endpoint as Steam's own "Add to account" button (answers with a result code).
      var out = await post(
        Uri.parse('https://store.steampowered.com/freelicense/addfreelicense/$subid?l=$lang'),
        'ajax=true&sessionid=$sid',
      );
      // 2) Fallback: checkout page (answers with an HTML page in the chosen language).
      if ((out.status == 'error' || out.status == 'rate_limited') && !out.detail.contains('(code ')) {
        out = await post(
          Uri.parse('https://store.steampowered.com/checkout/addfreelicense?l=$lang'),
          'action=add_to_cart&sessionid=$sid&subid=$subid',
        );
      }

      // HTTP 403 while the login is still valid = Steam refuses this one package
      // (region lock / retired). Before v3.0.3 this was taken for "logged out" and
      // caused an endless re-login loop.
      if (out.status == 'auth_error' && out.detail.startsWith('HTTP 403')) {
        final (ok, _) = await verifySession(
          sessionId: cfg.freeSessionId,
          steamLoginSecure: cfg.freeSteamLoginSecure,
        );
        if (ok) return ClaimOutcome('skipped', forbiddenDetail(), resolvedSubId: subid);
      }
      // Logged in, yet Steam sends the claim to its login page: that is how Steam refuses
      // activations past its limit (3.4.8). Taking it for an expired login made the app renew
      // the session over and over.
      if (out.status == 'auth_error' && out.detail.contains('(Login')) {
        final (ok, _) = await verifySession(
          sessionId: cfg.freeSessionId,
          steamLoginSecure: cfg.freeSteamLoginSecure,
        );
        if (ok) return ClaimOutcome('rate_limited', loginRedirectLimitDetail(), resolvedSubId: subid);
      }
      return out;
    } catch (e) {
      if (isNetworkError(e)) {
        // Never an item problem: the caller waits for the internet and retries this package.
        return ClaimOutcome('offline', 'Netzwerkfehler: $e');
      }
      return ClaimOutcome('error', 'Netzwerkfehler: $e');
    } finally {
      client.close(force: true);
    }
  }

  // -- playtests (v3.9.4) --------------------------------------------------------
  static const String playtestGrantedText = 'Playtest beigetreten – er liegt in deiner Bibliothek';
  static const String playtestRequestedText = 'Zugang angefragt – der Entwickler lässt Spieler rein';
  static const String playtestDoneText = 'Auf der Store-Seite schon beigetreten oder angefragt';
  static const String playtestClosedText = 'Gerade kein offener Playtest – in einer Woche wird wieder nachgesehen';
  static const String playtestRequestOnlyText =
      'Geschlossener Playtest – nur eine Anfrage möglich; im Feinfilter „Zugang anfragen“ einschalten, um sie zu senden';

  /// Joins the playtest of [baseAppid] the way the button on its store page does.
  /// The second value is 'granted', 'requested' or ''.
  static Future<(ClaimOutcome, String)> joinPlaytest(
    int baseAppid, {
    required String sessionId,
    required String steamLoginSecure,
    bool requestAccess = false,
    Uri? storeBase, // tests
  }) async {
    if (sessionId.trim().isEmpty || steamLoginSecure.trim().isEmpty) {
      return (const ClaimOutcome('auth_error', 'Keine Steam-Web-Session konfiguriert'), '');
    }
    final base = storeBase ?? Uri.parse('https://store.steampowered.com');
    final pageUri = base.replace(path: '/app/$baseAppid/');
    final cookies = 'sessionid=${sessionId.trim()}; steamLoginSecure=${steamLoginSecure.trim()}; '
        'birthtime=631152001; lastagecheckage=1-0-1990; wants_mature_content=1';
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    ClaimOutcome? badStatus(int code) => switch (code) {
          429 => const ClaimOutcome('rate_limited', 'HTTP 429 (Store-Rate-Limit)'),
          401 => const ClaimOutcome('auth_error', 'Steam-Web-Session abgelaufen'),
          >= 400 => ClaimOutcome('error', 'HTTP $code beim Playtest'),
          _ => null,
        };
    try {
      final get = await client.getUrl(pageUri);
      get.headers.set(HttpHeaders.cookieHeader, cookies);
      get.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      final page = await get.close().timeout(const Duration(seconds: 20));
      final html = await page.transform(const Utf8Decoder(allowMalformed: true)).join();
      final bad = badStatus(page.statusCode);
      if (bad != null) return (bad, '');
      if (!html.contains('account_pulldown') && html.toLowerCase().contains('login_btn_signin')) {
        return (const ClaimOutcome('auth_error', 'Steam-Web-Session abgelaufen'), '');
      }
      switch (playtestOffer(html)) {
        case PlaytestOffer.done:
          return (const ClaimOutcome('owned', playtestDoneText), 'requested');
        case PlaytestOffer.none:
          return (const ClaimOutcome('skipped', playtestClosedText), '');
        case PlaytestOffer.request when !requestAccess:
          return (const ClaimOutcome('skipped', playtestRequestOnlyText), '');
        case PlaytestOffer.request || PlaytestOffer.open:
          break;
      }
      final post = await client.postUrl(base.replace(path: '/ajaxrequestplaytestaccess/$baseAppid'));
      post.followRedirects = false;
      post.headers.set(HttpHeaders.cookieHeader, cookies);
      post.headers.set(HttpHeaders.contentTypeHeader, 'application/x-www-form-urlencoded; charset=UTF-8');
      post.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      post.headers.set(HttpHeaders.refererHeader, '$pageUri');
      post.headers.set('Origin', 'https://store.steampowered.com');
      post.headers.set('X-Requested-With', 'XMLHttpRequest');
      post.write('sessionid=${Uri.encodeQueryComponent(sessionId.trim())}');
      final resp = await post.close().timeout(const Duration(seconds: 20));
      final body = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
      if ((resp.headers.value(HttpHeaders.locationHeader) ?? '').toLowerCase().contains('/login')) {
        return (const ClaimOutcome('auth_error', 'Steam-Web-Session abgelaufen'), '');
      }
      final refused = badStatus(resp.statusCode);
      if (refused != null) return (refused, '');
      final Object? answer;
      try {
        answer = jsonDecode(body);
      } on FormatException {
        return (const ClaimOutcome('error', 'Steams Antwort zum Playtest war unlesbar'), '');
      }
      final success = answer is Map ? (answer['success'] ?? 1) : 0;
      if (success != 1 && success != true) {
        return (const ClaimOutcome('error', 'Steam hat die Playtest-Anfrage nicht angenommen'), '');
      }
      final granted = (answer as Map)['granted'];
      return granted == true || granted == 1
          ? (const ClaimOutcome('ok', playtestGrantedText), 'granted')
          : (const ClaimOutcome('ok', playtestRequestedText), 'requested');
    } catch (e) {
      return (ClaimOutcome(isNetworkError(e) ? 'offline' : 'error', 'Netzwerkfehler: $e'), '');
    } finally {
      client.close(force: true);
    }
  }

  /// Remembers a joined / requested playtest. It is no licence and never counts as an activation.
  static Future<void> recordPlaytest(String dataDir, PreviewFreePackage pkg, String state) async {
    if (dataDir.isEmpty || !pkg.isPlaytest) return;
    final file = File('$dataDir${Platform.pathSeparator}claimed_free.json');
    try {
      final map = <String, dynamic>{'appids': <int>[], 'subids': <int>[], 'skipped': <String, dynamic>{}};
      if (await file.exists()) {
        final raw = jsonDecode(await file.readAsString());
        if (raw is Map<String, dynamic>) map.addAll(raw);
      }
      final pt = map['playtests'] is Map ? Map<String, dynamic>.from(map['playtests'] as Map) : <String, dynamic>{};
      pt['${pkg.playtestOf}'] = {'state': state, 'time': DateTime.now().millisecondsSinceEpoch / 1000};
      map['playtests'] = pt;
      if (map['skipped'] is Map) (map['skipped'] as Map).remove(pkg.key);
      await SafeStore.atomicWriteJson(file.path, map);
    } catch (e) {
      DebugLogger.instance.warn('free', 'claimed_free.json (playtest) not saved: ${e.runtimeType}');
    }
  }

  /// Skipped playtests worth another look: closed ones after a week, "only a request is possible"
  /// at once when requests are allowed now. [skipped] is that section of claimed_free.json.
  static Set<String> revivablePlaytests(Map skipped, {bool requestAccess = false, double? now}) {
    final stamp = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    final out = <String>{};
    skipped.forEach((k, v) {
      if (v is! Map || !'$k'.startsWith('pt:') || v['category'] != 'no_free_sub') return;
      final at = v['timestamp'] ?? v['ts'];
      final reason = '${v['reason']}'.toLowerCase();
      final onlyRequest = reason.startsWith('geschlossener playtest') || reason.startsWith('closed playtest');
      if (stamp - (at is num ? at.toDouble() : 0) > 7 * 86400 || (requestAccess && onlyRequest)) out.add('$k');
    });
    return out;
  }

  static Future<Set<String>> loadRevivablePlaytests(String dataDir, {bool requestAccess = false}) async {
    try {
      final raw = jsonDecode(await File('$dataDir${Platform.pathSeparator}claimed_free.json').readAsString());
      if (raw is Map && raw['skipped'] is Map) {
        return revivablePlaytests(raw['skipped'] as Map, requestAccess: requestAccess);
      }
    } catch (_) {
      // no history yet
    }
    return const {};
  }

  /// Stored in German (like the other details) and shown translated with trDyn().
  static String loginRedirectLimitDetail() => (
      'Steam leitet das Hinzufügen zur Login-Seite um, obwohl du eingeloggt bist – Steam nimmt gerade keine weiteren Aktivierungen an (Aktivierungslimit)');

  static String forbiddenDetail() =>
      ('HTTP 403 – Steam verweigert dieses Paket für deinen Account (Regionssperre oder eingestellt)');

  static const Map<String, String> _groupStatus = {
    kGroupOwned: 'owned',
    kGroupRateLimit: 'rate_limited',
    kGroupBaseGame: 'skipped',
    kGroupUnavailable: 'skipped',
    // Transient hiccups go through the existing cooldown/probe logic.
    kGroupTemporary: 'rate_limited',
    kGroupAccount: 'error',
    kGroupOther: 'error',
  };

  /// Classifies Steam's answer like the Python app: login redirects first, then Steam's
  /// numeric result code (works in every language), then HTTP status, then the text of
  /// Steam's own error page (shown word for word in the note column).
  static ClaimOutcome interpretClaimResponse(int statusCode, String body,
      {String finalUrl = '', int? subid}) {
    if (statusCode == 429) {
      return ClaimOutcome('rate_limited', 'HTTP 429 – ${describePurchaseResult(53)}', resolvedSubId: subid);
    }
    if (statusCode == 401 || finalUrl.toLowerCase().contains('/login')) {
      return ClaimOutcome('auth_error', 'HTTP $statusCode (Login nötig)', resolvedSubId: subid);
    }
    final trimmed = body.trim();
    if (trimmed.startsWith('{') || trimmed.startsWith('[')) {
      Object? parsed;
      try {
        parsed = jsonDecode(trimmed);
      } catch (_) {
        parsed = null;
      }
      if (parsed is List && parsed.isEmpty && statusCode == 200) {
        return ClaimOutcome('ok', 'SubID ${subid ?? ''} hinzugefügt'.trim(), resolvedSubId: subid);
      }
      final first = parsed is List && parsed.isNotEmpty ? parsed.first : parsed;
      if (first is Map) {
        final rawDetail = first['purchaseresultdetail'] ?? first['purchase_result_detail'];
        final code = rawDetail is num ? rawDetail.toInt() : int.tryParse('${rawDetail ?? ''}');
        if (code != null && code != 0) {
          final res = lookupPurchaseResult(code);
          final st = res == null ? 'error' : (_groupStatus[res.group] ?? 'error');
          return ClaimOutcome(st, describePurchaseResult(code), resolvedSubId: subid);
        }
        if (first['success'] == 84) {
          return ClaimOutcome('rate_limited', describePurchaseResult(53), resolvedSubId: subid);
        }
        final err = first['error'];
        if (err != null && '$err'.isNotEmpty) {
          return _fromText('$err', statusCode, subid, shownText: '$err');
        }
        if ((first['success'] == 1 || first['success'] == true) && statusCode == 200) {
          return ClaimOutcome('ok', 'SubID ${subid ?? ''} hinzugefügt'.trim(), resolvedSubId: subid);
        }
      }
    }
    if (statusCode == 403) {
      return ClaimOutcome('auth_error', 'HTTP 403 (Login nötig?)', resolvedSubId: subid);
    }
    // A 5xx page that carries Steam's own sentence falls through to the text check below,
    // so the note column shows what the website says instead of a bare status code.
    if (statusCode >= 500 && extractPageError(trimmed).isEmpty) {
      return ClaimOutcome('rate_limited', 'HTTP $statusCode (Steam lehnt ab – evtl. Limit)', resolvedSubId: subid);
    }
    return _fromText(trimmed, statusCode, subid, shownText: extractPageError(trimmed));
  }

  static ClaimOutcome _fromText(String text, int statusCode, int? subid, {String shownText = ''}) {
    final low = text.toLowerCase();
    String shown(int code) =>
        shownText.isNotEmpty ? 'Steam: $shownText (code $code)' : describePurchaseResult(code);
    bool any(List<String> keys) => keys.any(low.contains);
    if (any(['too many', 'rate limit', 'try again later', 'zu viele', 'später erneut', 'versuche es später'])) {
      return ClaimOutcome('rate_limited', shown(53), resolvedSubId: subid);
    }
    if (any(['already own', 'already in your steam library', 'bereits in ihrer steam-bibliothek',
        'besitzen dieses produkt bereits'])) {
      return ClaimOutcome('owned', shown(9), resolvedSubId: subid);
    }
    if (any(['please sign in', 'must be logged in', 'login_btn_signin', 'bitte melden sie sich an'])) {
      return ClaimOutcome('auth_error', 'Steam-Web-Session abgelaufen', resolvedSubId: subid);
    }
    if (any(['base game', 'basisspiel', 'requires ownership', 'benötigt das hauptspiel'])) {
      return ClaimOutcome('skipped', shown(24), resolvedSubId: subid);
    }
    if (any(['add_free_content_success', 'has been added to your account', 'added to your account',
        'wurde ihrem account hinzugefügt', 'ihrem steam-account hinzugefügt'])) {
      return ClaimOutcome('ok', 'SubID ${subid ?? ''} hinzugefügt'.trim(), resolvedSubId: subid);
    }
    if (statusCode == 200 && text.isEmpty) {
      return ClaimOutcome('ok', 'SubID ${subid ?? ''} hinzugefügt'.trim(), resolvedSubId: subid);
    }
    // Unknown refusal (often "There was a problem adding this product"): the cooldown probe
    // decides whether it is Steam's limit or this one package.
    final msg = shownText.isNotEmpty ? 'Steam: $shownText' : 'HTTP $statusCode (Steam lehnt ab – evtl. Limit)';
    return ClaimOutcome('rate_limited', msg, resolvedSubId: subid);
  }

  /// Activation timestamps (Unix seconds) from `claimed_free.json`, shared with the Python app.
  static Future<List<double>> loadActivations(String dataDir) async {
    if (dataDir.isEmpty) return <double>[];
    final file = File('$dataDir${Platform.pathSeparator}claimed_free.json');
    try {
      if (!await file.exists()) return <double>[];
      final raw = jsonDecode(await file.readAsString());
      if (raw is Map) return ClaimWindow.prune(ClaimWindow.parse(raw['activations']));
    } catch (_) {}
    return <double>[];
  }

  /// Writes the activation list back (e.g. after Steam reported its limit early).
  static Future<void> saveActivations(String dataDir, List<double> activations) async {
    if (dataDir.isEmpty) return;
    final file = File('$dataDir${Platform.pathSeparator}claimed_free.json');
    try {
      final map = <String, dynamic>{'appids': <int>[], 'subids': <int>[], 'skipped': <String, dynamic>{}};
      if (await file.exists()) {
        final raw = jsonDecode(await file.readAsString());
        if (raw is Map<String, dynamic>) map.addAll(raw);
      }
      map['activations'] = ClaimWindow.prune(activations).map((t) => (t * 1000).round() / 1000).toList();
      await SafeStore.atomicWriteJson(file.path, map);
    } catch (e) {
      DebugLogger.instance.warn('free', 'claimed_free.json (activations) not saved: ${e.runtimeType}');
    }
  }

  /// Persists a claimed or skipped package into `claimed_free.json` (compatible with v1.2.1).
  static Future<void> recordHistory({
    required String dataDir,
    required PreviewFreePackage pkg,
    required bool claimed,
    String reason = '',
    String category = 'manual',
    bool countActivation = false,
  }) async {
    if (dataDir.isEmpty) return;
    if (claimed && countActivation) PlayHistory.instance?.noteFree(pkg.subid > 0 ? pkg.subid : pkg.key);
    final file = File('$dataDir${Platform.pathSeparator}claimed_free.json');
    try {
      final map = <String, dynamic>{'appids': <int>[], 'subids': <int>[], 'skipped': <String, dynamic>{}};
      if (await file.exists()) {
        final raw = jsonDecode(await file.readAsString());
        if (raw is Map<String, dynamic>) {
          map.addAll(raw);
        }
      }
      final key = pkg.key;
      if (claimed) {
        final appids = (map['appids'] as List? ?? []).map((e) => int.tryParse(e.toString())).whereType<int>().toSet();
        final subids = (map['subids'] as List? ?? []).map((e) => int.tryParse(e.toString())).whereType<int>().toSet();
        if (pkg.appid > 0) appids.add(pkg.appid);
        if (pkg.subid > 0) subids.add(pkg.subid);
        map['appids'] = appids.toList()..sort();
        map['subids'] = subids.toList()..sort();
        if (countActivation) {
          final acts = ClaimWindow.parse(map['activations'])..add(ClaimWindow.nowSeconds());
          map['activations'] = ClaimWindow.prune(acts).map((t) => (t * 1000).round() / 1000).toList();
        }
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
          'timestamp': DateTime.now().millisecondsSinceEpoch ~/ 1000, // read by the Python app
          'ts': DateTime.now().millisecondsSinceEpoch ~/ 1000,
        };
        map['skipped'] = skipped;
      }
      await SafeStore.atomicWriteJson(file.path, map);
    } catch (e) {
      DebugLogger.instance.warn('free', 'claimed_free.json not saved: ${e.runtimeType}');
    }
  }

  /// Removes a package from the persisted `skipped` list in `claimed_free.json` (Unskip).
  static Future<void> unskipPackage(String dataDir, PreviewFreePackage pkg) async {
    if (dataDir.isEmpty) return;
    final file = File('$dataDir${Platform.pathSeparator}claimed_free.json');
    if (!await file.exists()) return;
    try {
      final raw = jsonDecode(await file.readAsString());
      if (raw is! Map<String, dynamic>) return;
      final key = pkg.key;
      if (raw['skipped'] is Map) {
        (raw['skipped'] as Map).remove(key);
        await SafeStore.atomicWriteJson(file.path, raw);
      }
    } catch (e) {
      DebugLogger.instance.warn('free', 'claimed_free.json (unskip) not saved: ${e.runtimeType}');
    }
  }

  static const String noFreeSubText = 'Kein kostenloser SubID auf Store-Seite';

  /// Why a store page offers no free licence (same order as the Python app's
  /// `describe_store_page_without_free_sub`): a price in the app's own buy box,
  /// "Play Game" only in the client, coming soon, removed from sale, Early Access
  /// without a buy box, no buy box at all. Every text but the paid one keeps
  /// "SubID", so [skipCategory] sorts it into the same group as before.
  static String describeStorePageWithoutFreeSub(String html) {
    if (html.isEmpty) return noFreeSubText;
    final low = html.toLowerCase();
    final early = low.contains('early_access_header') || low.contains('early access game');
    // Only a real buy box counts: the page's inline CSS always mentions
    // ".game_area_purchase_game_dropdown_right_panel", even when there is no box at all.
    final start = RegExp(r'class="game_area_purchase_game(?:\s[^"]*)?"', caseSensitive: false)
            .firstMatch(html)
            ?.start ??
        -1;
    if (start >= 0) {
      final end = (start + 6000).clamp(0, html.length);
      final box = html.substring(start, end);
      final boxLow = box.toLowerCase();
      for (final rx in [
        RegExp(r'class="discount_final_price[^"]*"[^>]*>\s*([^<]+?)\s*<', caseSensitive: false),
        RegExp(r'class="game_purchase_price price[^"]*"[^>]*>\s*([^<]+?)\s*<', caseSensitive: false),
      ]) {
        final m = rx.firstMatch(box);
        final price = m == null ? '' : cleanHtmlName(m.group(1)!).trim();
        if (price.isNotEmpty && RegExp(r'\d').hasMatch(price)) {
          final d = RegExp(r'class="discount_pct"[^>]*>\s*(-\d+\s*%)\s*<', caseSensitive: false).firstMatch(box);
          final shown = d == null ? price : '$price, ${d.group(1)!.trim()}';
          return 'Kostet Geld ($shown) – gerade nicht gratis, nichts hinzuzufügen';
        }
      }
      if (boxLow.contains('game_pt_note') || boxLow.contains('request access') || boxLow.contains('zugang anfordern')) {
        return 'Geschlossener Playtest – nur über „Zugang anfordern“ auf der Store-Seite, der Entwickler lässt Spieler rein (keine freie SubID)';
      }
      if (boxLow.contains('free to play') || boxLow.contains('free-to-play') ||
          boxLow.contains('play game') || boxLow.contains('spiel spielen')) {
        return 'Nur über den Steam-Client spielbar („Spiel spielen“) – keine freie SubID im Web';
      }
    }
    if (low.contains('game_area_comingsoon') || low.contains('coming_soon_wrapper')) {
      return 'Noch nicht erschienen (demnächst) – noch keine freie SubID';
    }
    const delisted = [
      'is no longer available on the steam store',
      'no longer available for purchase',
      'is not available for purchase',
      'not available in your country',
      'nicht mehr im steam-shop erhältlich',
      'nicht mehr zum kauf verfügbar',
    ];
    if (delisted.any(low.contains)) {
      return 'Aus dem Verkauf genommen – keine Kaufoption auf der Store-Seite (keine freie SubID)';
    }
    if (start < 0) {
      return early
          ? 'Early Access ohne Kaufoption – wird nicht mehr an neue Spieler verkauft (keine freie SubID)'
          : 'Keine Kaufoption auf der Store-Seite – entfernt oder in deiner Region nicht verkauft (keine freie SubID)';
    }
    return noFreeSubText;
  }

  /// Skipped-dialog category from the stored reason text, matching the
  /// Python app's groups: manual, rejected, base_game, no_free_sub, owned, skipped.
  static String skipCategory(String detail) {
    final res = lookupPurchaseResult(codeFromDetail(detail));
    if (res != null) {
      if (res.group == kGroupBaseGame) return 'base_game';
      if (res.group == kGroupOwned) return 'owned';
      if (res.group == kGroupUnavailable) return 'rejected';
    }
    final d = detail.toLowerCase();
    if (d.contains('playtest') && (d.contains('geschlossen') || d.contains('closed') || d.contains('offen') || d.contains('open'))) {
      return 'no_free_sub';
    }
    if (d.contains('kostet geld') || d.contains('costs money')) return 'paid';
    if (d.contains('http 403')) return 'rejected';
    if (d.contains('manuell') || d.contains('manual')) return 'manual';
    if (d.contains('abgelehnt') || d.contains('rejected') || d.contains('auto-skip')) return 'rejected';
    if (d.contains('regionssperre') || d.contains('region lock')) return 'rejected';
    if (d.contains('basisspiel') || d.contains('base game')) return 'base_game';
    if (d.contains('subid')) return 'no_free_sub';
    if (d.contains('bibliothek') || d.contains('owned') || d.contains('vorhanden')) return 'owned';
    return 'skipped';
  }

  static const Map<String, String> skipCategoryLabels = {
    'manual': '👤 Manuell übersprungen',
    'rejected': '✖ Abgelehnt (3×)',
    'base_game': '🔒 Basisspiel fehlt',
    'no_free_sub': '– Keine freie SubID',
    'paid': '💰 Kostet Geld',
    'owned': '● Bereits vorhanden',
    'skipped': '– Übersprungen',
  };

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
      // a playtest says nothing about the activation limit
      if (p.state != FreePkgState.waiting || p.isPlaytest) continue;
      final key = p.key;
      if (excludeKeys.contains(key)) continue;
      pool.add(p);
    }
    if (pool.isEmpty) return null;
    final fresh = pool.where((p) {
      final key = p.key;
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
    final origKey = original.key;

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

  /// Fetches exact total achievement counts for free/unowned AppIDs.
  ///
  /// - With a 32-char Steam Web API key + SteamID64, queries
  ///   `IPlayerService/GetTopAchievementsForGames/v1` in batches of 100 (~0.25 s/batch).
  /// - Without an API key, falls back to the public
  ///   `ISteamUserStats/GetGlobalAchievementPercentagesForApp/v2` endpoint.
  static Future<Map<int, int>> fetchAchievementCounts({
    required List<int> appIds,
    String apiKey = '',
    String steamId = '',
    bool Function()? isCancelled,
    void Function(Map<int, int> batchCounts)? onBatchCounts,
  }) async {
    final unique = <int>[];
    final seen = <int>{};
    for (final id in appIds) {
      if (id > 0 && seen.add(id)) unique.add(id);
    }
    if (unique.isEmpty) return {};

    final counts = <int, int>{};
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    final hasKey = apiKey.trim().length == 32 && RegExp(r'^\d{15,20}$').hasMatch(steamId.trim());
    bool cancelled() => isCancelled != null && isCancelled();

    // AppIDs the fast keyed batch call could not answer (not returned, HTTP error,
    // network error). They are re-checked one by one via the public keyless
    // endpoint instead of being stored as a fake "0 achievements".
    final needKeyless = <int>[];

    try {
      if (hasKey) {
        for (var i = 0; i < unique.length; i += 100) {
          if (cancelled()) break;
          final slice = unique.sublist(i, math.min(i + 100, unique.length));
          final params = <String, String>{
            'key': apiKey.trim(),
            'steamid': steamId.trim(),
            'max_achievements': '1',
          };
          for (var j = 0; j < slice.length; j++) {
            params['appids[$j]'] = '${slice[j]}';
          }
          final uri = Uri.https(
            'api.steampowered.com',
            '/IPlayerService/GetTopAchievementsForGames/v1/',
            params,
          );
          final batchMap = <int, int>{};
          try {
            final req = await client.getUrl(uri);
            req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
            final resp = await req.close().timeout(const Duration(seconds: 15));
            if (resp.statusCode == 200) {
              final body = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
              final decoded = jsonDecode(body);
              final games = (decoded is Map && decoded['response'] is Map)
                  ? decoded['response']['games']
                  : null;
              if (games is List) {
                for (final entry in games) {
                  if (entry is! Map) continue;
                  final aid = int.tryParse((entry['appid'] ?? '').toString());
                  final total = int.tryParse((entry['total_achievements'] ?? '').toString());
                  if (aid != null && total != null && total > 0) {
                    batchMap[aid] = total;
                  }
                }
              }
            } else {
              await resp.drain<void>();
            }
          } catch (e) {
            DebugLogger.instance.debug('free', 'GetTopAchievementsForGames failed: $e');
          }
          for (final aid in slice) {
            if (!batchMap.containsKey(aid)) needKeyless.add(aid);
          }
          if (batchMap.isNotEmpty) {
            counts.addAll(batchMap);
            onBatchCounts?.call(batchMap);
          }
          await Future<void>.delayed(const Duration(milliseconds: 120));
        }
      } else {
        needKeyless.addAll(unique);
      }

      // Keyless public endpoint (concurrency 6). HTTP 403 = the app has no stats,
      // i.e. really 0 achievements. Network errors / 429 / 5xx stay unknown (-1)
      // so they are retried later instead of showing a wrong "—".
      const chunk = 6;
      for (var i = 0; i < needKeyless.length; i += chunk) {
        if (cancelled()) break;
        final slice = needKeyless.sublist(i, math.min(i + chunk, needKeyless.length));
        final batchMap = <int, int>{};
        await Future.wait(slice.map((aid) async {
          final c = await _fetchGlobalAchievementCount(client, aid);
          if (c != null) batchMap[aid] = c;
        }));
        if (batchMap.isNotEmpty) {
          counts.addAll(batchMap);
          onBatchCounts?.call(batchMap);
        }
      }
    } finally {
      client.close(force: true);
    }
    return counts;
  }

  /// Returns the number of achievements of [appid] via the public
  /// `GetGlobalAchievementPercentagesForApp` endpoint, `0` when Steam reports
  /// that the app has no stats (HTTP 403/404), or `null` when unknown (error).
  static Future<int?> _fetchGlobalAchievementCount(HttpClient client, int appid) async {
    try {
      final uri = Uri.https(
        'api.steampowered.com',
        '/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v2/',
        {'gameid': '$appid'},
      );
      final req = await client.getUrl(uri);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      final resp = await req.close().timeout(const Duration(seconds: 10));
      if (resp.statusCode == 403 || resp.statusCode == 404) {
        await resp.drain<void>();
        return 0;
      }
      if (resp.statusCode != 200) {
        await resp.drain<void>();
        return null;
      }
      final body = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
      return parseGlobalAchievementCount(body);
    } catch (_) {
      return null;
    }
  }

  /// Parses a `GetGlobalAchievementPercentagesForApp` JSON body into a count.
  static int? parseGlobalAchievementCount(String body) {
    try {
      final decoded = jsonDecode(body);
      if (decoded is! Map) return null;
      final pct = decoded['achievementpercentages'];
      if (pct is! Map) return 0;
      final achs = pct['achievements'];
      return achs is List ? achs.length : 0;
    } catch (_) {
      return null;
    }
  }

  /// Persists fetched achievement counts into `free_cache.json`'s `achievements` map.
  static Future<void> saveAchievementCountsToCache(
    String dataDir,
    Map<int, int> counts, {
    bool onlyMissing = false, // v3.6.2: catalog counts never overwrite what the scan found
  }) async {
    if (dataDir.isEmpty || counts.isEmpty) return;
    await _saveCountsInBackground(CacheDir.file(dataDir, 'free_cache.json'), counts, onlyMissing);
  }

  static Future<void> _saveCountsInBackground(String path, Map<int, int> counts, bool onlyMissing) =>
      CacheStore.inBackground(() => _saveCounts(path, counts, onlyMissing));

  static void _saveCounts(String path, Map<int, int> counts, bool onlyMissing) {
    final file = File(path);
    try {
      final root = <String, dynamic>{'items': <String, dynamic>{}, 'achievements': <String, dynamic>{}};
      final decoded = CacheStore.load(file.path); // v3.7.4: steam_cache.db
      if (decoded != null) root.addAll(decoded);
      final achMap = (root['achievements'] is Map)
          ? Map<String, dynamic>.from(root['achievements'] as Map)
          : <String, dynamic>{};
      counts.forEach((aid, cnt) {
        if (onlyMissing && achMap.containsKey('$aid')) return;
        if (aid > 0 && cnt >= 0) achMap['$aid'] = cnt;
      });
      root['achievements'] = achMap;
      CacheStore.save(file.path, root);
    } catch (_) {
      // Cache only (rebuilt from Steam); the failure is logged by SafeStore.
    }
  }

  /// Streams ALL free packages from Steam Store search matching [options] with
  /// per-row safe HTML parsing, live HTML-entity cleanup, real achievement-count
  /// enrichment, and transparent HTTP 429 / network pause countdown reporting.
  static Future<int> scanAllStorePackages({
    required String dataDir,
    required Set<int> existingAppIds,
    required void Function(List<PreviewFreePackage> newItems, int scannedTotal) onBatch,
    void Function(int page, int scannedTotal, int addedTotal, int storeTotal)? onProgress,
    void Function(String reason, {bool isPaused, int? retrySeconds, int? storeTotal})? onStatus,
    FreeScanOptions? options,
    String apiKey = '',
    String steamId = '',
    bool Function()? isCancelled,
    int maxPages = 0, // 0 = ALL pages until Steam returns empty results!
  }) async {
    final opts = options ?? const FreeScanOptions();
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    var addedTotal = 0;
    var storeTotal = 0;
    final pendingSave = <PreviewFreePackage>[];
    final pendingAchCounts = <int, int>{};
    // Parse strictly per <a ... class="...search_result_row...">...</a> block so one
    // row's AppID can NEVER bleed into the next row's title!
    final anchorRe = RegExp(
      r'<a\b([^>]*\bclass="[^"]*\bsearch_result_row\b[^"]*"[^>]*)>([\s\S]*?)</a>',
      caseSensitive: false,
    );
    final appidAttrRe = RegExp(r'\bdata-ds-appid="([\d,]+)"');
    final pkgAttrRe = RegExp(r'\bdata-ds-packageid="([\d,]+)"');
    final titleSpanRe = RegExp(r'<span\s+class="title"[^>]*>([\s\S]*?)</span>', caseSensitive: false);

    var start = 0;
    var emptyPages = 0;
    var page = 0;
    var backoffSec = 4;
    var retryAttempt = 0;

    Future<bool> waitWithPauseStatus(String prefix, int seconds) async {
      for (var rem = seconds; rem > 0; rem--) {
        if (isCancelled != null && isCancelled()) return false;
        onStatus?.call(
          '$prefix – weiter in ${rem}s (Versuch $retryAttempt)…',
          isPaused: true,
          retrySeconds: rem,
          storeTotal: storeTotal,
        );
        await Future<void>.delayed(const Duration(seconds: 1));
      }
      return isCancelled == null || !isCancelled();
    }

    try {
      while (true) {
        if (isCancelled != null && isCancelled()) {
          onStatus?.call(
            '⏹ Scan manuell gestoppt (Seite $page, +$addedTotal neu gecacht)',
            isPaused: true,
            storeTotal: storeTotal,
          );
          break;
        }
        if (maxPages > 0 && page >= maxPages) break;

        onStatus?.call(
          storeTotal > 0
              ? '🔍 Scanne Steam Store: Seite ${page + 1} ($start / $storeTotal Treffer, +$addedTotal neu)…'
              : '🔍 Scanne Steam Store: Seite ${page + 1} (+$addedTotal neu)…',
          isPaused: false,
          storeTotal: storeTotal,
        );

        final uri = Uri.https(
          'store.steampowered.com',
          '/search/results/',
          opts.toStoreQueryParams(start: start, count: 100),
        );

        HttpClientResponse resp;
        try {
          final req = await client.getUrl(uri);
          req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
          resp = await req.close().timeout(const Duration(seconds: 15));
        } catch (e) {
          retryAttempt++;
          DebugLogger.instance.debug('free', 'Store scan network error at page=$page: $e');
          final cont = await waitWithPauseStatus(
            '⏸ Scan pausiert: Netzwerkfehler / Timeout',
            backoffSec,
          );
          backoffSec = (backoffSec * 2).clamp(4, 30);
          if (!cont) break;
          continue;
        }

        if (resp.statusCode == 429 || resp.statusCode >= 500) {
          await resp.drain<void>();
          retryAttempt++;
          DebugLogger.instance.debug(
            'free',
            'Store scan HTTP ${resp.statusCode} at page=$page start=$start – backoff ${backoffSec}s',
          );
          final label = resp.statusCode == 429
              ? '⏸ Scan pausiert: Steam-Rate-Limit (HTTP 429)'
              : '⏸ Scan pausiert: Steam-Server-Fehler (HTTP ${resp.statusCode})';
          final cont = await waitWithPauseStatus(label, backoffSec);
          backoffSec = (backoffSec * 2).clamp(4, 45);
          if (!cont) break;
          continue;
        }
        backoffSec = 4;
        retryAttempt = 0;

        if (resp.statusCode != 200) {
          await resp.drain<void>();
          onStatus?.call(
            '⏸ Scan beendet: Unerwartete Antwort (HTTP ${resp.statusCode})',
            isPaused: true,
            storeTotal: storeTotal,
          );
          break;
        }

        final body = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
        final decoded = jsonDecode(body);
        if (decoded is Map && decoded['total_count'] != null) {
          final tc = int.tryParse(decoded['total_count'].toString()) ?? 0;
          if (tc > 0) storeTotal = tc;
        }
        final html = (decoded is Map && decoded['results_html'] is String)
            ? decoded['results_html'] as String
            : '';
        if (html.trim().isEmpty) {
          emptyPages++;
          if (emptyPages >= 2 || (storeTotal > 0 && start >= storeTotal)) {
            onStatus?.call(
              '✔ Scan vollständig abgeschlossen ($storeTotal Store-Treffer geprüft, +$addedTotal neu)',
              isPaused: false,
              storeTotal: storeTotal,
            );
            break;
          }
          start += 100;
          continue;
        }
        emptyPages = 0;

        final batch = <PreviewFreePackage>[];
        for (final m in anchorRe.allMatches(html)) {
          final attrs = m.group(1) ?? '';
          final inner = m.group(2) ?? '';
          final aidMatch = appidAttrRe.firstMatch(attrs);
          if (aidMatch == null) continue;
          final rawIds = aidMatch.group(1)!;
          final firstId = int.tryParse(rawIds.split(',').first.trim()) ?? 0;
          if (firstId <= 0 || existingAppIds.contains(firstId)) continue;
          existingAppIds.add(firstId);

          final pkgMatch = pkgAttrRe.firstMatch(attrs);
          final subid = pkgMatch != null
              ? (int.tryParse(pkgMatch.group(1)!.split(',').first.trim()) ?? 0)
              : 0;

          final titleMatch = titleSpanRe.firstMatch(inner);
          final cleaned = titleMatch != null ? cleanHtmlName(titleMatch.group(1)!) : '';
          final name = cleaned.isNotEmpty ? cleaned : 'App $firstId';
          final inferredType = opts.inferredScanItemType(name);
          batch.add(PreviewFreePackage(
            appid: opts.playtestsOnly ? 0 : firstId,
            subid: opts.playtestsOnly ? 0 : subid,
            playtestOf: opts.playtestsOnly ? firstId : 0,
            name: opts.playtestsOnly ? playtestName(name) : name,
            achievements: -1,
            isDemo: inferredType == 'demo',
            itemType: inferredType,
            hasTradingCards: opts.onlyTradingCards,
            detail: 'Live Steam Store Scan',
          ));
        }
        page++;

        // Achievement counts for new rows are filled in by the app's background
        // enricher (keyed batch + keyless fallback), so the scan itself stays fast.

        if (batch.isNotEmpty) {
          addedTotal += batch.length;
          pendingSave.addAll(batch);
          onBatch(batch, existingAppIds.length);
          if (page % 5 == 0) {
            await _appendToFreeCache(dataDir, pendingSave, achCounts: pendingAchCounts);
            pendingSave.clear();
            pendingAchCounts.clear();
          }
        }
        onProgress?.call(page, existingAppIds.length, addedTotal, storeTotal);
        start += 100;
        if (storeTotal > 0 && start >= storeTotal) {
          onStatus?.call(
            '✔ Scan vollständig abgeschlossen ($storeTotal Store-Treffer geprüft, +$addedTotal neu)',
            isPaused: false,
            storeTotal: storeTotal,
          );
          break;
        }
        await Future<void>.delayed(const Duration(milliseconds: 280));
      }
      if (pendingSave.isNotEmpty || pendingAchCounts.isNotEmpty) {
        await _appendToFreeCache(dataDir, pendingSave, achCounts: pendingAchCounts);
        pendingSave.clear();
        pendingAchCounts.clear();
      }
    } catch (e) {
      DebugLogger.instance.debug('free', 'Store scan interrupted: $e');
      onStatus?.call(
        '⏸ Scan unterbrochen: $e',
        isPaused: true,
        storeTotal: storeTotal,
      );
    } finally {
      client.close(force: true);
    }
    return addedTotal;
  }

  static Future<void> _appendToFreeCache(
    String dataDir,
    List<PreviewFreePackage> batch, {
    Map<int, int>? achCounts,
  }) async {
    if (dataDir.isEmpty || (batch.isEmpty && (achCounts == null || achCounts.isEmpty))) return;
    final file = File(CacheDir.file(dataDir, 'free_cache.json'));
    try {
      final root = <String, dynamic>{
        'items': <String, dynamic>{},
        'achievements': <String, dynamic>{},
      };
      final decoded = CacheStore.load(file.path); // v3.7.4: steam_cache.db
      if (decoded != null) root.addAll(decoded);
      final items = (root['items'] is Map)
          ? Map<String, dynamic>.from(root['items'] as Map)
          : <String, dynamic>{};
      final achMap = (root['achievements'] is Map)
          ? Map<String, dynamic>.from(root['achievements'] as Map)
          : <String, dynamic>{};
      for (final p in batch) {
        final k = p.key;
        items.putIfAbsent(k, () => {
              'appid': p.appid > 0 ? p.appid : null,
              if (p.isPlaytest) 'playtest_of': p.playtestOf,
              'subid': p.subid > 0 ? p.subid : null,
              'name': cleanHtmlName(p.name),
              'achievements': p.achievements >= 0 ? p.achievements : null,
              'item_type': p.normalizedType,
              'has_trading_cards': p.hasTradingCards,
            });
        if (p.achievements >= 0 && p.appid > 0) {
          achMap['${p.appid}'] = p.achievements;
        }
      }
      if (achCounts != null) {
        achCounts.forEach((aid, cnt) {
          if (aid > 0 && cnt >= 0) achMap['$aid'] = cnt;
        });
      }
      root['items'] = items;
      root['achievements'] = achMap;
      CacheStore.save(file.path, root);
    } catch (_) {
      // Cache only (rebuilt from Steam); the failure is logged by SafeStore.
    }
  }
}
