import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data';

import 'package:flutter/gestures.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cleanup.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/cover_cache.dart';
import 'package:steam_idle_preview/core/debug_log.dart';
import 'package:steam_idle_preview/core/eta.dart';
import 'package:steam_idle_preview/core/free_packages.dart';
import 'package:steam_idle_preview/core/scheduler.dart';
import 'package:steam_idle_preview/core/steam_login.dart';
import 'package:steam_idle_preview/core/vdf_reader.dart';
import 'package:steam_idle_preview/main.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/cache_dir.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

void main() {
  // The UI is tested in German (source language); see l10n_test.dart for English.
  L10n.debugLocaleOverride = 'de_DE';
  L10n.setLanguage('');
  group('Historical Bug Regression Tests (Pure Dart Core)', () {
    test('32-slot Steam pool isolates idle & achievements and caps at 32', () {
      final pool = SteamSlotPool(maxSlots: 32);
      for (var i = 1; i <= 31; i++) {
        expect(pool.tryAcquire(i, 'idle'), isTrue);
      }
      expect(pool.tryAcquire(999, 'achievements'), isTrue);
      expect(pool.activeCount, 32);
      expect(pool.freeSlots, 0);
      // 33rd process must be rejected
      expect(pool.tryAcquire(1000, 'idle'), isFalse);
      // Releasing achievements slot leaves all 31 idle slots intact
      pool.release(999);
      expect(pool.activeForOwner('idle'), 31);
      expect(pool.activeForOwner('achievements'), 0);
    });

    test('Free Packages: cluster of broken items auto-skips at 3x via random deep probe without cooldown', () {
      final broken = PreviewFreePackage(
        appid: 1810120,
        subid: 604111,
        name: 'Easy Quiz',
        achievements: 100,
        isDemo: false,
      );
      final randomHealthy = PreviewFreePackage(
        appid: 500001,
        subid: 700001,
        name: 'Healthy Free Game',
        achievements: 10,
        isDemo: false,
      );
      final failCounts = <String, int>{};

      // Rejections 1 & 2: random probe succeeds -> NOT cooldown, stays waiting for retry
      for (var attempt = 1; attempt <= 2; attempt++) {
        final d = FreePackagesService.resolveRejectionWithProbe(
          original: broken,
          probeItem: randomHealthy,
          probeOutcome: const ClaimOutcome('ok', 'added'),
          failCounts: failCounts,
          maxItemRejections: 3,
        );
        expect(d.isRealCooldown, isFalse);
        expect(d.autoSkippedOriginal, isFalse);
        expect(broken.state, FreePkgState.waiting);
      }

      // Rejection 3: random probe succeeds -> auto-skips broken item!
      final d3 = FreePackagesService.resolveRejectionWithProbe(
        original: broken,
        probeItem: randomHealthy,
        probeOutcome: const ClaimOutcome('ok', 'added'),
        failCounts: failCounts,
        maxItemRejections: 3,
      );
      expect(d3.isRealCooldown, isFalse);
      expect(d3.autoSkippedOriginal, isTrue);
      expect(broken.state, FreePkgState.skipped);
    });

    test('Free Packages: genuine 50/h cooldown resets failed random probe back to waiting (never stuck green)', () {
      final topItem = PreviewFreePackage(
        appid: 100,
        subid: 200,
        name: 'Top Package',
        achievements: 50,
        isDemo: false,
      );
      final randomProbe = PreviewFreePackage(
        appid: 900,
        subid: 901,
        name: 'Random Deep Candidate',
        achievements: 5,
        isDemo: false,
        state: FreePkgState.claiming,
      );
      final failCounts = <String, int>{};

      final d = FreePackagesService.resolveRejectionWithProbe(
        original: topItem,
        probeItem: randomProbe,
        probeOutcome: const ClaimOutcome('rate_limited', 'HTTP 500'),
        failCounts: failCounts,
        maxItemRejections: 3,
      );
      expect(d.isRealCooldown, isTrue);
      expect(d.autoSkippedOriginal, isFalse);
      expect(topItem.state, FreePkgState.cooldown);
      // Failed random probe MUST return cleanly to waiting!
      expect(randomProbe.state, FreePkgState.waiting);
    });

    test('Free Packages: pickRandomDeepProbe prefers fresh items & parses SteamDB SubID imports', () {
      final catalog = [
        PreviewFreePackage(appid: 1, subid: 10, name: 'A', achievements: 10, isDemo: false),
        PreviewFreePackage(appid: 2, subid: 20, name: 'B', achievements: 5, isDemo: false),
        PreviewFreePackage(appid: 3, subid: 30, name: 'C', achievements: 1, isDemo: false),
      ];
      final picked = FreePackagesService.pickRandomDeepProbe(
        catalog,
        excludeKeys: {'app:1'},
        failCounts: {'app:2': 2},
        rng: math.Random(42),
      );
      expect(picked?.appid, 3);

      final parsed = FreePackagesService.parseSubIdImport(
        'AddFreeLicense(41201); // Warframe\n34912, 41201, 98112',
      );
      expect(parsed, [41201, 34912, 98112]);
    });

    test('Adaptive ETA: handles endless 0/0 mode, parallel playtime, achievements & free burst guard', () {
      final eta = EtaEngine();
      final games = [
        PreviewGame(appid: 1, name: 'G1', playtimeMinutes: 0, targetMinutes: 120, achUnlocked: 0, achTotal: 10),
        PreviewGame(appid: 2, name: 'G2', playtimeMinutes: 0, targetMinutes: 120, achUnlocked: 0, achTotal: 10),
      ];

      // Endless mode (both limits = 0)
      const endlessCfg = AppConfig(hoursPerGame: 0, skipAboveHours: 0);
      final resEndless = eta.estimatePlaytime(games, endlessCfg, 2);
      expect(resEndless.endless, isTrue);
      expect(resEndless.label, contains('∞'));

      // 2 games × 2h in 2 parallel slots -> ~2h wall clock
      const timedCfg = AppConfig(hoursPerGame: 2, skipAboveHours: 0);
      final resTimed = eta.estimatePlaytime(games, timedCfg, 2);
      expect(resTimed.seconds, closeTo(7200, 1));

      // Achievements ETA calibrates and stays positive
      eta.recordAchGame(12.0);
      final resAch = eta.estimateAchievements(games, const AppConfig(achievementsDelaySeconds: 1.0), 1);
      expect(resAch.seconds, greaterThan(10));

      // Free Packages: a fast burst never beats the activation limit (burst guard)
      eta.recordFreeProgress(claimed: 200, activeSec: 3600);
      final resFree = eta.estimateFreePackages(100);
      expect(resFree.ratePerHour, lessThanOrEqualTo(50));
      expect(resFree.details, isNotEmpty);
    });

    test('3-level DebugLogger writes continuously with restart dividers & redacts all secrets', () async {
      final tmp = await Directory.systemTemp.createTemp('steam_idle_dlog_test_');
      try {
        final logPath = '${tmp.path}${Platform.pathSeparator}steam_idle.log';
        final logger = DebugLogger.instance;
        logger.setSecrets(['SUPER_SECRET_API_KEY_123456', 'SECRET_SESSION_TOKEN']);

        // Off mode writes nothing
        await logger.configure(logFilePath: logPath, level: DebugLogger.levelOff, appVersion: '2.1.0');
        logger.info('test', 'should not write');
        expect(await File(logPath).exists(), isFalse);

        // Important mode writes INFO, filters DEBUG, redacts secrets
        await logger.configure(logFilePath: logPath, level: DebugLogger.levelImportant, appVersion: '2.1.0');
        logger.debug('test', 'hidden debug trace');
        logger.info('test', 'key=SUPER_SECRET_API_KEY_123456 cookie=SECRET_SESSION_TOKEN');

        // Second session appends blank-line separator & All mode includes DEBUG
        await logger.configure(logFilePath: logPath, level: DebugLogger.levelAll, appVersion: '2.1.0');
        logger.debug('test', 'visible debug trace');

        final content = await File(logPath).readAsString();
        expect(content, isNot(contains('SUPER_SECRET_API_KEY_123456')));
        expect(content, isNot(contains('SECRET_SESSION_TOKEN')));
        expect(content, contains('[REDACTED]'));
        expect(content, isNot(contains('hidden debug trace')));
        expect(content, contains('visible debug trace'));
        expect(content, contains('\n\n\n================ Steam Idle Automation'));
      } finally {
        CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
        await tmp.delete(recursive: true);
      }
    });

    test('Mini-Browser cookie extractor prefers store.steampowered.com', () {
      final cookies = [
        {'domain': '.steampowered.com', 'name': 'sessionid', 'value': 'old_generic'},
        {'domain': 'store.steampowered.com', 'name': 'sessionid', 'value': 'fresh_store_sid'},
        {'domain': 'store.steampowered.com', 'name': 'steamLoginSecure', 'value': 'fresh_sls'},
      ];
      final extracted = SteamMiniBrowserLogin.extractStoreCookies(cookies);
      expect(extracted?['sessionid'], 'fresh_store_sid');
      expect(extracted?['steamLoginSecure'], 'fresh_sls');
    });

    test('VDF reader parses loginusers.vdf, localconfig.vdf, and binary packageinfo.vdf', () async {
      final tmp = await Directory.systemTemp.createTemp('steam_idle_vdf_test_');
      try {
        final cfgDir = await Directory('${tmp.path}${Platform.pathSeparator}config').create(recursive: true);
        await File('${cfgDir.path}${Platform.pathSeparator}loginusers.vdf').writeAsString('''
"users"
{
  "76561198000000123"
  {
    "MostRecent" "1"
  }
}
''');
        final sid = await SteamVdfReader.detectSteamId64(tmp);
        expect(sid, '76561198000000123');

        final accId = 76561198000000123 - 76561197960265728;
        final udDir = await Directory(
          '${tmp.path}${Platform.pathSeparator}userdata${Platform.pathSeparator}$accId${Platform.pathSeparator}config',
        ).create(recursive: true);
        await File('${udDir.path}${Platform.pathSeparator}localconfig.vdf').writeAsString('''
"UserLocalConfigStore"
{
  "Software" { "Valve" { "Steam" { "apps" {
    "620" { "Playtime" "185" }
  }}}}
}
''');
        final playtimes = await SteamVdfReader.readLocalPlaytimes(tmp, sid!);
        expect(playtimes[620], 185.0);

        // Minimal synthetic binary packageinfo.vdf (v27) with package 555 -> appid 777
        final appcache = await Directory('${tmp.path}${Platform.pathSeparator}appcache').create(recursive: true);
        final bb = BytesBuilder();
        void addU32(int v) => bb.add((ByteData(4)..setUint32(0, v, Endian.little)).buffer.asUint8List());
        addU32(0x06565527); // v27 magic
        addU32(1); // universe
        addU32(555); // pkgId
        bb.add(Uint8List(24)); // hash(20) + change(4)
        // Binary KV: map "555" { map "appids" { int32 "0" = 777 } }
        bb.add([0x00, ...'555'.codeUnits, 0x00]);
        bb.add([0x00, ...'appids'.codeUnits, 0x00]);
        bb.add([0x02, ...'0'.codeUnits, 0x00]);
        addU32(777);
        bb.add([0x08, 0x08, 0x08]); // close appids, 555, root
        addU32(0xFFFFFFFF); // EOF sentinel
        await File('${appcache.path}${Platform.pathSeparator}packageinfo.vdf').writeAsBytes(bb.toBytes());

        final pkg = await SteamVdfReader.readPackageInfo(tmp);
        expect(pkg.subIds, contains(555));
        expect(pkg.appIds, contains(777));
      } finally {
        CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
        await tmp.delete(recursive: true);
      }
    });

    test('SteamCleanupService removes ONLY empty uninstalled shadercache dirs', () async {
      final tmp = await Directory.systemTemp.createTemp('steam_idle_cleanup_test_');
      try {
        final sa = await Directory('${tmp.path}${Platform.pathSeparator}steamapps').create(recursive: true);
        // App 100 is installed -> must NOT be removed
        await File('${sa.path}${Platform.pathSeparator}appmanifest_100.acf').writeAsString('"AppState" {}');
        final sc100 = await Directory('${sa.path}${Platform.pathSeparator}shadercache${Platform.pathSeparator}100').create(recursive: true);
        // App 200 is uninstalled and empty -> MUST be removed
        final sc200 = await Directory('${sa.path}${Platform.pathSeparator}shadercache${Platform.pathSeparator}200').create(recursive: true);
        // App 300 is uninstalled but has a real file -> must NOT be removed
        final sc300 = await Directory('${sa.path}${Platform.pathSeparator}shadercache${Platform.pathSeparator}300').create(recursive: true);
        await File('${sc300.path}${Platform.pathSeparator}real.cache').writeAsString('data');

        // Test cleanEmptyShaderCaches logic without touching Windows registry by verifying folder behavior
        final res = await SteamCleanupService.cleanLeftovers(
          customSteamPath: tmp.path,
          cleanRegistry: false,
        );
        expect(res.removedShaderDirs, 1);
        expect(await sc100.exists(), isTrue);
        expect(await sc200.exists(), isFalse);
        expect(await sc300.exists(), isTrue);
      } finally {
        CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
        await tmp.delete(recursive: true);
      }
    });

    test('CoverCache supports off/owned/all modes, refreshStuckImages generation bump & clearDiskCache', () async {
      final tmp = await Directory.systemTemp.createTemp('steam_idle_covercache_test_');
      try {
        final cc = CoverCache.instance;
        cc.configure(dataDir: tmp.path, mode: CoverCache.modeOwned);
        expect(cc.mode, CoverCache.modeOwned);

        // Seed a fake cached cover file on disk and verify stats & clearDiskCache
        final cacheDir = await Directory('${CacheDir.of(tmp.path)}${Platform.pathSeparator}cover_cache').create(recursive: true);
        final f1 = File('${cacheDir.path}${Platform.pathSeparator}620.jpg');
        await f1.writeAsBytes(List<int>.filled(1024, 42));

        final st1 = await cc.stats();
        expect(st1.fileCount, 1);
        expect(st1.totalBytes, 1024);

        final genBefore = cc.generation.value;
        await cc.refreshStuckImages();
        expect(cc.generation.value, genBefore + 1);

        final cleared = await cc.clearDiskCache();
        expect(cleared.fileCount, 1);
        final st2 = await cc.stats();
        expect(st2.fileCount, 0);

        cc.configure(dataDir: tmp.path, mode: CoverCache.modeAll);
        expect(cc.mode, CoverCache.modeAll);
        cc.configure(dataDir: tmp.path, mode: CoverCache.modeOff);
        expect(cc.mode, CoverCache.modeOff);
      } finally {
        CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
        await tmp.delete(recursive: true);
      }
    });

    test('DebugLogger showDebugInWindow filter & safe Settings summary header work cleanly', () async {
      final tmp = await Directory.systemTemp.createTemp('steam_idle_dlog_ui_test_');
      try {
        final logPath = '${tmp.path}${Platform.pathSeparator}steam_idle.log';
        final logger = DebugLogger.instance;
        await logger.clearFile();
        logger.showDebugInWindow = false;
        const cfg = AppConfig(apiKey: 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA', steamId: '76561198000000123');
        logger.setSecrets([cfg.apiKey]);
        await logger.configure(
          logFilePath: logPath,
          level: DebugLogger.levelAll,
          appVersion: '2.2.0',
          settingsSummary: cfg.formatSafeSummary(),
        );
        logger.info('app', 'normal info');
        logger.debug('app', 'verbose debug');

        // Hidden from window when showDebugInWindow == false, visible when true
        expect(logger.visibleLines.any((l) => l.contains('verbose debug')), isFalse);
        logger.showDebugInWindow = true;
        expect(logger.visibleLines.any((l) => l.contains('verbose debug')), isTrue);

        // File contains settings summary header and never raw API key
        final txt = await File(logPath).readAsString();
        expect(txt, contains('Settings:'));
        expect(txt, isNot(contains('AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA')));
      } finally {
        CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
        await tmp.delete(recursive: true);
      }
    });

    test('FreeScanOptions builds exact Steam Store query params and filterAndSort handles all types & sorts', () {
      const allOpts = FreeScanOptions(
        includeGames: true,
        includeDemos: true,
        includeDlc: true,
        includeSoftware: true,
        includeSoundtracks: true,
        includeMods: true,
        onlyAchievements: false,
        onlyTradingCards: false,
        skipOwned: false,
        sortBy: 'appid_desc',
      );
      final qAll = allOpts.toStoreQueryParams(start: 200, count: 100);
      expect(qAll.containsKey('category1'), isFalse);
      expect(qAll.containsKey('category2'), isFalse);
      expect(qAll['sort_by'], 'Released_DESC');
      expect(qAll['start'], '200');

      const filteredOpts = FreeScanOptions(
        includeGames: true,
        includeDemos: false,
        includeDlc: true,
        includeSoftware: false,
        includeSoundtracks: false,
        includeMods: false,
        onlyAchievements: true,
        onlyTradingCards: true,
        skipOwned: true,
        sortBy: 'achievements_desc',
        searchTerm: 'quest',
      );
      final qFlt = filteredOpts.toStoreQueryParams();
      expect(qFlt['category1'], '998,21');
      expect(qFlt['category2'], '22,29');
      expect(qFlt['term'], 'quest');

      final catalog = [
        PreviewFreePackage(appid: 10, subid: 1, name: 'Zeta Game', achievements: 50, isDemo: false, itemType: 'game'),
        PreviewFreePackage(appid: 20, subid: 2, name: 'Alpha Demo', achievements: 80, isDemo: true, itemType: 'demo'),
        PreviewFreePackage(appid: 30, subid: 3, name: 'Beta DLC', achievements: 120, isDemo: false, itemType: 'dlc', hasTradingCards: true),
        PreviewFreePackage(appid: 40, subid: 4, name: 'Owned Hit', achievements: 200, isDemo: false, itemType: 'game', state: FreePkgState.claimed),
        PreviewFreePackage(appid: 50, subid: 5, name: 'No Ach OST', achievements: 0, isDemo: false, itemType: 'soundtrack'),
      ];

      // Default no_demos + achievements + skipOwned -> Beta DLC (120) then Zeta Game (50)
      final defaultRes = FreePackagesService.filterAndSort(
        catalog,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: false,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: false,
          includeMods: false,
          onlyAchievements: true,
          skipOwned: true,
          sortBy: 'achievements_desc',
        ),
      );
      expect(defaultRes.map((e) => e.appid).toList(), [30, 10]);

      // Status tab 'claimed' MUST show owned items even when skipOwned is true
      final claimedRes = FreePackagesService.filterAndSort(
        catalog,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: true,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: true,
          includeMods: true,
          onlyAchievements: false,
          skipOwned: true,
        ),
        statusFilter: 'claimed',
      );
      expect(claimedRes.map((e) => e.appid).toList(), [40]);

      // Name A-Z sort across all items
      final nameAsc = FreePackagesService.filterAndSort(
        catalog,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: true,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: true,
          includeMods: true,
          onlyAchievements: false,
          skipOwned: false,
          sortBy: 'name_asc',
        ),
      );
      expect(nameAsc.first.name, 'Alpha Demo');
      expect(nameAsc.last.name, 'Zeta Game');

      // Trading cards filter
      final cardsOnly = FreePackagesService.filterAndSort(
        catalog,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: true,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: true,
          includeMods: true,
          onlyAchievements: false,
          onlyTradingCards: true,
          skipOwned: false,
        ),
      );
      expect(cardsOnly.map((e) => e.appid).toList(), [30]);

      // achievements_asc puts positive achievement counts ascending BEFORE 0-achievement items
      final achAsc = FreePackagesService.filterAndSort(
        catalog,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: true,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: true,
          includeMods: true,
          onlyAchievements: false,
          skipOwned: false,
          sortBy: 'achievements_asc',
        ),
      );
      // Strict sort (v2.3.1): known counts ascending, then 0 – no hidden status reordering
      expect(achAsc.map((e) => e.appid).toList(), [10, 20, 30, 40, 50]);

      // achievements_desc is strict too: owned 200 stays on top, unknown (-1) goes last
      final withUnknown = [
        ...catalog,
        PreviewFreePackage(appid: 60, subid: 6, name: 'Loading', achievements: -1, isDemo: false),
      ];
      final achDescAll = FreePackagesService.filterAndSort(
        withUnknown,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: true,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: true,
          includeMods: true,
          onlyAchievements: false,
          skipOwned: false,
          sortBy: 'achievements_desc',
        ),
      );
      expect(achDescAll.map((e) => e.appid).toList(), [40, 30, 20, 10, 50, 60]);
      final achAscAll = FreePackagesService.filterAndSort(
        withUnknown,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: true,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: true,
          includeMods: true,
          onlyAchievements: false,
          skipOwned: false,
          sortBy: 'achievements_asc',
        ),
      );
      expect(achAscAll.last.appid, 60);

      // AppID sorts
      final appDesc = FreePackagesService.filterAndSort(
        catalog,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: true,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: true,
          includeMods: true,
          onlyAchievements: false,
          skipOwned: false,
          sortBy: 'appid_desc',
        ),
      );
      expect(appDesc.map((e) => e.appid).toList(), [50, 40, 30, 20, 10]);
    });

    test('Name sort ignores case and leading quotes/symbols', () {
      expect(FreePackagesService.sortableName('"Dota 2"'), 'dota 2"');
      expect(FreePackagesService.sortableName('★ Star'), 'star');
      expect(FreePackagesService.sortableName('!!!'), '!!!');
      final list = [
        PreviewFreePackage(appid: 1, subid: 0, name: '"Dota 2"', achievements: 0, isDemo: false),
        PreviewFreePackage(appid: 2, subid: 0, name: 'apex', achievements: 0, isDemo: false),
        PreviewFreePackage(appid: 3, subid: 0, name: 'Bravo', achievements: 0, isDemo: false),
      ];
      final res = FreePackagesService.filterAndSort(
        list,
        options: const FreeScanOptions(
          includeGames: true,
          includeDemos: true,
          includeDlc: true,
          includeSoftware: true,
          includeSoundtracks: true,
          includeMods: true,
          onlyAchievements: false,
          skipOwned: false,
          sortBy: 'name_asc',
        ),
      );
      expect(res.map((e) => e.appid).toList(), [2, 3, 1]);
    });

    test('Keyless achievement count parser', () {
      expect(
        FreePackagesService.parseGlobalAchievementCount(
          '{"achievementpercentages":{"achievements":[{"name":"A","percent":"1"},{"name":"B","percent":"2"}]}}',
        ),
        2,
      );
      expect(FreePackagesService.parseGlobalAchievementCount('{"achievementpercentages":{}}'), 0);
      expect(FreePackagesService.parseGlobalAchievementCount('{}'), 0);
      expect(FreePackagesService.parseGlobalAchievementCount('not json'), isNull);
    });

    test('cleanHtmlName decodes HTML entities and loadCachedPackages reads v1.x achievements map', () async {
      expect(
        FreePackagesService.cleanHtmlName('Our Life: Beginnings &amp; Always'),
        'Our Life: Beginnings & Always',
      );
      expect(
        FreePackagesService.cleanHtmlName('&quot;NOBUNAGA&#39;S&quot; &amp;amp; Co&#x2019;s\u00A0Game'),
        '"NOBUNAGA\'S" & Co’s Game',
      );
      expect(
        FreePackagesService.cleanHtmlName('<b>Rideshare &quot;Stimulator&quot;</b> &gt; Demo'),
        'Rideshare "Stimulator" > Demo',
      );

      final tmp = await Directory.systemTemp.createTemp('steam_idle_freecache_test_');
      try {
        final cacheFile = File(CacheDir.file(tmp.path, 'free_cache.json'));
        await cacheFile.parent.create(recursive: true);
        await cacheFile.writeAsString('''
{
  "version": 1,
  "items": {
    "app:230410": {"appid": 230410, "subid": null, "name": "Warframe &amp; Friends", "achievements": null, "item_type": "game"},
    "app:570": {"appid": 570, "subid": null, "name": "&quot;Dota 2&quot;", "achievements": null, "item_type": "game"},
    "app:999999": {"appid": 999999, "subid": null, "name": "Unchecked Freebie", "achievements": null, "item_type": "game"}
  },
  "achievements": {
    "230410": 193,
    "570": 0
  }
}
''');
        final res = await FreePackagesService.loadCachedPackages(tmp.path, <int>{});
        final byId = {for (final p in res.packages) p.appid: p};
        expect(byId[230410]?.achievements, 193);
        expect(byId[230410]?.name, 'Warframe & Friends');
        expect(byId[570]?.achievements, 0);
        expect(byId[570]?.name, '"Dota 2"');
        expect(byId[999999]?.achievements, -1); // unchecked, ready for background enrichment

        // Repaired HTML names were written back cleanly (v3.7.4: into steam_cache.db)
        final updatedTxt = jsonEncode(CacheStore.load(cacheFile.path));
        expect(updatedTxt, isNot(contains('&amp;')));
        expect(updatedTxt, isNot(contains('&quot;')));
      } finally {
        CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
        await tmp.delete(recursive: true);
      }
    });
  });

  group('Flutter UI Regression Tests (Themes, OSD-Safe, All 5 Tabs, 7 Ach Orders, Dialogs)', () {
    testWidgets('All 5 tabs, 3 live themes, OSD-Safe, 7 Ach orders & dialogs render with zero overflows', (tester) async {
      tester.view.physicalSize = const Size(1600, 960);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);
      addTearDown(tester.view.resetDevicePixelRatio);

      await tester.pumpWidget(const SteamIdlePreviewApp(autoLoadRealLibrary: false));
      await tester.pump(const Duration(milliseconds: 100));

      // Toggle OSD-Safe mode on & off cleanly
      await tester.tap(find.text('OSD-Safe'));
      await tester.pump(const Duration(milliseconds: 250));
      await tester.tap(find.text('OSD-Safe'));
      await tester.pump(const Duration(milliseconds: 250));

      // Switch all 3 live themes
      for (final name in ['Arcade Trophy', 'Minimal Studio', 'Steam Neon']) {
        await tester.tap(find.text(name));
        await tester.pump(const Duration(milliseconds: 120));
      }

      // Open Achievements tab & verify AppID column + sort dropdown
      await tester.tap(find.text('Achievements').first);
      await tester.pump(const Duration(milliseconds: 300));
      expect(find.text('Trophäen-Fortschritt'), findsOneWidget);
      expect(find.text('AppID'), findsAtLeastNWidgets(1));

      // v2.9.1: status tabs instead of the extra "Liste anzeigen" window
      expect(find.textContaining('Geprüft ('), findsOneWidget);
      await tester.tap(find.textContaining('Übersprungen (').first);
      await tester.pump(const Duration(milliseconds: 200));
      await tester.tap(find.textContaining('Alle (').first);
      await tester.pump(const Duration(milliseconds: 200));

      // Open Free Packages tab, verify overview KPIs, AppID column, scan settings, sort & row selection clear
      await tester.tap(find.text('Free Packages'));
      await tester.pump(const Duration(milliseconds: 300));
      expect(find.text('Paket / Spiel'), findsOneWidget);
      expect(find.text('AppID'), findsAtLeastNWidgets(1));
      expect(find.text('230410'), findsOneWidget);
      expect(find.text('🏆 193'), findsOneWidget);
      expect(find.text('Geladen'), findsOneWidget);
      expect(find.text('Offen'), findsOneWidget);
      expect(find.text('Hinzugefügt'), findsOneWidget);
      expect(find.text('Übersprungen'), findsOneWidget);
      expect(find.text('Alle (ALLE)'), findsOneWidget);
      expect(find.text('Ohne Demos + Ach.'), findsOneWidget);
      expect(find.text('🏆 Meiste Achievements'), findsOneWidget);

      // Tap a row to select it, then tap top bar to verify deselection works without error
      await tester.tap(find.text('Warframe'));
      await tester.pump(const Duration(milliseconds: 350));
      await tester.tap(find.text('OSD-Safe'));
      await tester.pump(const Duration(milliseconds: 120));
      await tester.tap(find.text('OSD-Safe'));
      await tester.pump(const Duration(milliseconds: 120));

      // Toggle a preset directly above the list & collapse/re-expand Scan-Filter panel
      await tester.tap(find.text('Alle (ALLE)'));
      await tester.pump(const Duration(milliseconds: 120));
      await tester.tap(find.text('Scan-Filter ▴'));
      await tester.pump(const Duration(milliseconds: 120));
      expect(find.text('Scan-Filter ▾'), findsOneWidget);
      await tester.tap(find.text('Scan-Filter ▾'));
      await tester.pump(const Duration(milliseconds: 120));

      // v2.5.0: right-click menu on a Free Packages row
      await tester.tapAt(tester.getCenter(find.text('Warframe')), buttons: kSecondaryMouseButton);
      await tester.pump(const Duration(milliseconds: 300));
      expect(find.text('Jetzt hinzufügen'), findsOneWidget);
      expect(find.text('Steam-Seite öffnen'), findsOneWidget);
      await tester.tapAt(const Offset(5, 5));
      await tester.pump(const Duration(milliseconds: 300));

      // v2.9.1: the "Übersprungen" card opens the Skipped tab (no extra window)
      await tester.tap(find.text('Übersprungen'));
      await tester.pump(const Duration(milliseconds: 300));
      expect(find.textContaining('Übersprungene Pakete'), findsNothing);
      expect(find.text('Übersprungene erneut versuchen'), findsOneWidget);
      await tester.tap(find.textContaining('Alle (').first);
      await tester.pump(const Duration(milliseconds: 300));

      await tester.tap(find.text('SubIDs'));
      await tester.pump(const Duration(milliseconds: 200));
      expect(find.text('SteamDB SubIDs importieren'), findsOneWidget);
      await tester.tap(find.text('Abbrechen'));
      await tester.pump(const Duration(milliseconds: 200));

      // Open Live-Log & Settings tabs
      await tester.tap(find.text('Live-Log'));
      await tester.pump(const Duration(milliseconds: 200));
      expect(find.text('Datei leeren'), findsOneWidget);

      await tester.tap(find.text('Themes & Settings'));
      await tester.pump(const Duration(milliseconds: 200));
      expect(find.text('Alle Einstellungen speichern'), findsOneWidget);
      expect(find.text('Bilder-Cache erneuern (hängende Bilder)'), findsOneWidget);
      expect(find.text('Nur eigene Spiele'), findsOneWidget);
      expect(find.text('Komplett für alle (inkl. Free Packages)'), findsOneWidget);
      expect(find.text('Steam neu starten'), findsOneWidget);
      expect(find.text('Erledigt-Listen zurücksetzen'), findsOneWidget);
      expect(find.text('Session prüfen'), findsOneWidget);
      expect(find.textContaining('Aktiver Modus:'), findsOneWidget);
      expect(find.byKey(const ValueKey('fold_now_data')), findsOneWidget); // v4.2.6: card "folders"
      await tester.ensureVisible(find.text('Vorteile & Nachteile'));
      await tester.tap(find.text('Vorteile & Nachteile'));
      await tester.pump(const Duration(milliseconds: 250));
      expect(find.text('Lokal-Modus (ohne Key) vs. Steam Web API-Key'), findsOneWidget);
      await tester.tap(find.text('Schließen'));
      await tester.pump(const Duration(milliseconds: 250));

      // v2.4.0: safety question before restarting Steam (cancel = nothing happens)
      await tester.ensureVisible(find.text('Steam neu starten'));
      await tester.pump(const Duration(milliseconds: 100));
      await tester.tap(find.text('Steam neu starten'));
      await tester.pump(const Duration(milliseconds: 250));
      expect(find.text('Steam neu starten?'), findsOneWidget);
      await tester.tap(find.text('Abbrechen'));
      await tester.pump(const Duration(milliseconds: 250));
      expect(find.text('Steam neu starten?'), findsNothing);
    });

    testWidgets('60,000-row virtualized ListView scrolls smoothly to bottom without crashing', (tester) async {
      final ctrl = ScrollController();
      addTearDown(ctrl.dispose);
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Scrollbar(
              controller: ctrl,
              thumbVisibility: true,
              child: ListView.builder(
                controller: ctrl,
                itemCount: 60000,
                itemExtent: 38,
                itemBuilder: (_, i) => Text('Package #$i'),
              ),
            ),
          ),
        ),
      );
      expect(find.text('Package #0'), findsOneWidget);
      ctrl.jumpTo(ctrl.position.maxScrollExtent);
      await tester.pump();
      expect(find.text('Package #59999'), findsOneWidget);
    });
  });
}
