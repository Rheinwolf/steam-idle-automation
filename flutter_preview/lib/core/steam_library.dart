import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'config_store.dart';
import 'cache_dir.dart';
import 'cache_store.dart';
import 'debug_log.dart';
import 'family.dart';
import 'kept.dart';
import 'licence.dart';
import 'price_target.dart';
import 'run_control.dart';
import 'steam_paths.dart';
import 'vdf_reader.dart';
import 'ach_schema.dart';

class LibraryLoadResult {
  const LibraryLoadResult({
    required this.games,
    required this.sourceLabel,
    required this.usedWebApi,
  });

  final List<PreviewGame> games;
  final String sourceLabel;
  final bool usedWebApi;
}

/// Pure-Dart Steam library loader:
/// 1) Fetches full owned library via Steam Web API (`GetOwnedGames`) when API key + SteamID64 are available.
/// 2) Merges locally installed Steam manifests (`libraryfolders.vdf` + `appmanifest_*.acf`) and local playtimes.
class SteamLibraryService {
  static const Set<int> _systemAppIds = {
    228980, 1070560, 1391110, 1628350, 1493710, 1826330, 2180100, 2230260, 961940, 1420170, 480,
  };

  static final RegExp _systemNameRe = RegExp(
    r'redistributable|steamworks common|proton|steam linux runtime|steamvr',
    caseSensitive: false,
  );

  static Future<LibraryLoadResult> loadRealLibrary(LoadedUserState userState) async {
    final cfg = userState.config;
    final byId = <int, PreviewGame>{};
    var usedWebApi = false;
    final licensed = <int>{}; // bought, or typed in by hand: never "borrowed"

    // 1. Steam Web API (complete library incl. unplayed & free licenses)
    if (cfg.hasWebApi) {
      try {
        final apiGames = await _fetchWebApiGames(cfg, userState);
        for (final g in apiGames) {
          byId[g.appid] = g;
        }
        if (apiGames.isNotEmpty) usedWebApi = true;
        licensed.addAll(byId.keys);
      } catch (_) {
        // Fall through cleanly to local Steam manifests
      }
    }

    // 2. Local Steam library manifests (adds installed/local titles not returned by Web API)
    final localGames = await _readLocalManifests(cfg, userState);
    for (final g in localGames) {
      byId.putIfAbsent(g.appid, () => g);
    }

    // 3. Local Steam packageinfo.vdf + appinfo.vdf + localconfig.vdf (real names & playtimes!)
    final steamDir = await _findSteamDir(cfg.steamPath);
    if (steamDir != null) {
      final sid = cfg.steamId.isNotEmpty
          ? cfg.steamId
          : (await SteamVdfReader.detectSteamId64(steamDir) ?? '');
      final localPlaytimes =
          sid.isNotEmpty ? await SteamVdfReader.readLocalPlaytimes(steamDir, sid) : <int, double>{};

      // Update any existing games with higher local playtime if Web API wasn't used
      if (!usedWebApi && localPlaytimes.isNotEmpty) {
        for (final g in byId.values) {
          final lp = localPlaytimes[g.appid];
          if (lp != null && lp > g.playtimeMinutes) {
            g.playtimeMinutes = lp;
          }
        }
      }

      final weekends = <int, double>{}, owned = <int>{}; // v4.1.8: games Steam does not start
      final pkg = await SteamVdfReader.readPackageInfo(steamDir, weekends: weekends, licensed: owned);
      await Licence.setLibrary(
          cfg.dataDirPath.isNotEmpty ? cfg.dataDirPath : ConfigStore.activeDataDir(), sid, owned, weekends);
      final missingIds = pkg.appIds
          .where((aid) => !_systemAppIds.contains(aid) && !byId.containsKey(aid))
          .toSet();
      if (missingIds.isNotEmpty) {
        final metas = await SteamVdfReader.readAppInfo(steamDir, onlyAppIds: missingIds);
        for (final aid in missingIds) {
          final meta = metas[aid];
          // Skip non-playable DLC/music/video entries when appinfo knows the type
          if (meta == null || !SteamVdfReader.playableTypes.contains(meta.type)) continue;
          if (_systemNameRe.hasMatch(meta.name)) continue;
          final pt = localPlaytimes[aid] ?? 0.0;
          final isExcluded = cfg.excluded.contains(aid);
          final isDone = RunControl.isPlaytimeDone(userState.doneAppIds, aid, pt.toDouble(), cfg);
          byId[aid] = PreviewGame(
            appid: aid,
            name: meta.name,
            playtimeMinutes: pt,
            targetMinutes: PriceTarget.targetMinutesFor(aid, cfg),
            achUnlocked: 0,
            achTotal: -1,
            isFree: true,
            state: isExcluded
                ? GameRunState.excluded
                : (isDone ? GameRunState.done : GameRunState.queued),
          );
        }
      }
    }

    // 3b. Protected (server-only) achievements from the local schema cache
    if (steamDir != null) {
      try {
        final prot = await AchSchema.readProtectedCounts(steamDir);
        prot.forEach((aid, n) => byId[aid]?.achProtected = n);
      } catch (_) {}
    }

    // 4. Extra manual AppIDs from settings (`extra_appids`)
    if (cfg.includeExtra && cfg.extraAppIds.isNotEmpty) {
      licensed.addAll(cfg.extraAppIds);
      for (final aid in cfg.extraAppIds) {
        if (aid <= 0 || byId.containsKey(aid)) continue;
        byId[aid] = PreviewGame(
          appid: aid,
          name: 'Extra App $aid',
          isExtra: true,
          playtimeMinutes: 0,
          targetMinutes: PriceTarget.targetMinutesFor(aid, cfg),
          achUnlocked: 0,
          achTotal: -1,
          state: cfg.excluded.contains(aid)
              ? GameRunState.excluded
              : (RunControl.isPlaytimeDone(userState.doneAppIds, aid, 0, cfg)
                  ? GameRunState.done
                  : GameRunState.queued),
        );
      }
    }

    // 5. Games borrowed from the Steam family (v4.1.2)
    Family.applyToLibrary(byId, await Family.load(cfg, cfg.steamId), cfg.familyOptions,
        keep: licensed,
        isSystem: (appid, name) => _systemAppIds.contains(appid) || _systemNameRe.hasMatch(name),
        user: userState);

    // v4.5.7: everything, so that another filter needs no new answer of Steam
    final owner = await steamIdOf(cfg);
    final folder = CacheDir.of(cfg.dataDirPath);
    await _keep(folder, owner, [for (final g in byId.values) _toKept(g)]);

    final list = _shown(byId.values, cfg);
    Licence.configure(cfg.licenceOptions);
    Family.updateHeld(list, cfg.familyOptions); // before anything can start
    cfg.playlists.settle(list, cfg, userState.doneAppIds, const {});

    DebugLogger.instance.debug(
      'lib',
      'loadRealLibrary total=${list.length} usedWebApi=$usedWebApi filterGames=${cfg.includeGames} filterFree=${cfg.includeFree}',
    );

    final src = usedWebApi
        ? 'Steam Web API + Lokal (${list.length} Spiele)'
        : 'Lokale Steam-Bibliothek (${list.length} Spiele)';

    return LibraryLoadResult(games: list, sourceLabel: src, usedWebApi: usedWebApi);
  }

  /// The games the settings want to see, by name.
  static List<PreviewGame> _shown(Iterable<PreviewGame> games, AppConfig cfg) {
    final needle = cfg.nameFilter.trim().toLowerCase();
    bool shown(PreviewGame g) {
      if (g.isFree && !cfg.includeFree) return false;
      if (g.isFamily && cfg.familyOptions['include_family'] != true) return false;
      if (!g.isFree && !g.isFamily && !cfg.includeGames) return false;
      if (needle.isNotEmpty && !g.name.toLowerCase().contains(needle)) return false;
      return true;
    }

    // v4.5.1: a game of a playlist runs whatever the filters say
    final listed = {for (final p in cfg.playlists.lists) ...p.games};
    return games.where((g) => !(g.onlyPlaylist = !shown(g)) || listed.contains(g.appid)).toList()
      ..sort((a, b) => a.name.toLowerCase().compareTo(b.name.toLowerCase()));
  }

  // -- v4.5.7: the library of the last time ------------------------------------------------------
  /// Whose library it is: the settings say so, or the account of the Steam client. "" = nobody knows.
  static Future<String> steamIdOf(AppConfig cfg) async {
    if (cfg.steamId.isNotEmpty) return cfg.steamId;
    final dir = await _findSteamDir(cfg.steamPath);
    return dir == null ? '' : await SteamVdfReader.detectSteamId64(dir) ?? '';
  }

  /// What the last start knew, for the lists until Steam has answered. Only to look at: nothing runs from it.
  static Future<(List<PreviewGame>, double)> keptLibrary(LoadedUserState user) async {
    final cfg = user.config;
    final (games, fetched) = await _kept(CacheDir.of(cfg.dataDirPath), await steamIdOf(cfg));
    return (_shown([for (final g in games) _fromKept(g, user)], cfg), fetched);
  }

  /// Achievement counts that came in after the library.
  static Future<void> keepCounts(AppConfig cfg, Map<int, (int, int)> counts) async =>
      _keepCounts(CacheDir.of(cfg.dataDirPath), await steamIdOf(cfg), counts);

  // Functions of their own: what goes to another isolate must hold nothing but these values.
  static Future<(List<KeptGame>, double)> _kept(String folder, String owner) =>
      CacheStore.inBackground(() => Kept.loadLibrary(folder, owner));
  static Future<bool> _keep(String folder, String owner, List<KeptGame> games) =>
      CacheStore.inBackground(() => Kept.saveLibrary(folder, owner, games));
  static Future<bool> _keepCounts(String folder, String owner, Map<int, (int, int)> counts) =>
      CacheStore.inBackground(() => Kept.saveCounts(folder, owner, counts));

  static KeptGame _toKept(PreviewGame g) => KeptGame(g.appid, g.name,
      minutes: g.playtimeMinutes.round(),
      recent: g.recentMinutes.round(),
      kind: g.isFamily ? 'family' : (g.isFree ? 'free' : (g.isExtra ? 'extra' : 'game')),
      stats: g.achTotal != 0,
      unlocked: g.achUnlocked,
      total: g.achTotal < 0 ? null : g.achTotal,
      protected: g.achProtected);

  static PreviewGame _fromKept(KeptGame g, LoadedUserState user) => PreviewGame(
        appid: g.appid,
        name: g.name,
        playtimeMinutes: g.minutes.toDouble(),
        recentMinutes: g.recent.toDouble(),
        targetMinutes: PriceTarget.targetMinutesFor(g.appid, user.config),
        achUnlocked: g.unlocked,
        achTotal: g.stats ? g.total ?? -1 : 0,
        achProtected: g.protected,
        achCheckedProtected: user.achDoneAppIds.contains(g.appid),
        isFree: g.kind == 'free',
        isFamily: g.kind == 'family',
        isExtra: g.kind == 'extra',
        state: user.config.excluded.contains(g.appid)
            ? GameRunState.excluded
            : (RunControl.isPlaytimeDone(user.doneAppIds, g.appid, g.minutes.toDouble(), user.config)
                ? GameRunState.done
                : GameRunState.queued),
      );

  static Future<List<PreviewGame>> _fetchWebApiGames(
    AppConfig cfg,
    LoadedUserState userState,
  ) async {
    final uri = Uri.https(
      'api.steampowered.com',
      '/IPlayerService/GetOwnedGames/v1/',
      {
        'key': cfg.apiKey,
        'steamid': cfg.steamId,
        'include_appinfo': '1',
        'include_played_free_games': '1',
        'include_free_sub': '1',
        'format': 'json',
      },
    );

    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.getUrl(uri);
      final resp = await req.close().timeout(const Duration(seconds: 15));
      if (resp.statusCode != 200) return [];
      final body = await resp.transform(utf8.decoder).join();
      final decoded = jsonDecode(body);
      if (decoded is! Map<String, dynamic>) return [];
      final response = decoded['response'];
      if (response is! Map<String, dynamic>) return [];
      final rawGames = response['games'];
      if (rawGames is! List) return [];

      final out = <PreviewGame>[];
      for (final item in rawGames) {
        if (item is! Map) continue;
        final appid = int.tryParse((item['appid'] ?? '').toString());
        if (appid == null || appid <= 0 || _systemAppIds.contains(appid)) continue;
        final name = (item['name'] ?? 'App $appid').toString().trim();
        if (_systemNameRe.hasMatch(name)) continue;
        final playtime = (item['playtime_forever'] is num)
            ? (item['playtime_forever'] as num).toDouble()
            : 0.0;
        final hasStats = item['has_community_visible_stats'] == true;

        final isExcluded = cfg.excluded.contains(appid);
        final isDone = RunControl.isPlaytimeDone(userState.doneAppIds, appid, playtime.toDouble(), cfg);

        out.add(PreviewGame(
          appid: appid,
          name: name.isEmpty ? 'App $appid' : name,
          playtimeMinutes: playtime,
          recentMinutes: item['playtime_2weeks'] is num ? (item['playtime_2weeks'] as num).toDouble() : 0,
          targetMinutes: PriceTarget.targetMinutesFor(appid, cfg),
          achUnlocked: 0,
          achTotal: hasStats ? -1 : 0,
          state: isExcluded
              ? GameRunState.excluded
              : (isDone ? GameRunState.done : GameRunState.queued),
        ));
      }
      return out;
    } finally {
      client.close(force: true);
    }
  }

  /// The Steam folder (custom path or the default locations), or `null`.
  static Future<Directory?> findSteamDir(String customSteamPath) => _findSteamDir(customSteamPath);

  static Future<Directory?> _findSteamDir(String customSteamPath) => SteamPaths.findSteamDir(customSteamPath);

  static Future<List<PreviewGame>> _readLocalManifests(
    AppConfig cfg,
    LoadedUserState userState,
  ) async {
    final steamDir = await _findSteamDir(cfg.steamPath);
    if (steamDir == null) return [];

    final libraryDirs = <Directory>[Directory(SteamPaths.join([steamDir.path, 'steamapps']))];
    final libVdf = File(SteamPaths.join([steamDir.path, 'steamapps', 'libraryfolders.vdf']));
    if (await libVdf.exists()) {
      try {
        final text = await libVdf.readAsString();
        final pathRe = RegExp(r'"path"\s+"([^"]+)"');
        for (final m in pathRe.allMatches(text)) {
          final raw = SteamPaths.vdfPath(m.group(1)!);
          final sa = Directory(SteamPaths.join([raw, 'steamapps']));
          if (await sa.exists()) libraryDirs.add(sa);
        }
      } catch (_) {}
    }

    final seen = <int>{};
    final out = <PreviewGame>[];
    final appidRe = RegExp(r'"appid"\s+"(\d+)"');
    final nameRe = RegExp(r'"name"\s+"([^"]+)"');

    for (final dir in libraryDirs) {
      if (!await dir.exists()) continue;
      await for (final entity in dir.list(followLinks: false)) {
        if (entity is! File) continue;
        final base = entity.uri.pathSegments.isEmpty ? '' : entity.uri.pathSegments.last;
        if (!base.startsWith('appmanifest_') || !base.endsWith('.acf')) continue;
        try {
          final txt = await entity.readAsString();
          final am = appidRe.firstMatch(txt);
          final nm = nameRe.firstMatch(txt);
          if (am == null || nm == null) continue;
          final appid = int.tryParse(am.group(1)!);
          if (appid == null || appid <= 0 || seen.contains(appid) || _systemAppIds.contains(appid)) {
            continue;
          }
          final name = nm.group(1)!;
          if (_systemNameRe.hasMatch(name)) continue;
          seen.add(appid);
          final isExcluded = cfg.excluded.contains(appid);
          final isDone = RunControl.isPlaytimeDone(userState.doneAppIds, appid, 0, cfg);
          out.add(PreviewGame(
            appid: appid,
            name: name,
            isExtra: true,
            playtimeMinutes: 0,
            targetMinutes: PriceTarget.targetMinutesFor(appid, cfg),
            achUnlocked: 0,
            achTotal: -1,
            state: isExcluded
                ? GameRunState.excluded
                : (isDone ? GameRunState.done : GameRunState.queued),
          ));
        } catch (_) {}
      }
    }
    return out;
  }

  /// Fetches real per-game `unlocked / total` achievement counts from Steam Web API
  /// (`ISteamUserStats/GetPlayerAchievements/v1`) in parallel batches, streaming updates
  /// back to the UI via [onBatch] so 500+ games populate smoothly in seconds.
  /// Parses `IPlayerService/GetTopAchievementsForGames` into
  /// `{appid: (unlocked, total)}` (same as the Python app's parser).
  static Map<int, (int, int)> parseTopAchievements(Object? decoded) {
    final out = <int, (int, int)>{};
    final resp = decoded is Map ? decoded['response'] : null;
    final games = resp is Map ? resp['games'] : null;
    if (games is! List) return out;
    for (final e in games) {
      if (e is! Map) continue;
      final appid = int.tryParse('${e['appid']}');
      if (appid == null) continue;
      final total = math.max(0, int.tryParse('${e['total_achievements'] ?? 0}') ?? 0);
      final list = e['achievements'];
      final unl = list is List ? list.length : 0;
      out[appid] = (total > 0 ? math.min(unl, total) : 0, total);
    }
    return out;
  }

  /// Loads real achievement counts for many games at once.
  ///
  /// v2.7.2: uses the batch endpoint `GetTopAchievementsForGames` (100 games
  /// per request, like the Python app) instead of one `GetPlayerAchievements`
  /// call per game. The old way fired ~1800 requests in parallel, Steam
  /// answered most with HTTP 429 (rate limit) and those games stayed
  /// "open (?)" forever. Rate limits and network errors are now retried with
  /// back-off, and the outcome is written to the debug log.
  static Future<void> fetchAchievementProgress({
    required AppConfig cfg,
    required List<int> appIds,
    required void Function(Map<int, (int unlocked, int total)> batch) onBatch,
    bool Function()? isCancelled,
    Future<String?> Function(Uri uri)? fetch,
    Duration retryBase = const Duration(seconds: 2),
  }) async {
    if (!cfg.hasWebApi || appIds.isEmpty) return;
    final unique = appIds.toSet().where((a) => a > 0).toList();
    const batchSize = 100;
    final batches = <List<int>>[
      for (var i = 0; i < unique.length; i += batchSize)
        unique.sublist(i, math.min(i + batchSize, unique.length)),
    ];
    final log = DebugLogger.instance;
    log.debug('lib', 'Achievement counts: ${unique.length} games in ${batches.length} batches');

    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    var resolved = 0;
    var failedBatches = 0;

    Future<String?> defaultFetch(Uri uri) async {
      for (var attempt = 0; attempt < 5; attempt++) {
        if (isCancelled != null && isCancelled()) return null;
        try {
          final req = await client.getUrl(uri);
          final resp = await req.close().timeout(const Duration(seconds: 30));
          final body = await resp.transform(utf8.decoder).join();
          if (resp.statusCode == 200) return body;
          log.debug('lib', 'Achievement batch HTTP ${resp.statusCode} (attempt ${attempt + 1})');
          if (resp.statusCode != 429 && resp.statusCode < 500) return null;
        } catch (e) {
          log.debug('lib', 'Achievement batch network error (attempt ${attempt + 1}): $e');
        }
        await Future<void>.delayed(retryBase * (1 << attempt));
      }
      return null;
    }

    final get = fetch ?? defaultFetch;
    var cursor = 0;
    Future<void> worker() async {
      while (cursor < batches.length) {
        if (isCancelled != null && isCancelled()) return;
        final batch = batches[cursor++];
        final params = <String, String>{
          'key': cfg.apiKey,
          'steamid': cfg.steamId,
          'max_achievements': '10000',
          for (var i = 0; i < batch.length; i++) 'appids[$i]': '${batch[i]}',
        };
        final uri = Uri.https('api.steampowered.com', '/IPlayerService/GetTopAchievementsForGames/v1/', params);
        final body = await get(uri);
        if (body == null) {
          failedBatches++;
          continue;
        }
        Map<int, (int, int)> parsed;
        try {
          parsed = parseTopAchievements(jsonDecode(body));
        } catch (_) {
          failedBatches++;
          continue;
        }
        // A successful answer covers the whole batch: a game Steam leaves out
        // has no achievements (dedicated servers, tools, demos …).
        for (final id in batch) {
          parsed.putIfAbsent(id, () => (0, 0));
        }
        resolved += parsed.length;
        onBatch(parsed);
      }
    }

    try {
      await Future.wait(List.generate(math.min(3, batches.length), (_) => worker()));
    } finally {
      client.close(force: true);
      log.debug('lib', 'Achievement counts done: $resolved/${unique.length} resolved, $failedBatches failed batches');
    }
  }
}
