import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:isolate';
import 'dart:math' as math;
import 'dart:ui' show AppExitResponse;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'ai_panel.dart';
import 'core/achievement_view.dart';
import 'core/stats_editor.dart';
import 'core/claim_window.dart';
import 'core/cleanup.dart';
import 'core/column_filter.dart';
import 'core/config_store.dart';
import 'core/master_key.dart';
import 'core/transfer_pack.dart';
import 'core/cover_cache.dart';
import 'core/debug_log.dart';
import 'core/desktop_shell.dart';
import 'core/eta.dart';
import 'core/free_filter.dart';
import 'core/free_live.dart';
import 'core/free_packages.dart';
import 'core/card_farming.dart';
import 'core/free_watch.dart';
import 'accounts_card.dart';
import 'core/account_switch.dart';
import 'core/event_helper.dart';
import 'events_card.dart';
import 'morning_card.dart';
import 'core/game_cheats.dart';
import 'core/morning_report.dart';
import 'core/other_device.dart';
import 'core/safe_store.dart';
import 'core/steam_paths.dart';
import 'core/other_device_texts.dart';
import 'core/play_detect.dart';
import 'core/play_history.dart';
import 'core/license_cleanup.dart';
import 'core/key_redeem.dart';
import 'core/l10n.dart';
import 'core/media_library.dart';

import 'core/remote_details.dart';
import 'core/remote_server.dart';
import 'core/remote_tls.dart';
import 'core/run_control.dart';
import 'beat_times_card.dart';
import 'core/beat_times.dart';
import 'core/collection_extras.dart';
import 'core/game_facts.dart';
import 'core/game_facts_texts.dart';
import 'core/protondb.dart';
import 'core/price_target.dart';
import 'core/problems.dart';
import 'core/profile_features.dart';
import 'core/live_target.dart';
import 'core/licence.dart';
import 'core/licence_texts.dart';
import 'core/refund_guard.dart';
import 'collections_dialog.dart';
import 'core/collection_rules.dart';
import 'core/community_login.dart';
import 'core/collections_tidy.dart';
import 'core/inventory.dart';
import 'core/market.dart';
import 'core/market_desk.dart';
import 'core/login_pause.dart';
import 'core/ludusavi.dart';
import 'core/save_browser.dart';
import 'core/save_editor.dart';
import 'core/savegames.dart';
import 'core/stats_dashboard.dart';
import 'core/autostart.dart';
import 'core/storage.dart';
import 'core/store_userdata.dart';
import 'core/scheduler.dart';
import 'core/handoff.dart';
import 'core/elevate.dart';
import 'core/self_update.dart';
import 'core/setup_live.dart';
import 'core/schedule.dart';
import 'core/settings_layout.dart';
import 'core/steam_library.dart';
import 'core/steam_login.dart';
import 'core/steamworks_finder.dart';
import 'core/update_auto.dart';
import 'core/update_permission.dart';
import 'core/update_watch.dart';
import 'core/updater.dart';
import 'core/changelog.dart';
import 'core/version_back.dart';
import 'core/update_texts.dart' show kUpdateDe;
import 'changelog_view.dart';
import 'version_back_dialog.dart';
import 'core/vdf_reader.dart';
import 'core/wishlist.dart';
import 'free_filter_box.dart';
import 'free_live_box.dart';
import 'media_dialog.dart';
import 'models.dart';
import 'remote_qr.dart';
import 'inventory_view.dart';
import 'packs_view.dart';
import 'market_dialog.dart';
import 'theme.dart';
import 'core/cache_dir.dart';
import 'core/cache_manager.dart';
import 'core/cache_store.dart';
import 'ach_extras_view.dart';
import 'core/ach_extras.dart';
import 'core/kept.dart';
import 'core/kept_texts.dart';
import 'core/ach_extras_texts.dart';
import 'core/ach_potential.dart';
import 'core/bundles.dart';
import 'core/bundles_texts.dart';
import 'core/cart.dart';
import 'core/catalog.dart';
import 'cheat_dialog.dart';
import 'core/store_picture_texts.dart';
import 'core/packages_texts.dart';
import 'core/steam_packages.dart';
import 'core/store_pictures.dart';
import 'core/store_search.dart';
import 'core/store_search_texts.dart';
import 'core/phone_login.dart';
import 'core/phone_push.dart';
import 'core/remote_relay.dart';
import 'core/picture_finder.dart';
import 'core/family.dart';
import 'core/desktop_note.dart';
import 'core/limit_watch.dart';
import 'core/ach_reach.dart';
import 'core/folder_move.dart';
import 'core/rank_hunter.dart';
import 'core/slot_share.dart';
import 'core/playlists.dart';
import 'core/stop_all.dart';
import 'core/unlock_pacing.dart';
import 'family_card.dart';
import 'folders_card.dart';
import 'phone_login_card.dart';
import 'phone_push_card.dart';
import 'phone_relay_card.dart';
import 'picture_sources_card.dart';
import 'limit_watch_card.dart';
import 'ach_reach_card.dart';
import 'rank_hunter_view.dart';
import 'slot_share_card.dart';
import 'playlists_dialog.dart';
import 'stop_all_view.dart';
import 'core/tripwire.dart';
import 'tripwire_card.dart';
import 'packages_card.dart';
import 'store_pictures_card.dart';
import 'unlock_pacing_card.dart';
import 'update_auto_widgets.dart';

/// The one place for the app version (window, sidebar, debug log).
const String kAppVersion = '4.7.3';

Future<void> main(List<String> args) async {
  // v3.9.3: the updater's helper with admin rights – swaps the files and ends, no window.
  if (ElevatedUpdate.isHelperCall(args)) exit(ElevatedUpdate.helperMain(args));
  // v4.2.0: the task that installs updates without a question of Windows, and its set-up.
  if (UpdatePermission.isCall(args)) exit(await UpdatePermission.main(args, kAppVersion));
  Autostart.launchArgs = args;
  _waitForPreviousVersion(args);
  WidgetsFlutterBinding.ensureInitialized();
  DebugLogger.instance.installGlobalErrorHooks();
  // Keep decoded image memory bounded when rapidly scrolling 500+ games / 60,000+ Free Packages
  CoverCache.instance.setMemory(kStorePictureDefaults['qt_pic_memory_mb']! as int); // v4.1.7: `qt_pic_memory_mb`
  await VersionBack.comeBack(ConfigStore.activeDataDir(), kAppVersion); // v4.6.3: before the settings are read
  await finishFolderMove(); // v4.2.6: before anything opens a file of the program
  runApp(const SteamIdlePreviewApp());
}

/// v3.6.8: after a built-in update the new version is started while the old one
/// is still closing – wait (at most 20 s) until it is gone, so the window, the
/// phone port and the files are free again.
void _waitForPreviousVersion(List<String> args) {
  final (oldPid, _) = SelfUpdate.parseAfterUpdate(args);
  if (oldPid == null || oldPid <= 0 || oldPid == pid) return;
  final until = DateTime.now().add(const Duration(seconds: 20));
  while (Handoff.pidAlive(oldPid) && DateTime.now().isBefore(until)) {
    sleep(const Duration(milliseconds: 200));
  }
}

enum ViewDensity { compactTable, mediumCards, largeCovers }

enum StatusFilter { all, running, open, done }

class SteamIdlePreviewApp extends StatefulWidget {
  const SteamIdlePreviewApp({super.key, this.autoLoadRealLibrary = true});

  final bool autoLoadRealLibrary;

  @override
  State<SteamIdlePreviewApp> createState() => _SteamIdlePreviewAppState();
}

class _SteamIdlePreviewAppState extends State<SteamIdlePreviewApp> {
  AppStylePreset _preset = AppStylePreset.steamNeon;

  @override
  Widget build(BuildContext context) {
    final palette = AppPalette.of(_preset);
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Steam Idle Automation v$kAppVersion (${AppUpdater.edition})',
      theme: palette.toThemeData(),
      // v3.8.6: right-to-left for Arabic (Settings › Language › Advanced › Text direction).
      builder: (context, child) => ValueListenableBuilder<int>(
        valueListenable: L10n.changes,
        builder: (context, _, _) => Directionality(textDirection: L10n.textDirection, child: child ?? const SizedBox()),
      ),
      home: PreviewShell(
        preset: _preset,
        palette: palette,
        autoLoadRealLibrary: widget.autoLoadRealLibrary,
        onPresetChanged: (p) => setState(() => _preset = p),
      ),
    );
  }
}

class PreviewShell extends StatefulWidget {
  const PreviewShell({
    super.key,
    required this.preset,
    required this.palette,
    required this.autoLoadRealLibrary,
    required this.onPresetChanged,
  });

  final AppStylePreset preset;
  final AppPalette palette;
  final bool autoLoadRealLibrary;
  final ValueChanged<AppStylePreset> onPresetChanged;

  @override
  State<PreviewShell> createState() => _PreviewShellState();

  /// Tests only: starts as if an update had just handed over these games.
  @visibleForTesting
  static Map<String, int> debugTakeover = const {};
}

class _PreviewShellState extends State<PreviewShell>
    with SingleTickerProviderStateMixin, WidgetsBindingObserver
    implements RemoteBridge, RemoteDetails, RemoteOnTheRoad, DesktopShellHost {
  NavTab _tab = NavTab.playtime;
  ViewDensity _density = ViewDensity.compactTable;
  StatusFilter _statusFilter = StatusFilter.all;

  late List<PreviewGame> _games;

  /// v4.5.7: the library of the last time, shown until Steam has answered. Only to look at: runs use [_games].
  List<PreviewGame>? _keptGames;
  double _keptAt = 0;
  List<PreviewGame> get _listed => _keptGames ?? _games;

  /// True (and says so) while only the kept list is there.
  bool get _listNotFresh {
    if (_keptGames == null) return false;
    _showToast(tr('Bibliothek wird schon geladen…'));
    return true;
  }
  late List<PreviewFreePackage> _freePackages;

  bool _usingRealSteam = false;
  bool _loadingSteam = false;
  bool _loadingAchStats = false;
  int _achLoadedCount = 0;
  int _achTotalToLoad = 0;
  bool _scanningFreeStore = false;
  bool _loginActive = false;
  bool _disposed = false;
  final Set<int> _doneIds = {};
  final Set<int> _achDoneIds = {};
  /// Games whose Achievements worker could not start in this run (e.g. Steam
  /// refused SteamAPI_Init). Skipped until the next run so one broken game
  /// can never block the whole queue in an endless retry loop.
  final Set<int> _achFailedIds = {};
  final Map<int, String> _achLastError = {};
  final Map<String, int> _freeFailCounts = {};
  EtaEngine _eta = EtaEngine();
  EtaResult? _lastFreeEta;
  DateTime? _etaLastTick;
  DateTime _etaLastSave = DateTime.now();

  /// Games the running Free Packages pipeline will still hand to Playtime / Achievements.
  FreeInflow? _freeInflow() {
    if (!_freeRunning) return null;
    final waiting = _freePackages.where((x) => x.state == FreePkgState.waiting).toList();
    final est = _lastFreeEta ?? _eta.estimateFreePackages(waiting.length, cfg: _userConfig, running: true);
    if (est.claims < 1 || (est.ratePerHour ?? 0) <= 0) return null;
    final withAch = waiting.where((x) => x.achievements > 0).toList();
    final share = waiting.isEmpty ? 1.0 : withAch.length / waiting.length;
    final avg = withAch.isEmpty ? 12.0 : withAch.fold<int>(0, (a, b) => a + b.achievements) / withAch.length;
    return FreeInflow(count: est.claims, ratePerHour: est.ratePerHour!, achShare: share, avgAchievements: avg);
  }

  /// Learns when the app is working (daily rhythm) and how long Free Packages runs.
  void _etaTick() {
    final now = DateTime.now();
    final last = _etaLastTick;
    final anyActive = _playtimeRunning || _achRunning || _freeRunning || _cardFarmer != null;
    if (!anyActive) {
      _etaLastTick = null;
      return;
    }
    _etaLastTick = now;
    if (last == null) return;
    final dt = (now.difference(last).inMilliseconds / 1000.0).clamp(0.0, 10.0);
    _eta.recordActivity(dt);
    if (_freeRunning && !_freeLoginWait) _eta.recordFreeProgress(activeSec: dt);
    if (now.difference(_etaLastSave).inSeconds >= 30) {
      _etaLastSave = now;
      unawaited(_eta.save(_userConfig.dataDirPath));
    }
  }

  late final PlayHistory _history = PlayHistory(folder: () => _userConfig.dataDirPath);
  DateTime? _historyWho;

  /// v4.4.1: keeps for good which game ran when (the year in review counts it).
  void _historyTick() {
    if (!_usingRealSteam || _userConfig.dataDirPath.isEmpty) return;
    PlayHistory.instance = _history;
    final now = DateTime.now();
    if (_historyWho == null || now.difference(_historyWho!) > const Duration(minutes: 1)) {
      _historyWho = now;
      unawaited(_accLoad().then<void>((found) => _history.account = found.$2, onError: (Object _) {}));
    }
    if (_history.account.isEmpty) return;
    _history.look(_workerMgr.jobs, (appid) => _games.where((g) => g.appid == appid).firstOrNull?.name);
  }

  TotalEta? _totalEtaCache;
  String _totalEtaLang = '';
  DateTime _totalEtaAt = DateTime.fromMillisecondsSinceEpoch(0);

  /// v3.5.0: one finish time for Free Packages + Achievements + Playtime running side by
  /// side (same simulation as the Python app). Recomputed at most every 10 s.
  TotalEta _totalEta() {
    final now = DateTime.now();
    final cached = _totalEtaCache;
    if (cached != null && _totalEtaLang == L10n.language && now.difference(_totalEtaAt).inSeconds < 10) return cached;
    _totalEtaLang = L10n.language;
    final c = _userConfig;
    final running = _playtimeRunning || _achRunning || _freeRunning;
    final useFree = running ? (_freeRunning && c.pipelineClaim) : c.pipelineClaim;
    final useAch = running ? (_achRunning || (_freeRunning && c.pipelineAchievements)) : c.pipelineAchievements;
    final usePt = running ? (_playtimeRunning || (_freeRunning && c.pipelinePlaytime)) : c.pipelinePlaytime;
    final waiting = _freePackages.where((x) => x.state == FreePkgState.waiting).toList();
    FreeLoad? free;
    FreeInflow? inflow;
    if (useFree && waiting.isNotEmpty) {
      free = EtaEngine.freeLoadOf(_eta.estimateFreePackages(waiting.length, cfg: c, running: _freeRunning));
      if (free != null) {
        final withAch = waiting.where((x) => x.achievements > 0).toList();
        final avg = withAch.isEmpty ? 12.0 : withAch.fold<int>(0, (a, b) => a + b.achievements) / withAch.length;
        inflow = FreeInflow(
            count: free.claims,
            ratePerHour: math.max(0.1, free.ratePerHour),
            achShare: withAch.length / waiting.length,
            avgAchievements: avg);
      }
    }
    final ach = (useAch && _games.isNotEmpty) ? _eta.achievementsLoad(_games, c, _achSlots, inflow: inflow) : null;
    final pt = (usePt && _games.isNotEmpty) ? _eta.playtimeLoad(_games, _runConfig, _ptSlotsMax) : null;
    final pool = math.max(1, SlotShare.poolSize(_shareOpts) - _slotPool.activeForOwner('cards'));
    final est = _eta.estimateTotal(free, ach, pt, pool: pool, running: running, preview: !running);
    _totalEtaCache = est;
    _totalEtaAt = now;
    return est;
  }

  /// Small KPI with the total ETA and its explanation on hover (all three views).
  Widget _totalEtaKpi(AppPalette p) {
    final total = _totalEta();
    final kpi = _miniKpi(p, tr('Gesamt (alle Modi)'), total.label, total.subLabel, p.success);
    return KeyedSubtree(
      key: const ValueKey('total_eta'),
      child: total.details.isEmpty
          ? kpi
          : Tooltip(message: total.details, waitDuration: const Duration(milliseconds: 300), child: kpi),
    );
  }

  Widget _etaTip(EtaResult eta, Widget child) =>
      eta.details.isEmpty ? child : Tooltip(message: eta.details, waitDuration: const Duration(milliseconds: 300), child: child);
  String _librarySourceLabel = 'Demo-Bibliothek';
  final List<String> _logs = [];
  final TextEditingController _apiKeyCtrl = TextEditingController();
  final TextEditingController _steamIdCtrl = TextEditingController();
  final TextEditingController _targetHoursCtrl = TextEditingController();
  final TextEditingController _maxHoursCtrl = TextEditingController();
  final TextEditingController _achMaxCtrl = TextEditingController(text: '0');
  final TextEditingController _achDelayCtrl = TextEditingController(text: '1.0');
  final TextEditingController _achDelayMaxCtrl = TextEditingController(text: '0');
  bool _achNatural = false;
  // v3.5.2: two achievement counts (library / Steam profile), each can be hidden
  bool _achCountLibrary = true;
  bool _achCountSteam = true;
  // v3.8.0: stats & achievement editor options (config.json keys, see kStatsEditorDefaults)
  Map<String, Object> _editorOpts = Map.of(kStatsEditorDefaults);
  Map<String, Object> _paceOpts = Map.of(kPaceDefaults);
  // v4.0.7: playthrough time as target and column (config.json keys, see kBeatDefaults)
  Map<String, Object> _beatOpts = Map.of(kBeatDefaults);
  final _igdbIdCtrl = TextEditingController();
  final _igdbSecretCtrl = TextEditingController();
  String _beatStatus = '';
  int _beatGen = 0;
  int _targetGen = 0;
  int _beatFormGen = 0; // new key = the box shows the options again after a declined change
  Map<String, Object> _extraOpts = Map.of(kExtrasDefaults);
  late final ExtrasRunner _extras = ExtrasRunner(() => CacheDir.file(_cacheDataDir, kExtrasCacheFile));
  String _extrasSid = '';
  // v4.3.8: rank hunter (rank_hunter.dart)
  Map<String, Object> _rankOpts = Map.of(kRankDefaults);
  late final RankKeeper _rank = RankKeeper(() => '$_dataDir${Platform.pathSeparator}$kRankFile');
  Timer? _rankTimer;
  // v4.0.9: shared places (slot_share.dart)
  Map<String, Object> _shareOpts = Map.of(kShareDefaults);
  Map<String, Object> _limitOpts = Map.of(kLimitDefaults);
  Map<String, Object> _reachOpts = Map.of(kReachDefaults);
  // v4.4.0: "Stop everything" (stop_all.dart)
  Map<String, Object> _stopOpts = Map.of(kStopDefaults);
  final StopHold _stopHold = StopHold();
  final Stopwatch _stopClock = Stopwatch()..start();
  final Map<String, int> _stopMarks = {}; // part -> how often it was stopped
  final ValueNotifier<StopState> _stopState = ValueNotifier(kStopIdle);
  final ValueNotifier<int> _stopLeft = ValueNotifier(1);
  List<HandoffJob> _stopOrphans = []; // games of the previous version that were stopped before this one had them
  double _stopUntil = 0; // "stopping …" is shown at most until then
  Timer? _stopTimer;
  Duration _stopGrace = const Duration(seconds: 3);
  Set<String> _stopFresh = {}; // what "stopping …" is about: neither unticked parts nor new starts
  bool _stopQuitting = false, _stopNow = false;
  bool _keysBusy = false, _licencesBusy = false;
  Map<String, Object> _familyOpts = Map.of(kFamilyDefaults); // v4.1.2: family.dart
  final Set<int> _byHand = {}; // single games the user started: the family rules leave them alone
  Map<String, Object> _pictureOpts = Map.of(kPictureDefaults); // v4.1.1: picture_finder.dart
  Map<String, Object> _spicOpts = Map.of(kStorePictureDefaults); // v4.1.7: store_pictures.dart
  String _spicPlace = '';
  Timer? _spicTimer;
  final PlayDetector _spicDetector = PlayDetector();
  final ValueNotifier<int> _spicChanged = ValueNotifier(0);
  late final StorePictures _storePictures = StorePictures(PictureSources(
    options: () => _spicOpts,
    catalogOn: () => _catalogCache,
    catalog: () => _catalog,
    library: () => [if (_usingRealSteam) for (final g in _games) g.appid],
    wishes: () async {
      final sid = await _wishSteamId();
      if (sid.isEmpty) return const [];
      return [for (final w in await Wishlist.fetchWishlist(sid, _userConfig.apiKey) ?? const <WishItem>[]) w.appid];
    },
    needCatalog: () => unawaited(_ensureCatalog()),
    busy: () => _playtimeRunning || _achRunning || _freeRunning || _cardFarmer != null,
    playing: () async {
      _spicDetector.ignored = _playIgnored;
      return (await _spicDetector.foreign(_ownWorkerApps)).isNotEmpty;
    },
    place: () => _spicPlace,
    savePlace: (folder) => _saveUiPref({'spic_place': _spicPlace = folder}),
    changed: () {
      if (!_disposed) _spicChanged.value++;
    },
  ));
  final _sgdbKeyCtrl = TextEditingController();
  final _ladderKeyCtrl = TextEditingController();
  final ShareLoan _shareLoan = ShareLoan();
  Set<int> _shareWanted = {}; // achievement games that start next
  bool _shareWasOn = false; // Playtime runs (or ran a moment ago) with shared places
  final Set<int> _shareStopping = {}; // playtime games that are just making room
  final Set<int> _shareLent = {}; // ... and wait to go on
  final Set<int> _shareSwappedIn = {}; // v4.6.9: got a place because they are closer to the target, once per run
  final Set<int> _limitStopping = {}; // games that make room for the person's own game
  bool _editorAdvanced = false;
  ProfileFeaturesCache? _profileCache;
  Map<int, String> _profileStatuses = {};
  bool _profileScanRunning = false;
  int _profileScanGen = 0; // v3.5.6: bumped by "start over", older scans are ignored
  bool _profileScanAgain = false; // v3.6.2: the catalog grew while a scan ran
  // v3.6.2: whole Steam catalog + own cache folder
  bool _catalogCache = false;
  SteamCatalog? _catalog;
  CatalogProgress? _catalogProg;
  bool _catalogRunning = false;
  bool _catalogStop = false;
  int _catalogGen = 0;
  // v3.7.4: every cache in steam_cache.db, managed in the settings
  String _cacheStorage = kCacheStorageFile;
  Map<String, dynamic> _cacheRules = {};
  bool _catalogPrices = false;
  // v3.8.9: profile check scope (library / library + catalog) and pause between store pages
  String _profileScanScope = 'catalog';
  double _profilePageDelay = 2.0;
  final TextEditingController _profileDelayCtrl = TextEditingController(text: '2');
  String _cacheSel = 'steam_catalog';
  Map<String, Map<String, num>> _cacheInfo = {};
  int _cacheDbSize = 0;
  int _cacheLegacy = 0;
  Timer? _cacheTimer;
  Timer? _cacheLiveTimer;
  bool _catalogPricesRunning = false;
  bool _catalogPricesStop = false;
  final TextEditingController _cacheEveryCtrl = TextEditingController(text: '1');
  final TextEditingController _excludedCtrl = TextEditingController();
  final TextEditingController _steamPathCtrl = TextEditingController();
  final TextEditingController _testAppIdCtrl = TextEditingController(text: '480');
  final TextEditingController _extraAppIdsCtrl = TextEditingController();
  final TextEditingController _nameFilterCtrl = TextEditingController();
  final TextEditingController _autoRefreshCtrl = TextEditingController(text: '3');
  final TextEditingController _freeBatchCtrl = TextEditingController(text: '0');
  final TextEditingController _freeCooldownCtrl = TextEditingController(text: '91');
  final TextEditingController _freeWindowLimitCtrl = TextEditingController(text: '30');
  final TextEditingController _freeWindowMinCtrl = TextEditingController(text: '90');
  /// Own activation counter (Unix seconds, shared with the Python app via claimed_free.json).
  List<double> _freeActivations = <double>[];
  /// Emergency brake: times of silent session renewals during the pipeline.
  final List<DateTime> _freeRenewTimes = <DateTime>[];
  /// Quick retries of one package while the internet itself works (single hiccup).
  final Map<String, int> _freeOfflineBlips = <String, int>{};
  final TextEditingController _freeProbeSecCtrl = TextEditingController(text: '60');
  final TextEditingController _freeMaxRejCtrl = TextEditingController(text: '3');
  final TextEditingController _freeReqDelayCtrl = TextEditingController(text: '1.5');
  final TextEditingController _freeSessionIdCtrl = TextEditingController();
  final TextEditingController _freeLoginSecureCtrl = TextEditingController();

  bool _includeGames = true;
  bool _includeFree = true;
  bool _includeApps = true;
  bool _includeExtra = true;
  bool _watchForNewGames = true;
  bool _cleanupSteamLeftovers = true;
  bool _freeIncludeGames = true;
  bool _freeIncludeDemos = false;
  bool _freeIncludeDlc = true;
  bool _freeIncludeSoftware = true;
  bool _freeIncludeSoundtracks = false;
  bool _freeIncludeMods = false;
  bool _freeOnlyAchievements = true;
  bool _freeOnlyTradingCards = false;
  bool _freeSkipOwned = true;
  bool _freeOwnedFromSteam = true;
  bool _freePrecheck = true;
  bool _freeSkipIgnored = true;
  // "Neu laden" dialog: what to wipe (remembered in config.json, same keys as Python).
  bool _freeReloadSearch = true;
  bool _freeReloadDetails = true;
  bool _freeReloadAutoSkips = true;
  bool _freeReloadManualSkips = false;
  bool _freeOnlyWishlist = false;
  bool _freeOnlyPromos = false;
  // v3.9.4: fine filter (rating, tags, languages), playtests, pause while playing
  Map<String, Object> _ffOpts = ffNormalize(const {});
  late final RefineFilter _ff = RefineFilter(() => _catalogCache ? _catalog : null);
  final PlayGate _ffGate = PlayGate();
  final PlayDetector _ffDetector = PlayDetector();
  DateTime _ffLastCheck = DateTime.fromMillisecondsSinceEpoch(0);
  DateTime _ffWatchAfter = DateTime.fromMillisecondsSinceEpoch(0);
  final Set<String> _freeCostHits = {}; // skipped by the promo / demo filter, not by the lists
  Timer? _ffTimer;
  bool _ffLoading = false;
  String _ffStatus = '';
  bool _ffMarked = false;
  // Watcher mode for giveaways (#13)
  int _freeWatchHours = 0;
  bool _freeWatchClaim = true;
  bool _freeWatchBusy = false;
  FreeWatchState _freeWatchState = FreeWatchState();
  Timer? _freeWatchTimer;
  // v4.2.7: new free packages from Steam's list of changes
  Map<String, Object> _flOpts = liveNormalize(const {});
  final Map<String, int> _flTries = {};
  late final LiveFinder _live = LiveFinder(
    dataDir: () => _userConfig.dataDirPath,
    options: () => _flOpts,
    onChange: _liveChanged,
    onLook: _liveLook,
    count: (ids) => FreePackagesService.fetchAchievementCounts(
        appIds: ids, apiKey: _userConfig.apiKey, steamId: _userConfig.steamId, isCancelled: () => _disposed),
    catalogOn: () => _catalogCache && _catalog != null,
    takeApps: _liveApps,
    takePackages: (news) => _packages.take(news.packages, news.details, lost: news.lost),
    rests: () => _holds('free'),
  );
  String _saveDir = '';
  int _saveKeep = Savegames.defaultKeep;
  LudOptions _ludOpts = LudOptions(); // v3.8.2: Ludusavi savegame places
  SedOptions _sedOpts = SedOptions(); // v3.8.4: savegame editor
  // v3.9.2: Store search
  SsOptions _ssOpts = SsOptions();
  SsQuery _ssQuery = SsQuery();
  SsResult? _ssResult;
  SsTagNames? _ssTags;
  bool _ssBusy = false;
  GameFacts _ssFacts = const GameFacts(); // v4.3.3: playthrough times and ProtonDB ratings of the last search
  FactRun? _ssFactRun;
  String _ssFactText = '';
  Map<String, int> _protonOpts = kProtonDefaults;
  bool _ssTagsBusy = false;
  bool _ssAdvanced = false;
  bool _ssOptsOpen = false;
  int _ssGen = 0;
  int _ssFormGen = 0;
  String? _ssPresetSel;
  Timer? _ssDebounce;
  Timer? _ssSaveTimer;
  final TextEditingController _ssTextCtrl = TextEditingController();
  final ScrollController _ssHScroll = ScrollController();
  // v4.6.2: every package of Steam in the cache
  Map<String, Object> _pkgOpts = packageOptions(const {});
  late final PackageCatalog _packages = PackageCatalog(
    path: () => CacheDir.file(_cacheDataDir, kPkFile),
    options: () => _pkgOpts,
    save: (patch) {
      void change() => _pkgOpts = packageOptions({..._pkgOpts, ...patch});
      mounted ? setState(change) : change();
      _saveUiPref(patch);
    },
    rule: () => cacheRuleFor(_cacheRules, kCachePackages),
    freeLiveMinutes: () => _flOpts['free_live'] == true && !_holds('free') ? _flOpts['free_live_minutes']! as int : null,
    language: () => L10n.steamLanguage,
  );
  // v4.5.4: cheap packs, marked rows and the Steam cart
  bool _ssPacks = false;
  late final PackDesk _packs = PackDesk(
    save: _saveUiPref,
    cachePath: () => CacheDir.file(_cacheDataDir, kBdCacheFile),
    owned: () => {for (final g in _games) if (!g.isFamily) g.appid},
    login: () => _userConfig.freeSteamLoginSecure,
    country: () => _userConfig.priceCountry,
    log: (text) => _addLog(text, tag: 'store_search'),
    catalog: _packages,
    startCatalog: _startPackages,
  );
  LudManifest? _ludManifest;
  bool _ludBusy = false;
  List<String> _collRules = const ['tag', 'playtime'];
  String _collPrefix = CollectionsTidy.defaultPrefix;
  List<CollRule> _collAutoRules = const []; // v3.9.6: own rules
  int _collMinSize = 2;
  final Map<int, CatalogApp> _collStore = {}; // store facts for the rules, kept until the app closes
  int _wishHours = 0;
  int _wishMinDiscount = 50;
  double _wishMaxPrice = 0;
  String _wishCountry = '';
  bool _wishBusy = false;
  double? _wishLastCheck;
  CardFarmer? _cardFarmer;
  int _cardsParallel = 4;
  int _cardsCheckMinutes = 20;
  String _cardsOrder = 'fewest_drops'; // v4.0.4
  double _cardsWarmupHours = 0;
  int _cardsWarmupParallel = 20;
  Map<String, Object> _marketOpts = Map.of(kMarketDefaults);
  Map<String, Object> _inventoryOpts = Map.of(kInventoryDefaults); // v4.3.6
  Map<String, Object>? _deskOpts; // both together, made anew after a change
  InventoryDesk? _marketDesk;
  List<CardGame> _cardGames = const [];
  VoidCallback? _cardDialogRefresh;
  bool _pauseWhenPlaying = true;
  final TextEditingController _pauseIgnoreCtrl = TextEditingController();
  bool _gameDllDebug = false; // #17 debug option: a game's steam_api64.dll instead of Steam's own steamclient64.dll (default)
  final PlayDetector _playDetector = PlayDetector();
  Timer? _limitTimer;
  late final LimitDesk _limitDesk = LimitDesk(
    options: () => _limitOpts,
    pausing: () => _pauseWhenPlaying,
    tell: _limitTell,
    places: _limitPlaces,
  );
  bool _ownPlayPaused = false;
  // v4.0.2: switching between Steam accounts
  AccOptions _accOpts = AccOptions.defaults;
  MediaOptions _mediaOpts = MediaOptions.defaults; // v4.0.6: screenshots and Workshop
  bool _accBusy = false;
  String _accStatus = '';
  String _accActive = ''; // whose lists this window shows
  int _accGen = 0; // a new number rebuilds the cards that belong to one account
  bool _accRecovered = false;
  DateTime? _accNextCheck;
  // v4.0.5: Steam events
  late final EventDesk _events = EventDesk(
    helper: EvHelper(() => _dataDir),
    login: () => (
      account: EventDesk.accountOf(_userConfig.freeSteamLoginSecure, _userConfig.steamId),
      sessionId: _userConfig.freeSessionId,
      loginSecure: _userConfig.freeSteamLoginSecure,
      country: _wishCountry,
    ),
    log: (text) => _addLog('🎪 $text', tag: 'events'),
    desktop: (title, text) => _showToast('🎪 $text'),
    phone: (title, text) {
      _remote?.feed.emit('notice', {'title': title, 'text': text});
      _phonePush.send('notice', title, text);
    },
    blocked: () => _accBusy || _disposed || !mounted || _loadingSteam,
  );
  // v4.3.9: good-morning report
  late final MorningDesk _morning = MorningDesk(
    diary: MrDiary(() => _dataDir),
    account: () => MorningDesk.accountOf(_userConfig.freeSteamLoginSecure, _userConfig.steamId),
    measure: _morningNow,
    log: (text) => _addLog('☕ $text', tag: 'morning'),
    desktop: (title, text) => _showToast('☕ $title\n$text'),
    // The own phone app hears everything, the push server only what it may know.
    phone: (title, text, push) {
      _remote?.feed.emit('notice', {'title': title, 'text': text});
      _phonePush.send('morning', title, push);
    },
    busy: () => _loadingSteam,
    blocked: () => _accBusy || _disposed || !mounted,
  );
  // v4.3.1: messages that reach the phone even when its app is closed
  late final PhonePush _phonePush = PhonePush(
    status: remoteStatus,
    save: _saveUiPref,
    log: (text) => _addLog('📨 $text', tag: 'push'),
    folder: () => _dataDir,
  );
  // v4.5.9: the phone remote on the road, through a letter box in the user's own Cloudflare account
  late final RemoteRelay _phoneRelay = RemoteRelay(
    server: () => _remote,
    save: _saveUiPref,
    log: (text) => _addLog('✉️ $text', tag: 'remote'),
  );
  // v4.4.6: the Steam sign-in handed to the phone
  late final PhoneLogin _phoneLogin = PhoneLogin(
    folder: () => '$_dataDir${Platform.pathSeparator}steam_login_profile',
    save: _saveUiPref,
    take: (login) => _useSteamLogin(login.sessionId, login.store),
    login: () => (_userConfig.freeSessionId, _userConfig.freeSteamLoginSecure),
    steamId: () => _userConfig.steamId,
    tell: (title, text) {
      _remote?.feed.emit('notice', {'title': title, 'text': text});
      _phonePush.send('notice', title, text);
    },
    log: (text) => _addLog('🔑 $text', tag: 'login'),
    waiting: () => _freeLoginWait,
    blocked: () => _accBusy || _disposed || !mounted,
  );
  // v4.3.7: notices missing or wrong playtime
  late final TripwireDesk _tripwire = TripwireDesk(
    folder: () => _dataDir,
    ask: _tripwireAsk,
    running: () {
      final ids = _workerMgr.runningAppIdsForOwner('idle');
      return [for (final g in _games) if (g.state == GameRunState.running && ids.contains(g.appid)) g.appid];
    },
    shown: () => {for (final g in _games) g.appid: (g.name, g.playtimeMinutes / 60)},
    restart: _tripwireRestart,
    refreshMinutes: () => int.tryParse(_autoRefreshCtrl.text.trim()) ?? _userConfig.autoRefreshMinutes,
    log: (text) => _addLog('⏱ $text', tag: 'tripwire'),
    desktop: (title, text) => _showToast('⏱ $text'),
    phone: (title, text) {
      _remote?.feed.emit('notice', {'title': title, 'text': text});
      _phonePush.send('notice', title, text);
    },
    blocked: () => _accBusy || _disposed || !mounted,
  );
  bool _freeLoopActive = false;
  // v3.9.5: playing on another device
  OdOptions _odOpts = const OdOptions();
  late final OdProber _odProber = OdProber(ownFile: () => '$_dataDir${Platform.pathSeparator}$kOdOwnFile');
  final OdWatcher _odWatcher = OdWatcher();
  DateTime? _odNextCheck;
  DateTime? _odRenewAt;
  bool _odBusy = false;
  bool _odAdvanced = false;
  String _odBlind = ''; // last "cannot detect" reason written into the log
  List<String> _odLines = const [];
  final TextEditingController _odSkipCtrl = TextEditingController();
  final Map<String, TextEditingController> _odNumCtrl = {
    for (final k in const ['other_device_check_seconds', 'other_device_resume_minutes', 'other_device_error_minutes'])
      k: TextEditingController(text: '${const OdOptions().toConfig()[k]}'),
  };
  // v3.8.1: idle schedules
  bool _schedEnabled = false;
  List<ScheduleRule> _schedRules = const [];
  Map<String, ScheduleModeOption> _schedModes = scheduleDefaultModeOptions();
  bool _schedLog = true;
  bool _schedApplyParallel = true;
  bool _schedAdvanced = false;
  Set<String> _schedPaused = {};
  int _schedPtCap = 0;
  int _schedAchCap = 0;
  bool _schedFirst = true;
  final ScheduleWatcher _schedWatcher = ScheduleWatcher();
  Timer? _schedTimer;
  Timer? _playTimer;
  final TextEditingController _freeWatchHoursCtrl = TextEditingController(text: '0');
  bool _refundGuard = true;
  int _refundGuardDays = 14;
  double _refundGuardHours = 2.0;
  Map<String, Object> _licenceOpts = Map.of(kLicenceDefaults); // v4.1.8: licence.dart
  final _licenceDaysCtrl = TextEditingController(text: '${kLicenceDefaults['licence_retry_days']}');
  final _refundDaysCtrl = TextEditingController(text: '14');
  // Price-per-hour target (price_target.dart)
  String _ptTargetMode = PriceTarget.modeHours;
  String _ptPriceSource = PriceTarget.sourceRegular;
  final _priceGoalCtrl = TextEditingController(text: '0.00');
  final _priceMaxCtrl = TextEditingController(text: '0');
  final _priceCountryCtrl = TextEditingController(text: 'DE');
  final _itadKeyCtrl = TextEditingController();
  String _priceStatus = '';
  Map<int, StorePrice> _statsStore = {};
  Map<int, double> _statsOwn = {};
  bool _statsLoading = false;
  final _refundHoursCtrl = TextEditingController(text: '2.0');
  StoreUserData? _storeUserdata;
  AppDetailsCache? _appDetailsCache;
  Set<int> _libraryOwnedIds = <int>{};
  bool _freeSaveCookies = false;
  // Since 3.4.8 Free Packages only claims; Achievements and Playtime are started on their own tabs.
  final bool _pipelineClaim = true;
  bool _pipelineLoop = true;
  bool _debugShowInWindow = false;
  String _coverCacheMode = CoverCache.modeOwned;
  String _language = '';
  // v3.8.6: advanced language options (config.json)
  String _langFallback = 'en';
  String _textDirection = 'auto';
  String _numberFormat = 'auto';
  String _storeLanguage = 'auto';
  bool _checkUpdates = true;
  // v4.1.6: a Setup started by hand may swap the files while the games run on
  bool _setupLiveUpdate = true;
  int _setupLiveWait = SetupLive.waitMinutes;
  final SetupLive _setupLive = SetupLive();
  Timer? _setupTimer;
  bool _swappingFiles = false;
  FreeNote? _freeWaiting; // Free Packages of the version before, while the Steam login is still being restored
  Future<void>? _loginRestore; // running since the library was loaded
  HandoffData? _handoffWaiting; // of the version before, while the library is still being read
  UpdateInfo? _updateInfo;
  String? _updateZipPath;
  bool _updateDownloading = false;
  int _updatePercent = -1;
  bool _closingForUpdate = false;
  // v4.2.0: when to look and when to install by itself; both know the last run (update_*_flutter.json)
  Timer? _updateTimer;
  UpdateWatch? _updateWatch;
  UpdateAuto? _updateAuto;
  bool? _updatesAlone; // can this copy install without a question of Windows? null = not asked yet
  final _updateNotice = ValueNotifier<UpdateNotice?>(null);
  UpdateLook _updateSeen = const UpdateLook(); // the last answer of GitHub
  Map<String, Object> _updateOpts = Map.of(kUpdateDefaults); // v4.1.4: updater.dart
  bool _autostartOn = false;
  bool _autostartResume = true;
  bool _autostartMinimized = true;
  // v3.5.5: X button, notification-area icon, window memory
  late final DesktopShell _desktop = DesktopShell(this);
  bool _desktopStarted = false;
  String _closeAction = 'ask';
  bool _minimizeToTray = false;
  bool _trayAlways = true;
  bool _rememberWindow = true;
  int _autostartDelay = Autostart.defaultDelay;
  bool _updateChecking = false;
  // Phone remote (web page served to the iPhone).
  RemoteServer? _remote;
  bool _remoteEnabled = false;
  int _remotePort = 8765;
  String _remoteToken = '';
  bool _remoteTls = true;
  String _remoteCertRenew = 'start';
  int _remoteCertEvery = 30;
  String _remoteCertUnit = 'days';
  String _remotePairSecret = '';
  String _remoteDataDir = '';
  bool _remoteCertChecked = false;
  Timer? _remoteCertTimer;
  String _remoteError = '';
  List<RemoteAddress> _remoteAddrs = const [];
  String _remoteAddress = ''; // for the QR code; '' = the first one

  bool _playtimeRunning = false;
  /// v4.1.0: games of the version before the update that still run and are taken over as soon
  /// as the library is there (mode -> how many). Until then nothing may be started twice.
  Map<String, int> _takeover = Map.of(PreviewShell.debugTakeover);
  bool _playtimeStandby = false;
  bool _achRunning = false;
  bool _achStandby = false;
  bool _freeRunning = false;
  bool _ambientEnabled = true;
  bool _windowFocused = true;
  bool _osdSafeMode = false;
  double _osdSidebarTopPad = 240;
  double _osdMainTopPad = 140;

  int _playtimeSlots = 30;

  /// v4.5.1: playlists and "paid games only"; [_plFinished] = games that ended in this run.
  PlaylistState _pl = const PlaylistState();
  final Set<int> _plFinished = {};
  int _plPriceGen = 0;
  AppConfig get _runConfig => _pl.run(_userConfig);
  int _achSlots = 1;
  int? _selectedAppId;
  int? _selectedAchAppId;
  int _achRandomSeed = 1337;

  String _search = '';
  String _achOrder = 'most_achievements';
  String _ptOrder = 'least_left';
  int _ptRandomSeed = math.Random().nextInt(1 << 30);

  /// Playtime (minutes) each running game had when its worker started.
  final Map<int, double> _ptStartMinutes = {};
  /// Run time each Playtime worker was started with (for a live target change).
  final Map<int, double> _ptRunSeconds = {};
  /// When each running Playtime worker started: the table adds the time it has
  /// run so far, so a running game climbs live in the sorted list.
  final Map<int, DateTime> _ptStartedAt = {};
  String _freeStatusFilter = 'all';
  String _achTab = 'all';
  String _freeSortBy = 'achievements_desc';
  String _freeStoreSort = '';
  final TextEditingController _freeStoreTermCtrl = TextEditingController();
  int _freeRandomSeed = 4242;
  bool _freeScanPanelExpanded = true;
  int _freeScanPage = 0;
  int _freeScanAddedSession = 0;
  int _freeScanStoreTotal = 0;
  String _freeScanStatusReason = '';
  bool _freeScanPaused = false;
  bool _enrichingFreeAch = false;
  int _freeAchEnrichedCount = 0;
  int _freeAchToEnrich = 0;
  String? _selectedFreeKey;
  /// Why the Auto-Claim pipeline is currently waiting (shown above the list).
  String _freeClaimPauseReason = '';
  final EarlyRenewal _earlyRenewal = EarlyRenewal(); // v4.4.3: a fresh login before the old one ends
  bool _freeLoginWait = false; // v4.4.3: waits for a new Steam sign-in
  DateTime? _freeClaimPauseUntil;
  String _debugLevel = DebugLogger.levelImportant;
  String _logFileSize = '0 B';
  bool _logSplitOn = true;
  final TextEditingController _logRotateMbCtrl = TextEditingController(text: '10');
  final TextEditingController _logKeepCtrl = TextEditingController(text: '3');
  bool _cooldownProbeEnabled = true;
  int _cooldownProbeSeconds = 60;
  int _maxItemRejections = 3;

  late final AnimationController _ambientCtrl;
  final ScrollController _playtimeScrollCtrl = ScrollController();
  final ScrollController _achScrollCtrl = ScrollController();
  final ScrollController _freeScrollCtrl = ScrollController();
  final SteamSlotPool _slotPool = SteamSlotPool(maxSlots: 32);
  late final NativeWorkerManager _workerMgr;
  AppConfig _userConfig = const AppConfig();
  String? _steamDllPath;
  Timer? _simTimer;
  bool _playtimePumpBusy = false;
  bool _sessionChecking = false;
  bool _liveRefreshBusy = false;
  DateTime? _lastAutoRefresh;
  int _tickCount = 0;
  int _freeClaimedSession = 0;
  String? _toastText;
  Timer? _toastTimer;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) => _tellFolderMove()); // v4.2.6
    WidgetsBinding.instance.addObserver(this);
    CommunityLogin.profileDir = () => '$_dataDir${Platform.pathSeparator}steam_login_profile';
    // A failed save is never silent: toast + log (at most one toast per minute).
    ConfigStore.onSaveError = (file, error) {
      if (!mounted) return;
      final now = DateTime.now();
      if (_lastSaveErrorToast != null && now.difference(_lastSaveErrorToast!) < const Duration(minutes: 1)) return;
      _lastSaveErrorToast = now;
      _showToast(tr('⚠ {file} konnte nicht gespeichert werden ({error}). Deine bisherigen Daten sind unverändert – bitte Speicherplatz und Schreibrechte im Datenordner prüfen.')
          .replaceAll('{file}', file)
          .replaceAll('{error}', error.runtimeType.toString()));
    };
    _storageRecoveryTimer = Timer(const Duration(seconds: 3), () => unawaited(_reportStorageRecovery()));
    _games = buildDemoGames();
    _freePackages = buildDemoFreePackages();
    _workerMgr = NativeWorkerManager(
      pool: _slotPool,
      onStatus: _onNativeWorkerStatus,
      onRunEnded: _onNativeRunEnded,
    );

    // Subtle continuous ambient pulse so the dashboard feels alive and
    // GPU overlays (e.g. RTSS/MSI Afterburner) never appear frozen.
    // Automatically pauses when unfocused/minimized or disabled in Settings.
    _ambientCtrl = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 2600),
    )..repeat(reverse: true);

    _simTimer = Timer.periodic(const Duration(milliseconds: 1200), (_) {
      _onSimTick();
      if (_usingRealSteam && !_accBusy) {
        _phonePush.tick();
        _phoneRelay.tick();
      }
    });
    _freeWatchTimer = Timer.periodic(const Duration(seconds: 30), (_) {
      _maybeRunFreeWatch();
      if (_usingRealSteam && !_accBusy) {
        if (!_loginActive && !_holds('free') && _earlyRenewal.due(_userConfig.freeSteamLoginSecure)) {
          unawaited(_restoreLoginFromProfile(renew: true));
        }
        _live.tick();
        unawaited(_liveMerge());
      }
      _maybeRunWishlistCheck();
      if (_usingRealSteam) {
        if (!_holds('events')) unawaited(_events.tick());
        unawaited(_tripwire.tick());
        unawaited(_morning.tick());
      }
    });
    unawaited(CheatDefinitions.load().then((d) {
      if (mounted) setState(() => _cheatDefs = d);
    }));
    _limitTimer = Timer.periodic(const Duration(seconds: 1), (_) {
      if (_disposed || !_usingRealSteam) return;
      unawaited(_limitDesk.tick(DateTime.now().millisecondsSinceEpoch / 1000, () => _ownWorkerApps,
          _playtimeRunning || _achRunning || _cardFarmer != null, _playIgnored));
    });
    _playTimer = Timer.periodic(PlayDetect.checkEvery, (_) {
      unawaited(_checkOwnPlay());
      unawaited(_checkOtherDevice());
      unawaited(_accFollow());
    });
    // v3.8.1: the first schedule check waits a little, so an autostart can resume first.
    _schedTimer = Timer(const Duration(seconds: 20), () {
      unawaited(_checkSchedule());
      _schedTimer = Timer.periodic(kScheduleCheckEvery, (_) => unawaited(_checkSchedule()));
    });
    _stopTimer = Timer.periodic(const Duration(seconds: 1), (_) => _stopTick());
    _cacheTimer = Timer.periodic(const Duration(seconds: kCacheTickSeconds), (_) => _cacheTick());
    // v3.7.7: the cache table updates itself while Settings are on screen
    _cacheLiveTimer = Timer.periodic(const Duration(seconds: 2), (_) {
      if (!_disposed && _tab == NavTab.settings) _refreshCacheOverview();
    });

    if (widget.autoLoadRealLibrary) {
      CoverCache.instance.stock = _storePictures..onEmptied = CoverCache.instance.forget;
      _rankTimer = Timer.periodic(const Duration(minutes: 10), (_) => unawaited(_rankTick()));
      _spicTimer = Timer.periodic(const Duration(seconds: 1), (_) {
        _storePictures.held = _holds('pictures');
        if (_usingRealSteam) unawaited(_storePictures.tick());
        _packages.held = _holds('scans');
        if (_usingRealSteam) _packages.tick();
      });
      unawaited(_loadRealSteamLibrary(silentIfEmpty: true));
      unawaited(_selfUpdateInit());
      _setupTimer = Timer.periodic(SetupLive.poll, (_) => unawaited(_lookForSetup()));
      unawaited(_initRemoteFromConfig());
      unawaited(_ai.load());
      unawaited(_autostartBegin());
      // Own update check of the Flutter/Dart edition (can be turned off in Settings).
      Future.delayed(const Duration(seconds: 5), () async {
        if (!mounted) return;
        try {
          final st = await ConfigStore.loadReadOnly();
          _checkUpdates = st.config.checkUpdates;
          _updateOpts = Map.of(st.config.updateOptions);
        } catch (_) {}
        final watch = UpdateWatch(_dataDir), auto = UpdateAuto(_dataDir);
        await watch.load();
        await auto.load();
        if (!mounted || _disposed) return;
        _updateWatch = watch;
        _updateAuto = auto;
        _updateTimer = Timer.periodic(const Duration(seconds: 1), (_) => _updateTick());
      });
    }
  }

  // -- Phone remote ----------------------------------------------------------

  Future<void> _initRemoteFromConfig() async {
    try {
      final st = await ConfigStore.loadReadOnly();
      if (!mounted) return;
      setState(() {
        _remoteEnabled = st.config.remoteEnabled;
        _remotePort = st.config.remotePort;
        _remoteAddress = st.config.remoteAddress;
        _remoteToken = st.config.remoteToken;
        _remoteTls = st.config.remoteTls;
        _remoteCertRenew = st.config.remoteCertRenew;
        _remoteCertEvery = st.config.remoteCertEvery;
        _remoteCertUnit = st.config.remoteCertUnit;
        _remotePairSecret = st.config.remotePairSecret;
        _remoteDataDir = st.config.dataDirPath.isNotEmpty ? st.config.dataDirPath : ConfigStore.activeDataDir();
      });
      if (_remoteEnabled) await _startRemote();
    } catch (_) {}
  }

  /// Starts (or restarts) the remote server with the saved port and code.
  Future<void> _startRemote() async {
    if (_remoteToken.isEmpty) {
      _remoteToken = RemoteToken.generate();
      await ConfigStore.savePatch({'remote_token': _remoteToken});
    }
    final server = _remote ??= RemoteServer(bridge: this, appKind: 'flutter', version: kAppVersion);
    final cert = await _remoteCert();
    try {
      try {
        await server.start(port: _remotePort, token: _remoteToken, tls: cert, pairSecret: _remotePairSecret);
      } on TlsException catch (e) {
        _addLog(tr('Verschlüsselung ließ sich nicht starten ({0}) – die Fernbedienung läuft ohne.', ['$e']),
            tag: 'remote', severity: 'warn');
        await server.start(port: _remotePort, token: _remoteToken);
      }
      _remoteCertTimer ??= Timer.periodic(const Duration(minutes: 10), (_) => unawaited(_remoteCertTick()));
      final addrs = await RemoteServer.localAddresses();
      if (!mounted) return;
      setState(() {
        _remoteError = '';
        _remoteAddrs = addrs;
      });
      _addLog(tr('Fernbedienung aktiv auf Port {0} ({1})', [_remotePort, addrs.map((a) => a.ip).join(', ')]), tag: 'remote');
    } catch (e) {
      if (!mounted) return;
      setState(() => _remoteError = tr('Port {0} ist belegt (läuft die andere Steam-Idle-App mit Fernbedienung?).', [_remotePort]));
      _addLog(tr('Fernbedienung konnte nicht starten: {0}', [e]), tag: 'remote', severity: 'warn');
    }
  }

  /// The certificate to use (made or renewed as the settings say), null without encryption.
  Future<RemoteCertInfo?> _remoteCert({bool? starting}) async {
    if (!_remoteTls) return null;
    if (_remotePairSecret.isEmpty) {
      _remotePairSecret = RemoteTls.newPairSecret();
      await ConfigStore.savePatch({'remote_pair_secret': _remotePairSecret});
    }
    final first = starting ?? !_remoteCertChecked;
    _remoteCertChecked = true;
    try {
      final dir = _remoteDataDir.isNotEmpty ? _remoteDataDir : ConfigStore.activeDataDir();
      final info = RemoteCertStore(Directory(dir)).ensure(_remoteCertRenew, _remoteCertEvery, _remoteCertUnit, starting: first);
      if (info.renewed) {
        _addLog(tr('Neues Zertifikat für die Handy-Fernbedienung (Fingerabdruck {0}).', [RemoteTls.pretty(info.fingerprint, 4)]),
            tag: 'remote');
      }
      return info;
    } catch (e) {
      _addLog(tr('Verschlüsselung ließ sich nicht starten ({0}) – die Fernbedienung läuft ohne.', ['$e']),
          tag: 'remote', severity: 'warn');
      return null;
    }
  }

  /// Renews the certificate while the program runs ("every X days/weeks").
  Future<void> _remoteCertTick() async {
    final server = _remote;
    final t = server?.tls;
    if (server == null || !server.running || t == null || _remoteCertRenew != 'interval') return;
    if (!RemoteTls.renewDue('interval', t.created, _remoteCertEvery, _remoteCertUnit, starting: false)) return;
    _remoteCertChecked = true;
    // Dart cannot swap the certificate of a running server: restart it (takes a moment).
    final dir = _remoteDataDir.isNotEmpty ? _remoteDataDir : ConfigStore.activeDataDir();
    RemoteCertStore(Directory(dir)).create();
    await _startRemote();
  }

  Future<void> _setRemoteTls({bool? on, String? renew, int? every, String? unit}) async {
    final restart = on != null && on != _remoteTls;
    setState(() {
      if (on != null) _remoteTls = on;
      if (renew != null) _remoteCertRenew = renew;
      if (every != null) _remoteCertEvery = every.clamp(1, 999);
      if (unit != null) _remoteCertUnit = unit;
    });
    await ConfigStore.savePatch({
      'remote_tls': _remoteTls,
      'remote_cert_renew': _remoteCertRenew,
      'remote_cert_every': _remoteCertEvery,
      'remote_cert_unit': _remoteCertUnit,
    });
    if (restart && _remoteEnabled) await _startRemote();
  }

  Future<void> _setRemoteEnabled(bool on) async {
    setState(() => _remoteEnabled = on);
    await ConfigStore.savePatch({'remote_enabled': on, 'remote_port': _remotePort});
    if (on) {
      await _startRemote();
    } else {
      await _remote?.stop();
      if (mounted) setState(() => _remoteError = '');
      _addLog('Fernbedienung ausgeschaltet', tag: 'remote');
    }
  }

  /// New pairing code: every phone has to connect again.
  Future<void> _newRemoteToken() async {
    final ok = await _confirm(
      title: tr('Neuen Code erzeugen?'),
      message: tr('Alle verbundenen Handys werden getrennt und müssen den neuen Code eingeben oder den QR-Code neu scannen.'),
      okLabel: tr('Neuer Code'),
    );
    if (!ok) return;
    setState(() {
      _remoteToken = RemoteToken.generate();
      // A new secret too: phones paired before cannot take over later certificates any more.
      _remotePairSecret = RemoteTls.newPairSecret();
    });
    await ConfigStore.savePatch({'remote_token': _remoteToken, 'remote_pair_secret': _remotePairSecret});
    if (_remoteEnabled) await _startRemote();
  }

  /// v3.6.5: the password the one-time codes are made from – generated (128 characters)
  /// or typed (16 to 128). Paired phones have to scan the QR code again afterwards.
  Future<void> _remoteSecretDialog() async {
    final p = AppPalette.of(widget.preset);
    final ctrl = TextEditingController();
    var show = false;
    final chosen = await showDialog<String>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        final text = ctrl.text;
        final problem = text.isEmpty ? 'short' : RemoteTls.secretProblem(text);
        final why = switch (problem) {
          'short' => tr('mindestens 16'),
          'long' => tr('höchstens 128'),
          'chars' => tr('nur sichtbare Zeichen, keine Leerzeichen oder Umlaute'),
          _ => '',
        };
        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(tr('Passwort für Einmal-Codes'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 560,
            child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                  tr('Seit 3.6.5 schickt die Handy-App bei jeder Anfrage einen Einmal-Code (wie eine Authenticator-App, alle 30 Sekunden neu) statt des 8-stelligen Codes. Die Codes werden aus diesem Passwort berechnet. Bei jedem neuen Code entsteht ein zufälliges; hier kannst du ein neues erzeugen (128 Zeichen) oder ein eigenes eintippen (16 bis 128 sichtbare Zeichen, keine Leerzeichen). Danach muss jedes Handy den QR-Code neu scannen.'),
                  style: TextStyle(color: p.muted, fontSize: 12.5, height: 1.4)),
              const SizedBox(height: 8),
              Text(tr('Aktuelles Passwort: {0} Zeichen (unter Windows verschlüsselt in config.json).', [_remotePairSecret.length]),
                  style: TextStyle(color: p.muted, fontSize: 12)),
              const SizedBox(height: 6),
              TextField(
                controller: ctrl,
                obscureText: !show,
                maxLength: RemoteTls.secretMax,
                style: TextStyle(color: p.text, fontFamily: 'Consolas', fontSize: 12.5),
                onChanged: (_) => setD(() {}),
              ),
              Row(children: [
                Checkbox(value: show, onChanged: (v) => setD(() => show = v ?? false)),
                Text(tr('Passwort anzeigen'), style: TextStyle(color: p.text, fontSize: 12.5)),
                const Spacer(),
                if (why.isNotEmpty) Text(why, style: TextStyle(color: p.muted, fontSize: 12)),
              ]),
            ]),
          ),
          actions: [
            TextButton.icon(
              onPressed: () => setD(() => ctrl.text = RemoteTls.generatePassword()),
              icon: const Icon(Icons.casino_outlined, size: 16),
              label: Text(tr('Erzeugen (128 Zeichen)')),
            ),
            TextButton(
              onPressed: () => Navigator.of(ctx).pop(),
              child: Text(tr('Abbrechen'), style: TextStyle(color: p.muted)),
            ),
            ElevatedButton(
              style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
              onPressed: problem.isEmpty ? () => Navigator.of(ctx).pop(text) : null,
              child: Text(tr('Dieses Passwort verwenden')),
            ),
          ],
        );
      }),
    );
    ctrl.dispose();
    if (chosen == null || chosen.isEmpty) return;
    final ok = await _confirm(
      title: tr('Neues Passwort verwenden?'),
      message: tr('Jedes gekoppelte Handy wird getrennt und muss den QR-Code neu scannen.'),
      okLabel: tr('Dieses Passwort verwenden'),
    );
    if (!ok) return;
    setState(() => _remotePairSecret = chosen);
    await ConfigStore.savePatch({'remote_pair_secret': chosen});
    if (_remoteEnabled) await _startRemote();
  }

  Future<void> _setRemotePort(int port) async {
    if (port < 1024 || port > 65535 || port == _remotePort) return;
    setState(() => _remotePort = port);
    await ConfigStore.savePatch({'remote_port': port});
    if (_remoteEnabled) await _startRemote();
  }

  Map<String, dynamic> _remoteGame(PreviewGame g) => {
        'appid': g.appid,
        'name': g.name,
        'state': g.state.name,
        'hours': g.playtimeMinutes / 60.0,
        'target_hours': g.targetMinutes / 60.0,
        'progress': g.playtimeProgress,
        'ach_unlocked': g.achUnlocked,
        'ach_total': g.achTotal,
        'ach_tab': RunControl.achievementTabOf(g),
      };

  /// v4.3.9: this moment in numbers, for the good-morning report.
  MrNow _morningNow() => MrNow(
        games: !_usingRealSteam
            ? null
            : {
                for (final g in _games)
                  g.appid: MrGame(g.name, g.playtimeMinutes, g.achTotal < 0 ? null : g.achUnlocked),
              },
        running: _takeover['playtime'] ?? _workerMgr.runningAppIdsForOwner('idle').length,
        unlocking: _takeover['achievements'] ?? _workerMgr.runningAppIdsForOwner('achievements').length,
        waiting: _games.where((g) => g.isOpen && g.state != GameRunState.running).length,
      );

  @override
  Map<String, dynamic> remoteStatus() {
    final running = _games.where((g) => g.state == GameRunState.running).length;
    final open = _games.where((g) => g.isOpen).length;
    final done = _games.where((g) => g.state == GameRunState.done).length;
    final avg = _games.isEmpty ? 0.0 : _games.map((g) => g.playtimeProgress).reduce((a, b) => a + b) / _games.length;
    final ptEta = _eta.estimatePlaytime(_games, _runConfig, _ptSlotsMax,
        running: _playtimeRunning, inflow: _freeInflow());
    final achEta = _eta.estimateAchievements(_games, _userConfig, _achSlots, running: _achRunning, inflow: _freeInflow());
    final achGames = _games.where((g) => g.achTotal > 0);
    final achIds = _workerMgr.runningAppIdsForOwner('achievements');
    final ptIds = _workerMgr.runningAppIdsForOwner('idle');
    final active = <Map<String, dynamic>>[];
    for (final g in _games) {
      final isAch = achIds.contains(g.appid);
      if (g.state == GameRunState.running || ptIds.contains(g.appid) || isAch) {
        active.add({..._remoteGame(g), 'state': 'running', 'mode': isAch ? 'achievements' : 'playtime'});
      }
    }
    active.sort((a, b) => (b['progress'] as double).compareTo(a['progress'] as double));
    int freeCount(FreePkgState st) => _freePackages.where((p) => p.state == st).length;
    return {
      'library': {'total': _games.length, 'source': trDyn(_librarySourceLabel), 'loading': _loadingSteam},
      'playtime': {
        'running': _playtimeRunning || (_takeover['playtime'] ?? 0) > 0,
        'standby': _playtimeStandby,
        'paused': _playtimeRunning ? _pauseReason('playtime') : '',
        'slots': _ptSlotsMax,
        'active': _takeover['playtime'] ?? running,
        'open': open,
        'done': done,
        'total': _games.length,
        'progress': avg,
        'eta': ptEta.label,
        'eta_sub': ptEta.subLabel,
      },
      'achievements': {
        'running': _achRunning || (_takeover['achievements'] ?? 0) > 0,
        'standby': _achStandby,
        'paused': _achRunning ? _pauseReason('achievements') : '',
        'slots': _achSlots,
        'active': _takeover['achievements'] ?? achIds.length,
        'open_games': _games.where((g) => RunControl.achievementTabOf(g) == 'open').length,
        'unlocked': achGames.fold<int>(0, (s, g) => s + g.achUnlocked),
        'total': achGames.fold<int>(0, (s, g) => s + g.achTotal),
        'eta': achEta.label,
        'eta_sub': achEta.subLabel,
      },
      'free': {
        'running': _freeRunning,
        'available': _usingRealSteam && _userConfig.hasFreeSession,
        'waiting': freeCount(FreePkgState.waiting) + freeCount(FreePkgState.claiming),
        'claimed': freeCount(FreePkgState.claimed),
        'skipped': freeCount(FreePkgState.skipped),
        'total': _freePackages.length,
        'claimed_session': _freeClaimedSession,
        'pause_reason': _freeClaimPauseReason,
        'login': _phoneLogin.state(),
        'pause_until': _freeClaimPauseUntil == null ? null : _freeClaimPauseUntil!.millisecondsSinceEpoch ~/ 1000,
      },
      'active': active,
      'steam_events': _events.status(),
      'tripwire': _tripwire.status(),
    };
  }

  @override
  Map<String, dynamic> remoteList(String list, String filter, String query, int offset, int limit) {
    final q = query.trim().toLowerCase();
    bool hit(String name, int appid) => q.isEmpty || name.toLowerCase().contains(q) || appid.toString().contains(q);
    if (list == 'free') {
      final pkgs = FreePackagesService.filterAndSort(
        _freePackages,
        options: _currentFreeScanOptions(),
        statusFilter: filter,
        searchQuery: query,
        randomSeed: _freeRandomSeed,
      );
      return remotePage([
        for (final p in pkgs)
          {
            'appid': p.appid,
            'subid': p.subid,
            'name': p.name,
            'state': p.state.name,
            'detail': trDyn(p.detail),
            'achievements': p.achievements,
            'type': p.normalizedType,
          }
      ], offset, limit);
    }
    if (list == 'achievements') {
      final all = List<PreviewGame>.from(_games);
      final saveSearch = _search;
      final saveFilter = _statusFilter;
      _search = '';
      _statusFilter = StatusFilter.all;
      final sorted = _sortedAchievementGames();
      _search = saveSearch;
      _statusFilter = saveFilter;
      final rows = sorted.isEmpty ? all : sorted;
      return remotePage([
        for (final g in rows)
          if (hit(g.name, g.appid) && (filter == 'all' || RunControl.achievementTabOf(g) == filter)) _remoteGame(g)
      ], offset, limit);
    }
    final sorted = RunControl.sortPlaytimeView(List<PreviewGame>.from(_games), _runConfig, _ptOrder, seed: _ptRandomSeed);
    bool keep(PreviewGame g) => switch (filter) {
          'running' => g.state == GameRunState.running,
          'open' => g.isOpen,
          'done' => g.state == GameRunState.done,
          _ => true,
        };
    return remotePage([
      for (final g in sorted)
        if (hit(g.name, g.appid) && keep(g)) _remoteGame(g)
    ], offset, limit);
  }

  @override
  List<String> remoteLog(int n) {
    final lines = DebugLogger.instance.visibleLines;
    final start = math.max(0, lines.length - n);
    return lines.sublist(start).reversed.toList();
  }

  @override
  Future<Map<String, dynamic>> remoteAction(String action, Map<String, dynamic> body) async {
    if (_disposed) return {'ok': false, 'error': 'closing'};
    _addLog('${body['source'] == 'ai' ? 'KI-Assistent' : 'Fernbedienung'}: $action', tag: 'remote');
    final pushed = _phonePush.action(action);
    if (pushed != null) return pushed;
    final signed = _phoneLogin.action(action, body['encrypted'] == true);
    if (signed != null) return signed;
    switch (action) {
      case 'playtime_start':
        if (!_playtimeRunning) await _togglePlaytimeBatch();
        return {'ok': true, 'message': tr('⏱ Spielzeit gestartet.')};
      case 'playtime_stop':
        if (_playtimeRunning) await _togglePlaytimeBatch();
        return {'ok': true, 'message': tr('⏹ Spielzeit gestoppt.')};
      case 'achievements_start':
        if (body['confirm'] != true) return {'ok': false, 'error': 'confirm required'};
        if (!_achRunning) await _toggleAchBatch(confirmed: true);
        return {'ok': true, 'message': tr('🏆 Achievements gestartet.')};
      case 'achievements_stop':
        if (_achRunning) await _toggleAchBatch();
        return {'ok': true, 'message': tr('⏹ Achievements gestoppt.')};
      case 'free_start':
        if (!_freeRunning) await _toggleFreeAutoClaim();
        return {'ok': true, 'message': tr('🎁 Free Packages gestartet.')};
      case 'free_stop':
        if (_freeRunning) await _toggleFreeAutoClaim();
        return {'ok': true, 'message': tr('⏹ Free Packages gestoppt.')};
      case 'stop_all':
        await _stopParts(_stopChosen);
        return {'ok': true, 'message': stopT('stopall_done')};
      case 'library_reload':
        if (_loadingSteam) return {'ok': true, 'message': tr('Bibliothek wird schon geladen…')};
        if (_playtimeRunning || _achRunning) {
          unawaited(_refreshLibraryLive(reason: 'Fernbedienung'));
        } else {
          unawaited(_loadRealSteamLibrary());
        }
        return {'ok': true, 'message': tr('↻ Bibliothek wird neu geladen…')};
      case 'set_playtime_slots':
        final v = int.tryParse('${body['value']}');
        if (v == null) return {'ok': false, 'error': 'value'};
        if (SlotShare.isOn(_shareOpts)) {
          _shareChanged(SlotShare.normalize({..._shareOpts, 'slot_share_total': v}));
        } else {
          setState(() => _playtimeSlots = v.clamp(1, 32));
          _saveUiPref({'max_parallel': _playtimeSlots});
        }
        return {'ok': true, 'message': tr('Spielzeit parallel: {0}', [_ptSlotsMax])};
      case 'game_toggle':
        final id = int.tryParse('${body['appid']}');
        final matches = _games.where((g) => g.appid == id).toList();
        if (matches.isEmpty) return {'ok': false, 'error': 'unknown game'};
        final g = matches.first;
        final wasRunning = g.state == GameRunState.running;
        await _toggleSingleGameIdle(g);
        return {'ok': true, 'message': wasRunning ? tr('⏹ {0} gestoppt.', [g.name]) : tr('▶ {0} gestartet.', [g.name])};
    }
    return {'ok': false, 'error': 'unknown action'};
  }

  // -- detail pages of the phone (v4.4.8), see core/remote_details.dart
  final AchievementReader _achReader = AchievementReader();

  Future<(Map<int, StorePrice>, Map<int, double>)> _remotePrices(Iterable<int> appids) async =>
      (PriceTarget.loadCache(_priceDataDir, appids), await PriceTarget.loadOwn(_priceDataDir));

  @override
  Future<Map<String, dynamic>> remoteDetails() async {
    final games = List<PreviewGame>.of(_games), cfg = _userConfig;
    final (store, own) = await _remotePrices(games.map((g) => g.appid));
    return {
      'stats': detailStats(games, store, own, cfg.priceSource),
      'rank': detailRank(await _rankReport()),
      'schedule': detailSchedule(_schedEnabled, _schedRules, DateTime.now()),
      'tripwire': _tripwire.status(),
      'steam_events': _events.status(),
    };
  }

  @override
  Future<Map<String, dynamic>?> remoteGame(int appid) async {
    final g = _games.where((x) => x.appid == appid).firstOrNull;
    if (g == null) return null;
    final (store, own) = await _remotePrices([appid]);
    return detailGame(
      g,
      _remoteGame(g),
      {'playtime': _workerMgr.runOf(appid, 'idle'), 'achievements': _workerMgr.runOf(appid, 'achievements')},
      store: store,
      own: own,
      beat: BeatTimes.loadCache(_priceDataDir),
      ownBeat: await BeatTimes.loadOwn(_priceDataDir),
      proton: ProtonDb.loadCache(_priceDataDir)[appid],
      cfg: _userConfig,
    );
  }

  @override
  Future<Map<String, dynamic>?> remoteAchievements(int appid) async {
    if (!_games.any((g) => g.appid == appid)) return null;
    return _achReader.read(
      appid,
      steam: await SteamLibraryService.findSteamDir(_userConfig.steamPath),
      steamId: await _wishSteamId(),
      apiKey: _userConfig.apiKey,
      language: L10n.steamLanguage,
    );
  }

  @override
  Map<String, dynamic> remotePush(bool encrypted) => _phonePush.answer(encrypted);

  @override
  Map<String, dynamic> remoteRelay(bool encrypted) => _phoneRelay.answer(encrypted);

  @override
  Map<String, dynamic> remoteSteamLogin(bool encrypted) => _phoneLogin.answer(encrypted);

  // -- AI assistants (v3.9.9) --------------------------------------------------
  late final AiController _ai = AiController(
    bridge: this,
    version: kAppVersion,
    log: (text, {warn = false}) => _addLog(text, tag: 'remote', severity: warn ? 'warn' : 'info'),
  );

  Widget _remoteSettingsCard(AppPalette p) {
    final running = _remote?.running == true;
    final addrs = _remoteAddrs;
    final used = RemoteServer.usedAddress(addrs, _remoteAddress);
    final qrAddr = used < 0 ? null : addrs[used];
    String kindLabel(RemoteAddressKind k) => switch (k) {
          RemoteAddressKind.home => tr('Heimnetz (WLAN)'),
          RemoteAddressKind.tailscale => tr('Tailscale (unterwegs)'),
          RemoteAddressKind.other => tr('Sonstiges Netz'),
        };
    return _settingsCard(p, tr('📱 Handy-Fernbedienung (iPhone & Android)'), [
      Text(
        rlT('rl_intro'),
        style: TextStyle(color: p.muted, fontSize: 12),
      ),
      const SizedBox(height: 8),
      Wrap(
        spacing: 12,
        runSpacing: 8,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          Row(mainAxisSize: MainAxisSize.min, children: [
            Switch(
              key: const ValueKey('remote_enabled_switch'),
              value: _remoteEnabled,
              onChanged: (v) => unawaited(_setRemoteEnabled(v)),
            ),
            Text(tr('Fernbedienung einschalten'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
          ]),
          SizedBox(
            width: 120,
            child: TextFormField(
              key: ValueKey('remote_port_$_remotePort'),
              initialValue: '$_remotePort',
              keyboardType: TextInputType.number,
              style: TextStyle(color: p.text, fontSize: 12.5),
              decoration: InputDecoration(labelText: tr('Port'), isDense: true),
              onFieldSubmitted: (v) => unawaited(_setRemotePort(int.tryParse(v.trim()) ?? _remotePort)),
            ),
          ),
          if (_remoteEnabled)
            _tinyTag(p, running ? tr('● Aktiv') : tr('● Aus'), running ? p.success : p.danger),
        ],
      ),
      const SizedBox(height: 6),
      Wrap(
        spacing: 10,
        runSpacing: 6,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          Row(mainAxisSize: MainAxisSize.min, children: [
            Switch(
              key: const ValueKey('remote_tls_switch'),
              value: _remoteTls,
              onChanged: (v) => unawaited(_setRemoteTls(on: v)),
            ),
            Text('🔒 ${tr('Verschlüsseln (HTTPS)')}', style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
          ]),
          Text(tr('Neues Zertifikat:'), style: TextStyle(color: p.muted, fontSize: 12.5)),
          DropdownButton<String>(
            key: const ValueKey('remote_cert_renew'),
            value: _remoteCertRenew,
            dropdownColor: p.surface,
            style: TextStyle(color: p.text, fontSize: 12.5),
            items: [
              DropdownMenuItem(value: 'never', child: Text(tr('nie'))),
              DropdownMenuItem(value: 'start', child: Text(tr('bei jedem Programmstart'))),
              DropdownMenuItem(value: 'interval', child: Text(tr('alle'))),
            ],
            onChanged: _remoteTls ? (v) => unawaited(_setRemoteTls(renew: v)) : null,
          ),
          if (_remoteCertRenew == 'interval') ...[
            SizedBox(
              width: 64,
              child: TextFormField(
                key: ValueKey('remote_cert_every_$_remoteCertEvery'),
                initialValue: '$_remoteCertEvery',
                keyboardType: TextInputType.number,
                style: TextStyle(color: p.text, fontSize: 12.5),
                decoration: const InputDecoration(isDense: true),
                onFieldSubmitted: (v) => unawaited(_setRemoteTls(every: int.tryParse(v.trim()) ?? _remoteCertEvery)),
              ),
            ),
            DropdownButton<String>(
              value: _remoteCertUnit,
              dropdownColor: p.surface,
              style: TextStyle(color: p.text, fontSize: 12.5),
              items: [
                DropdownMenuItem(value: 'days', child: Text(tr('Tage'))),
                DropdownMenuItem(value: 'weeks', child: Text(tr('Wochen'))),
              ],
              onChanged: _remoteTls ? (v) => unawaited(_setRemoteTls(unit: v)) : null,
            ),
          ],
        ],
      ),
      if (_remoteError.isNotEmpty) ...[
        const SizedBox(height: 6),
        Text(_remoteError, style: TextStyle(color: p.danger, fontSize: 12)),
      ],
      if (_remoteEnabled && running) ...[
        const SizedBox(height: 10),
        RelayWayLine(palette: p, relay: _phoneRelay),
        const SizedBox(height: 12),
        Text(rlT('rl_part_home'), style: TextStyle(color: p.text, fontSize: 14, fontWeight: FontWeight.w800)),
        const SizedBox(height: 8),
        Wrap(
          spacing: 18,
          runSpacing: 12,
          children: [
            if (qrAddr != null)
              RemoteQrCode(
                  data: qrAddr.url(_remotePort,
                      token: _remoteToken, fingerprint: _remote?.tls?.fingerprint ?? '', secret: _remotePairSecret)),
            ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 460),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(rlT('rl_home_steps'), style: TextStyle(color: p.text, fontSize: 12.5, height: 1.4)),
                  const SizedBox(height: 10),
                  Row(children: [
                    Text(tr('Code: '), style: TextStyle(color: p.muted, fontSize: 12.5)),
                    SelectableText(RemoteToken.pretty(_remoteToken),
                        style: TextStyle(color: p.accent, fontSize: 20, fontWeight: FontWeight.w900, letterSpacing: 2)),
                    const SizedBox(width: 10),
                    OutlinedButton.icon(
                      onPressed: () => unawaited(_newRemoteToken()),
                      icon: const Icon(Icons.refresh_rounded, size: 15),
                      label: Text(tr('Neuer Code'), style: const TextStyle(fontSize: 12)),
                    ),
                    const SizedBox(width: 8),
                    OutlinedButton.icon(
                      onPressed: () => unawaited(_remoteSecretDialog()),
                      icon: const Icon(Icons.key_rounded, size: 15),
                      label: Text(tr('Passwort für Einmal-Codes'), style: const TextStyle(fontSize: 12)),
                    ),
                  ]),
                  const SizedBox(height: 8),
                  if (addrs.isEmpty)
                    Text(tr('Keine Netzwerkadresse gefunden – ist der PC mit dem WLAN/LAN verbunden?'),
                        style: TextStyle(color: p.warning, fontSize: 12))
                  else
                    PhoneAddressPicker(
                      palette: p,
                      addresses: addrs,
                      used: used,
                      label: (a) => '${_remote?.encrypted == true ? 'https' : 'http'}://${a.ip}:$_remotePort   ${kindLabel(a.kind)}',
                      confirm: (message) => _confirm(title: tr('📱 Handy-Fernbedienung (iPhone & Android)'), message: message),
                      onChosen: (ip) {
                        setState(() => _remoteAddress = ip);
                        unawaited(ConfigStore.savePatch({'remote_address': ip}));
                      },
                    ),
                  if (_remote?.tls != null) ...[
                    const SizedBox(height: 8),
                    SelectableText('🔒 ${tr('Fingerabdruck')}: ${RemoteTls.pretty(_remote!.tls!.fingerprint)}',
                        style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
                    Text(
                      tr('Die Handy-App prüft diesen Fingerabdruck (er steckt im QR-Code), so kann sich niemand als dieser PC ausgeben. Gekoppelte Handys übernehmen ein neues Zertifikat von selbst. Ein Browser warnt einmal pro Zertifikat, weil der PC es selbst gemacht hat – das ist normal. „Neuer Code“ meldet alle Handys ab.'),
                      style: TextStyle(color: p.muted, fontSize: 11.5),
                    ),
                  ],
                ],
              ),
            ),
          ],
        ),
      ],
      const Divider(height: 28),
      PhoneRelayCard(
        palette: p,
        relay: _phoneRelay,
        confirm: (message) => _confirm(title: rlT('rl_title'), message: message),
        openUrl: _openWebUrl,
      ),
    ]);
  }

  // -- Updates ---------------------------------------------------------------

  /// Asks GitHub for a newer version of this edition. A version that is still being built is not
  /// offered (v4.1.4): the newest finished one is, and the program looks again soon.
  Future<void> _checkForUpdates({required bool manual}) async {
    if (_updateChecking) return;
    setState(() => _updateChecking = true);
    UpdateLook? seen;
    String error = '';
    try {
      if (!manual && (_updateWatch?.signIsEnough(_updateOpts) ?? false)) {
        final number = await AppUpdater.newestNumber(kAppVersion);
        if (!AppUpdater.signIsNew(number, _updateSeen, kAppVersion)) seen = _updateSeen;
      }
      final canSwap = Platform.isWindows && SelfUpdate.detectCopy().canSwap;
      seen ??= await AppUpdater.look(kAppVersion, (r) => AppUpdater.hasFile(r, canSwap: canSwap),
          unfinished: '${_updateOpts['update_unfinished']}');
    } catch (e) {
      error = e.toString();
    }
    if (!mounted) return;
    final same = identical(seen, _updateSeen);
    unawaited(_updateWatch?.looked(_updateOpts, failed: seen == null, building: seen?.building != null, full: !same));
    setState(() => _updateChecking = false);
    if (seen != null) {
      unawaited(ChangeLogs.keep(_updateOpts, (seen.offer ?? seen.building)?.version ?? kAppVersion, L10n.language,
          CacheDir.file(_dataDir, ChangeLogs.cacheFile)));
    }
    if (same) return; // the newest number is still the one we know
    if (seen == null) {
      DebugLogger.instance.info('update', 'update check failed: $error');
      if (manual) _showToast(tr('⚠ Update-Prüfung fehlgeschlagen: {0}', [error]));
      return;
    }
    _updateSeen = seen;
    final info = seen.offer;
    if (seen.building != null) {
      DebugLogger.instance.info('update',
          'v${seen.building!.version} is out, its files are not there yet - offering ${info == null ? 'nothing' : 'v${info.version}'}, looking again soon');
      if (info == null) {
        if (manual) await _showUpdateDialog(null);
        return;
      }
    }
    if (info == null) {
      DebugLogger.instance.info('update', 'up to date (v$kAppVersion)');
      if (manual) _showToast(tr('✅ Du hast die neueste Version: v{0} ({1}).', [kAppVersion, AppUpdater.edition]));
      return;
    }
    final known = _updateInfo?.version == info.version;
    _updateInfo = info;
    if (!known) {
      _updateZipPath = null; // a file of an older version
      _addLog(tr('⬆ Update verfügbar: Steam Idle Automation v{0} ({1}).', [info.version, AppUpdater.edition]));
    }
    // v3.6.8: download quietly, then show "Jetzt aktualisieren" – no dialog in your face.
    final asset = _selfUpdateAsset(info);
    if (asset != null && _updateOpts['update_mode'] != kUpdateOff && !manual) {
      if (_updateZipPath == null && !_updateDownloading) unawaited(_startUpdateDownload(info, asset));
      return;
    }
    if (known && !manual) return;
    await _showUpdateDialog(info);
  }

  // -- v4.2.0: automatic updates (update_watch.dart, update_auto.dart) ---------

  /// Once a second: is it time to look, or a good moment to install?
  void _updateTick() {
    final watch = _updateWatch, auto = _updateAuto;
    if (!mounted || _disposed || _closingForUpdate || _stopQuitting || watch == null || auto == null) return;
    auto.see(_windowFocused);
    final mode = _updateOpts['update_mode'], idle = !(_updateChecking || _updateDownloading || _swappingFiles);
    final looking = mode != kUpdateOff || _checkUpdates;
    watch.listen(_updateOpts, looking: looking, current: kAppVersion);
    if (idle && looking && watch.due(_updateOpts)) {
      unawaited(_checkForUpdates(manual: false));
      return;
    }
    final info = _updateInfo;
    if (mode != kUpdateAuto || info == null || _updateZipPath == null || _swappingFiles) return _showUpdateCount(null);
    if (_updatesAlone == null) {
      _updatesAlone = false; // asked once; the answer comes in a moment
      unawaited(_askUpdatesAlone());
    }
    if (_updatesAlone != true) return _showUpdateCount(null);
    final step = auto.tick(
        _updateOpts,
        auto.facts(info.version, info.published,
            front: _windowFocused,
            awayMinutes: ElevatedUpdate.awayMinutes(),
            games: _runningGameCount,
            dialog: _questionOpen,
            work: _tiedUp));
    _showUpdateCount(step == 'count' ? info.version : null);
    if (step == 'go') unawaited(_installQuietly());
  }

  /// A dialog, a menu or an editor is on top of the main window.
  bool get _questionOpen => Navigator.of(context).canPop();

  /// Free Packages for [UpdateAuto.freeBlocks].
  String get _freeState => !_freeRunning ? '' : (_freeClaimPauseUntil != null ? kFreeRest : kFreeBusy);

  /// What the next version needs to carry on with Free Packages (v4.2.3).
  FreeNote? get _freeNote => _freeRunning && _usingRealSteam && _userConfig.hasFreeSession
      ? FreeNote(until: _freeClaimPauseUntil, reason: _freeClaimPauseReason, claimed: _freeClaimedSession)
      : null;

  /// Something runs that a new version could not carry on with, or that needs a moment to come to a break.
  bool get _tiedUp =>
      (_updateAuto?.freeBlocks(_freeState) ?? false) ||
      _cardFarmer != null ||
      _workerMgr.blocked ||
      _accBusy ||
      _loginActive ||
      _ludBusy ||
      _svtBusy;

  Future<bool> _askUpdatesAlone() async {
    final copy = SelfUpdate.detectCopy();
    return _updatesAlone = copy.canSwap && (!ElevatedUpdate.needed(copy) || await UpdatePermission.granted(copy));
  }

  /// The notice before it starts, with a way out.
  void _showUpdateCount(String? version) {
    if (version == null) {
      if (_updateNotice.value?.counting ?? false) _updateNotice.value = null;
      return;
    }
    _updateNotice.value = UpdateNotice(updateT('upd_auto_count', {'version': version, 'seconds': _updateAuto!.left}),
        counting: true,
        buttons: [
          (updateT('upd_auto_now'), () => unawaited(_installQuietly())),
          (
            updateT('upd_auto_later'),
            () {
              _updateAuto!.later(_updateOpts);
              _updateNotice.value = null;
            }
          ),
        ]);
  }

  void _tellUpdate(String text, {bool changes = false}) => _updateNotice.value = UpdateNotice(text, buttons: [
        if (changes)
          (
            updateT('upd_log_btn'),
            () {
              _updateNotice.value = null;
              unawaited(_showUpdateDialog(null));
            }
          ),
        (tr('Schließen'), () => _updateNotice.value = null),
      ]);

  Future<void> _installQuietly() async {
    final info = _updateInfo, zip = _updateZipPath;
    if (info == null || zip == null || _swappingFiles) return;
    _updateNotice.value = null;
    if (!File(zip).existsSync()) {
      // somebody tidied the temp folder up
      _updateZipPath = null;
      final asset = _selfUpdateAsset(info);
      if (asset != null) await _startUpdateDownload(info, asset);
      return;
    }
    await _updateAuto!.remember(info.version);
    await _applySelfUpdate(info, quietly: true);
  }

  /// Files of the all-users installation: the permitted task, else Windows asks once.
  Future<String> _installLocked(UpdateInfo info, String zip, SelfUpdateCopy copy,
      {required bool quietly, bool exactly = false}) async {
    // The task always takes the newest version, so it is no help on the way down (v4.6.3).
    if (!exactly && await UpdatePermission.granted(copy)) {
      try {
        return await UpdatePermission.install(copy, info.version);
      } on SelfUpdateError catch (e) {
        if (quietly) rethrow;
        DebugLogger.instance.warn('update', '${e.message}, asking Windows instead');
      }
    } else if (quietly) {
      throw const SelfUpdateError('no permission to install by itself');
    }
    DebugLogger.instance.info('update', '${copy.folder} needs admin rights, asking Windows');
    final name = zip.split(Platform.pathSeparator).last;
    return ElevatedUpdate.install(zip, copy, info.version, sha256: info.digests[name] ?? '');
  }

  /// Stand where the window of the old version stood, and never jump into the picture.
  Future<void> _comeBack(HandoffData data) async {
    final tab = NavTab.values.asNameMap()['${data.extra['page']}'];
    if (tab != null && mounted) setState(() => _tab = tab);
    if (DesktopShell.supported) unawaited(_desktop.comeBack('${data.extra['window']}'));
    if (data.extra['auto'] != true || data.versionFrom == kAppVersion) return;
    try {
      if ((await ConfigStore.loadReadOnly()).config.updateOptions['update_tell_after'] != true) return;
    } catch (_) {}
    if (mounted) _tellUpdate(updateT('upd_auto_done', {'version': kAppVersion, 'old': data.versionFrom}), changes: true);
  }

  // -- v3.6.8: built-in updater ------------------------------------------------

  /// The `…-Update.zip` this copy can install itself, or null (then the old
  /// way: Setup or download page).
  (String, String)? _selfUpdateAsset(UpdateInfo info) {
    if (!Platform.isWindows) return null;
    final copy = SelfUpdate.detectCopy();
    final folder = copy.folder;
    if (!copy.canSwap || folder == null) return null;
    if (copy.kind == SelfUpdateCopy.kindOnefile && SelfUpdate.dataNextTo(_dataDir, folder)) return null;
    // A locked program folder (all-users Setup) is fine since v3.9.3: Windows asks once.
    return info.assetFor('Update');
  }

  Future<void> _startUpdateDownload(UpdateInfo info, (String, String) asset) async {
    if (_updateDownloading) return;
    setState(() {
      _updateDownloading = true;
      _updatePercent = 0;
    });
    _addLog(tr('⬇ Lade das Update v{0} im Hintergrund …', [info.version]));
    try {
      final path = await AppUpdater.download(asset.$2, asset.$1, sha256: info.digests[asset.$1] ?? '', onProgress: (done, total) {
        if (total <= 0 || !mounted) return;
        final pc = done * 100 ~/ total;
        if (pc != _updatePercent) setState(() => _updatePercent = pc);
      });
      if (!mounted) return;
      setState(() {
        _updateZipPath = path;
        _updateDownloading = false;
      });
      DebugLogger.instance.info('update', 'update ${info.version} downloaded to $path');
      if (_updateOpts['update_mode'] == kUpdateAuto) {
        final alone = await _askUpdatesAlone();
        if (!mounted) return;
        final text = updateT(alone ? 'upd_auto_wait' : 'upd_auto_locked', {'version': info.version});
        alone ? _addLog(text) : _tellUpdate(text);
        return;
      }
      _addLog(tr('✅ Update v{0} ist bereit – links auf „Jetzt aktualisieren“ klicken (dauert nur Sekunden, laufende Spiele laufen weiter).', [info.version]));
      _showToast(tr('⬆ Update v{0} bereit – „Jetzt aktualisieren“ startet es in Sekunden.', [info.version]));
    } catch (e) {
      DebugLogger.instance.warn('update', 'background download failed: $e');
      if (mounted) {
        setState(() {
          _updateDownloading = false;
          _updatePercent = -1;
        });
      }
      _addLog(tr('⚠ Update konnte nicht geladen werden: {0}', [e.toString()]));
    }
  }

  int get _runningGameCount =>
      _workerMgr.activeCountForOwner('idle') + _workerMgr.activeCountForOwner('achievements');

  /// Swaps the program files, hands the running workers over, starts the new
  /// version and closes this one – the games keep running. Only returns when
  /// something went wrong, with the text for the update window.
  Future<String> _applySelfUpdate(UpdateInfo info, {bool quietly = false}) async {
    final zip = _updateZipPath;
    if (zip == null || _closingForUpdate || _stopQuitting || _swappingFiles) return '';
    _swappingFiles = true;
    try {
      return await _swapAndRestart(info, zip, quietly: quietly);
    } finally {
      _swappingFiles = false;
    }
  }

  Future<String> _swapAndRestart(UpdateInfo info, String zip, {required bool quietly, bool back = false}) async {
    final copy = SelfUpdate.detectCopy();
    _addLog(tr('⟳ Aktualisiere auf v{0} …', [info.version]));
    String newExe;
    try {
      newExe = ElevatedUpdate.needed(copy)
          ? await _installLocked(info, zip, copy, quietly: quietly, exactly: back)
          : SelfUpdate.install(zip, copy);
    } on ElevationDeclined {
      final msg = tr('Du hast die Windows-Abfrage mit „Nein“ beantwortet. Es wurde nichts verändert, laufende Spiele laufen weiter. Du kannst es jederzeit noch einmal versuchen.');
      DebugLogger.instance.info('update', 'the Windows question was declined, nothing changed');
      _addLog(msg);
      return msg;
    } catch (e) {
      final msg = e is SelfUpdateError ? e.message : e.toString();
      DebugLogger.instance.warn('update', 'install failed: $msg');
      if (quietly) {
        final text = updateT('upd_auto_failed', {'version': info.version, 'error': msg});
        _addLog(text);
        if (mounted) _tellUpdate(text);
        return text;
      }
      _addLog(tr('⚠ Update fehlgeschlagen, alles bleibt wie es war: {0}', [msg]));
      _showToast(tr('⚠ Update fehlgeschlagen, alles bleibt wie es war: {0}', [msg]));
      return tr('⚠ Update fehlgeschlagen, alles bleibt wie es war: {0}', [msg]);
    }
    if (back) await _holdUpdates(info.version);
    while (quietly && mounted && (_questionOpen || _tiedUp)) {
      await Future<void>.delayed(const Duration(seconds: 1)); // let them finish first
    }
    final (jobs, modes) = await _handGamesOver(quietly: quietly);
    final replaced = copy.kind == SelfUpdateCopy.kindOnefile ? copy.exe : null;
    try {
      await SelfUpdate.launch(newExe, SelfUpdate.restartArgs(pid, replacedOnefile: replaced));
    } catch (e) {
      DebugLogger.instance.warn('update', 'could not start the new version: $e');
      _addLog(tr('⚠ Die neue Version konnte nicht gestartet werden ({0}). Bitte die App von Hand neu öffnen – deine Spiele laufen noch {1} Minuten weiter.',
          [e.toString(), (Handoff.workerGraceSeconds / 60).round()]));
      _showToast(tr('⚠ Die neue Version konnte nicht gestartet werden ({0}). Bitte die App von Hand neu öffnen – deine Spiele laufen noch {1} Minuten weiter.',
          [e.toString(), (Handoff.workerGraceSeconds / 60).round()]));
      return tr('⚠ Update fehlgeschlagen, alles bleibt wie es war: {0}', [tr('siehe Protokoll')]);
    }
    DebugLogger.instance.info('update', 'handing ${jobs.length} worker(s) and $modes to v${info.version}');
    await _endForRestart();
  }

  // -- v4.6.3: an older version -------------------------------------------------

  /// The button under an older version in the change log. [say] shows one line there.
  Future<void> _goBack(BuildContext ctx, String version, void Function(String) say) async {
    final p = AppPalette.of(widget.preset);
    if (_swappingFiles || _updateDownloading || _closingForUpdate) return;
    void tell(String text) {
      say('');
      _addLog(text);
      if (!ctx.mounted) return;
      showDialog<void>(
        context: ctx,
        builder: (c) => AlertDialog(
          backgroundColor: p.surface,
          title: Text(updateT('vb_title'), style: TextStyle(color: p.text, fontSize: 16)),
          content: Text(text, style: TextStyle(color: p.text, fontSize: 12.5)),
          actions: [TextButton(onPressed: () => Navigator.of(c).pop(), child: Text(tr('Schließen')))],
        ),
      );
    }

    say(updateT('vb_looking', {'version': version}));
    final UpdateInfo info;
    try {
      info = await VersionBack.find(version, kAppVersion);
    } on VersionMissing {
      return tell(updateT('vb_missing', {'version': version}));
    } catch (e) {
      return tell(tr('⚠ Update-Prüfung fehlgeschlagen: {0}', [e.toString()]));
    }
    if (!ctx.mounted) return;
    say('');
    final asset = _selfUpdateAsset(info), options = Map.of(_updateOpts), copyFirst = options['update_back_backup'] == true;
    final agreed = await VersionBackDialog.ask(ctx, p, version, kAppVersion, [
      for (final key in VersionBack.warnings(version, swap: asset != null)) updateT(key),
      if (copyFirst) updateT('vb_backup', {'folder': '$_dataDir${Platform.pathSeparator}${VersionBack.backups}'}),
      if (asset != null) '${updateT('update_back_updates')}: ${updateT('update_back_updates_${options['update_back_updates']}')}',
    ]);
    if (!agreed || !mounted || _swappingFiles || _updateDownloading || _closingForUpdate) return; // an update was faster
    _swappingFiles = true;
    try {
      say(tr('Update wird geladen…'));
      if (copyFirst) await VersionBack.backup(_dataDir, kAppVersion, keep: options['update_back_keep']! as int);
      if (asset == null) {
        say('');
        return _openSteamUrl(info.pageUrl);
      }
      DebugLogger.instance.info('update', 'going back to v$version: ${asset.$1}');
      final zip = await AppUpdater.download(asset.$2, asset.$1, sha256: info.digests[asset.$1] ?? '', onProgress: (done, total) {
        if (total > 0) say(tr('Update wird geladen… {0} %', [done * 100 ~/ total]));
      });
      // Only comes back when something went wrong (otherwise the app restarts).
      tell(await _swapAndRestart(info, zip, quietly: false, back: true));
    } on BackupFailed catch (e) {
      tell(updateT('vb_backup_failed', {'error': e.reason}));
    } catch (e) {
      DebugLogger.instance.warn('update', 'going back did not work: $e');
      tell(tr('⚠ Update konnte nicht geladen werden: {0}', [e.toString()]));
    } finally {
      _swappingFiles = false;
    }
  }

  /// The files are the old ones already: whatever goes wrong here must not stop the restart.
  Future<void> _holdUpdates(String version) async {
    try {
      final now = await VersionBack.hold(_dataDir, version, '${_updateOpts['update_back_updates']}', kAppVersion);
      if (now.isEmpty) return;
      _checkUpdates = now['check_updates'] == true;
      _updateOpts = {..._updateOpts, 'update_mode': kUpdateOff};
    } catch (e) {
      DebugLogger.instance.warn('update', 'automatic updates not switched off: $e');
    }
  }

  /// v4.2.6: the same program again, e.g. to finish moving its folders. Comes back only when that did not work.
  Future<void> _restartProgram() async {
    if (_stopQuitting) return; // the next start finishes it
    await _handGamesOver();
    try {
      await SelfUpdate.launch(SelfUpdate.detectCopy().exe ?? Platform.resolvedExecutable, SelfUpdate.restartArgs(pid));
    } catch (e) {
      DebugLogger.instance.warn('folders', 'could not start again: $e');
      _addLog(tr('⚠ Die neue Version konnte nicht gestartet werden ({0}). Bitte die App von Hand neu öffnen – deine Spiele laufen noch {1} Minuten weiter.',
          [e.toString(), (Handoff.workerGraceSeconds / 60).round()]));
      return;
    }
    await _endForRestart();
  }

  Future<Never> _endForRestart() async {
    _closingForUpdate = true;
    await _phonePush.close(update: true);
    try {
      await _remote?.stop().timeout(const Duration(seconds: 2));
      await _ai.stop().timeout(const Duration(seconds: 2));
    } catch (_) {}
    if (DesktopShell.supported) {
      try {
        await _desktop.quit();
      } catch (_) {}
    }
    exit(0);
  }

  /// Lets go of the running games without stopping them; the next start of the program finds them.
  Future<(List<HandoffJob>, List<String>)> _handGamesOver({bool quietly = false}) async {
    final window = DesktopShell.supported ? await _desktop.stands(front: _windowFocused) : 'front';
    final modes = <String>[
      if (_playtimeRunning) 'playtime',
      if (_achRunning) 'achievements',
    ];
    // Stop the loops first (they would refill the slots), then let go of the workers.
    _playtimeRunning = false;
    _achRunning = false;
    final jobs = <HandoffJob>[];
    final waiting = _handoffWaiting;
    final free = _freeNote ?? _freeWaiting ?? (waiting == null ? null : FreeNote.read(waiting.extra));
    _freeRunning = false;
    _freeWaiting = null;
    // Let the package that is being added right now finish.
    for (var i = 0; i < 50 && _freeLoopActive; i++) {
      await Future<void>.delayed(const Duration(milliseconds: 100));
    }
    _handoffWaiting = null;
    if (waiting != null) {
      modes.addAll(waiting.modes);
      jobs.addAll(waiting.jobs);
    }
    _historyTick();
    await _history.flush();
    for (final j in _workerMgr.detachForHandoff()) {
      final g = _games.where((x) => x.appid == j.appid).firstOrNull;
      jobs.add(j.withInfo(name: g?.name, playtimeMinutes: _ptStartMinutes[j.appid] ?? g?.playtimeMinutes));
    }
    _odProber.remember(jobs.map((j) => j.appid));
    await _odProber.syncOwn(); // Steam still shows them when the new version looks
    try {
      Handoff.saveApp(
        Handoff.appFile(_dataDir),
        HandoffData(
          edition: 'flutter',
          oldPid: pid,
          created: Handoff.nowSeconds(),
          versionFrom: kAppVersion,
          jobs: jobs,
          modes: modes,
          extra: {
            'auto': quietly,
            'page': _tab.name,
            'window': window,
            if (free != null) 'free': free.toJson(),
            'stop_hold': ?_stopHold.note(_stopSeconds),
          },
        ),
      );
    } catch (e) {
      DebugLogger.instance.warn('update', 'could not save the hand-over: $e');
    }
    return (jobs, modes);
  }

  /// Somebody started the Setup by hand: hand the games over, wait without a window and come back
  /// in the version that is installed then (v4.1.6).
  Future<void> _lookForSetup() async {
    if (_closingForUpdate || _stopQuitting || _setupLive.tick(_setupLiveUpdate) == null) return;
    if (_swappingFiles) {
      _setupLive.refuse();
      return;
    }
    _closingForUpdate = true;
    _addLog(tr('Ein Setup tauscht die Programmdateien aus. Laufende Spiele laufen weiter, das Programm kommt von selbst zurück.'));
    final (jobs, modes) = await _handGamesOver();
    DebugLogger.instance.info('update', 'handing ${jobs.length} worker(s) and $modes over, waiting for the Setup');
    // Nothing may start by itself while the files are being replaced.
    for (final t in [_setupTimer, _schedTimer, _playTimer, _limitTimer, _cacheTimer, _cacheLiveTimer, _freeWatchTimer, _updateTimer]) {
      t?.cancel();
    }
    try {
      await _remote?.stop().timeout(const Duration(seconds: 2));
      await _ai.stop().timeout(const Duration(seconds: 2));
    } catch (_) {}
    if (DesktopShell.supported) await _desktop.vanish();
    await _phonePush.close(update: true);
    CacheStore.closeAll();
    await _setupLive.standBy(Handoff.appFile(_dataDir), minutes: _setupLiveWait);
    CacheStore.closeAll();
    try {
      await _setupLive.startAgain();
    } catch (e) {
      DebugLogger.instance.warn('update', 'could not start again: $e');
      if (DesktopShell.supported) await _desktop.showWindow();
      _showToast(tr('⚠ Die neue Version konnte nicht gestartet werden ({0}). Bitte die App von Hand neu öffnen – deine Spiele laufen noch {1} Minuten weiter.',
          [e.toString(), (Handoff.workerGraceSeconds / 60).round()]));
      return;
    }
    exit(0);
  }

  /// Start of the new version after an update: clean up, take over the workers
  /// the old version left running and carry on with its modes.
  Future<void> _selfUpdateInit() async {
    if (!Platform.isWindows && !Platform.isLinux) return;
    final copy = SelfUpdate.detectCopy();
    final folder = copy.folder;
    if (folder != null) {
      try {
        SelfUpdate.sweepLeftovers(folder);
      } catch (_) {}
    }
    _sweepOldOnefiles();
    final (oldPid, replaced) = SelfUpdate.parseAfterUpdate(Autostart.launchArgs);
    if (replaced != null && replaced.isNotEmpty && SelfUpdate.isOldOnefile(replaced)) _rememberOldOnefile(replaced);
    if (oldPid == null || oldPid <= 0) return;
    // First of all, before anything slow: show that the games are still running.
    final data = Handoff.loadApp(Handoff.appFile(_dataDir));
    if (data != null && mounted) setState(() => _takeover = data.takeoverCounts());
    if (data != null) {
      _stopHold.restore(data.extra['stop_hold'], _stopSeconds); // what was stopped stays stopped
      unawaited(_comeBack(data));
    }
    try {
      await _takeOverRunning(data);
    } finally {
      if (_takeover.isNotEmpty) {
        _takeover = {};
        if (mounted) setState(() {});
      }
    }
  }

  Future<void> _takeOverRunning(HandoffData? data) async {
    // The portable copy moved into a folder: point the Windows autostart at it.
    try {
      if (await Autostart.isEnabled()) await Autostart.setEnabled(true);
    } catch (_) {}
    if (data?.versionFrom != kAppVersion) {
      _addLog(tr('✅ Aktualisiert auf v{0}.', [kAppVersion]));
    }
    if (data == null) return;
    _handoffWaiting = data;
    _odProber.remember(data.jobs.map((j) => j.appid));
    // Wait for the Steam library (game names, playtimes) before taking over.
    await Future<void>.delayed(const Duration(milliseconds: 300));
    final until = DateTime.now().add(const Duration(seconds: 90));
    while (mounted && _loadingSteam && DateTime.now().isBefore(until)) {
      await Future<void>.delayed(const Duration(milliseconds: 250));
    }
    if (!mounted || _disposed || _handoffWaiting == null) return;
    data = _handoffWaiting!; // without what "Stop everything" ended meanwhile
    _handoffWaiting = null;
    var adopted = 0;
    for (final rec in data.jobs) {
      final g = _games.where((x) => x.appid == rec.appid).firstOrNull;
      bool ok;
      if (rec.mode == 'achievements') {
        ok = _workerMgr.adopt(rec, onAchProgress: _onAchProgress, onAchDone: _onAchDone);
      } else {
        if (rec.seconds <= 0) continue;
        // The playtime from the start of the run, also when it was 0: the library read
        // just now already contains the run so far and would count it twice.
        _ptStartMinutes[rec.appid] = rec.playtimeMinutes;
        _ptStartedAt[rec.appid] = DateTime.fromMillisecondsSinceEpoch((rec.startedWall * 1000).round());
        _ptRunSeconds[rec.appid] = rec.seconds;
        ok = _workerMgr.adopt(rec);
        if (!ok) {
          _ptStartMinutes.remove(rec.appid);
          _ptStartedAt.remove(rec.appid);
          _ptRunSeconds.remove(rec.appid);
        } else if (g != null) {
          g.state = GameRunState.running;
        }
      }
      if (ok) adopted++;
    }
    _takeover = {}; // the start buttons work again
    if (mounted) setState(() {});
    if (adopted > 0) {
      _addLog(tr('🎮 {0} laufende Spiele aus v{1} übernommen – sie liefen beim Update einfach weiter.', [adopted, data.versionFrom]));
    }
    final free = FreeNote.read(data.extra);
    if (free != null) unawaited(_carryOnFree(free));
    if (data.modes.contains('playtime') && !_playtimeRunning) await _togglePlaytimeBatch();
    if (data.modes.contains('achievements') && !_achRunning) await _toggleAchBatch(confirmed: true);
  }

  /// The previous version was adding packages: go on as soon as the library and the Steam login are there.
  /// v4.2.4: a login that is not saved is read from the Mini-Browser first, that takes some seconds.
  Future<void> _carryOnFree(FreeNote note) async {
    _freeWaiting = note;
    while (mounted && !_disposed && _loadingSteam && _freeWaiting != null) {
      await Future<void>.delayed(const Duration(milliseconds: 250));
    }
    await _loginRestore;
    if (!mounted || _disposed || _freeWaiting == null) return; // handed on to the next version meanwhile
    _freeWaiting = null;
    if (_freeRunning) return; // started by hand
    if (!_usingRealSteam || !_userConfig.hasFreeSession) {
      _addLog(tr('Bitte zuerst bei Free Packages anmelden (Steam-Login).'));
      return;
    }
    await _toggleFreeAutoClaim(note);
  }

  String get _leftoverFile => '$_dataDir${Platform.pathSeparator}${SelfUpdate.leftoverFileName}';

  void _rememberOldOnefile(String path) {
    final list = _readLeftovers()..add(path);
    _writeLeftovers(list.toSet().toList()..sort());
    _sweepOldOnefiles();
  }

  List<String> _readLeftovers() {
    try {
      final raw = jsonDecode(File(_leftoverFile).readAsStringSync());
      if (raw is List) return [for (final x in raw) '$x'];
    } catch (_) {}
    return [];
  }

  void _writeLeftovers(List<String> list) {
    try {
      if (list.isEmpty) {
        final f = File(_leftoverFile);
        if (f.existsSync()) f.deleteSync();
        return;
      }
      File(_leftoverFile).writeAsStringSync('${const JsonEncoder.withIndent('  ').convert(list)}\n');
    } catch (_) {}
  }

  /// The old portable EXE can only be deleted once it is no longer running.
  void _sweepOldOnefiles() {
    final list = _readLeftovers();
    if (list.isEmpty) return;
    final left = <String>[];
    for (final path in list) {
      if (!SelfUpdate.isOldOnefile(path)) continue;
      try {
        File(path).deleteSync();
        DebugLogger.instance.info('update', 'removed the old portable file $path');
      } catch (_) {
        left.add(path);
      }
    }
    _writeLeftovers(left);
    if (left.isNotEmpty) Timer(const Duration(minutes: 10), _sweepOldOnefiles);
  }

  void _onAchProgress(int aid, int u, int t) {
    if (!mounted) return;
    setState(() {
      for (final item in _games) {
        if (item.appid == aid) {
          item.achUnlocked = item.achReached = u;
          if (t > 0) item.achTotal = t;
        }
      }
    });
  }

  void _onAchDone(int aid, int newly, int u, int t, double elapsedSec) {
    // Wanted pauses are no measurement for the manual mode.
    if (!UnlockPacing.isActive(_userConfig.paceOptions)) {
      _eta.recordAchGame(elapsedSec, unlocked: newly, delaySeconds: _userConfig.achievementsDelaySeconds);
      unawaited(_eta.save(_userConfig.dataDirPath));
    }
    if (!mounted) return;
    var name = 'App $aid';
    setState(() {
      for (final item in _games) {
        if (item.appid == aid) {
          name = item.name;
          item.achUnlocked = item.achReached = u;
          if (t > 0) item.achTotal = t;
          final capped = _userConfig.achievementsMax > 0 && newly >= _userConfig.achievementsMax;
          if (u < t && UnlockPacing.mayLeaveLocked(_userConfig.paceOptions)) {
            _achFailedIds.add(aid); // left locked on purpose: enough for this run, but not finished
          } else if (!capped) {
            item.achCheckedProtected = true;
            _achDoneIds.add(aid);
            if (_usingRealSteam) {
              unawaited(ConfigStore.saveIdSet('achievements_done.json', _achDoneIds));
            }
          }
        }
      }
    });
    _showToast(tr('🏆 {0}: +{1} neu ({2}/{3})', [name, newly, u, t]));
  }

  /// The big update window (v4.1.4) with the whole change log. Without [info]: a version is still
  /// being built, or the person only wants to read.
  Future<void> _showUpdateDialog(UpdateInfo? info) async {
    final p = AppPalette.of(widget.preset);
    final seen = _updateSeen;
    final building = seen.building;
    final upto = info?.version ?? building?.version ?? kAppVersion;
    final options = _updateOpts;
    final screen = MediaQuery.sizeOf(context);
    final selfAsset = info == null ? null : _selfUpdateAsset(info);
    final needsAdmin = selfAsset != null && ElevatedUpdate.needed(SelfUpdate.detectCopy());
    final setup = Platform.isWindows && selfAsset == null ? info?.assetFor('Setup') : null;
    final installed = AppUpdater.isInstalledCopy();
    final running = _runningGameCount;
    final status = ValueNotifier<String>('');
    final busy = ValueNotifier<bool>(false);
    await showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        key: const ValueKey('update_dialog'),
        backgroundColor: p.surface,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius),
          side: BorderSide(color: p.cardBorder),
        ),
        insetPadding: const EdgeInsets.all(24),
        title: Text(
          info == null
              ? (building == null ? updateT('upd_log_btn') : updateT('upd_building', {'version': building.version}))
              : tr('⬆ Steam Idle Automation v{0} ({1}) ist da – du hast v{2}.', [info.version, AppUpdater.edition, kAppVersion]),
          style: TextStyle(color: p.text, fontSize: 16),
        ),
        content: SizedBox(
          width: math.min(1080, screen.width - 100),
          height: math.min(780, screen.height - 190),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              if (building != null) ...[
                Text(
                  info != null
                      ? updateT('upd_building_offer', {'newer': building.version, 'version': info.version})
                      : _checkUpdates || options['update_mode'] != kUpdateOff
                          ? updateT('upd_building_auto', {'minutes': options['update_pending_minutes']})
                          : updateT('upd_building_manual'),
                  key: const ValueKey('update_building'),
                  style: TextStyle(color: p.warning, fontSize: 12.5),
                ),
                const SizedBox(height: 10),
              ],
              Expanded(
                child: ChangeLogView(
                  palette: p,
                  installed: kAppVersion,
                  upto: upto,
                  releases: seen.releases,
                  fetch: () => AppUpdater.fetchReleases(currentVersion: kAppVersion),
                  goBack: (version, say) => _goBack(ctx, version, say),
                  stored: (upto, releases) => ChangeLogs.stored(
                      options, upto, L10n.language, CacheDir.file(_dataDir, ChangeLogs.cacheFile),
                      releases: releases),
                  load: (upto, releases) => ChangeLogs.read(
                      options, upto, L10n.language, CacheDir.file(_dataDir, ChangeLogs.cacheFile),
                      releases: releases),
                ),
              ),
              if (selfAsset != null) ...[
                const SizedBox(height: 10),
                Text(
                  running > 0
                      ? tr('„Jetzt aktualisieren“ tauscht die Programmdateien aus und startet die App in wenigen Sekunden neu – ohne Installer. Deine {0} laufenden Spiele laufen dabei einfach weiter und werden von der neuen Version übernommen.', [running])
                      : tr('„Jetzt aktualisieren“ tauscht die Programmdateien aus und startet die App in wenigen Sekunden neu – ohne Installer.'),
                  style: TextStyle(color: p.muted, fontSize: 11.5),
                ),
                if (needsAdmin) ...[
                  const SizedBox(height: 6),
                  Text(
                    tr('Das Programm ist für alle Benutzer installiert. Windows fragt deshalb einmal nach, ob es Änderungen vornehmen darf – bitte mit „Ja“ bestätigen.'),
                    style: TextStyle(color: p.muted, fontSize: 11.5),
                  ),
                ],
              ],
              if (info != null && selfAsset == null && !installed) ...[
                const SizedBox(height: 10),
                Text(
                  tr('Diese Kopie wurde nicht mit dem Setup installiert (Portable). Lade die neue Version auf der Download-Seite herunter.'),
                  style: TextStyle(color: p.muted, fontSize: 11.5),
                ),
              ],
              ValueListenableBuilder<String>(
                valueListenable: status,
                builder: (_, s, _) => s.isEmpty
                    ? const SizedBox.shrink()
                    : Padding(
                        padding: const EdgeInsets.only(top: 10),
                        child: Text(s, style: TextStyle(color: p.accent, fontSize: 12)),
                      ),
              ),
            ],
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: Text(info == null ? tr('Schließen') : tr('Später'), style: TextStyle(color: p.muted)),
          ),
          if (info != null)
            TextButton(
              onPressed: () => _openSteamUrl(info.pageUrl),
              child: Text(tr('Download-Seite öffnen'), style: TextStyle(color: p.accent)),
            ),
          if (info != null && selfAsset != null)
            ValueListenableBuilder<bool>(
              valueListenable: busy,
              builder: (_, isBusy, _) => ElevatedButton(
                key: const ValueKey('update_self'),
                style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
                onPressed: isBusy
                    ? null
                    : () async {
                        busy.value = true;
                        if (_updateZipPath == null) {
                          status.value = tr('Update wird geladen…');
                          if (!_updateDownloading) await _startUpdateDownload(info, selfAsset);
                          while (_updateDownloading && mounted) {
                            await Future<void>.delayed(const Duration(milliseconds: 300));
                            if (_updatePercent >= 0) status.value = tr('Update wird geladen… {0} %', [_updatePercent]);
                          }
                          if (_updateZipPath == null) {
                            status.value = tr('⚠ Update konnte nicht geladen werden: {0}', [tr('siehe Protokoll')]);
                            busy.value = false;
                            return;
                          }
                        }
                        status.value = tr('⟳ Aktualisiere auf v{0} …', [info.version]);
                        // Only comes back when something went wrong (otherwise the app restarts).
                        final problem = await _applySelfUpdate(info);
                        if (!ctx.mounted) return;
                        busy.value = false;
                        status.value = problem;
                      },
                child: Text(tr('⟳ Jetzt aktualisieren'), style: const TextStyle(fontWeight: FontWeight.w800)),
              ),
            ),
          if (info != null && setup != null && installed)
            ValueListenableBuilder<bool>(
              valueListenable: busy,
              builder: (_, isBusy, _) => ElevatedButton(
                key: const ValueKey('update_install'),
                style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
                onPressed: isBusy
                    ? null
                    : () async {
                        busy.value = true;
                        try {
                          final path = await AppUpdater.download(setup.$2, setup.$1, sha256: info.digests[setup.$1] ?? '', onProgress: (done, total) {
                            status.value = total > 0
                                ? tr('Setup wird geladen… {0} %', [done * 100 ~/ total])
                                : tr('Setup wird geladen…');
                          });
                          DebugLogger.instance.info('update', 'starting installer $path');
                          // v3.9.3: first let go of the games, then start the Setup and end at once;
                          // /SIAUPDATE: the Setup waits for this window instead of asking to close it.
                          _historyTick();
                          await _workerMgr.stopAll();
                          await _history.flush();
                          await _phonePush.close(update: true);
                          await Process.start(path, const ['/SIAUPDATE'], mode: ProcessStartMode.detached);
                          exit(0);
                        } catch (e) {
                          status.value = tr('⚠ Update-Prüfung fehlgeschlagen: {0}', [e.toString()]);
                          busy.value = false;
                        }
                      },
                child: Text(tr('⬇ Jetzt aktualisieren'), style: const TextStyle(fontWeight: FontWeight.w800)),
              ),
            ),
        ],
      ),
    );
  }

  String get _priceDataDir =>
      _userConfig.dataDirPath.isNotEmpty ? _userConfig.dataDirPath : ConfigStore.activeDataDir();

  Map<String, dynamic> _pricePatch() {
    final country = _priceCountryCtrl.text.trim().toUpperCase();
    return {
      'target_mode': _ptTargetMode,
      'price_source': _ptPriceSource,
      'price_goal': (double.tryParse(_priceGoalCtrl.text.trim().replaceAll(',', '.')) ?? 0.0).clamp(0.0, 100.0),
      'price_max_hours': (double.tryParse(_priceMaxCtrl.text.trim().replaceAll(',', '.')) ?? 0.0).clamp(0.0, 1000000.0),
      'price_country': RegExp(r'^[A-Z]{2}$').hasMatch(country) ? country : 'DE',
      'itad_key': _itadKeyCtrl.text.trim(),
      ...BeatTimes.normalize(_beatOpts),
      'igdb_client_id': _igdbIdCtrl.text.trim(),
      'igdb_client_secret': _igdbSecretCtrl.text.trim(),
    };
  }

  /// Playthrough times (cache: `beat_cache_days`) of all games; `null` = a newer request is on its way.
  Future<BeatResult?> _loadBeatTimes({bool force = false}) async {
    final gen = ++_beatGen;
    final cfg = _userConfig;
    final ids = [for (final g in _games) g.appid];
    setState(() => _beatStatus = beatT('beat_loading', {'count': ids.length}));
    final result = await BeatTimes.refresh(ids, _priceDataDir, cfg.beatOptions,
        clientId: cfg.igdbClientId,
        secret: cfg.igdbClientSecret,
        force: force,
        log: (m) => DebugLogger.instance.info('beat', m));
    if (!mounted || gen != _beatGen) return null;
    setState(() => _beatStatus = BeatTimes.status(result));
    return result;
  }

  Future<void> _saveOwnTimes(Map<int, double> own) async {
    await BeatTimes.saveOwn(_priceDataDir, own);
    await _refreshPriceTargets();
  }

  Future<void> _askOwnTime(PreviewGame g) async {
    final own = await BeatTimes.loadOwn(_priceDataDir);
    if (!mounted) return;
    final answer = await _askText(
        title: beatT('beat_own_title'),
        help: beatT('beat_own_prompt', {'name': g.name}),
        value: own[g.appid]?.toString() ?? '',
        fieldKey: 'own_time_field');
    if (answer == null) return;
    final hours = BeatTimes.parseHours(answer);
    if (hours == null && answer.trim().isNotEmpty) {
      _showToast('⚠ ${beatT('beat_own_bad')}');
      return;
    }
    own.remove(g.appid);
    if (hours != null) own[g.appid] = hours;
    await _saveOwnTimes(own);
    _addLog('⏱ ${beatT('beat_own_saved', {'name': g.name, 'hours': BeatTimes.text(hours)})}');
  }

  Future<void> _importOwnTimes() async {
    final text = await _askText(
        title: beatT('beat_import_csv'), hint: '2835570;12,5\nThe Village;3h 30m', lines: 12, fieldKey: 'time_csv_field');
    if (text == null || text.trim().isEmpty) return;
    final (found, bad) = BeatTimes.parseCsv(text, {for (final g in _games) g.name: g.appid});
    await _saveOwnTimes(await BeatTimes.loadOwn(_priceDataDir)..addAll(found));
    final msg = beatT('beat_imported', {'count': found.length, 'bad': bad.length});
    _addLog('⏱ $msg');
    _showToast(msg);
  }

  /// One text field in a dialog; `null` = cancelled.
  Future<String?> _askText(
      {required String title, required String fieldKey, String? help, String? hint, String value = '', int lines = 1}) async {
    final ctrl = TextEditingController(text: value);
    final answer = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(title),
        content: SizedBox(
          width: 520,
          child: TextField(
            key: ValueKey(fieldKey),
            controller: ctrl,
            autofocus: true,
            maxLines: lines,
            decoration: InputDecoration(hintText: hint, helperText: help, helperMaxLines: 4),
            onSubmitted: lines == 1 ? (v) => Navigator.pop(ctx, v) : null,
          ),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: Text(tr('Abbrechen'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, ctrl.text), child: Text(tr('Speichern'))),
        ],
      ),
    );
    ctrl.dispose();
    return answer;
  }

  /// Price-per-hour target: loads prices (cache: 1 day) and gives every game
  /// its own target. Free games and games without a price are left out
  /// (combo mode: they use the fixed target playtime instead).
  Future<void> _refreshPriceTargets({bool force = false}) async {
    final cfg = _userConfig;
    final gen = ++_targetGen; // v4.1.3: an answer for a target that was changed meanwhile is dropped
    if (_usingRealSteam && PriceTarget.isBeatMode(cfg)) {
      final result = await _loadBeatTimes(force: force);
      if (result == null || gen != _targetGen) return;
      PriceTarget.setTargets(result.targets);
      if (_priceStatus.isNotEmpty) setState(() => _priceStatus = '');
      _applyGameTargets(cfg);
      _addLog('⏱ $_beatStatus');
      return;
    }
    if (_usingRealSteam && cfg.beatOptions['beat_column'] == true) {
      unawaited(_loadBeatTimes(force: force && !PriceTarget.usesPrices(cfg.targetMode))); // only for the column
    } else {
      _beatGen++;
      BeatTimes.setShown(const {});
    }
    if (!_usingRealSteam || !PriceTarget.usesPrices(cfg.targetMode)) {
      PriceTarget.clear();
      if (mounted && _priceStatus.isNotEmpty) setState(() => _priceStatus = '');
      _applyGameTargets(cfg);
      return;
    }
    final paid = [for (final g in _games) if (!g.isFree && !g.isFamily) g.appid];
    if (mounted) setState(() => _priceStatus = tr('Lade Preise für {0} Spiele…', [paid.length]));
    final dir = _priceDataDir;
    final own = await PriceTarget.loadOwn(dir);
    final store = await PriceTarget.refreshPrices(paid, dir,
        source: cfg.priceSource,
        country: cfg.priceCountry,
        itadKey: cfg.itadKey,
        log: (m) => DebugLogger.instance.info('price', m),
        maxAge: force ? 0 : PriceTarget.cacheMaxAge);
    if (gen != _targetGen) return;
    final targets = PriceTarget.computeTargets(paid, store, own, cfg.priceSource, cfg.priceGoal, cfg.priceMaxHours);
    for (final g in _games) {
      if (g.isFree || g.isFamily) targets[g.appid] = null;
    }
    PriceTarget.setTargets(targets);
    if (!mounted) return;
    final priced = targets.values.where((v) => v != null && v > 0).length;
    var msg = tr('Preis pro Stunde: {0} von {1} Spielen haben einen Preis und ein Ziel ({2} eigene Preise).',
        [priced, targets.length, own.length]);
    if (cfg.priceSource == PriceTarget.sourceLowest && cfg.itadKey.trim().isEmpty) {
      msg += ' ${tr('Kein IsThereAnyDeal-Schlüssel: statt des Tiefstpreises gilt der Normalpreis.')}';
    }
    setState(() => _priceStatus = msg);
    _applyGameTargets(cfg);
    _addLog('💶 $msg');
  }

  /// Writes each game's target into its row and moves games that reached it to "done".
  void _applyGameTargets(AppConfig cfg) {
    if (!mounted) return;
    cfg = _pl.run(cfg);
    setState(() {
      for (final g in _games) {
        g.targetMinutes = PriceTarget.targetMinutesFor(g.appid, cfg);
        if (g.state == GameRunState.queued &&
            !PriceTarget.lacksPrice(g.appid, cfg) &&
            RunControl.isPlaytimeDone(_doneIds, g.appid, g.playtimeMinutes, cfg)) {
          g.state = GameRunState.done;
        } else if (g.state == GameRunState.done &&
            (PriceTarget.perGame(cfg) || cfg.skipAboveHours > 0) &&
            !PriceTarget.lacksPrice(g.appid, cfg) &&
            !RunControl.isPlaytimeDone(_doneIds, g.appid, g.playtimeMinutes, cfg)) {
          g.state = GameRunState.queued;
        }
      }
      _plSettle();
    });
    if (_pl.paidOnly) unawaited(_plLoadPrices());
  }

  // -- Playlists and paid games only (v4.5.1, playlists.dart) ---------------------
  void _plSettle({bool refresh = false}) => _pl.settle(_games, _userConfig, _doneIds, _plFinished, refresh: refresh);

  /// Which games cost money. The store is asked once a day at most.
  Future<void> _plLoadPrices() async {
    final gen = ++_plPriceGen;
    final Set<int> ids;
    if (!_usingRealSteam) {
      ids = {for (final g in _games) if (!g.isFree && !g.isFamily) g.appid};
    } else {
      final cfg = _userConfig, dir = _priceDataDir;
      final own = await PriceTarget.loadOwn(dir);
      final asked = [for (final g in _games) if (!g.isFree && !g.isFamily) g.appid];
      var store = <int, StorePrice>{};
      try {
        store = await PriceTarget.refreshPrices(asked, dir,
            source: cfg.priceSource,
            country: cfg.priceCountry,
            itadKey: cfg.itadKey,
            log: (m) => DebugLogger.instance.info('price', m));
      } catch (e) {
        _addLog(tr('⚠ Preise nicht geladen: {0}', [e]));
      }
      if (gen != _plPriceGen || !mounted || _disposed) return;
      ids = {
        for (final g in _games)
          if (isPaidGame(
              free: g.isFree,
              family: g.isFamily,
              extra: g.isExtra,
              store: store[g.appid],
              own: own[g.appid] ?? 0,
              unsold: _pl.paid['unsold'] == true))
            g.appid
      };
    }
    final before = PlaylistState.paidIds;
    if (before != null && before.length == ids.length && before.containsAll(ids)) return;
    PlaylistState.paidIds = ids;
    if (_pl.paidOnly) await _plFollow(announce: before == null);
  }

  /// The run follows what is chosen now: games that no longer belong to it stop, the others start.
  Future<void> _plFollow({bool announce = true}) async {
    if (!mounted || _disposed) return;
    final now = _runConfig;
    setState(() {
      for (final g in _games) {
        g.targetMinutes = PriceTarget.targetMinutesFor(g.appid, now);
      }
      _plSettle(refresh: true);
    });
    _totalEtaCache = null;
    if (!_playtimeRunning || _pl.waitsForPrices) return;
    final cfg = _runConfig;
    for (final id in _workerMgr.runningAppIdsForOwner('idle').toList()) {
      if (_byHand.contains(id)) continue;
      final g = _games.where((x) => x.appid == id).firstOrNull;
      final old = _ptRunSeconds[id], start = _ptStartMinutes[id];
      if (g == null || old == null || start == null) continue;
      if (g.ptHold.isNotEmpty ||
          LiveTarget.needsRestart(
              oldSeconds: old,
              newSeconds: EtaEngine.runSecondsFor(start, cfg, appid: id),
              noTarget: PriceTarget.lacksPrice(id, cfg))) {
        await _workerMgr.stopGame(id);
      }
    }
    if (!_canRunNativeSteamworks && mounted) {
      setState(() {
        for (final g in _games) {
          if (g.state == GameRunState.running && g.ptHold.isNotEmpty) g.state = GameRunState.queued;
        }
      });
    }
    await _stopSurplus();
    if (announce) _plAnnounce();
    unawaited(_pumpPlaytimeSlots());
  }

  /// One line for the log: which list runs, how many games and how long.
  void _plAnnounce() {
    if (_pl.waitsForPrices) return;
    final n = _games.where((g) => g.isOpen).length;
    final text = _pl.options == null
        ? playlistT('pl_back')
        : n == 0
            ? playlistT('pl_nothing', {'name': _pl.label})
            : _pl.startText(n, _ptSlotsMax);
    _addLog('♫ $text', tag: 'sched');
    _showToast(text);
  }

  Future<void> _plChange(PlaylistState next) async {
    final before = _pl;
    setState(() => _pl = next);
    if (_usingRealSteam) await ConfigStore.savePatch(next.toPatch());
    if (!mounted || _disposed) return;
    if (before.active != next.active) _plFinished.clear();
    if (before.paid['unsold'] != next.paid['unsold']) PlaylistState.paidIds = null;
    await _plFollow(announce: before.active != next.active);
    if (next.paidOnly && PlaylistState.paidIds == null) unawaited(_plLoadPrices());
  }

  Future<void> _plStart(String id) async {
    if (id != _pl.active) await _plChange(_pl.choose(id));
    if (!_playtimeRunning) await _togglePlaytimeBatch();
  }

  Future<void> _openPlaylists() => showDialog<void>(
        context: context,
        builder: (_) => PlaylistsDialog(
          palette: AppPalette.of(widget.preset),
          first: _pl.active,
          host: PlaylistsHost(
            state: () => _pl,
            games: () => _games,
            excluded: () => _userConfig.excluded,
            running: () => _playtimeRunning,
            change: _plChange,
            start: _plStart,
            stop: () async {
              if (_playtimeRunning) await _togglePlaytimeBatch();
            },
          ),
        ),
      );

  /// Second step of the right-click menu: the lists, ticked where the game is already in.
  Future<void> _plMenu(Offset pos, PreviewGame g) async {
    final choice = await _showCtxMenu(pos, [
      for (final p in _pl.lists)
        _ctxItem(p.id, p.games.contains(g.appid) ? Icons.check_box_outlined : Icons.check_box_outline_blank,
            '${p.name} (${p.games.length})'),
      _ctxItem('@new', Icons.playlist_add_rounded, playlistT('pl_menu_new')),
    ]);
    if (!mounted || choice == null) return;
    if (choice == '@new') {
      final name = await askPlaylistName(context, AppPalette.of(widget.preset), playlistT('pl_new_name'));
      if (name.isNotEmpty) await _plChange(_pl.put(_pl.create(name, games: [g.appid])));
      return;
    }
    final list = _pl.find(choice);
    if (list == null) return;
    if (list.games.contains(g.appid)) {
      await _plChange(_pl.put(list.change(games: [for (final a in list.games) if (a != g.appid) a])));
      return;
    }
    final (next, left) = list.add([g.appid]);
    await _plChange(_pl.put(next));
    _showToast(playlistT(left > 0 ? 'pl_full' : 'pl_added', {'name': list.name, 'n': 1}));
  }

  Widget _playlistBox(AppPalette p) => Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text('${playlistT('pl_what')} ', style: TextStyle(color: p.muted, fontSize: 12)),
          Container(
            height: 36,
            constraints: const BoxConstraints(maxWidth: 230),
            padding: const EdgeInsets.symmetric(horizontal: 10),
            decoration: BoxDecoration(
                color: p.card, borderRadius: BorderRadius.circular(9), border: Border.all(color: p.cardBorder)),
            child: DropdownButtonHideUnderline(
              child: DropdownButton<String>(
                key: const ValueKey('playlist_choice'),
                value: _pl.active,
                isExpanded: true,
                dropdownColor: p.surface,
                style: TextStyle(color: p.text, fontSize: 12),
                items: [
                  for (final e in _pl.choices.entries)
                    DropdownMenuItem(value: e.key, child: Text(e.value, overflow: TextOverflow.ellipsis)),
                ],
                onChanged: (v) => v == null ? null : unawaited(_plChange(_pl.choose(v))),
              ),
            ),
          ),
          IconButton(
            key: const ValueKey('playlist_edit'),
            tooltip: playlistT('pl_manage'),
            onPressed: () => unawaited(_openPlaylists()),
            icon: Icon(Icons.queue_music_rounded, size: 20, color: p.accent),
          ),
        ],
      );

  Future<void> _savePriceSettings({bool force = false}) async {
    final before = LiveTarget.ofConfig(_userConfig);
    final patch = _pricePatch();
    final live = await _confirmLiveTarget(before, LiveTarget.ofPatch(patch, _userConfig));
    if (live == false) {
      _resetTargetControls(_userConfig);
      return;
    }
    await ConfigStore.savePatch(patch);
    final fresh = await ConfigStore.loadReadOnly();
    if (!mounted) return;
    setState(() => _userConfig = fresh.config);
    await _refreshPriceTargets(force: force);
    if (live == true) await _restartChangedRuns();
  }

  /// Asks before a running Playtime run gets a new target. `null` = nothing to
  /// ask (no run or no change), `true` = apply live, `false` = keep the old one.
  Future<bool?> _confirmLiveTarget(Map<String, Object?> before, Map<String, Object?> after) async {
    if (!_playtimeRunning || LiveTarget.same(before, after) || !mounted) return null;
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(tr('Ziel während des Laufs ändern?')),
        content: Text(tr(
            'Du hast das Ziel geändert, während Playtime läuft.\n\nVorher: {0}\nNeu: {1}\n\nLaufende Spiele, deren Restzeit sich ändert, stoppen kurz und starten sofort mit der neuen Restzeit neu (die schon gelaufene Zeit zählt). Spiele, die das neue Ziel schon erreicht haben, sind fertig.\n\nNeues Ziel jetzt übernehmen?',
            [LiveTarget.summary(before), LiveTarget.summary(after)])),
        actions: [
          TextButton(
              key: const ValueKey('retarget_keep'),
              onPressed: () => Navigator.pop(ctx, false),
              child: Text(tr('Altes Ziel behalten'))),
          FilledButton(
              key: const ValueKey('retarget_apply'),
              onPressed: () => Navigator.pop(ctx, true),
              child: Text(tr('Neues Ziel übernehmen'))),
        ],
      ),
    );
    if (ok != true) {
      final msg = tr('Zieländerung verworfen – der Lauf behält das alte Ziel.');
      _addLog('🎯 $msg');
      _showToast(msg);
      return false;
    }
    return true;
  }

  /// Puts the saved target back into the form after "keep the old target".
  void _resetTargetControls(AppConfig c) {
    if (!mounted) return;
    setState(() {
      _targetHoursCtrl.text = c.skipAboveHours.toStringAsFixed(1);
      _maxHoursCtrl.text = c.hoursPerGame.toStringAsFixed(1);
      _ptTargetMode = PriceTarget.normalizeMode(c.targetMode);
      _ptPriceSource = PriceTarget.normalizeSource(c.priceSource);
      _priceGoalCtrl.text = c.priceGoal.toStringAsFixed(2);
      _priceMaxCtrl.text = c.priceMaxHours.toStringAsFixed(0);
      _priceCountryCtrl.text = c.priceCountry;
      _beatOpts = Map.of(c.beatOptions);
      _protonOpts = c.protonOptions;
      _beatFormGen++;
    });
  }

  /// After a confirmed live target change: running games whose run time changes
  /// stop (their time is credited, they go back to the queue) and the playtime
  /// loop starts them again with the new time left – or marks them done.
  Future<void> _restartChangedRuns() async {
    var restarted = 0;
    for (final g in _games) {
      if (g.state != GameRunState.running) continue;
      final old = _ptRunSeconds[g.appid];
      final start = _ptStartMinutes[g.appid];
      if (old == null || start == null) continue;
      final now = EtaEngine.runSecondsFor(start, _runConfig, appid: g.appid);
      if (LiveTarget.needsRestart(
          oldSeconds: old, newSeconds: now, noTarget: PriceTarget.lacksPrice(g.appid, _runConfig))) {
        await _workerMgr.stopGame(g.appid);
        restarted++;
      }
    }
    final msg = tr('Ziel live geändert: {0} laufende(s) Spiel(e) starten mit neuer Restzeit neu.', [restarted]);
    _addLog('🎯 $msg');
    _showToast(msg);
    if (_playtimeRunning) unawaited(_pumpPlaytimeSlots());
  }

  /// Steam's own minutes; the numbers of the local client count as well, as in the library.
  Future<TripAnswer> _tripwireAsk() async {
    final key = _userConfig.apiKey.trim(), dir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    var sid = _userConfig.steamId.trim();
    if (sid.isEmpty && dir != null) sid = await SteamVdfReader.detectSteamId64(dir) ?? '';
    if (key.isEmpty || sid.isEmpty) throw const TripNoKey();
    final minutes = await fetchTripMinutes(key, sid);
    if (dir != null) {
      (await SteamVdfReader.readLocalPlaytimes(dir, sid)).forEach((id, m) {
        final web = minutes[id];
        if (web != null && m > web) minutes[id] = m;
      });
    }
    return (sid, minutes);
  }

  /// Stops these games; their time is credited and the playtime loop starts them again.
  Future<int> _tripwireRestart(List<int> ids) async {
    if (!_playtimeRunning || _holds('playtime')) return 0;
    for (final id in ids) {
      await _workerMgr.stopGame(id);
    }
    unawaited(_pumpPlaytimeSlots());
    return ids.length;
  }

  Future<void> _askOwnPrice(PreviewGame g) async {
    final dir = _priceDataDir;
    final own = await PriceTarget.loadOwn(dir);
    final ctrl = TextEditingController(text: own[g.appid]?.toStringAsFixed(2) ?? '');
    if (!mounted) return;
    final answer = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(tr('Eigener Preis')),
        content: TextField(
          key: const ValueKey('own_price_field'),
          controller: ctrl,
          autofocus: true,
          decoration: InputDecoration(
              helperText: tr('Was hast du für {0} bezahlt? (z. B. 1,79 – leer lassen zum Entfernen)', [g.name])),
          onSubmitted: (v) => Navigator.pop(ctx, v),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: Text(tr('Abbrechen'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, ctrl.text), child: Text(tr('Speichern'))),
        ],
      ),
    );
    ctrl.dispose();
    if (answer == null) return;
    final price = PriceTarget.parsePrice(answer);
    if (price == null) {
      own.remove(g.appid);
    } else {
      own[g.appid] = price;
    }
    await PriceTarget.saveOwn(dir, own);
    _addLog(tr('Eigener Preis für {0}: {1}', [g.name, price?.toStringAsFixed(2) ?? '–']));
    await _refreshPriceTargets();
  }

  Future<void> _importOwnPrices() async {
    final ctrl = TextEditingController();
    final text = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(tr('Eigene Preise importieren (CSV)…')),
        content: SizedBox(
          width: 520,
          child: TextField(
            key: const ValueKey('price_csv_field'),
            controller: ctrl,
            maxLines: 12,
            decoration: InputDecoration(
              hintText: 'AppID;Preis\n2835570;1,79\nThe Village;0,49',
              helperText: tr('CSV-Inhalt hier einfügen. Format pro Zeile: AppID;Preis oder Name;Preis'),
            ),
          ),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: Text(tr('Abbrechen'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, ctrl.text), child: Text(tr('Importieren'))),
        ],
      ),
    );
    ctrl.dispose();
    if (text == null || text.trim().isEmpty) return;
    final (found, bad) = PriceTarget.parseCsv(text, {for (final g in _games) g.name: g.appid});
    final dir = _priceDataDir;
    final own = await PriceTarget.loadOwn(dir)..addAll(found);
    await PriceTarget.saveOwn(dir, own);
    final msg = tr('{0} eigene Preise importiert, {1} Zeilen nicht verstanden.', [found.length, bad.length]);
    _addLog('💶 $msg');
    _showToast(msg);
    await _refreshPriceTargets();
  }

  Widget _priceTargetBox(AppPalette p) {
    final style = TextStyle(color: p.text, fontSize: 12.5);
    final modeLabels = {
      PriceTarget.modeHours: tr('Feste Ziel-Spielzeit (oben)'),
      PriceTarget.modePrice: tr('Bis Preis pro Stunde erreicht'),
      PriceTarget.modeCombo: tr('Kombiniert: Kaufspiele nach Preis, Rest nach Spielzeit'),
      PriceTarget.modeBeat: beatT('target_mode_beat'),
    };
    final sourceLabels = {
      PriceTarget.sourceRegular: tr('Steam-Normalpreis (ohne Rabatt)'),
      PriceTarget.sourceCurrent: tr('Aktueller Steam-Preis (mit Sale)'),
      PriceTarget.sourceLowest: tr('Steam-Tiefstpreis aller Zeiten (IsThereAnyDeal)'),
      PriceTarget.sourceOwn: tr('Nur meine eigenen Preise'),
    };
    Widget field(Key key, TextEditingController c, String label, {double width = 130, bool secret = false}) =>
        SizedBox(
          width: width,
          child: TextField(
            key: key,
            controller: c,
            obscureText: secret,
            style: style,
            decoration: InputDecoration(labelText: label, isDense: true),
            onSubmitted: (_) => _savePriceSettings(),
          ),
        );
    return Container(
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(border: Border.all(color: p.muted.withValues(alpha: 0.3)), borderRadius: BorderRadius.circular(8)),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(tr('Ziel pro Spiel: Preis pro Stunde'), style: TextStyle(color: p.text, fontWeight: FontWeight.w600)),
          const SizedBox(height: 6),
          Wrap(
            spacing: 12,
            runSpacing: 8,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              // Narrower settings columns (v3.4.9): the longest label must not push the card wider.
              SizedBox(
                width: 300,
                child: DropdownButton<String>(
                  isExpanded: true,
                  key: const ValueKey('price_target_mode'),
                  value: _ptTargetMode,
                  style: style,
                  dropdownColor: p.card,
                  items: [for (final e in modeLabels.entries) DropdownMenuItem(value: e.key, child: Text(e.value, overflow: TextOverflow.ellipsis))],
                  onChanged: (v) {
                    if (v == null) return;
                    setState(() => _ptTargetMode = v);
                    _savePriceSettings();
                  },
                ),
              ),
              // Narrower settings columns (v3.4.9): the longest label must not push the card wider.
              SizedBox(
                width: 300,
                child: DropdownButton<String>(
                  isExpanded: true,
                  key: const ValueKey('price_source'),
                  value: _ptPriceSource,
                  style: style,
                  dropdownColor: p.card,
                  items: [for (final e in sourceLabels.entries) DropdownMenuItem(value: e.key, child: Text(e.value, overflow: TextOverflow.ellipsis))],
                  onChanged: (v) {
                    if (v == null) return;
                    setState(() => _ptPriceSource = v);
                    _savePriceSettings();
                  },
                ),
              ),
              field(const ValueKey('price_goal'), _priceGoalCtrl, tr('Ziel (€ pro Stunde)')),
              field(const ValueKey('price_max_hours'), _priceMaxCtrl, tr('Obergrenze (Stunden, 0 = keine)'), width: 190),
              field(const ValueKey('price_country'), _priceCountryCtrl, tr('Store-Land'), width: 80),
              field(const ValueKey('itad_key'), _itadKeyCtrl, tr('IsThereAnyDeal-Schlüssel'), width: 260, secret: true),
            ],
          ),
          const SizedBox(height: 6),
          Text(
            tr('0,00 = läuft, bis der Preis pro Stunde gerundet 0,00 € zeigt (unter 0,005 €). Beispiel: 0,49 € → 98 Std., 1,79 € → 358 Std. Ein selbst eingetragener Preis (Rechtsklick aufs Spiel oder CSV-Import) gewinnt immer. Gratisspiele und Spiele ohne Preis bleiben außen vor. Den kostenlosen IsThereAnyDeal-Schlüssel gibt es auf isthereanydeal.com (Apps → App registrieren).'),
            style: TextStyle(color: p.muted, fontSize: 11.5),
          ),
          const SizedBox(height: 6),
          Wrap(spacing: 8, runSpacing: 6, children: [
            OutlinedButton(
              key: const ValueKey('price_save'),
              onPressed: () => _savePriceSettings(),
              child: Text(tr('Übernehmen')),
            ),
            OutlinedButton(
              key: const ValueKey('price_import'),
              onPressed: _usingRealSteam ? _importOwnPrices : null,
              child: Text(tr('Eigene Preise importieren (CSV)…')),
            ),
            OutlinedButton(
              key: const ValueKey('price_reload'),
              onPressed: _usingRealSteam ? () => _savePriceSettings(force: true) : null,
              child: Text(tr('Preise jetzt neu laden')),
            ),
            OutlinedButton(
              onPressed: () => _openSteamUrl('https://isthereanydeal.com/apps/my/'),
              child: Text(tr('Schlüssel holen…')),
            ),
          ]),
          if (_priceStatus.isNotEmpty) ...[
            const SizedBox(height: 4),
            Text(_priceStatus, style: TextStyle(color: p.muted, fontSize: 11.5)),
          ],
        ],
      ),
    );
  }

  /// Refund protection (#9): recently bought games (first seen < N days ago,
  /// under N hours played) are not idled automatically, so Steam's refund
  /// window (14 days / 2 hours) stays open. Manual start still works.
  Future<void> _updateRefundGuard({bool announce = false}) async {
    if (!_usingRealSteam) return;
    final dir = _userConfig.dataDirPath.isNotEmpty ? _userConfig.dataDirPath : ConfigStore.activeDataDir();
    final held = await RefundGuard.refresh(dir, _games,
        enabled: _refundGuard, days: _refundGuardDays, hours: _refundGuardHours);
    if (!mounted) return;
    _familyRules(announce: announce);
    if (announce && held.isNotEmpty) {
      _addLog(tr('🛡 Refund-Schutz: {0} frisch gekaufte Spiele werden noch nicht automatisch gestartet.',
          [held.length]));
    }
  }

  // -- Steam family (v4.1.2, family.dart) ----------------------------------------
  /// Decides which borrowed games stay out of the runs; running ones leave them, too.
  void _familyRules({bool announce = false}) {
    if (!_usingRealSteam || !mounted) return;
    setState(() {
      Family.updateHeld(_games, _familyOpts);
      _plSettle();
    });
    var left = 0;
    for (final (owner, held) in [
      ('idle', (PreviewGame g) => g.ptHold),
      ('achievements', (PreviewGame g) => g.achHold),
    ]) {
      final ids = _workerMgr.runningAppIdsForOwner(owner).toSet();
      for (final g in _games) {
        if (!ids.contains(g.appid) || held(g).isEmpty || held(g) == kPlaylistHold || _byHand.contains(g.appid)) continue;
        if (g.isFamily || held(g) != Licence.noLicence) left++;
        unawaited(_workerMgr.stopGame(g.appid));
      }
    }
    if (left > 0) _addLog(famT('fam_log_left', {'count': left}), tag: 'sched');
    if (!announce) return;
    for (final line in [Family.statusLine(_games), Licence.statusLine(_games)]) {
      if (line.isNotEmpty) _addLog(line, tag: 'lib');
    }
  }

  /// The rules count at once; what decides which games are listed needs the library again.
  Future<void> _familyChanged(Map<String, Object> next, {bool ask = false}) async {
    final reload = ask || kFamilyReload.any((k) => next[k] != _familyOpts[k]);
    setState(() => _familyOpts = next);
    if (!_usingRealSteam) return;
    await ConfigStore.savePatch(next);
    if (!mounted || _disposed) return;
    if (reload) {
      if (ask) Family.force = true;
      await _refreshLibraryLive(reason: famT('coll_kind_family'));
    }
    _familyRules();
    if (_playtimeRunning) unawaited(_pumpPlaytimeSlots());
  }

  // -- games without a licence (v4.1.8, licence.dart) ----------------------------
  /// Started by hand: Steam is asked again, whatever it said before.
  void _licenceRetry(Iterable<PreviewGame> games) {
    if (!_usingRealSteam) return;
    final again = games.where((g) => Licence.held(g).isNotEmpty).toList();
    if (again.isEmpty) return;
    Licence.retry(again);
    _achFailedIds.removeAll(again.map((g) => g.appid));
    setState(() {
      Family.updateHeld(_games, _familyOpts);
      _plSettle();
    });
  }

  /// Steam turned this game away although it runs and is online; false = an ordinary error.
  bool _licenceRefused(int appid) {
    final g = _games.where((g) => g.appid == appid).firstOrNull;
    if (g == null || !Licence.noteRefused(g)) return false;
    setState(() {
      if (g.state == GameRunState.running) g.state = GameRunState.queued;
    });
    _addLog('${g.name}: ${Licence.tip(g)}', tag: 'lib');
    return true;
  }

  Future<void> _licenceChanged() async {
    final next = normalizeLicence({..._licenceOpts, 'licence_retry_days': _licenceDaysCtrl.text});
    setState(() => _licenceOpts = next);
    _licenceDaysCtrl.text = '${next['licence_retry_days']}';
    Licence.configure(next);
    await ConfigStore.savePatch(next);
    if (mounted) _familyRules();
  }

  Widget _licenceRow(AppPalette p) {
    final on = _licenceOpts['licence_check'] == true;
    final small = TextStyle(color: p.muted, fontSize: 12);
    return Wrap(
      spacing: 10,
      runSpacing: 8,
      crossAxisAlignment: WrapCrossAlignment.center,
      children: [
        Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Switch(
              key: const ValueKey('licence_check_switch'),
              value: on,
              onChanged: (v) {
                _licenceOpts = {..._licenceOpts, 'licence_check': v};
                unawaited(_licenceChanged());
              },
            ),
            Flexible(child: Text(licT('licence_check'), style: small)),
          ],
        ),
        Text(licT('licence_retry_days'), style: small),
        SizedBox(
          width: 64,
          child: TextField(
            key: const ValueKey('licence_days'),
            controller: _licenceDaysCtrl,
            enabled: on,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: const InputDecoration(isDense: true),
            onSubmitted: (_) => _licenceChanged(),
            onEditingComplete: _licenceChanged,
          ),
        ),
        Text(licT('licence_check_hint'), style: TextStyle(color: p.muted, fontSize: 11.5)),
      ],
    );
  }

  Widget _refundRow(AppPalette p) {
    Future<void> save() async {
      final d = (int.tryParse(_refundDaysCtrl.text.trim()) ?? 14).clamp(1, 60);
      final h = (double.tryParse(_refundHoursCtrl.text.trim().replaceAll(',', '.')) ?? 2.0).clamp(0.5, 24.0);
      setState(() {
        _refundGuardDays = d;
        _refundGuardHours = h;
      });
      await ConfigStore.savePatch({
        'refund_guard': _refundGuard,
        'refund_guard_days': d,
        'refund_guard_hours': h,
      });
      await _updateRefundGuard();
    }

    Widget numField(Key key, TextEditingController c) => SizedBox(
          width: 64,
          child: TextField(
            key: key,
            controller: c,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: const InputDecoration(isDense: true),
            onSubmitted: (_) => save(),
            onEditingComplete: save,
          ),
        );

    return Wrap(
      spacing: 10,
      runSpacing: 8,
      crossAxisAlignment: WrapCrossAlignment.center,
      children: [
        Text(tr('🛡 Refund-Schutz:'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
        Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Switch(
              key: const ValueKey('refund_guard_switch'),
              value: _refundGuard,
              onChanged: (v) {
                setState(() => _refundGuard = v);
                unawaited(save());
              },
            ),
            Flexible(child: Text(tr('Neu gekaufte Spiele nicht automatisch idlen'), style: TextStyle(color: p.muted, fontSize: 12))),
          ],
        ),
        Text(tr('Tage:'), style: TextStyle(color: p.muted, fontSize: 12)),
        numField(const ValueKey('refund_days'), _refundDaysCtrl),
        Text(tr('Stunden:'), style: TextStyle(color: p.muted, fontSize: 12)),
        numField(const ValueKey('refund_hours'), _refundHoursCtrl),
        Text(
          tr('Steam erstattet Spiele bis 14 Tage nach Kauf und unter 2 Stunden Spielzeit. Gezählt wird ab dem Tag, an dem die App das Spiel zum ersten Mal sieht. Manuell starten geht weiterhin. Zurzeit zurückgehalten: {0}',
              [RefundGuard.heldCount]),
          style: TextStyle(color: p.muted, fontSize: 11.5),
        ),
      ],
    );
  }

  // -- Autostart and resume after a restart (L) ------------------------------

  /// Started by Windows at sign-in: minimize, wait for Steam (+ grace time), resume.
  Future<void> _autostartBegin() async {
    _autostartOn = await Autostart.isEnabled();
    if (mounted) setState(() {});
    if (!Autostart.startedByAutostart) return;
    AppConfig cfg;
    try {
      cfg = (await ConfigStore.loadReadOnly()).config;
    } catch (_) {
      return;
    }
    if (cfg.autostartMinimized) {
      Future.delayed(const Duration(milliseconds: 800), () async {
        if (DesktopShell.supported) {
          await _desktop.minimizeOrTray();
        } else {
          Autostart.minimizeWindow();
        }
      });
    }
    final modes = cfg.autostartResume ? await Autostart.resumeModes(_dataDir) : <String>[];
    if (modes.isEmpty) return;
    DebugLogger.instance.info('autostart', 'started at sign-in, waiting for Steam to resume $modes');
    _showToast(tr('Automatisch gestartet – warte auf Steam (dann {0} s), um weiter zu idlen …', [cfg.autostartDelay]));
    final started = DateTime.now();
    final marks = Map.of(_stopMarks); // "Stop everything" while waiting calls it off
    bool wanted(String mode) => modes.contains(mode) && !_stoppedSince(marks, mode);
    DateTime? steamSeen;
    while (mounted && !_disposed) {
      if (!modes.any(wanted)) return;
      final now = DateTime.now();
      if (steamSeen == null && await Savegames.steamRunning()) steamSeen = now;
      final step = Autostart.resumeReady(now, started, steamSeen, cfg.autostartDelay);
      if (step == 'give_up') {
        _showToast(tr('Automatisch gestartet, aber Steam lief nach 15 Minuten noch nicht – nichts fortgesetzt.'));
        return;
      }
      if (step == 'go') break;
      await Future.delayed(const Duration(seconds: 5));
    }
    if (!mounted || _disposed) return;
    if (_games.isEmpty) await _loadRealSteamLibrary(silentIfEmpty: true);
    if (!mounted || !modes.any(wanted)) return;
    final names = modes.where(wanted).map((m) => m == 'playtime' ? tr('Spielzeit') : tr('Achievements')).join(', ');
    _showToast(tr('Weiter nach dem Neustart: {0}', [names]));
    DebugLogger.instance.info('autostart', 'resuming $modes');
    if (wanted('playtime') && !_playtimeRunning) await _togglePlaytimeBatch();
    if (wanted('achievements') && !_achRunning) await _toggleAchBatch(confirmed: true);
  }

  Widget _autostartRow(AppPalette p) {
    final small = TextStyle(color: p.muted, fontSize: 12);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Wrap(
          spacing: 10,
          runSpacing: 6,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            Text(tr('🚀 Autostart:'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
            Row(mainAxisSize: MainAxisSize.min, children: [
              Switch(
                key: const ValueKey('autostart_switch'),
                value: _autostartOn,
                onChanged: (v) async {
                  final err = await Autostart.setEnabled(v);
                  if (!mounted) return;
                  if (err != null) {
                    _showToast(tr('Autostart konnte nicht geändert werden: {0}', [err]));
                    return;
                  }
                  setState(() => _autostartOn = v);
                  DebugLogger.instance.info('autostart', v ? 'sign-in entry: ${Autostart.windowsCommandLine(Autostart.command())}' : 'sign-in entry removed');
                  _showToast(v ? tr('Autostart eingeschaltet: Die App startet bei deiner Anmeldung.') : tr('Autostart ausgeschaltet.'));
                },
              ),
              Text(tr('Mit dem PC starten (bei der Anmeldung)'), style: small),
            ]),
            Row(mainAxisSize: MainAxisSize.min, children: [
              Checkbox(
                key: const ValueKey('autostart_resume'),
                value: _autostartResume,
                onChanged: (v) {
                  setState(() => _autostartResume = v ?? true);
                  unawaited(ConfigStore.savePatch({'autostart_resume': _autostartResume}));
                },
              ),
              Text(tr('danach weiter idlen'), style: small),
            ]),
            Row(mainAxisSize: MainAxisSize.min, children: [
              Checkbox(
                key: const ValueKey('autostart_minimized'),
                value: _autostartMinimized,
                onChanged: (v) {
                  setState(() => _autostartMinimized = v ?? true);
                  unawaited(ConfigStore.savePatch({'autostart_minimized': _autostartMinimized}));
                },
              ),
              Text(tr('minimiert'), style: small),
            ]),
            DropdownButton<int>(
              key: const ValueKey('autostart_delay'),
              value: const [0, 30, 60, 120, 300, 600].contains(_autostartDelay) ? _autostartDelay : 60,
              items: [
                for (final s in const [0, 30, 60, 120, 300, 600])
                  DropdownMenuItem(value: s, child: Text(tr('{0} s warten nach Steam-Start', [s]), style: small)),
              ],
              onChanged: (v) {
                if (v == null) return;
                setState(() => _autostartDelay = v);
                unawaited(ConfigStore.savePatch({'autostart_delay': v}));
              },
            ),
          ],
        ),
        Text(
          tr('Wie ein Weckruf im Hotel: Das System startet diese App, wenn du dich anmeldest. Mit „weiter idlen“ wartet sie, bis Steam läuft (plus die Wartezeit für die Steam-Anmeldung), und startet Spielzeit und/oder Achievements neu, wenn sie vor dem Neustart liefen. Der Stopp-Knopf löscht das, Fenster schließen nicht. Nur für dein Benutzerkonto, keine Administratorrechte nötig.'),
          style: TextStyle(color: p.muted, fontSize: 11.5),
        ),
        const SizedBox(height: 10),
        _closeRow(p),
      ],
    );
  }

  /// Settings row: what a Setup may do, "check now", the change log. The rest is in UpdateOptionsBox.
  Widget _updateRow(AppPalette p) {
    return Wrap(
      spacing: 10,
      runSpacing: 8,
      crossAxisAlignment: WrapCrossAlignment.center,
      children: [
        Text(tr('⬆ Updates:'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
        Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Switch(
              key: const ValueKey('setup_live_update_switch'),
              value: _setupLiveUpdate,
              onChanged: (v) {
                setState(() => _setupLiveUpdate = v);
                unawaited(ConfigStore.savePatch({'setup_live_update': v}));
              },
            ),
            Flexible(
              child: Tooltip(
                message: tr('Aus: Das Setup fragt und beendet das Programm zuerst, wie bisher. Die Spiele stoppen dann.'),
                child: Text(
                    tr('Ein selbst gestartetes Setup darf das Programm im laufenden Betrieb aktualisieren: Spiele laufen weiter, das Programm startet von selbst neu'),
                    style: TextStyle(color: p.muted, fontSize: 12)),
              ),
            ),
          ],
        ),
        if (_setupLiveUpdate)
          Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              Flexible(
                child: Text(tr('Höchstens so lange auf das Setup warten (Minuten)'), style: TextStyle(color: p.muted, fontSize: 12)),
              ),
              const SizedBox(width: 8),
              DropdownButton<int>(
                key: const ValueKey('setup_live_wait'),
                value: _setupLiveWait,
                items: [
                  for (final m in {1, 2, 5, 10, 15, 20, 30, 45, 60, _setupLiveWait}.toList()..sort())
                    DropdownMenuItem(value: m, child: Text('$m', style: const TextStyle(fontSize: 12))),
                ],
                onChanged: (v) {
                  if (v == null) return;
                  setState(() => _setupLiveWait = v);
                  unawaited(ConfigStore.savePatch({'setup_live_wait_minutes': v}));
                },
              ),
            ],
          ),
        OutlinedButton.icon(
          key: const ValueKey('check_updates_now'),
          onPressed: _updateChecking ? null : () => _checkForUpdates(manual: true),
          icon: const Icon(Icons.system_update_alt_rounded, size: 16),
          label: Text(tr('Jetzt nach Updates suchen')),
        ),
        OutlinedButton.icon(
          key: const ValueKey('open_changelog'),
          onPressed: () => _showUpdateDialog(_updateSeen.offer),
          icon: const Icon(Icons.history_rounded, size: 16),
          label: Text(updateT('upd_log_btn')),
        ),
        Text(tr('Installiert: v{0} ({1})', [kAppVersion, AppUpdater.edition]),
            style: TextStyle(color: p.muted, fontSize: 11.5)),
      ],
    );
  }

  // -- v3.5.5: DesktopShellHost ------------------------------------------------
  @override
  String get closeAction => _closeAction;
  @override
  bool get minimizeToTray => _minimizeToTray;
  @override
  bool get trayAlways => _trayAlways;
  @override
  bool get rememberWindow => _rememberWindow;
  @override
  String get dataDir => _dataDir;
  @override
  void showToast(String text) {
    if (mounted) _showToast(text);
  }

  @override
  String get trayNews =>
      _updateNotice.value?.text ??
      (_updateZipPath == null ? '' : tr('⟳ v{0} – Jetzt aktualisieren', [_updateInfo!.version]));

  @override
  Future<void> startAchievementsAsked() async {
    if (!_achRunning) await _toggleAchBatch();
  }

  @override
  Future<bool> confirmQuit() async {
    if (_closingForUpdate || _stopQuitting) return true;
    final busy = _playtimeRunning || _achRunning || _freeRunning || _workerMgr.activeCountForOwner('idle') > 0 ||
        _workerMgr.activeCountForOwner('achievements') > 0;
    if (!busy || !mounted) return true;
    return _confirm(
      title: tr('Wirklich beenden?'),
      message: tr('Es laufen noch Spiele bzw. Durchläufe. Alles stoppen und die App schließen?'),
      okLabel: tr('Stoppen & beenden'),
      danger: true,
    );
  }

  @override
  Future<void> beforeQuit() async {
    await Future.wait([_storePictures.close(), _packages.close()]);
    if (_closingForUpdate) return; // the workers were handed over to the new version
    _historyTick();
    await Future.wait([_workerMgr.stopAll(), _phonePush.close()]);
    await _history.flush();
  }

  @override
  Future<String?> askCloseAction() async {
    if (!mounted) return 'quit';
    final p = AppPalette.of(widget.preset);
    var remember = false;
    final picked = await showDialog<String>(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (ctx, setLocal) => AlertDialog(
          backgroundColor: p.surface,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(p.cardRadius),
            side: BorderSide(color: p.cardBorder),
          ),
          title: Text(tr('Beenden oder weiterlaufen?'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 480,
            child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                tr('Soll das Programm im Hintergrund weiterarbeiten? Es sitzt dann als kleines Symbol neben der Uhr (unten rechts, evtl. hinter dem ^-Pfeil) – Klick darauf zeigt eine Übersicht und das Menü mit „Beenden“.'),
                style: TextStyle(color: p.muted, fontSize: 13, height: 1.4),
              ),
              const SizedBox(height: 10),
              Row(children: [
                Checkbox(
                  key: const ValueKey('close_ask_remember'),
                  value: remember,
                  onChanged: (v) => setLocal(() => remember = v ?? false),
                ),
                Flexible(
                  child: Text(tr('Auswahl merken (änderbar unter Einstellungen → Extras)'),
                      style: TextStyle(color: p.text, fontSize: 12.5)),
                ),
              ]),
            ]),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.of(ctx).pop(null),
              child: Text(tr('Abbrechen'), style: TextStyle(color: p.muted)),
            ),
            TextButton(
              key: const ValueKey('close_ask_quit'),
              onPressed: () => Navigator.of(ctx).pop('quit'),
              child: Text(tr('Beenden'), style: TextStyle(color: p.text)),
            ),
            ElevatedButton(
              key: const ValueKey('close_ask_tray'),
              style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
              onPressed: () => Navigator.of(ctx).pop('tray'),
              child: Text(tr('Neben der Uhr weiterlaufen'), style: const TextStyle(fontWeight: FontWeight.w800)),
            ),
          ],
        ),
      ),
    );
    if (picked != null && remember) {
      setState(() => _closeAction = picked);
      unawaited(ConfigStore.savePatch({'close_action': picked}));
    }
    return picked;
  }

  String _closeActionLabel(String key) => switch (key) {
        'tray' => tr('Neben der Uhr weiterlaufen'),
        'quit' => tr('Programm beenden'),
        _ => tr('Jedes Mal fragen'),
      };

  /// Settings row (Extras, below Autostart): X button, minimize to tray, window memory.
  Widget _closeRow(AppPalette p) {
    final small = TextStyle(color: p.text, fontSize: 12.5);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Wrap(
          spacing: 12,
          runSpacing: 6,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            Text(tr('🗔 X-Knopf des Fensters:'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
            DropdownButton<String>(
              key: const ValueKey('close_action'),
              value: _closeAction,
              items: [
                for (final k in const ['ask', 'tray', 'quit'])
                  DropdownMenuItem(value: k, child: Text(_closeActionLabel(k), style: small)),
              ],
              onChanged: (v) {
                if (v == null) return;
                setState(() => _closeAction = v);
                unawaited(ConfigStore.savePatch({'close_action': v}));
                unawaited(_desktop.syncTray());
              },
            ),
            Row(mainAxisSize: MainAxisSize.min, children: [
              Checkbox(
                key: const ValueKey('minimize_to_tray'),
                value: _minimizeToTray,
                onChanged: (v) {
                  setState(() => _minimizeToTray = v ?? false);
                  unawaited(ConfigStore.savePatch({'minimize_to_tray': _minimizeToTray}));
                  unawaited(_desktop.syncTray());
                },
              ),
              Flexible(child: Text(tr('Minimieren-Knopf versteckt auch neben der Uhr'), style: small)),
            ]),
            if (Platform.isWindows) ...[
              Row(mainAxisSize: MainAxisSize.min, children: [
                Checkbox(
                  key: const ValueKey('tray_always'),
                  value: _trayAlways,
                  onChanged: (v) {
                    setState(() => _trayAlways = v ?? true);
                    unawaited(ConfigStore.savePatch({'tray_always': _trayAlways}));
                    unawaited(_desktop.syncTray());
                  },
                ),
                Flexible(child: Text(tr('Symbol neben der Uhr immer zeigen, solange das Programm läuft'), style: small)),
              ]),
              OutlinedButton.icon(
                key: const ValueKey('taskbar_settings'),
                onPressed: () => unawaited(_openOutside('explorer.exe', const ['ms-settings:taskbar'])),
                icon: const Icon(Icons.settings_outlined, size: 16),
                label: Text(tr('Taskleisten-Einstellungen …')),
              ),
            ],
            Row(mainAxisSize: MainAxisSize.min, children: [
              Checkbox(
                key: const ValueKey('remember_window'),
                value: _rememberWindow,
                onChanged: (v) {
                  setState(() => _rememberWindow = v ?? true);
                  unawaited(ConfigStore.savePatch({'remember_window': _rememberWindow}));
                },
              ),
              Flexible(child: Text(tr('Fensterposition merken (Monitor, Größe, maximiert/Vollbild)'), style: small)),
            ]),
          ],
        ),
        Text(
          tr('Wie ein Laden, der nur das Rollgitter runterlässt: Mit „Neben der Uhr weiterlaufen“ versteckt das X nur das Fenster – das Idlen läuft weiter, und unten rechts im Infobereich der Taskleiste sitzt ein kleines Symbol (evtl. hinter dem ^-Pfeil). Klick darauf = Menü mit kleiner Übersicht, Fenster öffnen, Start/Stopp und Beenden. F11 schaltet Vollbild an/aus. Mit „Fensterposition merken“ öffnet sich die App auf demselben Monitor, an derselben Stelle und in derselben Größe, maximiert oder im Vollbild wie beim letzten Mal; fehlt der Monitor, erscheint sie stattdessen auf deinem Hauptmonitor.'),
          style: TextStyle(color: p.muted, fontSize: 11.5),
        ),
        if (Platform.isWindows)
          Text(
            tr('Symbol hinter dem ^-Pfeil versteckt? Das darfst laut Windows nur du ändern: „Taskleisten-Einstellungen“ anklicken, dort „Weitere Taskleistensymbole“ aufklappen und Steam Idle Automation einschalten.'),
            style: TextStyle(color: p.muted, fontSize: 11.5),
          ),
      ],
    );
  }

  /// "Es laufen noch Spiele. Beenden und schließen?" when the window is closed
  /// during a run (same as the Python app).
  @override
  Future<AppExitResponse> didRequestAppExit() async {
    _historyTick();
    await _history.flush();
    if (_closingForUpdate) {
      await Future.wait([_storePictures.close(), _packages.close()]);
      return AppExitResponse.exit;
    }
    final busy = _playtimeRunning || _achRunning || _freeRunning || _workerMgr.activeCountForOwner('idle') > 0 ||
        _workerMgr.activeCountForOwner('achievements') > 0;
    if (!busy || !mounted) {
      await Future.wait([_storePictures.close(), _packages.close(), _phonePush.close()]);
      return AppExitResponse.exit;
    }
    final ok = await _confirm(
      title: tr('Wirklich beenden?'),
      message: tr('Es laufen noch Spiele bzw. Durchläufe. Alles stoppen und die App schließen?'),
      okLabel: tr('Stoppen & beenden'),
      danger: true,
    );
    if (!ok) return AppExitResponse.cancel;
    await Future.wait([_storePictures.close(), _packages.close()]);
    await Future.wait([_workerMgr.stopAll(), _phonePush.close()]);
    await _history.flush();
    return AppExitResponse.exit;
  }

  /// Small yes/no safety dialog in the app's style.
  Future<bool> _confirm({
    required String title,
    required String message,
    String okLabel = '',
    bool danger = false,
  }) async {
    final p = AppPalette.of(widget.preset);
    final res = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius),
          side: BorderSide(color: p.cardBorder),
        ),
        title: Text(title, style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 460,
          child: Text(message, style: TextStyle(color: p.muted, fontSize: 13, height: 1.4)),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(false),
            child: Text(tr('Abbrechen'), style: TextStyle(color: p.muted)),
          ),
          ElevatedButton(
            style: ElevatedButton.styleFrom(
              backgroundColor: danger ? p.danger : p.accent,
              foregroundColor: p.bg,
            ),
            onPressed: () => Navigator.of(ctx).pop(true),
            child: Text(okLabel.isEmpty ? tr('Fortfahren') : okLabel, style: const TextStyle(fontWeight: FontWeight.w800)),
          ),
        ],
      ),
    );
    return res ?? false;
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    final active = state == AppLifecycleState.resumed;
    if (_windowFocused == active) return;
    _windowFocused = active;
    _syncAmbientController();
  }

  void _syncAmbientController() {
    if (_ambientEnabled && _windowFocused) {
      if (!_ambientCtrl.isAnimating) {
        _ambientCtrl.repeat(reverse: true);
      }
    } else {
      if (_ambientCtrl.isAnimating) {
        _ambientCtrl.stop();
      }
    }
  }

  @override
  void dispose() {
    _disposed = true;
    _updateTimer?.cancel();
    _updateWatch?.line.want(false);
    _updateNotice.dispose();
    _setupTimer?.cancel();
    _setupLive.close();
    _desktop.dispose();
    _freeWatchTimer?.cancel();
    _live.close();
    _events.dispose();
    _phoneLogin.stop();
    _morning.dispose();
    _phoneRelay.dispose();
    unawaited(_phonePush.close(update: _closingForUpdate).whenComplete(_phonePush.dispose));
    _tripwire.dispose();
    _stopTimer?.cancel();
    _stopState.dispose();
    _stopLeft.dispose();
    _cacheTimer?.cancel();
    _cacheLiveTimer?.cancel();
    _catalogPricesStop = true;
    _cacheEveryCtrl.dispose();
    _ssDebounce?.cancel();
    _ssSaveTimer?.cancel();
    _ssTextCtrl.dispose();
    _ssHScroll.dispose();
    _packs.dispose();
    _packages.dispose();
    _cardFarmer?.stop();
    _playTimer?.cancel();
    _limitTimer?.cancel();
    _schedTimer?.cancel();
    _pauseIgnoreCtrl.dispose();
    _ffTimer?.cancel();
    _odSkipCtrl.dispose();
    for (final c in _odNumCtrl.values) {
      c.dispose();
    }
    _freeWatchHoursCtrl.dispose();
    WidgetsBinding.instance.removeObserver(this);
    _remoteCertTimer?.cancel();
    unawaited(_remote?.stop());
    _ai.dispose();
    _spicTimer?.cancel();
    if (CoverCache.instance.stock == _storePictures) CoverCache.instance.stock = null;
    unawaited(_storePictures.close());
    _spicChanged.dispose();
    CoverCache.instance.close();
    unawaited(_workerMgr.stopAll());
    _ambientCtrl.dispose();
    _playtimeScrollCtrl.dispose();
    _achScrollCtrl.dispose();
    _refundDaysCtrl.dispose();
    _licenceDaysCtrl.dispose();
    _priceGoalCtrl.dispose();
    _priceMaxCtrl.dispose();
    _priceCountryCtrl.dispose();
    _itadKeyCtrl.dispose();
    _sgdbKeyCtrl.dispose();
    _ladderKeyCtrl.dispose();
    _rankTimer?.cancel();
    _igdbIdCtrl.dispose();
    _igdbSecretCtrl.dispose();
    _refundHoursCtrl.dispose();
    _freeScrollCtrl.dispose();
    for (final c in _colFilterCtrls.values) {
      c.dispose();
    }
    _apiKeyCtrl.dispose();
    _steamIdCtrl.dispose();
    _targetHoursCtrl.dispose();
    _maxHoursCtrl.dispose();
    _achMaxCtrl.dispose();
    _achDelayCtrl.dispose();
    _achDelayMaxCtrl.dispose();
    _excludedCtrl.dispose();
    _steamPathCtrl.dispose();
    _testAppIdCtrl.dispose();
    _extraAppIdsCtrl.dispose();
    _nameFilterCtrl.dispose();
    _autoRefreshCtrl.dispose();
    _freeStoreTermCtrl.dispose();
    _freeBatchCtrl.dispose();
    _freeCooldownCtrl.dispose();
    _freeWindowLimitCtrl.dispose();
    _logRotateMbCtrl.dispose();
    _logKeepCtrl.dispose();
    _freeWindowMinCtrl.dispose();
    _freeProbeSecCtrl.dispose();
    _freeMaxRejCtrl.dispose();
    _freeReqDelayCtrl.dispose();
    _freeSessionIdCtrl.dispose();
    _freeLoginSecureCtrl.dispose();
    DebugLogger.instance.endSession('clean shutdown');
    _simTimer?.cancel();
    _toastTimer?.cancel();
    _storageRecoveryTimer?.cancel();
    super.dispose();
  }

  void _saveUiPref(Map<String, dynamic> patch) {
    if (_usingRealSteam) {
      unawaited(ConfigStore.savePatch(patch));
    }
  }

  void _addLog(String text, {String tag = 'app', String severity = 'info'}) {
    final msg = text.replaceAll(RegExp(r'\s*\n\s*'), ' · '); // every line of the log has the same height
    if (severity == 'warn') {
      DebugLogger.instance.warn(tag, msg);
    } else if (severity == 'error') {
      DebugLogger.instance.error(tag, msg);
    } else if (severity == 'debug') {
      DebugLogger.instance.debug(tag, msg);
    } else {
      DebugLogger.instance.info(tag, msg);
    }
    _logs
      ..clear()
      ..addAll(DebugLogger.instance.visibleLines);
  }

  // ---- v3.7.9: encryption (AES-256-GCM, master key in the system vault) + transfer package ----

  String _vaultLabel(String vault) => switch (vault) {
        'dpapi' => tr('Windows-Anmeldung (DPAPI)'),
        'keychain' => tr('macOS-Schlüsselbund'),
        'secret-service' => tr('Secret Service (GNOME-Schlüsselbund / KWallet)'),
        _ => tr('Schlüsseldatei'),
      };

  String get _transferDir => '$_dataDir${Platform.pathSeparator}transfer';

  List<Widget> _securityWidgets(AppPalette p) {
    final key = MasterKey.key();
    final vault = MasterKey.vaultName;
    var state = key != null
        ? tr('🔒 Aktiv · Hauptschlüssel liegt in: {0}.', [_vaultLabel(vault)])
        : tr('⚠ Der Hauptschlüssel lässt sich gerade nicht öffnen ({0}: {1}). Verschlüsselte Werte bleiben unangetastet; auf einem neuen PC ein Umzugspaket importieren.',
            [_vaultLabel(vault), MasterKey.lastError]);
    if (key != null && vault == 'file') {
      state += ' ${tr('Kein System-Tresor gefunden: die Schlüsseldatei {0} ist nur für dein Benutzerkonto lesbar – sie ist nur so sicher wie dieses Konto.', [MasterKey.keyFile()])}';
    }
    final muted = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    return [
      const SizedBox(height: 12),
      Text(tr('🔐 Verschlüsselung & Umzug'), style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w700)),
      const SizedBox(height: 4),
      Text(tr('Alle Geheimnisse (API-Keys, Handy-Kopplung, KI-Schlüssel, Steam-Anmeldung) liegen mit AES-256-GCM verschlüsselt. Nur der Hauptschlüssel liegt im Tresor deines Systems – im Alltag tippst du nie ein Passwort.'),
          style: muted),
      const SizedBox(height: 4),
      Text(state, key: const ValueKey('security_state'), style: TextStyle(color: key != null ? p.success : p.warning, fontSize: 11.5)),
      const SizedBox(height: 6),
      Wrap(spacing: 8, runSpacing: 6, children: [
        OutlinedButton.icon(
          key: const ValueKey('transfer_export'),
          onPressed: () => unawaited(_transferExport()),
          style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
          icon: const Icon(Icons.inventory_2_rounded, size: 15),
          label: Text(tr('Umzugspaket erstellen…'), style: const TextStyle(fontSize: 12)),
        ),
        OutlinedButton.icon(
          key: const ValueKey('transfer_import'),
          onPressed: () => unawaited(_transferImport()),
          style: OutlinedButton.styleFrom(foregroundColor: p.accentSecondary, side: BorderSide(color: p.cardBorder)),
          icon: const Icon(Icons.move_to_inbox_rounded, size: 15),
          label: Text(tr('Umzugspaket importieren…'), style: const TextStyle(fontSize: 12)),
        ),
      ]),
      const SizedBox(height: 4),
      Text(tr('Für einen neuen PC oder ein anderes Windows-Konto: Das Paket enthält alle Geheimnisse (und das Zertifikat der Handy-Fernbedienung), geschützt mit einem Passwort deiner Wahl (Argon2id + AES-256-GCM). Datenordner wie gewohnt kopieren, dann dort das Paket importieren.'),
          style: muted),
    ];
  }

  /// Password dialog (twice for a new package); for an import also the file path.
  Future<(String, String)?> _askTransferPassword({required bool confirm, String path = ''}) async {
    final pw1 = TextEditingController(), pw2 = TextEditingController(), file = TextEditingController(text: path);
    String problem = '';
    final result = await showDialog<(String, String)>(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (ctx, setD) => AlertDialog(
          title: Text(tr('Passwort des Umzugspakets')),
          content: SizedBox(
            width: 480,
            child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(confirm
                  ? tr('Wähle ein Passwort für das Paket (mindestens {0} Zeichen). Ohne dieses Passwort lässt sich das Paket nicht öffnen – niemand kann es wiederherstellen.',
                      [TransferPack.minPassword])
                  : tr('Passwort des Umzugspakets:')),
              if (!confirm)
                TextField(
                  key: const ValueKey('transfer_file_field'),
                  controller: file,
                  decoration: InputDecoration(labelText: tr('Datei (kompletter Pfad)'), isDense: true),
                ),
              TextField(
                key: const ValueKey('transfer_pw1'),
                controller: pw1,
                obscureText: true,
                autofocus: true,
                decoration: InputDecoration(labelText: tr('Passwort'), isDense: true),
              ),
              if (confirm)
                TextField(
                  key: const ValueKey('transfer_pw2'),
                  controller: pw2,
                  obscureText: true,
                  decoration: InputDecoration(labelText: tr('Wiederholen'), isDense: true),
                ),
              if (problem.isNotEmpty)
                Padding(padding: const EdgeInsets.only(top: 6), child: Text(problem, style: const TextStyle(color: Colors.redAccent))),
            ]),
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(ctx), child: Text(tr('Abbrechen'))),
            FilledButton(
              key: const ValueKey('transfer_ok'),
              onPressed: () {
                if (confirm && pw1.text.length < TransferPack.minPassword) {
                  setD(() => problem = tr('Bitte mindestens {0} Zeichen.', [TransferPack.minPassword]));
                  return;
                }
                if (confirm && pw1.text != pw2.text) {
                  setD(() => problem = tr('Die beiden Passwörter sind verschieden.'));
                  return;
                }
                if (pw1.text.isEmpty || (!confirm && file.text.trim().isEmpty)) return;
                Navigator.pop(ctx, (pw1.text, file.text.trim()));
              },
              child: const Text('OK'),
            ),
          ],
        ),
      ),
    );
    pw1.dispose();
    pw2.dispose();
    file.dispose();
    return result;
  }

  Map<String, String> _transferSecretsNow() {
    final (fileSecrets, _) = ConfigStore.readSecretsSync(_dataDir);
    return {
      ...fileSecrets,
      'api_key': _apiKeyCtrl.text.trim(),
      'itad_key': _itadKeyCtrl.text.trim(),
      'igdb_client_secret': _igdbSecretCtrl.text.trim(),
      'sgdb_key': _sgdbKeyCtrl.text.trim(),
      'ladder_key': _ladderKeyCtrl.text.trim(),
      'remote_token': _remoteToken,
      'remote_pair_secret': _remotePairSecret,
      if (_freeSaveCookies) 'free_sessionid': _freeSessionIdCtrl.text.trim(),
      if (_freeSaveCookies) 'free_steam_login_secure': _freeLoginSecureCtrl.text.trim(),
    };
  }

  Future<void> _transferExport() async {
    final content = TransferPack.buildContent(_transferSecretsNow(), _dataDir, 'flutter $kAppVersion');
    if ((content['secrets'] as Map).isEmpty) {
      _showToast(tr('Es gibt noch keine Geheimnisse zum Exportieren.'));
      return;
    }
    final answer = await _askTransferPassword(confirm: true);
    if (answer == null) return;
    try {
      final pack = await Isolate.run(() => TransferPack.seal(content, answer.$1));
      final dir = Directory(_transferDir)..createSync(recursive: true);
      final target = File('${dir.path}${Platform.pathSeparator}${TransferPack.defaultName()}');
      await target.writeAsString(TransferPack.encodeFile(pack), flush: true);
      final msg = tr('Umzugspaket gespeichert: {0} ({1} Geheimnisse).', [target.path, (content['secrets'] as Map).length]);
      _addLog('📦 $msg');
      _showToast(msg);
      _openFolder(dir.path);
    } catch (e) {
      _showToast('$e');
    }
  }

  Future<void> _transferImport() async {
    var suggestion = '';
    try {
      final files = Directory(_transferDir).listSync().whereType<File>().where((f) => f.path.endsWith(TransferPack.suffix)).toList()
        ..sort((a, b) => b.lastModifiedSync().compareTo(a.lastModifiedSync()));
      if (files.isNotEmpty) suggestion = files.first.path;
    } catch (_) {}
    final answer = await _askTransferPassword(confirm: false, path: suggestion);
    if (answer == null) return;
    Map<String, dynamic> content;
    try {
      final raw = await File(answer.$2).readAsString();
      final password = answer.$1;
      content = await Isolate.run(() => TransferPack.open(jsonDecode(raw), password));
    } on TransferError catch (e) {
      _showToast(e.code == 'password' ? tr('Falsches Passwort (oder die Datei ist beschädigt).') : tr('Das ist kein lesbares Umzugspaket.'));
      return;
    } catch (_) {
      _showToast(tr('Das ist kein lesbares Umzugspaket.'));
      return;
    }
    final secrets = TransferPack.secretsOf(content);
    final cookies = secrets.containsKey('free_sessionid') || secrets.containsKey('free_steam_login_secure');
    setState(() {
      if (secrets['api_key'] != null) _apiKeyCtrl.text = secrets['api_key']!;
      if (secrets['itad_key'] != null) _itadKeyCtrl.text = secrets['itad_key']!;
      if (secrets['igdb_client_secret'] != null) _igdbSecretCtrl.text = secrets['igdb_client_secret']!;
      if (secrets['sgdb_key'] != null) _sgdbKeyCtrl.text = secrets['sgdb_key']!;
      if (secrets['ladder_key'] != null) _ladderKeyCtrl.text = secrets['ladder_key']!;
      if (secrets['remote_token'] != null) _remoteToken = secrets['remote_token']!;
      if (secrets['remote_pair_secret'] != null) _remotePairSecret = secrets['remote_pair_secret']!;
      if (secrets['free_sessionid'] != null) _freeSessionIdCtrl.text = secrets['free_sessionid']!;
      if (secrets['free_steam_login_secure'] != null) _freeLoginSecureCtrl.text = secrets['free_steam_login_secure']!;
      if (cookies) _freeSaveCookies = true;
    });
    if (secrets['push_topic'] != null || secrets['push_token'] != null) {
      _phonePush.setOptions({..._phonePush.options, ...secrets});
    }
    if (secrets['remote_relay_access'] != null || secrets['remote_relay_key'] != null) {
      _phoneRelay.setOptions({..._phoneRelay.options, ...secrets});
    }
    final files = TransferPack.restoreFiles(content, _dataDir);
    final ok = await ConfigStore.savePatch({...secrets, if (cookies) 'free_save_cookies': true});
    var msg = tr('{0} Geheimnisse importiert und mit dem Hauptschlüssel dieses PCs verschlüsselt.', [secrets.length]);
    if (files.isNotEmpty) {
      msg += ' ${tr('Das Zertifikat der Handy-Fernbedienung wurde wiederhergestellt – Programm neu starten, damit sich das gekoppelte Handy wieder verbindet.')}';
    }
    _addLog('📥 $msg');
    if (ok) _showToast(msg);
  }

  /// Hands a folder or an address to the system. A computer without a program
  /// for that (e.g. a slim Linux without xdg-open) gets a line in the log.
  Future<void> _openOutside(String command, List<String> args) async {
    try {
      await Process.run(command, args);
    } catch (e) {
      _addLog('⚠️ $command: $e', severity: 'warn');
    }
  }

  void _openFolder(String dirPath) {
    if (dirPath.isEmpty) return;
    final dir = Directory(dirPath);
    if (!dir.existsSync() && !File(dirPath).existsSync()) {
      // a file (e.g. a screenshot) opens in its own program
      try {
        dir.createSync(recursive: true);
      } catch (_) {}
    }
    if (Platform.isWindows) {
      unawaited(_openOutside('explorer', [dirPath]));
    } else if (Platform.isMacOS) {
      unawaited(_openOutside('open', [dirPath]));
    } else {
      unawaited(_openOutside('xdg-open', [dirPath]));
    }
  }

  Future<void> _refreshCoverStats() async {
    await _storePictures.count();
    final logSz = await DebugLogger.instance.fileSizeLabel();
    if (!mounted) return;
    setState(() {
      _logFileSize = logSz;
    });
  }

  Future<void> _refreshStuckCovers({bool forceAll = false}) async {
    final retried = await CoverCache.instance.refreshStuckImages(forceAllVisible: forceAll);
    await _refreshCoverStats();
    _showToast(
      forceAll
          ? tr('🔄 Alle Cover-Bilder im Cache werden frisch neu geladen!')
          : tr('🔄 Bilder-Cache erneuert ({0} hängende/fehlgeschlagene Bilder werden neu geladen).', [retried]),
    );
  }

  /// Language row (Settings › Themes card). Switches the UI immediately and
  /// stores the choice in config.json – same "language" key as the Python app.
  /// v3.8.6: 17 languages + "Erweitert" (fallback, text direction, numbers, Steam store data).
  Widget _languagePicker(AppPalette p) {
    TextStyle cell([Color? c]) => TextStyle(color: c ?? p.text, fontSize: 12);
    Widget option(String keyName, String label, String value, List<(String, String)> items, void Function(String) set) {
      return Padding(
        padding: const EdgeInsets.only(bottom: 4),
        child: Wrap(crossAxisAlignment: WrapCrossAlignment.center, spacing: 8, children: [
          SizedBox(width: 230, child: Text(label, style: cell())),
          DropdownButton<String>(
            key: ValueKey(keyName),
            value: value,
            isDense: true,
            dropdownColor: p.surface,
            style: cell(),
            items: [for (final (v, t) in items) DropdownMenuItem(value: v, child: Text(t))],
            onChanged: (v) {
              if (v != null) set(v);
            },
          ),
        ]),
      );
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Wrap(
        spacing: 8,
        runSpacing: 8,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          Text(tr('🌐 Sprache:'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
          for (final lg in [
            ('', tr('Automatisch (System)')),
            for (final e in L10n.languageNames.entries) (e.key, e.value),
          ])
            InkWell(
              key: ValueKey('lang_${lg.$1.isEmpty ? 'auto' : lg.$1}'),
              borderRadius: BorderRadius.circular(10),
              onTap: () => _setLanguage(lg.$1),
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
                decoration: BoxDecoration(
                  color: _language == lg.$1 ? p.accent.withValues(alpha: 0.2) : p.surface,
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: _language == lg.$1 ? p.accent : p.cardBorder),
                ),
                child: Text(lg.$2,
                    style: TextStyle(color: _language == lg.$1 ? p.accent : p.muted, fontSize: 11.5, fontWeight: FontWeight.w600)),
              ),
            ),
        ],
      ),
      Theme(
        data: Theme.of(context).copyWith(dividerColor: Colors.transparent),
        child: ExpansionTile(
          key: const ValueKey('lang_advanced'),
          dense: true,
          tilePadding: EdgeInsets.zero,
          title: Text(tr('Erweitert'), style: cell(p.accent)),
          children: [
            option('lang_fallback', tr('Noch nicht übersetzte Texte zeigen auf:'), _langFallback, [
              ('en', tr('Englisch (empfohlen)')),
              ('de', tr('Deutsch (Originaltext)')),
            ], (v) => _setLangOption(() => _langFallback = v, 'language_fallback', v)),
            option('lang_direction', tr('Schreibrichtung:'), _textDirection, [
              ('auto', tr('Automatisch – Arabisch von rechts nach links (empfohlen)')),
              ('ltr', tr('Immer von links nach rechts')),
              ('rtl', tr('Immer von rechts nach links')),
            ], (v) => _setLangOption(() => _textDirection = v, 'text_direction', v)),
            option('lang_numbers', tr('Zahlenformat:'), _numberFormat, [
              ('auto', tr('Wie die Sprache (empfohlen)')),
              ('comma', tr('1.234,5 (Komma)')),
              ('point', tr('1,234.5 (Punkt)')),
            ], (v) => _setLangOption(() => _numberFormat = v, 'number_format', v)),
            option('lang_store', tr('Steam-Store-Daten (Genres, Namen):'), _storeLanguage, [
              ('auto', tr('In der App-Sprache (empfohlen)')),
              ('english', tr('Immer Englisch')),
            ], (v) => _setLangOption(() => _storeLanguage = v, 'store_language', v)),
            Text(
                tr('Alles wirkt sofort und steht in config.json. Hindi: Steam hat keine Hindi-Daten, dort kommen Store-Daten auf Englisch.'),
                style: TextStyle(color: p.muted, fontSize: 11)),
          ],
        ),
      ),
    ]);
  }

  /// v3.8.6: stores one advanced language option and applies it at once.
  void _setLangOption(VoidCallback change, String key, String value) {
    setState(() {
      change();
      L10n.setOptions(
          fallback: _langFallback, direction: _textDirection, numberFormat: _numberFormat, storeLanguage: _storeLanguage);
    });
    unawaited(ConfigStore.savePatch({key: value}));
  }

  void _setLanguage(String code) {
    setState(() {
      _language = code;
      L10n.setLanguage(code);
    });
    unawaited(ConfigStore.savePatch({'language': code}));
    _showToast(tr('🌐 Sprache umgestellt: {0}', [L10n.languageNames[L10n.language] ?? L10n.language]));
  }

  DateTime? _lastSaveErrorToast;

  /// After start: tell the user when a damaged data file was replaced by its backup.
  Timer? _storageRecoveryTimer;

  Future<void> _reportStorageRecovery() async {
    if (!mounted) return;
    final dir = ConfigStore.activeDataDir();
    if (dir.isEmpty) return;
    final sep = Platform.pathSeparator;
    for (final name in const ['config.json', 'done.json', 'achievements_done.json']) {
      final st = SafeStore.lastStatus('$dir$sep$name');
      if (st == SafeStore.statusRecovered) {
        _showToast(tr('{file} war beschädigt und wurde aus der letzten funktionierenden Sicherung ({file}.bak) wiederhergestellt. Die beschädigte Datei liegt als {file}.corrupt daneben.').replaceAll('{file}', name));
      } else if (st == SafeStore.statusCorrupt) {
        _showToast(tr('{file} ist beschädigt und es gibt keine brauchbare Sicherung. Es gelten die Standardwerte; die beschädigte Datei liegt als {file}.corrupt daneben.').replaceAll('{file}', name));
      }
    }
    unawaited(SafeStore.cleanupStrayTempFiles(dir));
  }

  void _showToast(String msg) {
    _toastTimer?.cancel();
    setState(() {
      _toastText = msg;
      _addLog(msg);
    });
    _toastTimer = Timer(const Duration(seconds: 3), () {
      if (mounted) setState(() => _toastText = null);
    });
  }

  PopupMenuItem<String> _ctxItem(String value, IconData icon, String label, {bool enabled = true}) {
    final p = AppPalette.of(widget.preset);
    return PopupMenuItem<String>(
      value: value,
      enabled: enabled,
      height: 34,
      child: Row(
        children: [
          Icon(icon, size: 16, color: enabled ? p.accent : p.muted),
          const SizedBox(width: 10),
          Text(label, style: TextStyle(color: enabled ? p.text : p.muted, fontSize: 13)),
        ],
      ),
    );
  }

  Future<String?> _showCtxMenu(Offset pos, List<PopupMenuEntry<String>> items) {
    final p = AppPalette.of(widget.preset);
    final overlay = Overlay.of(context).context.findRenderObject() as RenderBox;
    return showMenu<String>(
      context: context,
      color: p.surface,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(10),
        side: BorderSide(color: p.cardBorder),
      ),
      position: RelativeRect.fromRect(pos & const Size(1, 1), Offset.zero & overlay.size),
      items: items,
    );
  }

  Future<void> _copyToClipboard(String text, String label) async {
    await Clipboard.setData(ClipboardData(text: text));
    _showToast(tr('📋 {0} kopiert: {1}', [label, text]));
  }

  /// Right-click menu for a game (playtime or achievements table), like the
  /// Python app: start now, open store page, copy AppID (+ re-queue).
  Future<void> _showGameContextMenu(Offset pos, PreviewGame g, {required bool achievements}) async {
    final running = g.state == GameRunState.running;
    final missing = Licence.tip(g);
    final items = <PopupMenuEntry<String>>[
      if (missing.isNotEmpty) ...[
        _ctxItem('', Icons.info_outline_rounded, missing, enabled: false),
        _ctxItem('licence_retry', Icons.replay_rounded, licT('lic_retry')),
        const PopupMenuDivider(),
      ],
      if (achievements) ...[
        _ctxItem('ach_now', Icons.emoji_events_rounded, tr('Achievements jetzt freischalten'),
            enabled: g.hasOpenAchievements && !_slotPool.isRunning(g.appid)),
        if (g.achCheckedProtected) _ctxItem('ach_requeue', Icons.replay_rounded, tr('Wieder in die Achievement-Liste')),
      ] else ...[
        _ctxItem('idle', running ? Icons.stop_rounded : Icons.play_arrow_rounded,
            running ? tr('Spielzeit für dieses Spiel stoppen') : tr('Jetzt idlen (Spielzeit sofort starten)'),
            enabled: g.state != GameRunState.excluded),
        if (g.state == GameRunState.done) _ctxItem('requeue', Icons.replay_rounded, tr('Wieder in die Warteschlange')),
        _ctxItem('own_price', Icons.euro_rounded, tr('€ Eigenen Preis eintragen…'), enabled: _usingRealSteam),
        _ctxItem('own_time', Icons.timer_outlined, beatT('beat_ctx_own'), enabled: _usingRealSteam),
        _ctxItem('beat_lookup', Icons.travel_explore_rounded, beatT('beat_ctx_lookup')),
        _ctxItem('playlist', Icons.queue_music_rounded, playlistT('pl_menu_add')),
      ],
      const PopupMenuDivider(),
      _ctxItem('ach_view', Icons.military_tech_rounded, tr('Achievements anzeigen (einzeln freischalten / sperren) …'),
          enabled: _usingRealSteam),
      if (_editorOpts['stats_editor_enabled'] != false)
        _ctxItem('stats_edit', Icons.query_stats_rounded, tr('📊 Statistiken bearbeiten (Werte ändern) …'),
            enabled: _usingRealSteam),
      _ctxItem('store', Icons.public_rounded, tr('Steam-Seite öffnen')),
      _ctxItem('save_edit', Icons.edit_note_rounded, tr('✏ Spielstand bearbeiten…'), enabled: _usingRealSteam),
      if (_cheatDefs?.game(g.appid) != null) _ctxItem('cheats', Icons.auto_fix_high_rounded, _cheatMenuLabel, enabled: _usingRealSteam),
      _ctxItem('savegames', Icons.save_alt_rounded, tr('Spielstände …'), enabled: _usingRealSteam),
      _ctxItem('copy', Icons.copy_rounded, tr('AppID {0} kopieren', [g.appid])),
    ];
    final choice = await _showCtxMenu(pos, items);
    if (!mounted || choice == null) return;
    switch (choice) {
      case 'licence_retry':
        _licenceRetry([g]);
      case 'ach_view':
        await _openAchievementView(g);
      case 'stats_edit':
        await _openStatsEditor(g);
      case 'idle':
        await _toggleSingleGameIdle(g);
      case 'own_price':
        await _askOwnPrice(g);
      case 'own_time':
        await _askOwnTime(g);
      case 'beat_lookup':
        _openWebUrl(BeatTimes.lookupUrl(g.name));
      case 'playlist':
        await _plMenu(pos, g);
      case 'requeue':
        setState(() {
          g.state = GameRunState.queued;
          _doneIds.remove(g.appid);
        });
        if (_usingRealSteam) await ConfigStore.saveIdSet('done.json', _doneIds);
        _showToast(tr('↻ {0} wieder in der Warteschlange.', [g.name]));
      case 'ach_now':
        final ok = await _confirm(
          title: tr('Achievements freischalten?'),
          message: tr('Alle offenen Achievements von „{0}“ jetzt freischalten? Das sieht man auf deinem Steam-Profil und es ist kaum rückgängig zu machen.', [g.name]),
          okLabel: tr('Ja, freischalten'),
          danger: true,
        );
        if (ok) await _unlockSingleGameAch(g);
      case 'ach_requeue':
        setState(() {
          g.achCheckedProtected = false;
          _achDoneIds.remove(g.appid);
        });
        if (_usingRealSteam) await ConfigStore.saveIdSet('achievements_done.json', _achDoneIds);
        _showToast(tr('↻ {0} wieder in der Achievement-Liste.', [g.name]));
      case 'store':
        _openSteamStore(g.appid);
      case 'save_edit':
        await _openSavegames(focusAppid: g.appid, edit: true);
      case 'cheats':
        await _openCheats(appid: g.appid);
      case 'savegames':
        await _openSavegames(focusAppid: g.appid);
      case 'copy':
        await _copyToClipboard('${g.appid}', 'AppID');
    }
  }

  /// Right-click menu for a Free Package row: claim now, skip/unskip,
  /// open store page, copy AppID/SubID.
  Future<void> _showFreeContextMenu(Offset pos, PreviewFreePackage pkg) async {
    final skipped = pkg.state == FreePkgState.skipped;
    final idText = pkg.filterAppid > 0 ? '${pkg.filterAppid}' : '${pkg.subid}';
    final idLabel = pkg.filterAppid > 0 ? 'AppID' : 'SubID';
    // Free-to-play games without a web licence (Simutrans …) only the Steam client can add (3.3.6).
    final cat = skipped ? FreePackagesService.skipCategory(pkg.detail) : '';
    int? clientAppId;
    if (cat == 'base_game' && (pkg.detail.contains('Steam-Client') || pkg.detail.contains('Steam client'))) clientAppId = baseAppIdFromReason(pkg.detail);
    if (cat == 'no_free_sub' && pkg.appid > 0) clientAppId = pkg.appid;
    final items = <PopupMenuEntry<String>>[
      _ctxItem('claim', Icons.card_giftcard_rounded, tr('Jetzt hinzufügen'),
          enabled: pkg.state == FreePkgState.waiting || pkg.state == FreePkgState.cooldown),
      if (clientAppId != null)
        _ctxItem('client', Icons.add_box_rounded,
            clientAppId == pkg.appid ? tr('In Steam hinzufügen (Client)') : tr('Basisspiel in Steam hinzufügen (Client)')),
      const PopupMenuDivider(),
      if (skipped)
        _ctxItem('unskip', Icons.lock_open_rounded, tr('Nicht mehr überspringen'))
      else
        _ctxItem('skip', Icons.block_rounded, tr('Überspringen'), enabled: pkg.state != FreePkgState.claimed),
      const PopupMenuDivider(),
      _ctxItem('store', Icons.public_rounded, tr('Steam-Seite öffnen')),
      _ctxItem('copy', Icons.copy_rounded, tr('{0} {1} kopieren', [idLabel, idText])),
    ];
    final choice = await _showCtxMenu(pos, items);
    if (!mounted || choice == null) return;
    switch (choice) {
      case 'claim':
        await _claimFreePackage(pkg);
      case 'skip':
        await _manualSkipFreePackage(pkg);
      case 'unskip':
        await _unskipFreePackage(pkg);
      case 'client':
        _openSteamUrl('steam://install/$clientAppId');
        _showToast(tr('Steam-Client geöffnet: Installationsfenster einfach schließen, das Spiel bleibt in deiner Bibliothek. Wartende DLCs kommen beim nächsten Lauf zurück.'));
      case 'store':
        pkg.filterAppid > 0
            ? _openSteamStore(pkg.filterAppid)
            : _openSteamUrl('https://store.steampowered.com/sub/${pkg.subid}/');
      case 'copy':
        await _copyToClipboard(idText, idLabel);
    }
  }

  /// Achievement view (#11): every achievement of one game, unlock or lock single ones.
  // -- Clean up free licenses (#14) ----------------------------------------

  // -- Pause while you play yourself (#16) ------------------------------------
  Future<void> _checkOwnPlay() async {
    if (_disposed || !_usingRealSteam) return;
    final active = _playtimeRunning || _achRunning || _cardFarmer != null;
    if (!_pauseWhenPlaying || !active) {
      if (_playDetector.paused || _ownPlayPaused) {
        _playDetector.reset();
        _setOwnPlayPause(false, const {});
      }
      return;
    }
    _playDetector.ignored = _playIgnored;
    final (action, playing) = await _playDetector.check(_ownWorkerApps);
    if (action == PlayAction.pause) {
      _limitDesk.beforePause(DateTime.now().millisecondsSinceEpoch / 1000, playing, _ownWorkerApps.length);
      _setOwnPlayPause(true, playing);
    } else if (action == PlayAction.resume) {
      _setOwnPlayPause(false, const {});
    } else if (_playDetector.paused && _cardFarmer != null && !_cardFarmer!.paused) {
      _cardFarmer!.setPaused(true);
    }
  }

  // -- Your own game while Steam's places are full (v4.4.2) ----------------------
  void _limitTell(Set<int> games, int ours) {
    if (!mounted || _disposed) return;
    final title = limitT('lw_title');
    final text = limitMessage(games.map(_gameName).join(', '), ours, _limitOpts, pausing: _pauseWhenPlaying);
    _showToast('⚠ $text');
    if (_limitOpts['limit_watch_desktop'] == true) DesktopNote.show(title, text);
    if (_limitOpts['limit_watch_phone'] == true) {
      _remote?.feed.emit('notice', {'title': title, 'text': text});
      _phonePush.send('notice', title, text);
    }
  }

  void _limitPlaces(int places) {
    if (_disposed) return;
    final before = _slotPool.maxSlots;
    _slotPool.maxSlots = places;
    if (places > before && _playtimeRunning) unawaited(_pumpPlaytimeSlots());
    if (places < kSteamLimit) unawaited(_limitMakeRoom());
  }

  /// The surplus stops and goes on as soon as there is a place again: first Playtime, then Achievements.
  Future<void> _limitMakeRoom() async {
    var surplus = _slotPool.activeCount - _limitStopping.where(_slotPool.isRunning).length - _slotPool.maxSlots;
    final now = DateTime.now();
    for (final owner in const ['idle', 'achievements']) {
      if (surplus <= 0) return;
      final picked = SlotShare.pickToPause([
        for (final id in _workerMgr.runningAppIdsForOwner(owner))
          if (!_shareStopping.contains(id) && !_limitStopping.contains(id))
            _shareRunning(id, now)
      ], surplus, {...kShareDefaults, 'slot_share_pick': _limitOpts['limit_watch_pick']!, 'slot_share_keep_minutes': 0.0});
      surplus -= picked.length;
      _limitStopping.addAll(picked);
      if (owner == 'idle') _shareLent.addAll(picked);
      for (final id in picked) {
        _addLog(limitT('lw_log_room', {'name': _gameName(id)}), tag: 'sched');
        await _workerMgr.stopGame(id);
      }
    }
  }

  String _gameName(int appid) {
    for (final g in _games) {
      if (g.appid == appid) return g.name;
    }
    return 'App $appid';
  }

  void _setOwnPlayPause(bool paused, Set<int> playing) {
    if (!mounted || _disposed) return;
    setState(() => _ownPlayPaused = paused);
    _cardFarmer?.setPaused(_cardsPaused);
    if (paused) {
      unawaited(_workerMgr.stopOwner('idle'));
      unawaited(_workerMgr.stopOwner('achievements'));
      final names = (playing.toList()..sort()).map((a) => '${_gameName(a)} ($a)').join(', ');
      _addLog(tr('Du spielst {0} – Idlen ist pausiert und läuft weiter, sobald du das Spiel schließt.', [names]), tag: 'app');
      _showToast(tr('⏸ Pausiert: du spielst {0}', [names]));
    } else {
      _addLog(tr('Dein Spiel ist zu – Idlen läuft weiter.'), tag: 'app');
      _showToast(tr('▶ Dein Spiel ist zu – Idlen läuft weiter.'));
      if (_playtimeRunning) unawaited(_pumpPlaytimeSlots());
    }
  }

  // -- Switching between Steam accounts (v4.0.2) ---------------------------------
  /// Nothing may start while the account changes.
  bool _accBlocked() {
    if (_accBusy) _showToast(accT('acc_busy'));
    return _accBusy;
  }

  Future<(List<SteamAccount>, String)> _accLoad() async {
    final steam = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    final accounts = readAccounts(steam?.path);
    return (accounts, await _accOwner(accounts));
  }

  /// Whose lists are loaded: the noted account, else the SteamID in the settings, else Steam's.
  Future<String> _accOwner(List<SteamAccount> accounts) async {
    final noted = await ProfileStore(_dataDir).active();
    if (noted.isNotEmpty) return noted;
    if (validSteamId(_userConfig.steamId)) return _userConfig.steamId;
    return accounts.where((a) => a.mostRecent).map((a) => a.steamId).followedBy(const ['']).first;
  }

  void _accSay(String text) {
    if (!mounted || _disposed) return;
    setState(() => _accStatus = text);
    _addLog(text, tag: 'accounts');
  }

  List<String> get _accRunning => [
        for (final m in const ['playtime', 'achievements', 'cards', 'free'])
          if (_schedRunning(m)) m,
      ];

  // -- v4.4.0: stop everything / stop everything and quit -----------------------
  double get _stopSeconds => _stopClock.elapsedMilliseconds / 1000;
  List<String> get _stopChosen => (_stopOpts['stop_all_parts']! as List).cast<String>();

  @override
  bool get shuttingDown => _stopQuitting;

  /// Nothing starts [part] by itself right now.
  bool _holds(String part) => _stopQuitting || _stopHold.blocks(part);

  bool _stoppedSince(Map<String, int> marks, String part) => marks[part] != _stopMarks[part];

  /// The user starts [part]: automatic starts are allowed again.
  void _byHandAgain(String part) {
    _stopFresh.remove(part);
    if (_stopHold.byHand(part)) _stopReleased(scans: false);
  }

  void _stopResume() {
    if (_stopHold.release()) _stopReleased();
  }

  void _stopReleased({bool scans = true}) {
    _addLog(stopT('stopall_resumed'), tag: 'stop');
    _schedWatcher.reset(); // the schedule looks again as if the program had just started
    _schedFirst = true;
    unawaited(_checkSchedule());
    if (scans && _usingRealSteam) unawaited(_startProfileScan()); // brings the catalog along
    _stopShow();
  }

  /// Part -> how many things of it are still running (games count one by one).
  Map<String, int> _stopCounts() {
    int games(String mode, String owner, bool on) {
      final old = _stopOrphans.where((j) => (j.mode == 'achievements') == (mode == 'achievements')).length;
      final own = _workerMgr.activeCountForOwner(owner);
      return old + (_takeover[mode] ?? 0) + math.max(own, on ? 1 : 0);
    }

    int one(bool on) => on ? 1 : 0;
    return {
      'playtime': games('playtime', 'idle', _playtimeRunning),
      'achievements': games('achievements', 'achievements', _achRunning),
      'free': one(_freeRunning || _freeLoopActive) + one(_freeWatchBusy),
      'cards': _cardFarmer == null ? 0 : math.max(1, _workerMgr.activeCountForOwner('cards')),
      'tools': one(_marketDesk?.busy.isNotEmpty ?? false) + one(_keysBusy) + one(_licencesBusy) + FactRun.active.length + _packs.active +
          _workerMgr.activeCountForOwner('test'),
      'events': one(_events.running),
      'pictures': one(_storePictures.running),
      'scans': [_scanningFreeStore, _catalogRunning, _profileScanRunning, _catalogPricesRunning, _wishBusy, _packages.running]
          .where((on) => on)
          .length,
    };
  }

  int _stopSum() {
    final counts = _stopCounts();
    return _stopFresh.fold(0, (sum, part) => sum + counts[part]!);
  }

  String _stopNames() {
    final names = [for (final e in _stopCounts().entries) if (e.value > 0) stopT('stopall_part_${e.key}')];
    return names.isEmpty ? stopT('stopall_nothing') : names.join(', ');
  }

  void _stopTick() {
    if (_disposed || !mounted) return;
    if (_stopHold.over(_stopSeconds)) _stopReleased();
    _stopOrphans = [for (final j in _stopOrphans) if (Handoff.sameProcess(j.pid, j.created)) j];
    if (_stopUntil > 0) {
      _stopLate();
      if (_stopQuitting) return;
      if (_stopSeconds >= _stopUntil || _stopSum() == 0) {
        _stopUntil = 0;
        _stopFresh = {};
        _addLog(stopT('stopall_done'), tag: 'stop');
        unawaited(_afterRunCleanup());
      }
    }
    _stopShow();
  }

  void _stopShow() {
    var until = '';
    if (_stopHold.active && _stopHold.until.isFinite) {
      final t = DateTime.now().add(Duration(milliseconds: ((_stopHold.until - _stopSeconds) * 1000).round()));
      until = '${t.hour.toString().padLeft(2, '0')}:${t.minute.toString().padLeft(2, '0')}';
    }
    _stopState.value = (left: _stopUntil > 0 ? _stopSum() : 0, held: _stopHold.active, until: until);
  }

  /// A worker that was just being started when the button was pressed is caught here.
  void _stopLate() {
    for (final (part, owner) in const [('playtime', 'idle'), ('achievements', 'achievements'), ('cards', 'cards')]) {
      if (_stopFresh.contains(part)) unawaited(_workerMgr.stopOwner(owner, grace: _stopGrace));
    }
  }

  /// Games and packages the previous version left behind while the library is still being read.
  void _stopWaiting(Set<String> parts) {
    if (parts.contains('free')) _freeWaiting = null;
    final waiting = _handoffWaiting;
    if (waiting == null) return;
    bool ours(String mode) => parts.contains(mode == 'achievements' ? 'achievements' : 'playtime');
    for (final j in waiting.jobs.where((j) => ours(j.mode))) {
      try {
        File(j.stopFile).writeAsStringSync('stop');
      } catch (_) {}
      if (Handoff.sameProcess(j.pid, j.created)) _stopOrphans.add(j);
    }
    _handoffWaiting = HandoffData(
      edition: waiting.edition,
      oldPid: waiting.oldPid,
      created: waiting.created,
      versionFrom: waiting.versionFrom,
      jobs: [for (final j in waiting.jobs) if (!ours(j.mode)) j],
      modes: [for (final m in waiting.modes) if (!parts.contains(m)) m],
      extra: {for (final e in waiting.extra.entries) if (e.key != 'free' || !parts.contains('free')) e.key: e.value},
    );
    _takeover = {for (final e in _takeover.entries) if (!parts.contains(e.key)) e.key: e.value};
  }

  /// Ends [which]. [forget]: the next autostart does not carry on with it.
  Future<void> _stopParts(List<String> which, {bool hold = true, bool forget = true, Duration grace = const Duration(seconds: 3)}) async {
    final parts = which.toSet();
    _addLog('⏹ ${stopT('stopall_btn')}', tag: 'stop');
    DebugLogger.instance.info('stop', 'parts ${parts.join(', ')}; now ${_stopCounts()}');
    for (final part in parts) {
      _stopMarks[part] = (_stopMarks[part] ?? 0) + 1;
    }
    if (hold) _stopHold.begin(parts, _stopOpts, _stopSeconds);
    _stopUntil = _stopSeconds + 45;
    _stopFresh = {...parts};
    _stopGrace = grace;
    _stopWaiting(parts);
    if (forget) {
      for (final mode in const ['playtime', 'achievements']) {
        if (parts.contains(mode)) unawaited(Autostart.markStopped(_dataDir, mode));
      }
    }
    setState(() {
      // The loops first, they would fill the places again.
      if (parts.contains('playtime')) {
        _playtimeRunning = _playtimeStandby = false;
        for (final g in _games) {
          if (g.state == GameRunState.running) g.state = GameRunState.queued;
        }
      }
      if (parts.contains('achievements')) _achRunning = _achStandby = false;
      if (parts.contains('free')) _freeRunning = false;
      if (parts.contains('scans')) {
        _scanningFreeStore = false;
        _catalogStop = _catalogPricesStop = true;
        _profileScanAgain = false;
      }
    });
    if (parts.contains('cards')) _cardFarmer?.stop();
    if (parts.contains('tools')) {
      _marketDesk?.stop();
      _packs.stop();
      for (final run in FactRun.active) {
        run.halt();
      }
    }
    if (parts.contains('events')) _events.stop();
    if (parts.contains('scans')) _packages.halt();
    if (parts.contains('pictures')) {
      _storePictures.held = true; // for one look at least; the timer sets it again as the options want
      unawaited(_storePictures.tick());
    }
    for (final (part, owner) in const [('playtime', 'idle'), ('achievements', 'achievements'), ('cards', 'cards'), ('tools', 'test')]) {
      if (parts.contains(part)) await _workerMgr.stopOwner(owner, grace: grace);
    }
    if (mounted && !_disposed) _stopShow();
  }

  /// The question before it, if the options want one.
  Future<bool> _stopAgreed(String option, String key, String title, List<String> parts) async {
    final counts = _stopCounts();
    if (!stopMustAsk(_stopOpts[option], running: parts.any((x) => counts[x]! > 0))) return true;
    if (DesktopShell.supported && _desktop.inTray) await _desktop.showWindow(); // it needs a window behind it
    if (!mounted) return false;
    return _confirm(title: stopT(title), message: stopT(key, {'parts': _stopNames()}), okLabel: stopT(title), danger: true);
  }

  @override
  Future<void> stopEverything() async {
    if (_stopQuitting || _disposed) return;
    if (!await _stopAgreed('stop_all_ask', 'stopall_ask', 'stopall_btn', _stopChosen)) return;
    if (!_stopQuitting && mounted) await _stopParts(_stopChosen);
  }

  /// Everything ends, is saved, and no process of ours is left; then the program closes by itself.
  @override
  Future<void> stopEverythingAndQuit() async {
    if (_stopQuitting || _closingForUpdate || _disposed) return;
    if (!await _stopAgreed('stop_quit_ask', 'stopall_quit_ask', 'stopall_quit_btn', kStopParts)) return;
    if (_stopQuitting || _closingForUpdate || !mounted) return;
    setState(() => _stopQuitting = true);
    _stopNow = false;
    final wait = Duration(seconds: _stopOpts['stop_quit_wait_seconds']! as int);
    var server = false;
    if (_stopOpts['stop_quit_server'] == true) {
      final other = ServerMode.find(_dataDir);
      server = other != null;
      unawaited(other?.end(wait).whenComplete(() => server = false));
    }
    int left() => _stopSum() + (server ? 1 : 0);
    _stopLeft.value = math.max(1, left());
    if (!(DesktopShell.supported && _desktop.inTray)) {
      unawaited(showDialog<void>(
        context: context,
        barrierDismissible: false,
        builder: (_) => StopQuitDialog(
            palette: AppPalette.of(widget.preset), left: _stopLeft, onNow: () => _stopNow = true),
      ));
    }
    await _stopParts(kStopParts, hold: false, forget: _stopOpts['stop_quit_resume'] != true, grace: wait);
    final until = _stopSeconds + wait.inSeconds + 10;
    while (left() > 0 && !_stopNow && _stopSeconds < until) {
      await Future<void>.delayed(const Duration(milliseconds: 200));
      if (!mounted || _disposed) return;
      _stopLeft.value = math.max(1, left());
    }
    _workerMgr.killAll();
    for (final j in _stopOrphans) {
      if (Handoff.sameProcess(j.pid, j.created)) Handoff.killPid(j.pid);
    }
    if (!DesktopShell.supported) return; // a test: there is no window to close
    _historyTick();
    try {
      await _history.flush().timeout(const Duration(seconds: 3));
      await _eta.save(_userConfig.dataDirPath).timeout(const Duration(seconds: 3));
      if (_usingRealSteam) await ConfigStore.savePatch(const {}).timeout(const Duration(seconds: 5)); // behind every open write
      await _remote?.stop().timeout(const Duration(seconds: 2));
      await _ai.stop().timeout(const Duration(seconds: 2));
    } catch (e) {
      DebugLogger.instance.warn('stop', 'while closing: $e');
    }
    DebugLogger.instance.info('stop', 'everything has stopped, closing');
    try {
      await _desktop.quit();
    } catch (_) {}
    exit(0);
  }

  Future<void> _accStopAll() async {
    if (_playtimeRunning) await _togglePlaytimeBatch();
    if (_achRunning) await _toggleAchBatch();
    _cardFarmer?.stop();
    _events.stop();
    if (_freeRunning) await _toggleFreeAutoClaim();
    _scanningFreeStore = false;
  }

  Future<void> _accSwitch(SteamAccount a, {required bool listsOnly}) async {
    if (_accBlocked()) return;
    if (_accOpts.on('account_confirm')) {
      final ok = await _confirm(
        title: accT('acc_title'),
        message: accT(listsOnly ? 'acc_confirm_lists' : 'acc_confirm', {'name': a.name}),
      );
      if (!ok || !mounted || _accBusy) return;
    }
    var modes = _accRunning;
    final marks = Map.of(_stopMarks); // "Stop everything" while the library loads calls the start off
    setState(() => _accBusy = true);
    _phoneLogin.stop();
    _workerMgr.blocked = true;
    AccOutcome out;
    try {
      _accSay(accT(modes.isEmpty ? 'acc_busy' : 'acc_stopping'));
      await _accStopAll();
      const owners = ['idle', 'achievements', 'cards', 'test'];
      for (final owner in owners) {
        await _workerMgr.stopOwner(owner);
      }
      bool waiting() =>
          owners.any((o) => _workerMgr.activeCountForOwner(o) > 0) ||
          _accRunning.isNotEmpty || _events.running || _freeLoopActive || _freeWatchBusy || _loginActive || _loadingSteam;
      final until = DateTime.now().add(const Duration(seconds: 90));
      while (waiting() && DateTime.now().isBefore(until)) {
        await Future<void>.delayed(const Duration(milliseconds: 300));
        if (!mounted || _disposed) return;
      }
      if (waiting()) {
        _accSay(accT('acc_stop_timeout'));
        return;
      }
      final (accounts, old) = await _accLoad();
      final steam = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
      if (listsOnly) {
        try {
          await ProfileStore(_dataDir).swap(old, a.steamId, parts: _accOpts.parts, modes: modes);
          out = AccOutcome('lists', account: a);
        } catch (e) {
          out = AccOutcome('profile_failed', account: a, detail: '$e');
        }
      } else if (steam == null || accounts.isEmpty) {
        out = AccOutcome('steam_not_found', account: a);
      } else {
        out = await AccountSwitcher(steam.path, _dataDir, _accOpts).switchTo(a.steamId,
            old: old, modes: modes, onStep: (s) => _accSay(accT('acc_step_$s', {'name': a.name})));
      }
      if (!mounted || _disposed) return;
      await _accReload(); // also after a failure: the files were put back
    } finally {
      _workerMgr.blocked = false;
      if (mounted && !_disposed) {
        setState(() {
          _accBusy = false;
          _accGen++;
        });
      }
    }
    if (!mounted || _disposed) return;
    final text = accT('acc_res_${out.code}', {'name': a.name, 'detail': out.detail});
    _accSay(text);
    _showToast(text);
    if (!listsOnly && !out.switched) return;
    if (_userConfig.apiKey.isEmpty) _addLog(accT('acc_new_key'), tag: 'accounts');
    // Never start anything on an account nobody confirmed.
    if (_accOpts.after == 'none' || !const {'lists', 'ok'}.contains(out.code)) return;
    if (_accOpts.after == 'last') modes = await ProfileStore(_dataDir).lastModes(a.steamId);
    for (final m in const ['playtime', 'achievements', 'cards', 'free']) {
      if (modes.contains(m) && _usingRealSteam && !_stoppedSince(marks, m)) await _schedStart(m);
    }
  }

  /// Files -> memory and form. What this window knew about the previous account is dropped.
  Future<void> _accReload() async {
    for (final name in const ['config.json', 'done.json', 'achievements_done.json', 'claimed_free.json', 'free_watch.json']) {
      SafeStore.forget(SteamPaths.join([_dataDir, name]));
    }
    _accActive = await ProfileStore(_dataDir).active();
    _flTries.clear();
    Family.reset(); // the other account may be in another family
    _byHand.clear();
    setState(() {
      _games = [];
      _keptGames = null;
      _freePackages = [];
      _doneIds.clear();
      _achDoneIds.clear();
      _achFailedIds.clear();
      _ptStartMinutes.clear();
      _libraryOwnedIds = {};
      _loginRestoreTried = false;
      _lastAutoRefresh = null;
    });
    await _loadRealSteamLibrary(silentIfEmpty: true);
    if (!mounted || _disposed) return;
    // An empty library leaves the form alone – it must never keep the other account's login.
    final c = _userConfig;
    _apiKeyCtrl.text = c.apiKey;
    _steamIdCtrl.text = c.steamId;
    _freeSessionIdCtrl.text = c.freeSessionId;
    _freeLoginSecureCtrl.text = c.freeSteamLoginSecure;
    _excludedCtrl.text = (c.excluded.toList()..sort()).join(', ');
    _extraAppIdsCtrl.text = c.extraAppIds.join(', ');
  }

  /// The Python app shares these files: follow it when it switched.
  Future<void> _accFollow() async {
    final now = DateTime.now();
    if (_accBusy || _disposed || !mounted || !_usingRealSteam || _loadingSteam) return;
    if (_accNextCheck != null && now.isBefore(_accNextCheck!)) return;
    _accNextCheck = now.add(const Duration(seconds: 10));
    final store = ProfileStore(_dataDir);
    if (store.busy) return; // the other app is in the middle of it
    final active = await store.active();
    if (active.isEmpty || active == _accActive || _accBusy || !mounted) return;
    if (_accRunning.isNotEmpty) {
      await _accStopAll(); // what runs belongs to the other account; load once it ended
      return;
    }
    await _accReload();
    if (!mounted || _disposed) return;
    final (accounts, _) = await _accLoad();
    final name = accounts.where((a) => a.steamId == active).map((a) => a.name).followedBy([active]).first;
    setState(() => _accGen++);
    _accSay(accT('acc_external', {'name': name}));
  }

  // -- Playing on another device (v3.9.5) --------------------------------------
  /// Text of this feature (same texts as the Python app); fills named placeholders.
  String odT(String key, [Map<String, Object?> args = const {}]) {
    var s = tr(kOdDe[key] ?? key);
    args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
    return s;
  }

  /// The functions that wait because a game runs on another device.
  Set<String> get _odPaused =>
      _odWatcher.active && _odOpts.enabled && _odOpts.action == 'pause' ? _odOpts.modes.toSet() : const {};

  /// Brings all runners in line with [_odPaused]; [before] is its value before the change.
  void _odApply(Set<String> before) {
    if (!mounted || _disposed) return;
    final now = _odPaused;
    setState(() {});
    if (now.contains('playtime') && !before.contains('playtime')) unawaited(_workerMgr.stopOwner('idle'));
    if (now.contains('achievements') && !before.contains('achievements')) unawaited(_workerMgr.stopOwner('achievements'));
    _cardFarmer?.setPaused(_cardsPaused);
    if (before.contains('playtime') && !now.contains('playtime') && _playtimeRunning) unawaited(_pumpPlaytimeSlots());
  }

  Future<void> _checkOtherDevice() async {
    if (_disposed || !mounted || !_usingRealSteam) return;
    if (!_odOpts.enabled || !(_playtimeRunning || _achRunning || _cardFarmer != null)) {
      _odNextCheck = null; // look right away when the next run starts
      _odBlind = '';
      if (_odWatcher.active) {
        final before = _odPaused;
        _odWatcher.reset();
        _odApply(before);
      }
      return;
    }
    _odProber.remember(_odOwn()); // also those that end before the next question
    if (_cardFarmer != null && _cardFarmer!.paused != _cardsPaused) _cardFarmer!.setPaused(_cardsPaused);
    final now = DateTime.now();
    if (_odBusy || (_odNextCheck != null && now.isBefore(_odNextCheck!))) return;
    _odNextCheck = now.add(Duration(seconds: _odOpts.checkSeconds));
    await _odProbe();
  }

  /// The games this program runs right now.
  Set<int> _odOwn() => {
        for (final owner in const ['idle', 'achievements', 'cards', 'test']) ..._workerMgr.runningAppIdsForOwner(owner),
      };

  Future<void> _odProbe() async {
    if (_odBusy) return;
    _odBusy = true;
    OdResult res;
    try {
      final cfg = _userConfig;
      final ours = _odOwn();
      res = await _odProber.probe(
        _odOpts,
        apiKey: cfg.apiKey,
        steamId: await _wishSteamId(),
        sessionId: cfg.freeSessionId,
        loginSecure: cfg.freeSteamLoginSecure,
        ours: ours,
        ignored: PlayDetect.parseIgnoreList(_pauseIgnoreCtrl.text),
      );
    } catch (e) {
      DebugLogger.instance.warn('app', 'other device check failed: ${e.runtimeType}');
      res = OdResult(states: {for (final s in kOdSources) s: OdState.error});
    } finally {
      _odBusy = false;
    }
    if (mounted && !_disposed) _odResult(res);
  }

  String _odGame(int appid, String name) =>
      name.isNotEmpty ? name : (appid == 0 ? odT('od_nonsteam_game') : _gameName(appid));

  String _odGames(List<OdHit> hits) => hits
      .map((h) => odT('od_on', {'game': _odGame(h.appid, h.name), 'device': h.device.isEmpty ? odT('od_elsewhere') : h.device}))
      .join(', ');

  String _odStates(OdResult res) => [
        for (final s in kOdSources)
          if (res.states[s] != null) '${odT('od_src_$s')}: ${odT(kOdStateKey[res.states[s]]!)}',
      ].join(' · ');

  void _odResult(OdResult res) {
    setState(() {
      _odLines = [
        if (res.hits.isNotEmpty) odT('od_found', {'games': _odGames(res.hits)}) else if (res.answered.isNotEmpty) odT('od_none'),
        _odStates(res),
        for (final d in res.devices)
          '• ${d.name}${d.here ? ' (${odT('od_this_pc')})' : ''}: '
              '${!d.reachable ? odT('od_state_error') : d.games.isEmpty ? odT('od_idle') : d.games.take(5).map((g) => _odGame(g.appid, g.name)).join(', ') + (d.games.length > 5 ? ' … +${d.games.length - 5}' : '')}',
      ];
    });
    _odRenew(res);
    if (!_odOpts.enabled || !(_playtimeRunning || _achRunning || _cardFarmer != null)) return;
    final blind = res.answered.isNotEmpty || res.states.containsValue(OdState.error) ? '' : _odStates(res);
    if (blind.isNotEmpty && blind != _odBlind) _addLog(odT('od_blind', {'reason': blind}), tag: 'app');
    _odBlind = blind;
    final before = _odPaused;
    final action = _odWatcher.update(res, resumeMinutes: _odOpts.resumeMinutes, errorMinutes: _odOpts.errorMinutes);
    if (action == OdAction.none) return;
    _odApply(before);
    final pausing = _odOpts.action == 'pause';
    if (action == OdAction.pause) {
      final games = _odGames(_odWatcher.hits);
      _addLog(odT(pausing ? 'od_paused' : 'od_noticed', {'games': games}), tag: 'app');
      if (pausing) _showToast('⏸ ${odT('od_paused_status', {'games': games})}');
    } else if (pausing) {
      final text = action == OdAction.resume ? odT('od_resumed') : odT('od_gave_up', {'minutes': _odOpts.errorMinutes});
      _addLog(text, tag: 'app');
      _showToast('▶ $text');
    }
  }

  /// An expired login is renewed from the Mini-Browser profile, at most every six hours.
  void _odRenew(OdResult res) {
    final now = DateTime.now();
    if (res.states['devices'] != OdState.denied || _loginActive || (_odRenewAt != null && now.isBefore(_odRenewAt!))) return;
    _odRenewAt = now.add(const Duration(hours: 6));
    unawaited(_restoreLoginFromProfile(renew: true));
  }

  void _odSet(Map<String, dynamic> patch) {
    final before = _odPaused;
    _odOpts = _odOpts.patched(patch);
    _saveUiPref(_odOpts.toConfig());
    final soon = DateTime.now().add(Duration(seconds: _odOpts.checkSeconds));
    if (_odNextCheck != null && _odNextCheck!.isAfter(soon)) _odNextCheck = soon;
    _odApply(before);
  }

  void _odShowNumbers() {
    final cfg = _odOpts.toConfig();
    _odNumCtrl.forEach((k, c) => c.text = '${cfg[k]}');
  }

  /// Takes over the number fields; they show the stored (clamped) value afterwards.
  void _odSaveNumbers() {
    FocusManager.instance.primaryFocus?.unfocus();
    final cfg = _odOpts.toConfig();
    if (_odNumCtrl.entries.any((e) => '${cfg[e.key]}' != e.value.text)) {
      _odSet({for (final e in _odNumCtrl.entries) e.key: e.value.text});
      _odShowNumbers();
    }
  }

  Future<void> _odTest() async {
    if (_odBusy) return;
    setState(() => _odLines = [odT('od_testing')]);
    await _odProbe();
  }

  Widget _otherDeviceSettingsCard(AppPalette p) {
    final small = TextStyle(color: p.muted, fontSize: 11.5);
    final text = TextStyle(color: p.text, fontSize: 12.5);
    Widget check(String key, String label, bool value, void Function(bool) onChanged) => Row(children: [
          Checkbox(key: ValueKey(key), value: value, onChanged: (v) => onChanged(v ?? false)),
          Flexible(child: Text(label, style: text)),
        ]);
    Widget number(String key, String label) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 3),
          child: Row(children: [
            SizedBox(
              width: 76,
              child: TextField(
                key: ValueKey(key),
                controller: _odNumCtrl[key],
                keyboardType: TextInputType.number,
                style: text,
                decoration: const InputDecoration(isDense: true),
                onSubmitted: (_) => _odSaveNumbers(),
                onTapOutside: (_) => _odSaveNumbers(),
              ),
            ),
            const SizedBox(width: 10),
            Flexible(child: Text(label, style: text)),
          ]),
        );
    return _settingsCard(p, '🎮 ${odT('od_title')}', [
      Row(children: [
        Switch(
          key: const ValueKey('other_device_enabled'),
          value: _odOpts.enabled,
          onChanged: (v) => _odSet({'other_device_enabled': v}),
        ),
        const SizedBox(width: 6),
        Flexible(child: Text(odT('od_enable'), style: text)),
      ]),
      const SizedBox(height: 4),
      Text(odT('od_hint'), style: small),
      const SizedBox(height: 6),
      Wrap(crossAxisAlignment: WrapCrossAlignment.center, spacing: 10, runSpacing: 4, children: [
        Text(odT('od_action'), style: text),
        ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 340),
          child: DropdownButton<String>(
            isExpanded: true,
            value: _odOpts.action,
            dropdownColor: p.surface,
            style: text,
            items: [
              for (final a in kOdActions)
                DropdownMenuItem(value: a, child: Text(odT('od_action_$a'), overflow: TextOverflow.ellipsis)),
            ],
            onChanged: (v) => _odSet({'other_device_action': v}),
          ),
        ),
        OutlinedButton.icon(
          key: const ValueKey('other_device_test'),
          onPressed: () => unawaited(_odTest()),
          icon: const Icon(Icons.search_rounded, size: 16),
          label: Text(odT('od_test')),
        ),
      ]),
      for (final line in _odLines) Text(line, style: TextStyle(color: p.accent, fontSize: 12)),
      const SizedBox(height: 6),
      InkWell(
        key: const ValueKey('other_device_advanced'),
        onTap: () => setState(() => _odAdvanced = !_odAdvanced),
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 4),
          child: Text('${tr('Erweitert')} ${_odAdvanced ? '▾' : '▸'}',
              style: TextStyle(color: p.accent, fontWeight: FontWeight.w700, fontSize: 12.5)),
        ),
      ),
      if (_odAdvanced) ...[
        check('other_device_devices', odT('od_devices'), _odOpts.devices, (v) => _odSet({'other_device_devices': v})),
        check('other_device_profile', odT('od_profile'), _odOpts.profile, (v) => _odSet({'other_device_profile': v})),
        check('other_device_nonsteam', odT('od_nonsteam'), _odOpts.nonsteam, (v) => _odSet({'other_device_nonsteam': v})),
        const SizedBox(height: 4),
        Text(odT('od_modes'), style: small),
        for (final m in kOdModes)
          check('other_device_mode_$m', _schedModeName(m), _odOpts.modes.contains(m), (v) {
            _odSet({
              'other_device_modes': [
                for (final x in kOdModes)
                  if (x == m ? v : _odOpts.modes.contains(x)) x,
              ],
            });
          }),
        number('other_device_check_seconds', odT('od_check_seconds')),
        number('other_device_resume_minutes', odT('od_resume_minutes')),
        number('other_device_error_minutes', odT('od_error_minutes')),
        const SizedBox(height: 4),
        TextField(
          key: const ValueKey('other_device_skip_devices'),
          controller: _odSkipCtrl,
          style: text,
          decoration: InputDecoration(isDense: true, labelText: odT('od_skip_devices')),
          onChanged: (v) => _odSet({'other_device_skip_devices': v}),
        ),
        const SizedBox(height: 4),
        Text(odT('od_skip_hint'), style: small),
      ],
    ]);
  }

  // -- Idle schedules (v3.8.1) -------------------------------------------------
  /// Why [mode] waits, for the remotes (v4.3.5): the same words as in the Python program; '' = it does not.
  String _pauseReason(String mode) => pauseReason(mode,
      ownPlay: _ownPlayPaused, other: _odPaused, schedule: _schedPaused);
  bool _modePaused(String mode) => _ownPlayPaused || _odPaused.contains(mode) || _schedPaused.contains(mode);
  bool get _ptPaused => _modePaused('playtime');
  bool get _achPaused => _modePaused('achievements');
  bool get _cardsPaused => _modePaused('cards');
  /// The most games Playtime may ever use, and the number right now.
  int get _ptSlotsMax => SlotShare.isOn(_shareOpts)
      ? _pl.sharedSlots(SlotShare.playtimeSlots(_shareOpts, _playtimeSlots))
      : _pl.slots(_playtimeSlots);
  int get _ptSlotsNow {
    final base = SlotShare.isOn(_shareOpts) ? _pl.sharedSlots(_sharePlaytimePlaces) : _pl.slots(_playtimeSlots);
    return _schedPtCap > 0 ? math.min(base, _schedPtCap) : base;
  }

  int get _achSlotsNow => _schedAchCap > 0 ? math.min(_achSlots, _schedAchCap) : _achSlots;

  String _schedModeName(String mode) => switch (mode) {
        'playtime' => tr('Spielzeit'),
        'achievements' => tr('Achievements'),
        'cards' => tr('Sammelkarten'),
        _ => tr('Free Packages'),
      };

  List<String> get _schedDayNames => tr('Mo,Di,Mi,Do,Fr,Sa,So').split(',');

  String _schedDescribe(ScheduleRule r) => scheduleDescribe(
        r,
        dayNames: _schedDayNames,
        modeNames: {for (final m in kScheduleModes) m: _schedModeName(m)},
        everyDay: tr('jeden Tag'),
        noDays: tr('kein Tag'),
        wholeDay: tr('ganztags'),
        noModes: tr('keine Funktion'),
        parallel: (n) => tr('max. {0} gleichzeitig', [n]),
      );

  String _schedWhen(DateTime? t) {
    if (t == null) return tr('nie (kein Wechsel in den nächsten 8 Tagen)');
    final now = DateTime.now();
    final today = DateTime(now.year, now.month, now.day);
    final day = DateTime(t.year, t.month, t.day);
    final hm = '${t.hour.toString().padLeft(2, '0')}:${t.minute.toString().padLeft(2, '0')}';
    if (day == today) return tr('heute {0}', [hm]);
    if (day == today.add(const Duration(days: 1))) return tr('morgen {0}', [hm]);
    return '${_schedDayNames[t.weekday - 1]} ${t.day.toString().padLeft(2, '0')}.${t.month.toString().padLeft(2, '0')}. $hm';
  }

  bool _schedRunning(String mode) => switch (mode) {
        'playtime' => _playtimeRunning,
        'achievements' => _achRunning,
        'cards' => _cardFarmer != null,
        _ => _freeRunning,
      };

  Future<void> _schedStart(String mode) async {
    if (_schedRunning(mode) || _loadingSteam) return;
    try {
      switch (mode) {
        case 'playtime':
          await _togglePlaytimeBatch();
        case 'achievements':
          await _toggleAchBatch(confirmed: true);
        case 'cards':
          await _startCardFarming();
        default:
          await _toggleFreeAutoClaim();
      }
    } catch (e) {
      _addLog(tr('🕒 Zeitplan: {0}', ['$e']), tag: 'schedule', severity: 'warn');
    }
  }

  Future<void> _schedStop(String mode) async {
    if (!_schedRunning(mode)) return;
    try {
      switch (mode) {
        case 'playtime':
          await _togglePlaytimeBatch();
        case 'achievements':
          await _toggleAchBatch();
        case 'cards':
          _cardFarmer?.stop();
        default:
          await _toggleFreeAutoClaim();
      }
    } catch (e) {
      _addLog(tr('🕒 Zeitplan: {0}', ['$e']), tag: 'schedule', severity: 'warn');
    }
  }

  /// Every 15 seconds: which function may run now? Pauses, stops, starts and caps them.
  Future<void> _checkSchedule() async {
    if (_disposed || !mounted || _accBusy) return;
    final now = DateTime.now();
    if (!_schedEnabled || _schedRules.isEmpty) {
      _schedWatcher.reset();
      if (_schedPaused.isNotEmpty || _schedPtCap != 0 || _schedAchCap != 0) {
        final hadPause = _schedPaused.isNotEmpty;
        setState(() {
          _schedPaused = {};
          _schedPtCap = 0;
          _schedAchCap = 0;
        });
        _cardFarmer?.setPaused(_cardsPaused);
        if (_playtimeRunning) unawaited(_pumpPlaytimeSlots());
        if (hadPause) _addLog(tr('🕒 Zeitpläne ausgeschaltet – pausierte Funktionen laufen weiter.'), tag: 'schedule');
      }
      return;
    }
    final first = _schedFirst;
    _schedFirst = false;
    for (final (mode, allowed) in _schedWatcher.check(_schedRules, now, reportStart: first)) {
      final o = _schedModes[mode] ?? scheduleDefaultModeOptions()[mode]!;
      final name = _schedModeName(mode);
      final when = _schedWhen(scheduleNextChange(_schedRules, mode, now));
      if (allowed) {
        if (!first && _schedLog) {
          _addLog(tr('🕒 Zeitplan: {0} darf jetzt laufen (bis {1}).', [name, when]), tag: 'schedule');
        }
        if (o.autoStart && !_schedRunning(mode) && !_holds(mode)) {
          _addLog(tr('🕒 Zeitplan: starte {0}.', [name]), tag: 'schedule');
          await _schedStart(mode);
        }
      } else if (!first) {
        if (_schedLog) {
          _addLog(tr('🕒 Zeitplan: {0} ist jetzt außerhalb seiner Zeit (wieder erlaubt {1}).', [name, when]), tag: 'schedule');
        }
        if (o.outside == 'stop' && _schedRunning(mode)) {
          _addLog(tr('🕒 Zeitplan: stoppe {0}.', [name]), tag: 'schedule');
          await _schedStop(mode);
        }
      }
    }
    if (_disposed || !mounted) return;
    final paused = <String>{
      for (final m in kSchedulePausable)
        if ((_schedModes[m]?.outside ?? 'pause') == 'pause' && !scheduleIsAllowed(_schedRules, m, now)) m,
    };
    final ptCap = _schedApplyParallel ? scheduleParallelLimit(_schedRules, 'playtime', now) : 0;
    final achCap = _schedApplyParallel ? scheduleParallelLimit(_schedRules, 'achievements', now) : 0;
    final newly = paused.difference(_schedPaused);
    final released = _schedPaused.difference(paused);
    setState(() {
      _schedPaused = paused;
      _schedPtCap = ptCap;
      _schedAchCap = achCap;
    });
    if (newly.contains('playtime')) unawaited(_workerMgr.stopOwner('idle'));
    if (newly.contains('achievements')) unawaited(_workerMgr.stopOwner('achievements'));
    _cardFarmer?.setPaused(_cardsPaused);
    for (final m in newly) {
      if (_schedRunning(m)) {
        _showToast(tr('⏸ Zeitplan: {0} pausiert bis {1}', [_schedModeName(m), _schedWhen(scheduleNextChange(_schedRules, m, now))]));
      }
    }
    if (released.contains('playtime') && _playtimeRunning) unawaited(_pumpPlaytimeSlots());
  }

  void _schedSave() {
    _saveUiPref({
      'schedule_enabled': _schedEnabled,
      'schedule_rules': [for (final r in _schedRules) r.toJson()],
      'schedule_modes': scheduleModeOptionsToJson(_schedModes),
      'schedule_log': _schedLog,
      'schedule_apply_parallel': _schedApplyParallel,
    });
    // A change in the settings is not a switch in time: take the new state as the baseline.
    _schedWatcher.reset();
    _schedWatcher.check(_schedRules, DateTime.now());
    _schedFirst = false;
    unawaited(_checkSchedule());
  }

  List<String> _schedStatusLines() {
    if (!_schedEnabled) return [tr('Zeitpläne sind aus – alles läuft, wann immer du es startest.')];
    if (_schedRules.isEmpty) return [tr('Noch keine Regeln – lege eine an oder nimm eine Vorlage.')];
    final now = DateTime.now();
    return [
      for (final m in kScheduleModes)
        if (!scheduleHasRules(_schedRules, m))
          tr('{0}: keine Regeln, immer erlaubt', [_schedModeName(m)])
        else if (scheduleIsAllowed(_schedRules, m, now))
          tr('✅ {0}: jetzt erlaubt · wechselt {1}', [_schedModeName(m), _schedWhen(scheduleNextChange(_schedRules, m, now))]) +
              ((m == 'playtime' || m == 'achievements') && _schedApplyParallel && scheduleParallelLimit(_schedRules, m, now) > 0
                  ? ' · ${tr('max. {0} gleichzeitig', [scheduleParallelLimit(_schedRules, m, now)])}'
                  : '')
        else
          tr('⏸ {0}: jetzt nicht erlaubt · wieder erlaubt {1}', [_schedModeName(m), _schedWhen(scheduleNextChange(_schedRules, m, now))]),
    ];
  }

  String _schedOutsideLabel(String o) => switch (o) {
        'pause' => tr('pausieren, später weiter (empfohlen)'),
        'stop' => tr('ganz stoppen'),
        _ => tr('weiterlaufen (Plan nur anzeigen)'),
      };

  String _schedPresetLabel(String key) => switch (key) {
        'nights' => tr('Nachts 22:00–08:00 (empfohlen)'),
        'workdays_daytime' => tr('Werktags 08:00–17:00 (während der Arbeit)'),
        'weekend' => tr('Wochenende ganztags'),
        _ => tr('Abends 18:00–23:00 sperren (du spielst selbst)'),
      };

  Widget _scheduleSettingsCard(AppPalette p) {
    final small = TextStyle(color: p.muted, fontSize: 11.5);
    final text = TextStyle(color: p.text, fontSize: 12.5);
    return _settingsCard(p, tr('🕒 Idle-Zeitpläne'), [
      Text(
        tr('Lege selbst fest, wann welche Funktion laufen darf – z. B. Spielzeit nur nachts, Karten nur am Wochenende, abends nichts, wenn du zu Hause bist. Nichts ist vorgegeben: beliebig viele Regeln. Die Vorlagen sind nur Vorschläge.'),
        style: small,
      ),
      const SizedBox(height: 6),
      Row(children: [
        Switch(
          key: const ValueKey('schedule_enabled'),
          value: _schedEnabled,
          onChanged: (v) {
            setState(() => _schedEnabled = v);
            _schedSave();
          },
        ),
        Text(tr('Idle-Zeitpläne verwenden'), style: text),
      ]),
      const SizedBox(height: 4),
      for (final line in _schedStatusLines()) Text(line, style: TextStyle(color: p.accent, fontSize: 12)),
      const SizedBox(height: 10),
      Text(tr('Regeln (von oben nach unten; eine „Sperren“-Regel gewinnt immer gegen „Erlauben“):'), style: small),
      const SizedBox(height: 4),
      for (var i = 0; i < _schedRules.length; i++) _schedRuleTile(p, i),
      Wrap(spacing: 8, runSpacing: 6, children: [
        OutlinedButton.icon(
          key: const ValueKey('schedule_add'),
          onPressed: _schedRules.length >= kScheduleMaxRules ? null : () => unawaited(_schedEdit(null)),
          icon: const Icon(Icons.add_rounded, size: 16),
          label: Text(tr('Neue Regel')),
        ),
        PopupMenuButton<String>(
          tooltip: tr('Vorlage'),
          onSelected: (k) {
            final tmpl = ScheduleRule.fromJson({...kSchedulePresets[k]!, 'name': _schedPresetLabel(k), 'modes': kScheduleModes})!;
            unawaited(_schedEdit(null, template: tmpl));
          },
          itemBuilder: (_) => [
            for (final k in kSchedulePresets.keys) PopupMenuItem(value: k, child: Text(_schedPresetLabel(k))),
          ],
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
            child: Text('📋 ${tr('Vorlage')}', style: TextStyle(color: p.accent, fontWeight: FontWeight.w700, fontSize: 12.5)),
          ),
        ),
      ]),
      const SizedBox(height: 12),
      Text(tr('Pro Funktion'), style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w800)),
      const SizedBox(height: 4),
      for (final m in kScheduleModes)
        Wrap(crossAxisAlignment: WrapCrossAlignment.center, spacing: 10, runSpacing: 2, children: [
          SizedBox(width: 120, child: Text(_schedModeName(m), style: text)),
          Text(tr('Außerhalb der erlaubten Zeit …'), style: small),
          // Bounded and expanded so long translations shrink with an ellipsis instead of overflowing.
          ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 320),
            child: DropdownButton<String>(
              isExpanded: true,
              value: _schedModes[m]?.outside ?? 'pause',
              dropdownColor: p.surface,
              style: text,
              items: [
                for (final o in kScheduleOutside)
                  if (o != 'pause' || kSchedulePausable.contains(m))
                    DropdownMenuItem(value: o, child: Text(_schedOutsideLabel(o), overflow: TextOverflow.ellipsis)),
              ],
              onChanged: (v) {
                if (v == null) return;
                setState(() => _schedModes = {..._schedModes, m: ScheduleModeOption(outside: v, autoStart: _schedModes[m]?.autoStart ?? false)});
                _schedSave();
              },
            ),
          ),
          Row(mainAxisSize: MainAxisSize.min, children: [
            Checkbox(
              value: _schedModes[m]?.autoStart ?? false,
              onChanged: (v) {
                setState(() => _schedModes = {
                      ..._schedModes,
                      m: ScheduleModeOption(outside: _schedModes[m]?.outside ?? 'pause', autoStart: v ?? false),
                    });
                _schedSave();
              },
            ),
            Flexible(child: Text(tr('Zu Beginn der Zeit selbst starten'), style: small)),
          ]),
        ]),
      Text(
        tr('Eine Funktion ohne eigene Regeln darf immer laufen. Free Packages lässt sich mitten im Einlösen nicht pausieren, deshalb wird es dann gestoppt.'),
        style: small,
      ),
      const SizedBox(height: 6),
      InkWell(
        onTap: () => setState(() => _schedAdvanced = !_schedAdvanced),
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 4),
          child: Text('${tr('Erweitert')} ${_schedAdvanced ? '▾' : '▸'}',
              style: TextStyle(color: p.accent, fontWeight: FontWeight.w700, fontSize: 12.5)),
        ),
      ),
      if (_schedAdvanced) ...[
        Row(children: [
          Checkbox(
            value: _schedLog,
            onChanged: (v) {
              setState(() => _schedLog = v ?? true);
              _schedSave();
            },
          ),
          Flexible(child: Text(tr('Jeden Wechsel ins Protokoll schreiben (empfohlen)'), style: text)),
        ]),
        Row(children: [
          Checkbox(
            value: _schedApplyParallel,
            onChanged: (v) {
              setState(() => _schedApplyParallel = v ?? true);
              _schedSave();
            },
          ),
          Flexible(child: Text(tr('Regeln dürfen „gleichzeitig“ verringern (empfohlen)'), style: text)),
        ]),
        Text(
          tr('So wird entschieden: Es zählen nur Regeln, die an sind, die Funktion nennen und innerhalb ihrer Daten liegen. In einer „Sperren“-Regel läuft die Funktion nie. Gibt es mindestens eine „Erlauben“-Regel, läuft sie nur in einer davon. Ein Fenster über Mitternacht (22:00–06:00) gehört zu dem Tag, an dem es beginnt. Geprüft wird alle 15 Sekunden.'),
          style: small,
        ),
      ],
    ]);
  }

  Widget _schedRuleTile(AppPalette p, int i) {
    final r = _schedRules[i];
    return Container(
      margin: const EdgeInsets.only(bottom: 6),
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(8),
        border: Border.all(color: r.action == 'block' ? Colors.redAccent.withValues(alpha: 0.6) : p.cardBorder),
      ),
      child: Row(children: [
        Switch(
          value: r.enabled,
          onChanged: (v) {
            setState(() => _schedRules = [..._schedRules]..[i] = r.copyWith(enabled: v));
            _schedSave();
          },
        ),
        const SizedBox(width: 6),
        Expanded(
          child: InkWell(
            onTap: () => unawaited(_schedEdit(i)),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                '${r.name.isEmpty ? tr('Regel {0}', [i + 1]) : r.name} · ${r.action == 'block' ? tr('sperren') : tr('erlauben')}',
                style: TextStyle(color: p.text, fontWeight: FontWeight.w700, fontSize: 12.5),
              ),
              Text(_schedDescribe(r), style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
        ),
        PopupMenuButton<String>(
          tooltip: tr('Mehr'),
          onSelected: (a) {
            final list = [..._schedRules];
            switch (a) {
              case 'edit':
                unawaited(_schedEdit(i));
                return;
              case 'dup':
                if (list.length >= kScheduleMaxRules) return;
                list.insert(i + 1, r.copyWith(name: '${r.name} ${tr('(Kopie)')}'.trim()));
              case 'up':
                if (i == 0) return;
                list[i] = list[i - 1];
                list[i - 1] = r;
              case 'down':
                if (i >= list.length - 1) return;
                list[i] = list[i + 1];
                list[i + 1] = r;
              case 'delete':
                list.removeAt(i);
            }
            setState(() => _schedRules = list);
            _schedSave();
          },
          itemBuilder: (_) => [
            PopupMenuItem(value: 'edit', child: Text(tr('✏ Bearbeiten'))),
            PopupMenuItem(value: 'dup', child: Text(tr('⧉ Duplizieren'))),
            PopupMenuItem(value: 'up', child: Text(tr('▲ Nach oben'))),
            PopupMenuItem(value: 'down', child: Text(tr('▼ Nach unten'))),
            PopupMenuItem(value: 'delete', child: Text(tr('🗑 Löschen'))),
          ],
        ),
      ]),
    );
  }

  Future<void> _schedEdit(int? index, {ScheduleRule? template}) async {
    final p = AppPalette.of(widget.preset);
    var r = index != null ? _schedRules[index] : (template ?? const ScheduleRule());
    final nameCtrl = TextEditingController(text: r.name);
    final startCtrl = TextEditingController(text: r.start);
    final endCtrl = TextEditingController(text: r.end);
    final fromCtrl = TextEditingController(text: r.dateFrom);
    final untilCtrl = TextEditingController(text: r.dateUntil);
    final parCtrl = TextEditingController(text: '${r.maxParallel}');
    var whole = r.wholeDay;
    ScheduleRule collect() {
      final start = scheduleParseTime(startCtrl.text, r.start);
      return ScheduleRule.fromJson({
        ...r.toJson(),
        'name': nameCtrl.text,
        'start': start,
        'end': whole ? start : scheduleParseTime(endCtrl.text, r.end),
        'date_from': fromCtrl.text,
        'date_until': untilCtrl.text,
        'max_parallel': int.tryParse(parCtrl.text.trim()) ?? 0,
      })!;
    }

    final saved = await showDialog<ScheduleRule>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        final small = TextStyle(color: p.muted, fontSize: 11.5);
        final cur = collect();
        final now = DateTime.now();
        final badDate = (fromCtrl.text.trim().isNotEmpty && cur.dateFrom.isEmpty) ||
            (untilCtrl.text.trim().isNotEmpty && cur.dateUntil.isEmpty);
        Widget label(String s) => Padding(
              padding: const EdgeInsets.only(top: 10, bottom: 2),
              child: Text(s, style: TextStyle(color: p.text, fontWeight: FontWeight.w700, fontSize: 12.5)),
            );
        return AlertDialog(
          key: const ValueKey('schedule_dialog'),
          backgroundColor: p.surface,
          title: Text(tr('Zeitplan-Regel'), style: TextStyle(color: p.text, fontSize: 16)),
          content: SizedBox(
            width: 520,
            child: SingleChildScrollView(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
                TextField(controller: nameCtrl, decoration: InputDecoration(labelText: tr('Name')), onChanged: (_) => setD(() {})),
                Row(children: [
                  Checkbox(value: r.enabled, onChanged: (v) => setD(() => r = r.copyWith(enabled: v ?? true))),
                  Text(tr('Regel ist an'), style: TextStyle(color: p.text)),
                ]),
                label(tr('Art')),
                Wrap(spacing: 6, runSpacing: 4, children: [
                  for (final a in kScheduleActions)
                    ChoiceChip(
                      key: ValueKey('schedule_action_$a'),
                      selected: r.action == a,
                      onSelected: (_) => setD(() => r = r.copyWith(action: a)),
                      label: Text(a == 'allow' ? tr('Erlauben – darf nur in dieser Zeit laufen') : tr('Sperren – darf in dieser Zeit nicht laufen'),
                          style: const TextStyle(fontSize: 12.5)),
                    ),
                ]),
                label(tr('Wochentage')),
                Wrap(spacing: 4, runSpacing: 4, children: [
                  for (final d in kWeekdays)
                    FilterChip(
                      label: Text(_schedDayNames[d]),
                      selected: r.days.contains(d),
                      onSelected: (on) => setD(() {
                        final days = {...r.days};
                        on ? days.add(d) : days.remove(d);
                        r = r.copyWith(days: days.toList()..sort());
                      }),
                    ),
                ]),
                Wrap(spacing: 4, children: [
                  for (final (lbl, days) in [
                    (tr('Alle'), kWeekdays),
                    (tr('Mo–Fr'), const [0, 1, 2, 3, 4]),
                    (tr('Sa+So'), const [5, 6]),
                    (tr('Keine'), const <int>[]),
                  ])
                    TextButton(onPressed: () => setD(() => r = r.copyWith(days: List.of(days))), child: Text(lbl)),
                ]),
                label(tr('Uhrzeit')),
                Row(children: [
                  SizedBox(width: 80, child: TextField(controller: startCtrl, onChanged: (_) => setD(() {}))),
                  const Text('  –  '),
                  SizedBox(width: 80, child: TextField(controller: endCtrl, enabled: !whole, onChanged: (_) => setD(() {}))),
                  const SizedBox(width: 10),
                  Checkbox(value: whole, onChanged: (v) => setD(() => whole = v ?? false)),
                  Text(tr('ganztags'), style: TextStyle(color: p.text)),
                ]),
                Text(tr('Von – bis, jede Minute möglich (z. B. 21:45). Ende früher als Beginn = über Mitternacht. Gleiche Zeit oder „ganztags“ = alle 24 Stunden.'), style: small),
                label(tr('Für')),
                Wrap(spacing: 4, runSpacing: 4, children: [
                  for (final m in kScheduleModes)
                    FilterChip(
                      label: Text(_schedModeName(m)),
                      selected: r.modes.contains(m),
                      onSelected: (on) => setD(() {
                        final modes = {...r.modes};
                        on ? modes.add(m) : modes.remove(m);
                        r = r.copyWith(modes: kScheduleModes.where(modes.contains).toList());
                      }),
                    ),
                ]),
                label(tr('Gültig von → bis')),
                Row(children: [
                  Expanded(child: TextField(controller: fromCtrl, decoration: const InputDecoration(hintText: '2026-12-21'), onChanged: (_) => setD(() {}))),
                  const Text('  →  '),
                  Expanded(child: TextField(controller: untilCtrl, decoration: const InputDecoration(hintText: '2026-12-22 20:00'), onChanged: (_) => setD(() {}))),
                ]),
                Text(tr('Optional: JJJJ-MM-TT oder JJJJ-MM-TT HH:MM, z. B. 2026-12-22 20:00. Leer = immer. Nach dem Ende zählt die Regel einfach nicht mehr.'), style: small),
                label(tr('Spiele gleichzeitig')),
                Row(children: [
                  SizedBox(width: 60, child: TextField(controller: parCtrl, keyboardType: TextInputType.number, onChanged: (_) => setD(() {}))),
                  const SizedBox(width: 8),
                  Flexible(child: Text(tr('0 = wie in den Einstellungen (nur Spielzeit/Achievements, nur bei „Erlauben“)'), style: small)),
                ]),
                const SizedBox(height: 12),
                Text(_schedDescribe(cur), style: TextStyle(color: p.accent, fontSize: 12)),
                Text(
                  scheduleRuleActiveNow(cur, now) ? tr('Gerade ist diese Regel aktiv.') : tr('Gerade ist diese Regel nicht aktiv.'),
                  style: TextStyle(color: p.accent, fontSize: 12),
                ),
                if (badDate) Text(tr('⚠ Ein Datum wird nicht verstanden und ignoriert.'), style: const TextStyle(color: Colors.orangeAccent, fontSize: 12)),
                if (cur.days.isEmpty || cur.modes.isEmpty)
                  Text(tr('⚠ Kein Wochentag oder keine Funktion gewählt – die Regel bewirkt nichts.'),
                      style: const TextStyle(color: Colors.orangeAccent, fontSize: 12)),
              ]),
            ),
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(ctx), child: Text(tr('Abbrechen'))),
            FilledButton(onPressed: () => Navigator.pop(ctx, collect()), child: Text(tr('Speichern'))),
          ],
        );
      }),
    );
    for (final c in [nameCtrl, startCtrl, endCtrl, fromCtrl, untilCtrl, parCtrl]) {
      c.dispose();
    }
    if (saved == null || !mounted) return;
    setState(() {
      final list = [..._schedRules];
      if (index == null) {
        list.add(saved);
      } else {
        list[index] = saved;
      }
      _schedRules = list;
    });
    _schedSave();
  }

  // -- Trading card farming (#15) ---------------------------------------------
  int? get _cardSteamId => CardFarming.steamIdFromLoginSecure(_userConfig.freeSteamLoginSecure);

  void _cardEvent(CardEvent ev, [Object? data]) {
    switch (ev) {
      case CardEvent.round:
        final todo = data as List<CardGame>;
        _cardGames = todo;
        _addLog(tr('Karten-Farmen: {0} Spiel(e) mit {1} Drop(s) übrig.',
            ['${todo.length}', '${todo.fold<int>(0, (a, g) => a + g.drops)}']), tag: 'cards');
      case CardEvent.started:
        final g = data as CardGame;
        _addLog(tr('Karten-Farmen: {0} gestartet ({1} Drop(s) übrig).', [g.name, '${g.drops}']), tag: 'cards');
      case CardEvent.finished:
        _addLog(tr('Karten-Farmen: {0} hat keine Drops mehr und wurde gestoppt.', [(data as CardGame).name]), tag: 'cards');
      case CardEvent.auth:
        _addLog(tr('Steam Community sieht deinen Login nicht. Melde dich bei Free Packages neu an.'),
            tag: 'cards', severity: 'warn');
      case CardEvent.error:
        _addLog(tr('Karten-Farmen: {0}', ['$data']), tag: 'cards', severity: 'warn');
      case CardEvent.done:
        _addLog(tr('Karten-Farmen fertig: keine Karten-Drops mehr übrig.'), tag: 'cards');
        _showToast(tr('🃏 Karten-Farmen fertig: keine Drops mehr übrig.'));
      case CardEvent.stopped:
        _addLog(tr('Karten-Farmen gestoppt.'), tag: 'cards');
      case CardEvent.ended:
        _cardFarmer = null;
    }
    if (mounted && !_disposed) setState(() {});
    _cardDialogRefresh?.call();
  }

  Future<bool> _startCardFarming() async {
    if (_cardFarmer != null) return true;
    if (_accBlocked()) return false;
    final steamId = _cardSteamId;
    if (!_usingRealSteam || !_userConfig.hasFreeSession || steamId == null) {
      _showToast(tr('Bitte zuerst bei Free Packages anmelden (Steam-Login).'));
      return false;
    }
    if (!_canRunNativeSteamworks) {
      _showToast(tr('⚠ Steamworks-DLL oder steam_worker.exe nicht gefunden.'));
      return false;
    }
    _byHandAgain('cards');
    final cfg = _userConfig;
    final dll = _steamDllPath!;
    late final CardFarmer farmer;
    farmer = CardFarmer(
      fetch: () => CardFarming.fetch(cfg.freeSessionId, cfg.freeSteamLoginSecure, steamId),
      startGame: (g) async {
        if (SlotShare.isOn(_shareOpts) && _playtimeRunning) {
          await _slotPool.waitForRoom(g.appid, const Duration(seconds: 30),
              cancelled: () => _disposed || farmer.stopping || farmer.paused);
          if (_disposed || farmer.stopping || farmer.paused) return false;
        }
        return _workerMgr.startGame(appid: g.appid, dllPath: dll, seconds: 0, owner: 'cards');
      },
      stopGame: (id) => _workerMgr.stopGame(id),
      isRunning: (id) => _slotPool.ownerOf(id) == 'cards',
      onEvent: _cardEvent,
      maxParallel: _cardsParallel,
      checkMinutes: _cardsCheckMinutes,
      excluded: cfg.excluded,
      order: _cardsOrder,
      warmupHours: _cardsWarmupHours,
      warmupParallel: _cardsWarmupParallel,
      seed: math.Random().nextInt(1 << 32),
    );
    setState(() => _cardFarmer = farmer);
    _addLog(tr('Karten-Farmen gestartet ({0} Spiel(e) gleichzeitig, Prüfung alle {1} Min.).',
        ['$_cardsParallel', '$_cardsCheckMinutes']), tag: 'cards');
    unawaited(farmer.run());
    return true;
  }

  Future<void> _openCardFarming() async {
    final steamId = _cardSteamId;
    if (!_usingRealSteam || !_userConfig.hasFreeSession || steamId == null) {
      _showToast(tr('Bitte zuerst bei Free Packages anmelden (Steam-Login).'));
      return;
    }
    final p = AppPalette.of(widget.preset);
    final cfg = _userConfig;
    var busy = true;
    var status = tr('Lese deine Abzeichen-Seite …');
    var started = false;
    final parCtrl = TextEditingController(text: '$_cardsParallel');
    final minCtrl = TextEditingController(text: '$_cardsCheckMinutes');
    final warmCtrl = TextEditingController(text: UnlockPacing.formatNumber(_cardsWarmupHours));
    final sideCtrl = TextEditingController(text: '$_cardsWarmupParallel');

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        _cardDialogRefresh = () {
          if (ctx.mounted) setD(() {});
        };
        Future<void> load() async {
          setD(() {
            busy = true;
            status = tr('Lese deine Abzeichen-Seite …');
          });
          List<CardGame>? got;
          var err = '';
          try {
            got = await CardFarming.fetch(cfg.freeSessionId, cfg.freeSteamLoginSecure, steamId);
            if (got == null) err = tr('Steam Community sieht deinen Login nicht.');
          } catch (e) {
            err = '$e';
          }
          if (!ctx.mounted) return;
          setD(() {
            busy = false;
            if (got == null) {
              status = tr('Abzeichen-Seite konnte nicht gelesen werden: {0}', [err]);
            } else {
              _cardGames = got;
              status = '';
            }
          });
        }

        if (!started) {
          started = true;
          Future.microtask(load);
        }
        final farmer = _cardFarmer;
        final rows = CardFarming.withDrops(_cardGames,
            excluded: cfg.excluded, order: farmer?.order ?? _cardsOrder, seed: farmer?.seed ?? 0);
        final drops = rows.fold<int>(0, (a, g) => a + g.drops);
        final runningIds = farmer?.running.keys.toSet() ?? const <int>{};
        final line = busy
            ? status
            : status.isNotEmpty
                ? status
                : farmer != null
                    ? tr('Farmen: {0} Spiel(e) laufen · {1} Spiel(e) mit {2} Drop(s) übrig.',
                        ['${runningIds.length}', '${rows.length}', '$drops'])
                    : tr('{0} Spiel(e) mit {1} Karten-Drop(s) übrig. Farmen ist aus.', ['${rows.length}', '$drops']);
        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(tr('Sammelkarten farmen'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 720,
            height: 460,
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                  tr('Steam lässt Sammelkarten fallen, solange ein Spiel läuft, bis sein Zähler „Karten-Drops übrig“ bei 0 ist. Die Liste kommt von deiner Abzeichen-Seite auf steamcommunity.com (Login aus Free Packages). Beim Farmen laufen die Spiele unten (bis zur eingestellten Anzahl), alle paar Minuten wird die Abzeichen-Seite neu gelesen, fertige Spiele stoppen und die nächsten starten. Ausgeschlossene Spiele bleiben außen vor.'),
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
              const SizedBox(height: 8),
              Row(children: [
                SizedBox(
                  width: 170,
                  child: TextField(
                    key: const ValueKey('cards_parallel'),
                    controller: parCtrl,
                    enabled: farmer == null,
                    style: TextStyle(color: p.text, fontSize: 12),
                    decoration: InputDecoration(isDense: true, labelText: tr('Spiele gleichzeitig')),
                  ),
                ),
                const SizedBox(width: 12),
                SizedBox(
                  width: 170,
                  child: TextField(
                    key: const ValueKey('cards_minutes'),
                    controller: minCtrl,
                    enabled: farmer == null,
                    style: TextStyle(color: p.text, fontSize: 12),
                    decoration: InputDecoration(isDense: true, labelText: tr('Prüfen alle (Minuten)')),
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: DropdownButtonFormField<String>(
                    key: const ValueKey('cards_order'),
                    initialValue: _cardsOrder,
                    isExpanded: true,
                    dropdownColor: p.surface,
                    style: TextStyle(color: p.text, fontSize: 12),
                    decoration: InputDecoration(isDense: true, labelText: marketT('cards_order')),
                    items: [
                      for (final o in CardFarming.orders)
                        DropdownMenuItem(
                            value: o, child: Text(marketT('cards_order_$o'), overflow: TextOverflow.ellipsis)),
                    ],
                    onChanged: (v) => setD(() {
                      _cardsOrder = CardFarming.normalizeOrder(v);
                      farmer?.order = _cardsOrder; // counts from the next look at the badges page
                      _saveUiPref({'cards_order': _cardsOrder});
                    }),
                  ),
                ),
              ]),
              const SizedBox(height: 8),
              for (final (key, ctrl) in [('cards_warmup_hours', warmCtrl), ('cards_warmup_parallel', sideCtrl)])
                Row(children: [
                  SizedBox(
                    width: 70,
                    child: TextField(
                      key: ValueKey(key),
                      controller: ctrl,
                      enabled: farmer == null,
                      style: TextStyle(color: p.text, fontSize: 12),
                      decoration: const InputDecoration(isDense: true),
                    ),
                  ),
                  const SizedBox(width: 10),
                  Expanded(child: Text(marketT(key), style: TextStyle(color: p.text, fontSize: 12))),
                ]),
              const SizedBox(height: 8),
              Expanded(
                child: ListView.builder(
                  itemCount: rows.length,
                  itemBuilder: (_, i) {
                    final g = rows[i];
                    final on = runningIds.contains(g.appid);
                    return ListTile(
                      key: ValueKey('card_${g.appid}'),
                      dense: true,
                      leading: Icon(on ? Icons.play_circle_fill_rounded : Icons.style_outlined,
                          size: 18, color: on ? p.success : p.muted),
                      title: Text(g.name, style: TextStyle(color: p.text, fontSize: 12.5)),
                      subtitle: Text(
                          '${tr('{0} Drop(s) übrig', ['${g.drops}'])} · ${g.hours.toStringAsFixed(1)} h · App ${g.appid}${on ? ' · ${tr('läuft')}' : ''}',
                          style: TextStyle(color: p.muted, fontSize: 11)),
                    );
                  },
                ),
              ),
              const SizedBox(height: 6),
              Text(line, style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
          actions: [
            TextButton(onPressed: busy ? null : () => unawaited(load()), child: Text(tr('↻ Neu laden'))),
            if (farmer == null)
              TextButton(
                key: const ValueKey('cards_start'),
                onPressed: busy
                    ? null
                    : () async {
                        _cardsParallel = (int.tryParse(parCtrl.text.trim()) ?? _cardsParallel).clamp(1, 32);
                        _cardsCheckMinutes = CardFarming.normalizeCheckMinutes(minCtrl.text);
                        parCtrl.text = '$_cardsParallel';
                        minCtrl.text = '$_cardsCheckMinutes';
                        _cardsWarmupHours = (double.tryParse(warmCtrl.text.trim().replaceAll(',', '.')) ?? _cardsWarmupHours)
                            .clamp(0, CardFarming.warmupMaxHours)
                            .toDouble();
                        _cardsWarmupParallel = (int.tryParse(sideCtrl.text.trim()) ?? _cardsWarmupParallel).clamp(1, 32);
                        warmCtrl.text = UnlockPacing.formatNumber(_cardsWarmupHours);
                        sideCtrl.text = '$_cardsWarmupParallel';
                        _saveUiPref(_cardsPatch());
                        await _startCardFarming();
                        if (ctx.mounted) setD(() {});
                      },
                child: Text(tr('Farmen starten'), style: TextStyle(color: p.success)),
              )
            else
              TextButton(
                key: const ValueKey('cards_stop'),
                onPressed: farmer.stopping
                    ? null
                    : () {
                        farmer.stop();
                        setD(() {});
                      },
                child: Text(tr('Farmen stoppen'), style: TextStyle(color: p.danger)),
              ),
            TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Schließen'))),
          ],
        );
      }),
    );
    _cardDialogRefresh = null;
    parCtrl.dispose();
    minCtrl.dispose();
    warmCtrl.dispose();
    sideCtrl.dispose();
  }

  Map<String, Object> _cardsPatch() => {
        'cards_parallel': _cardsParallel,
        'cards_check_minutes': _cardsCheckMinutes,
        'cards_order': _cardsOrder,
        'cards_warmup_hours': _cardsWarmupHours,
        'cards_warmup_parallel': _cardsWarmupParallel,
      };

  Map<String, Object> _deskOptions() => _deskOpts ??= {..._marketOpts, ..._inventoryOpts};

  void _setDeskOption(String key, Object value) {
    if (kInventoryDefaults.containsKey(key)) {
      _inventoryOpts = {..._inventoryOpts, key: value};
    } else {
      _marketOpts = {..._marketOpts, key: value};
    }
    _deskOpts = null;
    _saveUiPref({key: value});
  }

  /// v4.3.6: one desk for the Inventory tab and the market window, null without the login of Free Packages.
  InventoryDesk? _openDesk() {
    final steamId = _cardSteamId;
    final cfg = _userConfig;
    final old = _marketDesk;
    if (!_usingRealSteam || !cfg.hasFreeSession || steamId == null) {
      old?.stop();
      return _marketDesk = null;
    }
    if (old != null && old.client.steamId == steamId) {
      if (old.client.sessionId != cfg.freeSessionId || old.client.loginSecure != cfg.freeSteamLoginSecure) {
        // a renewed login of the same account keeps the loaded list
        old.client = InventoryClient(cfg.freeSessionId, cfg.freeSteamLoginSecure, steamId);
      }
      return old;
    }
    old?.stop();
    return _marketDesk = InventoryDesk(
      _deskOptions,
      InventoryClient(cfg.freeSessionId, cfg.freeSteamLoginSecure, steamId),
      pricesPath: CacheDir.file(_cacheDataDir, kMarketPricesFile),
      logPath: '${cfg.dataDirPath}${Platform.pathSeparator}$kMarketLogFile',
      allowed: () => !_accBusy,
      rules: () => _cacheRules,
    );
  }

  /// v4.0.4: inventory, badges and Community Market with the login of Free Packages.
  Future<void> _openMarket([String tab = 'items']) async {
    final desk = _openDesk();
    if (desk == null) {
      _showToast(tr('Bitte zuerst bei Free Packages anmelden (Steam-Login).'));
      return;
    }
    if (_accBlocked()) return;
    await showDialog<void>(
      context: context,
      builder: (_) => MarketDialog(
        palette: AppPalette.of(widget.preset),
        desk: desk,
        tab: tab,
        options: () => _marketOpts,
        onOption: _setDeskOption,
        openUrl: _openWebUrl,
      ),
    );
  }

  Widget _buildInventoryView(AppPalette p) => InventoryView(
        palette: p,
        desk: _openDesk(),
        options: _deskOptions,
        onOption: _setDeskOption,
        openUrl: _openWebUrl,
        openMarket: (tab) => unawaited(_openMarket(tab)),
        toLogin: () => setState(() => _tab = NavTab.freePackages),
        export: (rows, heads) => unawaited(_exportInventory(rows, heads)),
        tell: _showToast,
      );

  Future<void> _exportInventory(List<List<String>> rows, List<String> heads) async {
    final stamp = DateTime.now().toIso8601String().substring(0, 19).replaceAll(RegExp('[-:]'), '').replaceAll('T', '_');
    final path = '$_dataDir${Platform.pathSeparator}inventory_$stamp.csv';
    try {
      await exportInventoryCsv(path, rows, heads);
      _showToast(path);
    } catch (e) {
      _showToast('$e');
    }
  }

  Future<void> _openLicenseCleanup() async {
    if (!_usingRealSteam || !_userConfig.hasFreeSession) {
      _showToast(tr('Bitte zuerst bei Free Packages anmelden (Steam-Login).'));
      return;
    }
    final p = AppPalette.of(widget.preset);
    final cfg = _userConfig;
    var all = <FreeLicense>[];
    final selected = <int>{};
    var busy = true;
    var onlyClaimed = true;
    var needle = '';
    var kindFilter = LicenseCleanup.filterAll;
    var protect = true;
    String kindName(String k) => switch (k) {
          LicenseCleanup.kindGame => tr('Spiel'),
          LicenseCleanup.kindDemo => tr('Demo'),
          LicenseCleanup.kindDlc => tr('DLC'),
          LicenseCleanup.kindSoftware => tr('Software / Tool'),
          LicenseCleanup.kindOther => tr('Sonstiges'),
          LicenseCleanup.filterAll => tr('alle'),
          _ => '?',
        };
    var status = tr('lese deine Lizenzen von Steam …');
    var started = false;

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        List<FreeLicense> shown() => LicenseCleanup.filter(all, text: needle, onlyClaimed: onlyClaimed, kind: kindFilter);

        Future<void> load() async {
          setD(() {
            busy = true;
            status = tr('lese deine Lizenzen von Steam …');
          });
          List<FreeLicense>? got;
          String err = '';
          try {
            got = await LicenseCleanup.fetch(cfg);
            if (got == null) err = tr('nicht angemeldet');
            if (got != null && got.isNotEmpty) {
              if (ctx.mounted) setD(() => status = tr('prüfe im Steam-Store, was in jedem Paket steckt …'));
              await LicenseCleanup.applyKinds(got, cfg.dataDirPath);
            }
          } catch (e) {
            err = '$e';
          }
          final claimed = await FreeWatch.loadClaimed(cfg.dataDirPath);
          if (!ctx.mounted) return;
          setD(() {
            busy = false;
            if (got == null) {
              status = tr('Lizenzen konnten nicht gelesen werden: {0}', [err]);
            } else {
              all = LicenseCleanup.markClaimed(got, claimed.subs);
              selected.clear();
              status = tr('{0} von {1} Gratis-Lizenzen angezeigt', ['${shown().length}', '${all.length}']);
            }
          });
        }

        Future<void> removeSelected() async {
          final chosenRows = all.where((l) => selected.contains(l.packageId)).toList();
          if (chosenRows.isEmpty) return;
          final picked = LicenseCleanup.removable(chosenRows, protect);
          final skipped = chosenRows.length - picked.length;
          if (picked.isEmpty) {
            setD(() => status = tr('Alle markierten Lizenzen haben Achievements und sind geschützt. Haken bei „Spiele mit Achievements schützen“ entfernen, um sie trotzdem zu entfernen.'));
            return;
          }
          final skipNote = skipped > 0
              ? '\n\n${tr('{0} Lizenz(en) mit Achievements sind geschützt und wurden ausgelassen.', ['$skipped'])}'
              : '';
          if (skipped > 0) {
            _addLog(tr('{0} Lizenz(en) mit Achievements sind geschützt und wurden ausgelassen.', ['$skipped']), tag: 'free');
          }
          final names = picked.take(12).map((l) => '• ${l.name}').join('\n') + (picked.length > 12 ? '\n…' : '') + skipNote;
          final ok = await _confirm(
            title: tr('Gratis-Lizenzen aufräumen'),
            message: tr('Wirklich {0} Lizenz(en) aus deinem Steam-Konto entfernen?\n\n{1}\n\nZurückholen geht nur, solange ein Paket noch gratis ist.',
                ['${picked.length}', names]),
            okLabel: tr('Markierte entfernen'),
            danger: true,
          );
          if (!ok || !ctx.mounted) return;
          setD(() => busy = true);
          final marks = Map.of(_stopMarks);
          _licencesBusy = true;
          final removed = <int>{};
          for (var i = 0; i < picked.length; i++) {
            if (_stoppedSince(marks, 'tools')) break;
            final l = picked[i];
            if (ctx.mounted) setD(() => status = tr('entferne {0}/{1}: {2} …', ['${i + 1}', '${picked.length}', l.name]));
            final (res, detail) = await LicenseCleanup.remove(cfg, l.packageId);
            if (res == RemoveResult.removed) {
              removed.add(l.packageId);
              _addLog(tr('Lizenzen: {0} (Paket {1}) aus deinem Konto entfernt.', [l.name, '${l.packageId}']), tag: 'free');
            } else {
              _addLog(tr('Lizenzen: {0} (Paket {1}) konnte nicht entfernt werden – {2}', [l.name, '${l.packageId}', detail]),
                  tag: 'free', severity: 'warn');
              if (res == RemoveResult.authError) break;
            }
            if (i < picked.length - 1) await Future<void>.delayed(LicenseCleanup.removeDelay);
          }
          _licencesBusy = false;
          final msg = tr('Lizenzen: {0} von {1} entfernt.', ['${removed.length}', '${picked.length}']);
          _addLog(msg, tag: 'free');
          if (!ctx.mounted) return;
          setD(() {
            busy = false;
            all.removeWhere((l) => removed.contains(l.packageId));
            selected.removeAll(removed);
            status = msg;
          });
        }

        if (!started) {
          started = true;
          Future.microtask(load);
        }
        final rows = shown();
        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(tr('Gratis-Lizenzen aufräumen'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 760,
            height: 480,
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                  tr('Das sind die Gratis-Lizenzen in deinem Steam-Konto, die Steam entfernen lässt (dieselbe Liste wie Steam › Konto › Lizenzen). Zeilen markieren und entfernen – von selbst wird nichts entfernt. Entfernte Pakete sammelt weder der Free-Packages-Lauf noch der Wächter wieder ein. Zurückholen geht nur, solange ein Paket noch gratis ist.'),
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
              const SizedBox(height: 8),
              Row(children: [
                SizedBox(
                  width: 240,
                  child: TextField(
                    style: TextStyle(color: p.text, fontSize: 12),
                    decoration: InputDecoration(isDense: true, hintText: tr('Suche …')),
                    onChanged: (v) => setD(() => needle = v),
                  ),
                ),
                const SizedBox(width: 10),
                FilterChip(
                  key: const ValueKey('license_only_claimed'),
                  label: Text(tr('nur die von dieser App eingesammelten'), style: const TextStyle(fontSize: 11.5)),
                  selected: onlyClaimed,
                  onSelected: (v) => setD(() => onlyClaimed = v),
                ),
                const SizedBox(width: 8),
                DropdownButton<String>(
                  key: const ValueKey('license_kind'),
                  value: kindFilter,
                  isDense: true,
                  dropdownColor: p.surface,
                  style: TextStyle(color: p.text, fontSize: 12),
                  items: [
                    for (final k in [LicenseCleanup.filterAll, ...LicenseCleanup.kinds])
                      DropdownMenuItem(value: k, child: Text('${tr('Art:')} ${kindName(k)}')),
                  ],
                  onChanged: (v) => setD(() => kindFilter = v ?? LicenseCleanup.filterAll),
                ),
                const SizedBox(width: 8),
                FilterChip(
                  key: const ValueKey('license_protect'),
                  label: Text(tr('Spiele mit Achievements schützen'), style: const TextStyle(fontSize: 11.5)),
                  selected: protect,
                  onSelected: (v) => setD(() => protect = v),
                ),
                const Spacer(),
                TextButton(
                  onPressed: busy
                      ? null
                      : () => setD(() {
                            final free = LicenseCleanup.removable(rows, protect);
                            if (free.every((l) => selected.contains(l.packageId))) {
                              selected.removeAll(free.map((l) => l.packageId));
                            } else {
                              selected.addAll(free.map((l) => l.packageId));
                            }
                          }),
                  child: Text(tr('Alle sichtbaren markieren'), style: const TextStyle(fontSize: 11.5)),
                ),
              ]),
              const SizedBox(height: 6),
              Expanded(
                child: ListView.builder(
                  itemCount: rows.length,
                  itemBuilder: (_, i) {
                    final l = rows[i];
                    final locked = l.isProtected(protect);
                    final ach = l.achievements == null ? '?' : (l.achievements! ? '✓' : '–');
                    return CheckboxListTile(
                      key: ValueKey('license_${l.packageId}'),
                      dense: true,
                      value: !locked && selected.contains(l.packageId),
                      onChanged: busy || locked
                          ? null
                          : (v) => setD(() => v == true ? selected.add(l.packageId) : selected.remove(l.packageId)),
                      title: Text(l.name, style: TextStyle(color: locked ? p.muted : p.text, fontSize: 12.5)),
                      subtitle: Text(
                          '${kindName(l.kind)} · ${tr('Achievements')} $ach · ${tr('Paket-ID')} ${l.packageId} · ${l.acquired}${l.claimedByApp ? ' · ${tr('von dieser App')}' : ''}${locked ? ' · ${tr('geschützt')}' : ''}',
                          style: TextStyle(color: p.muted, fontSize: 11)),
                    );
                  },
                ),
              ),
              const SizedBox(height: 6),
              Text(status, style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
          actions: [
            TextButton(onPressed: busy ? null : () => unawaited(load()), child: Text(tr('↻ Neu laden'))),
            TextButton(
              key: const ValueKey('license_remove'),
              onPressed: busy || selected.isEmpty ? null : () => unawaited(removeSelected()),
              child: Text(tr('Markierte entfernen'), style: TextStyle(color: p.danger)),
            ),
            TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Schließen'))),
          ],
        );
      }),
    );
  }

  // -- Installation and disk space (H) ----------------------------------------

  String _leftoverLabel(LeftoverKind k) => switch (k) {
        LeftoverKind.shadercache => tr('Shader-Cache'),
        LeftoverKind.workshop => tr('Workshop-Dateien'),
        LeftoverKind.downloading => tr('Abgebrochener Download'),
        LeftoverKind.temp => tr('Temporäre Dateien'),
      };

  Future<void> _openStorage() async {
    final steamDir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (!mounted) return;
    if (steamDir == null) {
      _showToast(tr('Steam-Ordner nicht gefunden – bitte in den Einstellungen angeben.'));
      return;
    }
    final p = AppPalette.of(widget.preset);
    StorageReport? report;
    final picked = <String>{};
    var busy = true;
    var tab = 0;
    var status = tr('lese Bibliotheksordner …');
    var started = false;

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        String summary(StorageReport r) => tr('{0} installierte Spiele ({1}) · {2} Reste ({3}) können weg.', [
              '${r.apps.length}',
              StorageScan.humanSize(r.apps.fold(0, (a, b) => a + b.size)),
              '${r.leftovers.length}',
              StorageScan.humanSize(r.leftoverSize),
            ]);

        Future<void> load() async {
          setD(() {
            busy = true;
            status = tr('lese Bibliotheksordner …');
          });
          final r = await StorageScan.scan(steamDir.path);
          if (!ctx.mounted) return;
          setD(() {
            report = r;
            picked.clear();
            busy = false;
            status = summary(r);
          });
        }

        Future<void> trash() async {
          final r = report;
          if (r == null) return;
          final items = r.leftovers.where((l) => picked.contains(l.path) && StorageScan.isSafeLeftover(l.path, l.library)).toList();
          if (items.isEmpty) {
            setD(() => status = tr('Erst im zweiten Reiter Reste markieren.'));
            return;
          }
          final size = StorageScan.humanSize(items.fold(0, (a, b) => a + b.size));
          final ok = await _confirm(
            title: tr('Installation und Speicher'),
            message: tr('{0} Rest-Ordner ({1}) in den Papierkorb verschieben?', ['${items.length}', size]),
            okLabel: tr('In den Papierkorb'),
          );
          if (!ok || !ctx.mounted) return;
          setD(() {
            busy = true;
            status = tr('verschiebe in den Papierkorb …');
          });
          var done = 0;
          for (final l in items) {
            final (moved, detail) = await StorageScan.moveToTrash(l.path);
            if (moved) {
              done++;
              _addLog(tr('Speicher: {0} ({1}) in den Papierkorb verschoben.', [l.path, StorageScan.humanSize(l.size)]), tag: 'storage');
            } else {
              _addLog(tr('Speicher: {0} konnte nicht in den Papierkorb – {1}', [l.path, detail]), tag: 'storage', severity: 'warn');
            }
          }
          final r2 = await StorageScan.scan(steamDir.path);
          if (!ctx.mounted) return;
          setD(() {
            report = r2;
            picked.clear();
            busy = false;
            status = tr('{0} von {1} Rest-Ordner(n) in den Papierkorb verschoben ({2}).', ['$done', '${items.length}', size]);
          });
        }

        if (!started) {
          started = true;
          Future.microtask(load);
        }
        final r = report;
        final apps = r?.apps ?? const <InstalledApp>[];
        final left = r?.leftovers ?? const <Leftover>[];
        TextStyle cell([Color? c]) => TextStyle(color: c ?? p.text, fontSize: 12);
        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(tr('Installation und Speicher'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 880,
            height: 540,
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                  tr('Jeder Steam-Bibliotheksordner mit freiem Platz, jedes installierte Spiel nach Größe und Reste, die Steam vergessen hat: Shader-Cache und Workshop-Dateien von Spielen, die nicht mehr installiert sind, und liegengebliebene Downloads. Entfernen lassen sich hier nur Reste, und zwar nur in den Papierkorb. Spiele deinstalliert Steam selbst.'),
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
              const SizedBox(height: 8),
              for (final f in r?.folders ?? const <LibraryFolder>[])
                Padding(
                  padding: const EdgeInsets.only(bottom: 4),
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text(
                        tr('{0}: {1} Spiele, {2} · {3} frei von {4}', [
                          f.path,
                          '${f.apps.length}',
                          StorageScan.humanSize(f.appsSize),
                          StorageScan.humanSize(f.free),
                          StorageScan.humanSize(f.total)
                        ]),
                        style: cell()),
                    if (f.total > 0)
                      LinearProgressIndicator(
                          value: (f.total - f.free) / f.total, minHeight: 4, color: p.accent, backgroundColor: p.cardBorder),
                  ]),
                ),
              const SizedBox(height: 6),
              Row(children: [
                ChoiceChip(
                    key: const ValueKey('storage_tab_apps'),
                    label: Text(tr('Installierte Spiele')),
                    selected: tab == 0,
                    onSelected: (_) => setD(() => tab = 0)),
                const SizedBox(width: 8),
                ChoiceChip(
                    key: const ValueKey('storage_tab_left'),
                    label: Text('${tr('Reste')} (${left.length})'),
                    selected: tab == 1,
                    onSelected: (_) => setD(() => tab = 1)),
              ]),
              const SizedBox(height: 6),
              Expanded(
                child: tab == 0
                    ? ListView.builder(
                        itemCount: apps.length,
                        itemBuilder: (_, i) {
                          final a = apps[i];
                          return ListTile(
                            dense: true,
                            title: Text(a.name, style: cell()),
                            subtitle: Text(
                                '${a.library} · ${tr('Zuletzt gespielt')}: ${StorageScan.formatTime(a.lastPlayed)}',
                                style: cell(p.muted)),
                            trailing: Row(mainAxisSize: MainAxisSize.min, children: [
                              Text(StorageScan.humanSize(a.size), style: cell()),
                              IconButton(
                                tooltip: tr('Ordner öffnen'),
                                icon: Icon(Icons.folder_open_outlined, size: 18, color: p.muted),
                                onPressed: () => _openFolder(Directory(a.path).existsSync() ? a.path : a.library),
                              ),
                              IconButton(
                                tooltip: tr('In Steam deinstallieren …'),
                                icon: Icon(Icons.delete_outline, size: 18, color: p.muted),
                                onPressed: () => _openSteamUrl('steam://uninstall/${a.appid}'),
                              ),
                            ]),
                          );
                        })
                    : ListView.builder(
                        itemCount: left.length,
                        itemBuilder: (_, i) {
                          final l = left[i];
                          return CheckboxListTile(
                            key: ValueKey('leftover_$i'),
                            dense: true,
                            value: picked.contains(l.path),
                            onChanged: busy ? null : (v) => setD(() => v == true ? picked.add(l.path) : picked.remove(l.path)),
                            title: Text('${_leftoverLabel(l.kind)} · AppID ${l.appid} · ${StorageScan.humanSize(l.size)}', style: cell()),
                            subtitle: Text(l.path, style: cell(p.muted)),
                          );
                        }),
              ),
              const SizedBox(height: 6),
              Text(status, key: const ValueKey('storage_status'), style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
          actions: [
            TextButton(onPressed: busy ? null : () => unawaited(load()), child: Text(tr('↻ Neu laden'))),
            TextButton(
              key: const ValueKey('storage_trash'),
              onPressed: busy || picked.isEmpty ? null : () => unawaited(trash()),
              child: Text(tr('Markierte Reste in den Papierkorb'), style: TextStyle(color: p.warning)),
            ),
            TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Schließen'))),
          ],
        );
      }),
    );
  }

  // -- Savegame manager (A) ---------------------------------------------------

  String get _saveDirPath =>
      _saveDir.trim().isNotEmpty ? _saveDir.trim() : '$_dataDir${Platform.pathSeparator}savegames';

  String _saveWhen(double s) {
    if (s <= 0) return '–';
    final d = DateTime.fromMillisecondsSinceEpoch((s * 1000).round());
    String two(int n) => n.toString().padLeft(2, '0');
    return '${two(d.day)}.${two(d.month)}.${d.year} ${two(d.hour)}:${two(d.minute)}';
  }

  // -- v3.8.2: Ludusavi manifest (save places beyond Steam Cloud) ------------------------

  LudManifest _lud() {
    final dir = CacheDir.of(_cacheDataDir);
    final m = _ludManifest;
    if (m != null && m.cacheDir == dir) return m;
    return _ludManifest = LudManifest(dir);
  }

  /// Looks for a new manifest (ETag). False when an update is already running.
  Future<bool> _ludUpdate({bool force = false, void Function(LudFetchResult)? done}) async {
    if (_ludBusy) return false;
    _ludBusy = true;
    final man = _lud();
    unawaited(() async {
      LudFetchResult res;
      try {
        res = await man.update(_ludOpts.url, force: force);
      } catch (e) {
        res = LudFetchResult(false, games: man.count, detail: '$e', error: true);
      }
      _ludBusy = false;
      _addLog(
          res.error
              ? tr('Ludusavi-Datenbank konnte nicht geladen werden: {0}', [res.detail])
              : res.changed
                  ? tr('Ludusavi-Datenbank aktualisiert: {0} Steam-Spiele mit bekannten Spielstand-Orten.', ['${res.games}'])
                  : tr('Ludusavi-Datenbank ist aktuell ({0} Steam-Spiele).', ['${res.games}']),
          tag: 'cache',
          severity: res.error ? 'warn' : 'info');
      done?.call(res);
    }());
    return true;
  }

  String _ludStatus() {
    final m = _lud();
    if (m.count == 0) {
      return tr('Datenbank noch nicht geladen – sie wird beim ersten Füllen der Liste geholt (etwa 18 MB).');
    }
    return tr('Datenbank: {0} Steam-Spiele mit bekannten Spielstand-Orten · Stand {1}', [_fmtNum(m.count), _saveWhen(m.fetched)]);
  }

  /// Ludusavi places of the games in scope (the file search runs in a background isolate).
  Future<List<LudFound>> _ludFind(String steam, int account, LudOptions o) async {
    if (!o.enabled || o.scope == kLudScopeOff) return [];
    final man = _lud();
    if (man.count == 0 || man.due()) await man.update(o.url);
    if (man.count == 0) return [];
    final roots = await StorageScan.libraryFolders(steam);
    final installdirs = Ludusavi.installdirsOf(roots);
    final ids = <int>{...installdirs.keys};
    if (o.scope == kLudScopeLibrary) ids.addAll(_games.map((g) => g.appid));
    final entries = <int, Map<String, dynamic>>{};
    for (final id in ids) {
      final e = man.get(id);
      if (e != null) entries[id] = e;
    }
    final accounts = account != 0 ? [account] : await Savegames.accounts(steam);
    final skip = o.includeCloud ? [for (final a in accounts) [steam, 'userdata', '$a'].join(Platform.pathSeparator)] : <String>[];
    final names = {for (final id in entries.keys) id: _gameName(id)};
    final found = await Isolate.run(() {
      final ctx = Ludusavi.systemContext(roots, o.extraRoots, account: account);
      final out = <LudFound>[];
      for (final e in entries.entries) {
        final f = Ludusavi.locate(e.key, e.value, ctx, o, installdirs: installdirs, skip: skip);
        if (o.proton && ctx.os == 'linux') {
          for (final root in roots) {
            final p = Ludusavi.protonContext(root, e.key, account: account);
            if (p == null) continue;
            final more = Ludusavi.locate(e.key, e.value, p, o,
                installdirs: installdirs, skip: [...skip, ...f.locations.map((l) => l.path)]);
            for (final l in more.locations) {
              if (l.portable.startsWith('<')) l.portable = '<proton>${l.portable}';
            }
            f.locations.addAll(more.locations);
          }
        }
        final label = names[e.key] ?? '';
        if (label.isNotEmpty && !label.startsWith('App ')) f.name = label;
        if (f.locations.isNotEmpty || f.registry.isNotEmpty) out.add(f);
      }
      return out;
    });
    return found;
  }

  Future<void> _showSavePlaces(SaveSet s) async {
    final p = AppPalette.of(widget.preset);
    TextStyle cell([Color? c]) => TextStyle(color: c ?? p.text, fontSize: 12);
    final rows = <Widget>[
      if (s.path != null)
        ListTile(dense: true, title: Text(s.path!, style: cell()), subtitle: Text(tr('Cloud-Ordner'), style: cell(p.muted))),
      for (final l in s.locations)
        ListTile(
            dense: true,
            title: Text(l.path, style: cell()),
            subtitle: Text(
                '${l.kind == 'dir' ? tr('Ordner') : tr('Datei')} · ${l.portable} · ${l.files} ${tr('Dateien')} · ${StorageScan.humanSize(l.size)}',
                style: cell(p.muted))),
      for (final r in s.registry)
        ListTile(dense: true, title: Text(r.key, style: cell()), subtitle: Text(tr('Registry'), style: cell(p.muted))),
    ];
    await showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        title: Text(tr('Spielstand-Orte – {0}', [s.name]), style: TextStyle(color: p.text)),
        content: SizedBox(width: 760, height: 380, child: ListView(children: rows)),
        actions: [TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Schließen')))],
      ),
    );
  }

  /// [focusAppid] marks that game once the list is loaded; [edit] then opens the
  /// savegame editor for it (v3.9.0: right-click in the game list).
  Future<void> _openSavegames({int focusAppid = 0, bool edit = false}) async {
    final steamDir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (!mounted) return;
    if (steamDir == null) {
      _showToast(tr('Steam-Ordner nicht gefunden – bitte in den Einstellungen angeben.'));
      return;
    }
    final account = Savegames.accountId(await _wishSteamId());
    if (!mounted) return;
    final p = AppPalette.of(widget.preset);
    final dirCtrl = TextEditingController(text: _saveDirPath);
    final keepCtrl = TextEditingController(text: '$_saveKeep');
    var saves = <SaveSet>[];
    var backups = <SaveBackup>[];
    final picked = <int>{};
    int? pickedBackup;
    var busy = true;
    var tab = 0;
    var status = tr('Lese Spielstände …');
    var started = false;
    var lud = _ludOpts;
    var ludStatus = _ludStatus();
    final ludMaxFilesCtrl = TextEditingController(text: '${lud.maxFiles}');
    final ludMaxMbCtrl = TextEditingController(text: '${lud.maxMb}');
    final ludRootsCtrl = TextEditingController(text: lud.extraRoots.join('; '));
    final ludUrlCtrl = TextEditingController(text: lud.url);
    final ludFileCtrl = TextEditingController();

    LudOptions ludRead({bool? enabled, String? scope, bool? save, bool? config, bool? untagged, bool? otherOs,
            bool? proton, bool? registry, bool? cloud}) =>
        LudOptions(
          enabled: enabled ?? lud.enabled,
          scope: scope ?? lud.scope,
          tagSave: save ?? lud.tagSave,
          tagConfig: config ?? lud.tagConfig,
          untagged: untagged ?? lud.untagged,
          otherOs: otherOs ?? lud.otherOs,
          proton: proton ?? lud.proton,
          registry: registry ?? lud.registry,
          includeCloud: cloud ?? lud.includeCloud,
          maxFiles: Ludusavi.normalizeInt(ludMaxFilesCtrl.text, 20000, 1, 1000000),
          maxMb: Ludusavi.normalizeInt(ludMaxMbCtrl.text, 4096, 1, 1000000),
          extraRoots: Ludusavi.normalizeRoots(ludRootsCtrl.text),
          url: Ludusavi.normalizeUrl(ludUrlCtrl.text),
        );

    Future<void> applyOptions() async {
      final text = dirCtrl.text.trim();
      final def = '$_dataDir${Platform.pathSeparator}savegames';
      _saveDir = text == def ? '' : text;
      _saveKeep = Savegames.normalizeKeep(keepCtrl.text);
      lud = ludRead();
      _ludOpts = lud;
      await ConfigStore.savePatch({'savegame_dir': _saveDir, 'savegame_keep': _saveKeep, ...lud.toConfig()});
    }

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        String summary() => tr('{0} Spiele mit Cloud-Spielständen ({1}), {2} Sicherungen im Sicherungsordner.', [
              '${saves.length}',
              StorageScan.humanSize(saves.fold(0, (a, b) => a + b.size)),
              '${backups.length}',
            ]);

        Future<void> load() async {
          setD(() {
            busy = true;
            status = tr('Lese Spielstände …');
          });
          var s = await Savegames.scan(steamDir.path, account: account, names: _gameName);
          final o = ludRead();
          if (o.enabled && o.scope != kLudScopeOff) {
            setD(() => status = tr('Suche Spielstand-Orte …'));
            try {
              final found = await _ludFind(steamDir.path, account, o);
              s = Savegames.merge(o.includeCloud ? s : [], found, account: account);
            } catch (e) {
              _addLog(tr('Ludusavi-Datenbank konnte nicht geladen werden: {0}', ['$e']), tag: 'savegames', severity: 'warn');
            }
          }
          final b = await Savegames.listBackups(_saveDirPath);
          if (!ctx.mounted) return;
          setD(() {
            ludStatus = _ludStatus();
            saves = s;
            backups = b;
            picked.clear();
            pickedBackup = null;
            busy = false;
            status = summary();
          });
          if (focusAppid > 0) {
            final idx = Savegames.findIndex(s, focusAppid);
            final wanted = focusAppid;
            focusAppid = 0;
            if (idx == null) {
              setD(() => status = tr('Für {0} wurden keine Spielstände gefunden – weder in der Steam Cloud noch an den Ludusavi-Speicherorten. Wähle ein anderes Spiel in der Liste oder trage unter „Erweitert“ einen Ordner ein.',
                  [_gameName(wanted)]));
            } else {
              setD(() => picked.add(idx));
              if (edit) {
                await applyOptions();
                await _openSaveEditor(s[idx]);
              }
            }
          }
        }

        Future<void> runBackups(List<SaveSet> items) async {
          if (items.isEmpty) {
            setD(() => status = tr('Erst ein Spiel (oder eine Sicherung) auswählen.'));
            return;
          }
          await applyOptions();
          setD(() {
            busy = true;
            status = tr('Sichere …');
          });
          var done = 0;
          var size = 0;
          for (final item in items) {
            try {
              final b = await Savegames.backup(item, _saveDirPath,
                  keep: _saveKeep, maxFiles: lud.maxFiles, maxBytes: lud.maxMb * 1024 * 1024, registry: lud.registry);
              done++;
              size += b.size;
              _addLog(tr('Spielstände: Sicherung von {0} ({1}) -> {2}', [item.name, '${item.appid}', b.path]), tag: 'savegames');
            } on SaveTooBig catch (e) {
              _addLog(
                  tr('Nicht gesichert: {0} ({1}) ist größer als die Sicherheitsbremse erlaubt ({2}). Stimmt das, unter „Erweitert“ hochsetzen.',
                      [item.name, '${item.appid}', e.detail]),
                  tag: 'savegames',
                  severity: 'warn');
            } on FileSystemException catch (e) {
              _addLog(tr('Spielstände: Sicherung von {0} ({1}) fehlgeschlagen: {2}', [item.name, '${item.appid}', e.message]),
                  tag: 'savegames', severity: 'warn');
            }
          }
          await load();
          if (!ctx.mounted) return;
          setD(() => status = tr('{0} Sicherungen geschrieben ({1}).', ['$done', StorageScan.humanSize(size)]));
        }

        Future<void> restoreSelected() async {
          final i = pickedBackup;
          if (i == null || i >= backups.length) {
            setD(() {
              tab = 1;
              status = tr('Erst ein Spiel (oder eine Sicherung) auswählen.');
            });
            return;
          }
          final item = backups[i];
          var acc = account;
          if (acc == 0) {
            for (final s in saves) {
              if (s.appid == item.appid) {
                acc = s.account;
                break;
              }
            }
          }
          if (acc == 0) {
            final accs = await Savegames.accounts(steamDir.path);
            if (accs.length == 1) acc = accs.first;
          }
          if (acc == 0) {
            setD(() => status = tr('Für dieses Spiel gibt es keinen Steam-Kontoordner. Starte das Spiel einmal auf diesem PC und versuche es dann erneut.'));
            return;
          }
          final name = item.name.isNotEmpty ? item.name : _gameName(item.appid);
          var ok = await _confirm(
            title: tr('Spielstände (Steam Cloud)'),
            message: tr('Sicherung von {0} vom {1} zurückspielen?\n\nDer aktuelle Stand wird vorher gesichert. Schließe das Spiel (am besten auch Steam), bevor du weitermachst.',
                [name, _saveWhen(item.created)]),
            okLabel: tr('Zurückspielen'),
          );
          if (!ok) return;
          if (await Savegames.steamRunning()) {
            ok = await _confirm(
              title: tr('Spielstände (Steam Cloud)'),
              message: tr('Steam läuft. Steam kann die zurückgespielten Dateien mit der Cloud-Kopie überschreiben. Für ein sauberes Zurückspielen Steam vorher schließen.\n\nTrotzdem zurückspielen?'),
              okLabel: tr('Zurückspielen'),
              danger: true,
            );
            if (!ok) return;
          }
          await applyOptions();
          final roots = await StorageScan.libraryFolders(steamDir.path);
          final resolve = Ludusavi.resolver(item.appid, _lud(),
              steamRoots: roots, extraRoots: lud.extraRoots, account: acc, installdirs: Ludusavi.installdirsOf(roots));
          final res = await Savegames.restore(
              item, item.hasRemote ? Savegames.targetFor(steamDir.path, acc, item.appid) : null, _saveDirPath,
              account: acc, resolve: resolve, registry: lud.registry);
          var msg = res.ok
              ? tr('{0} Dateien von {1} zurückgespielt. Sicherheitskopie: {2}', ['${res.files}', name, res.safetyBackup ?? '–'])
              : tr('Zurückspielen fehlgeschlagen: {0}', [res.detail]);
          if (res.ok && res.skipped > 0) {
            msg += ' ${tr('{0} Dateien übersprungen (ihr Ort existiert auf diesem PC nicht).', ['${res.skipped}'])}';
          }
          if (res.ok && res.registry > 0) msg += ' ${tr('{0} Registry-Dateien importiert.', ['${res.registry}'])}';
          _addLog(msg, tag: 'savegames', severity: res.ok ? 'info' : 'warn');
          await load();
          if (!ctx.mounted) return;
          setD(() => status = msg);
        }

        if (!started) {
          started = true;
          Future.microtask(load);
        }
        TextStyle cell([Color? c]) => TextStyle(color: c ?? p.text, fontSize: 12);
        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(tr('Spielstände (Steam Cloud)'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 900,
            height: 680,
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                  '${tr('Steam hält von jedem Spiel eine lokale Kopie der Cloud-Spielstände. Hier sicherst du sie als ZIP-Dateien, spielst einen älteren Stand zurück oder nimmst sie auf einen anderen PC mit (Sicherungsordner kopieren, dort auswählen, zurückspielen). Vor jedem Zurückspielen wird der aktuelle Stand zuerst gesichert. Schließe vorher das Spiel, am besten auch Steam; fragt Steam danach nach einem Cloud-Konflikt, wähle die Dateien auf diesem Computer.')} ${tr('Mit der Ludusavi-Datenbank umfasst die Sicherung auch Spielstände außerhalb der Steam Cloud (AppData, Dokumente, Spielordner, Registry).')}',
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
              const SizedBox(height: 8),
              Row(children: [
                Expanded(
                  child: TextField(
                    key: const ValueKey('save_dir'),
                    controller: dirCtrl,
                    style: cell(),
                    decoration: InputDecoration(labelText: tr('Sicherungsordner'), isDense: true),
                    onSubmitted: (_) async {
                      await applyOptions();
                      await load();
                    },
                  ),
                ),
                const SizedBox(width: 10),
                SizedBox(
                  width: 120,
                  child: TextField(
                    controller: keepCtrl,
                    style: cell(),
                    keyboardType: TextInputType.number,
                    decoration: InputDecoration(labelText: tr('Pro Spiel behalten'), isDense: true),
                  ),
                ),
              ]),
              const SizedBox(height: 4),
              Text(tr('(0 = alle behalten; Sicherheitskopien vor dem Zurückspielen werden nie gelöscht)'),
                  style: TextStyle(color: p.muted, fontSize: 11)),
              const SizedBox(height: 6),
              // v3.8.2: Ludusavi – basic row + "Erweitert"
              Text(tr('Spielstände außerhalb der Steam Cloud (Ludusavi-Datenbank)'),
                  style: TextStyle(color: p.accent, fontSize: 12.5, fontWeight: FontWeight.w600)),
              Row(children: [
                Checkbox(
                    key: const ValueKey('lud_enable'),
                    value: lud.enabled,
                    onChanged: busy ? null : (v) => setD(() => lud = ludRead(enabled: v == true))),
                Expanded(
                    child: Text(tr('Ludusavi-Datenbank nutzen (Spielstand-Ordner, Einstellungen, Registry-Schlüssel)'),
                        style: cell())),
                Text(tr('Prüfen:'), style: cell()),
                const SizedBox(width: 6),
                DropdownButton<String>(
                  key: const ValueKey('lud_scope'),
                  value: lud.scope,
                  dropdownColor: p.surface,
                  style: cell(),
                  items: [
                    DropdownMenuItem(value: kLudScopeLibrary, child: Text(tr('alle Spiele der Bibliothek (empfohlen)'))),
                    DropdownMenuItem(value: kLudScopeInstalled, child: Text(tr('nur installierte Spiele'))),
                    DropdownMenuItem(value: kLudScopeOff, child: Text(tr('nur Steam-Cloud-Ordner'))),
                  ],
                  onChanged: busy ? null : (v) => setD(() => lud = ludRead(scope: v)),
                ),
              ]),
              Row(children: [
                Expanded(child: Text(ludStatus, key: const ValueKey('lud_status'), style: TextStyle(color: p.muted, fontSize: 11.5))),
                TextButton(
                  key: const ValueKey('lud_update'),
                  onPressed: () async {
                    await applyOptions();
                    setD(() => ludStatus = tr('Suche nach einer neuen Ludusavi-Datenbank …'));
                    final ok = await _ludUpdate(done: (_) {
                      if (ctx.mounted) {
                        setD(() => ludStatus = _ludStatus());
                        unawaited(load());
                      }
                    });
                    if (!ok) setD(() => ludStatus = tr('Die Datenbank wird gerade schon aktualisiert.'));
                  },
                  child: Text(tr('Datenbank aktualisieren')),
                ),
              ]),
              Theme(
                data: Theme.of(ctx).copyWith(dividerColor: Colors.transparent),
                child: ExpansionTile(
                  key: const ValueKey('lud_advanced'),
                  dense: true,
                  tilePadding: EdgeInsets.zero,
                  title: Text(tr('Erweitert'), style: cell(p.accent)),
                  children: [
                    ConstrainedBox(
                      constraints: const BoxConstraints(maxHeight: 230),
                      child: SingleChildScrollView(
                        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                          Wrap(spacing: 4, children: [
                            for (final (label, value, set) in [
                              (tr('Orte mit Kennzeichen „save“ (empfohlen)'), lud.tagSave, (bool v) => ludRead(save: v)),
                              (tr('Orte mit Kennzeichen „config“ – Einstellungen, Tastenbelegung (empfohlen)'), lud.tagConfig,
                                  (bool v) => ludRead(config: v)),
                              (tr('Orte ohne Kennzeichen (empfohlen)'), lud.untagged, (bool v) => ludRead(untagged: v)),
                              (tr('Auch Orte prüfen, die für ein anderes Betriebssystem eingetragen sind'), lud.otherOs,
                                  (bool v) => ludRead(otherOs: v)),
                              (tr('Linux: in Proton-Präfixen suchen (empfohlen)'), lud.proton, (bool v) => ludRead(proton: v)),
                              (tr('Windows: Registry-Schlüssel sichern und zurückspielen (empfohlen)'), lud.registry,
                                  (bool v) => ludRead(registry: v)),
                              (tr('Steams eigenen Cloud-Ordner weiter mitsichern (empfohlen)'), lud.includeCloud,
                                  (bool v) => ludRead(cloud: v)),
                            ])
                              SizedBox(
                                width: 420,
                                child: CheckboxListTile(
                                  dense: true,
                                  contentPadding: EdgeInsets.zero,
                                  controlAffinity: ListTileControlAffinity.leading,
                                  value: value,
                                  title: Text(label, style: cell()),
                                  onChanged: (v) => setD(() => lud = set(v == true)),
                                ),
                              ),
                          ]),
                          Row(children: [
                            SizedBox(
                                width: 260,
                                child: TextField(
                                    controller: ludMaxFilesCtrl,
                                    style: cell(),
                                    keyboardType: TextInputType.number,
                                    decoration: InputDecoration(
                                        labelText: tr('Sicherheitsbremse – höchstens Dateien pro Spiel:'), isDense: true))),
                            const SizedBox(width: 12),
                            SizedBox(
                                width: 200,
                                child: TextField(
                                    controller: ludMaxMbCtrl,
                                    style: cell(),
                                    keyboardType: TextInputType.number,
                                    decoration: InputDecoration(labelText: tr('höchstens MB pro Spiel:'), isDense: true))),
                          ]),
                          TextField(
                              controller: ludRootsCtrl,
                              style: cell(),
                              decoration:
                                  InputDecoration(labelText: tr('Weitere Spieleordner (<root>, mit ; getrennt):'), isDense: true)),
                          TextField(
                              controller: ludUrlCtrl,
                              style: cell(),
                              decoration: InputDecoration(labelText: tr('Manifest-Adresse (nur https):'), isDense: true)),
                          Row(children: [
                            Expanded(
                              child: TextField(
                                  controller: ludFileCtrl,
                                  style: cell(),
                                  decoration: InputDecoration(labelText: tr('Manifest-Datei (Pfad)'), isDense: true)),
                            ),
                            TextButton(
                              onPressed: () async {
                                var n = 0;
                                try {
                                  n = _lud().importText(await File(ludFileCtrl.text.trim()).readAsString());
                                } catch (_) {}
                                if (!ctx.mounted) return;
                                setD(() {
                                  ludStatus = _ludStatus();
                                  status = n > 0
                                      ? tr('Manifest-Datei geladen: {0} Steam-Spiele.', ['$n'])
                                      : tr('Ludusavi-Datenbank konnte nicht geladen werden: {0}', ['0']);
                                });
                                if (n > 0) unawaited(load());
                              },
                              child: Text(tr('Manifest-Datei laden …')),
                            ),
                          ]),
                          Wrap(spacing: 6, children: [
                            TextButton(
                              onPressed: () async {
                                await applyOptions();
                                setD(() => ludStatus = tr('Suche nach einer neuen Ludusavi-Datenbank …'));
                                await _ludUpdate(
                                    force: true,
                                    done: (_) {
                                      if (ctx.mounted) {
                                        setD(() => ludStatus = _ludStatus());
                                        unawaited(load());
                                      }
                                    });
                              },
                              child: Text(tr('Komplett neu laden')),
                            ),
                            TextButton(onPressed: () => _openSteamUrl(kLudProjectUrl), child: const Text('Ludusavi Manifest (GitHub)')),
                            TextButton(onPressed: () => _openSteamUrl(kLudDataSourceUrl), child: const Text('PCGamingWiki')),
                          ]),
                          Text(
                              tr('Spielstand-Pfade: {0}. Die Datenbank wird von GitHub geladen und im Cache abgelegt; sie gehört nicht zur App.',
                                  [kLudLicenseText]),
                              style: TextStyle(color: p.muted, fontSize: 11)),
                        ]),
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 6),
              Row(children: [
                ChoiceChip(
                    key: const ValueKey('save_tab_games'),
                    label: Text('${tr('Spiele mit Spielständen')} (${saves.length})'),
                    selected: tab == 0,
                    onSelected: (_) => setD(() => tab = 0)),
                const SizedBox(width: 8),
                ChoiceChip(
                    key: const ValueKey('save_tab_backups'),
                    label: Text('${tr('Sicherungen')} (${backups.length})'),
                    selected: tab == 1,
                    onSelected: (_) => setD(() => tab = 1)),
              ]),
              const SizedBox(height: 6),
              Expanded(
                child: tab == 0
                    ? ListView.builder(
                        itemCount: saves.length,
                        itemBuilder: (_, i) {
                          final s = saves[i];
                          return CheckboxListTile(
                            key: ValueKey('save_game_$i'),
                            dense: true,
                            value: picked.contains(i),
                            onChanged: busy ? null : (v) => setD(() => v == true ? picked.add(i) : picked.remove(i)),
                            title: Text('${s.name} · AppID ${s.appid}', style: cell()),
                            subtitle: Text(
                                '${{'cloud': tr('Steam Cloud'), 'ludusavi': 'Ludusavi', 'both': tr('Cloud + Ludusavi')}[s.source]} · ${s.files} ${tr('Dateien')} · ${StorageScan.humanSize(s.size)} · ${tr('Letzte Änderung')}: ${_saveWhen(s.modified)}',
                                style: cell(p.muted)),
                            secondary: Row(mainAxisSize: MainAxisSize.min, children: [
                              IconButton(
                                key: ValueKey('save_edit_$i'),
                                tooltip: tr('✏ Spielstand bearbeiten…'),
                                icon: Icon(Icons.edit_note, size: 20, color: p.accent),
                                onPressed: () async {
                                  await applyOptions();
                                  await _openSaveEditor(s);
                                },
                              ),
                              IconButton(
                                key: ValueKey('save_places_$i'),
                                tooltip: tr('Orte anzeigen'),
                                icon: Icon(Icons.folder_open, size: 18, color: p.muted),
                                onPressed: () => unawaited(_showSavePlaces(s)),
                              ),
                            ]),
                          );
                        })
                    : ListView.builder(
                        itemCount: backups.length,
                        itemBuilder: (_, i) {
                          final b = backups[i];
                          final kind = b.tag == Savegames.tagBeforeRestore ? tr('Vor Zurückspielen') : tr('Sicherung');
                          return ListTile(
                            key: ValueKey('save_backup_$i'),
                            dense: true,
                            selected: pickedBackup == i,
                            leading: Icon(pickedBackup == i ? Icons.radio_button_checked : Icons.radio_button_unchecked,
                                size: 18, color: pickedBackup == i ? p.accent : p.muted),
                            onTap: busy ? null : () => setD(() => pickedBackup = i),
                            title: Text('${b.name.isNotEmpty ? b.name : _gameName(b.appid)} · ${_saveWhen(b.created)}', style: cell()),
                            subtitle: Text('$kind · ${b.files} ${tr('Dateien')} · ${StorageScan.humanSize(b.size)}', style: cell(p.muted)),
                          );
                        }),
              ),
              const SizedBox(height: 6),
              Text(status, key: const ValueKey('save_status'), style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
          actions: [
            TextButton(onPressed: busy ? null : () => unawaited(load()), child: Text(tr('↻ Neu laden'))),
            TextButton(
              onPressed: () async {
                await applyOptions();
                await Directory(_saveDirPath).create(recursive: true);
                _openFolder(_saveDirPath);
              },
              child: Text(tr('Sicherungsordner öffnen')),
            ),
            TextButton(
              key: const ValueKey('save_restore'),
              onPressed: busy ? null : () => unawaited(restoreSelected()),
              child: Text(tr('Gewählte Sicherung zurückspielen'), style: TextStyle(color: p.warning)),
            ),
            TextButton(
              key: const ValueKey('save_backup_all'),
              onPressed: busy || saves.isEmpty ? null : () => unawaited(runBackups(List.of(saves))),
              child: Text(tr('Alle sichern')),
            ),
            TextButton(
              key: const ValueKey('save_backup_sel'),
              onPressed: busy || picked.isEmpty
                  ? null
                  : () => unawaited(runBackups([for (final i in picked.toList()..sort()) saves[i]])),
              child: Text(tr('Auswahl sichern')),
            ),
            TextButton(
                onPressed: () async {
                  await applyOptions();
                  if (ctx.mounted) Navigator.of(ctx).pop();
                },
                child: Text(tr('Schließen'))),
          ],
        );
      }),
    );
    dirCtrl.dispose();
    keepCtrl.dispose();
    ludMaxFilesCtrl.dispose();
    ludMaxMbCtrl.dispose();
    ludRootsCtrl.dispose();
    ludUrlCtrl.dispose();
    ludFileCtrl.dispose();
  }

  // -- Savegame editor (v3.8.4) --------------------------------------------------

  String get _saveEditorRoot => '$_saveDirPath${Platform.pathSeparator}editor';

  Future<String?> _sedAsk(String title, String label, String initial, {bool multi = false, String? hint}) async {
    final p = AppPalette.of(widget.preset);
    final ctrl = TextEditingController(text: initial);
    final res = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        title: Text(title, style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 620,
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(label, style: TextStyle(color: p.muted, fontSize: 12)),
            const SizedBox(height: 6),
            TextField(
              key: const ValueKey('sed_value'),
              controller: ctrl,
              autofocus: true,
              maxLines: multi ? 8 : 1,
              style: TextStyle(color: p.text, fontSize: 13),
              onSubmitted: multi ? null : (v) => Navigator.of(ctx).pop(v),
            ),
            if (hint != null) ...[
              const SizedBox(height: 6),
              Text(hint, style: TextStyle(color: p.muted, fontSize: 11.5)),
            ],
          ]),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Abbrechen'))),
          ElevatedButton(
              key: const ValueKey('sed_value_ok'),
              onPressed: () => Navigator.of(ctx).pop(ctrl.text),
              child: const Text('OK')),
        ],
      ),
    );
    ctrl.dispose();
    return res;
  }

  // -- v4.0.0: values in plain words, ready-made cheats, the game's own codes and mods ------------
  Map<String, Object> _cheatOpts = Map.of(kCheatDefaults);
  CheatDefinitions? _cheatDefs;
  String get _cheatMenuLabel => _cheatDefs?.text('menu', L10n.language) ?? 'Cheats …';

  /// The Steam folder of an installed game.
  Future<String?> _installFolder(int appid) async {
    final steam = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (steam == null) return null;
    for (final root in await StorageScan.libraryFolders(steam.path)) {
      final name = Ludusavi.installdirsOf([root])[appid];
      if (name == null) continue;
      final dir = [root, 'steamapps', 'common', name].join(Platform.pathSeparator);
      if (Directory(dir).existsSync()) return dir;
    }
    return null;
  }

  Future<void> _openCheats({int appid = 0, SaveSet? save}) => CheatDialog.show(
        context,
        CheatHost(
          palette: AppPalette.of(widget.preset),
          language: L10n.language,
          options: _cheatOpts,
          cacheRules: _cacheRules,
          saveOptions: (o) async {
            _cheatOpts = Map.of(o);
            await ConfigStore.savePatch({...o});
          },
          library: {for (final g in _games) g.appid},
          saves: () async {
            while (_svtBusy) {
              await Future<void>.delayed(const Duration(milliseconds: 200));
            }
            if (!_svtScanned) await _svtScan();
            return _svtSaves;
          },
          sedOptions: _sedOpts,
          backupRoot: _saveEditorRoot,
          runningGames: () async => (await PlayDetect.runningAppIds()).difference({
            for (final o in const ['idle', 'achievements', 'cards', 'test']) ..._workerMgr.runningAppIdsForOwner(o),
          }),
          installFolder: _installFolder,
          openUrl: _openWebUrl,
          confirm: (title, message) => _confirm(title: title, message: message),
          askPath: (title) => _sedAsk(title, tr('Datei'), ''),
          openExpert: (s, file) => _openSaveEditor(s, file: s == null ? file : null, plain: false),
          log: (m) => _addLog(m, tag: 'savegames'),
        ),
        appid: appid,
        save: save,
      );

  Future<void> _openSaveEditor(SaveSet? save, {String? file, bool plain = true}) async {
    final p = AppPalette.of(widget.preset);
    final appid = save?.appid ?? 0;
    final cheatDefs = await CheatDefinitions.load();
    if (plain && save != null && _cheatOpts['cheats_prefer'] != false && ((cheatDefs.game(appid)?['fields'] as List?) ?? const []).isNotEmpty) {
      await _openCheats(appid: appid, save: save);
      return;
    }
    // online games and games with anti-cheat: look, but do not change anything
    final locked = appid == 0 ? '' : cheatDefs.lockReason(appid, await _installFolder(appid));
    if (!mounted) return;
    final title = save?.name ?? (file ?? '').split(RegExp(r'[\\/]')).last;
    var o = _sedOpts.copy();
    final keepCtrl = TextEditingController(text: '${o.backupKeep}');
    final maxMbCtrl = TextEditingController(text: '${o.maxMb}');
    final rowsCtrl = TextEditingController(text: '${o.sqliteRows}');
    final widthCtrl = TextEditingController(text: '${o.hexWidth}');
    final mapCtrl = TextEditingController(text: o.formatMap);
    final queryCtrl = TextEditingController();
    final replCtrl = TextEditingController();
    final otherCtrl = TextEditingController(text: file ?? '');
    var files = <SedFile>[];
    final regKeys = <String>[];
    SedDocument? doc;
    var shown = <SedEntry>[];
    List<(int, String, Uint8List)>? hits;
    var hexType = 'auto';
    var status = '';
    var started = false;
    var fullDone = false;
    const showMax = 20000;

    SedOptions read() {
      final cfg = o.toConfig()
        ..['save_editor_backup_keep'] = keepCtrl.text
        ..['save_editor_max_mb'] = maxMbCtrl.text
        ..['save_editor_sqlite_rows'] = rowsCtrl.text
        ..['save_editor_hex_width'] = widthCtrl.text
        ..['save_editor_format_map'] = mapCtrl.text;
      return SedOptions.fromConfig(cfg);
    }

    Future<void> apply() async {
      o = read();
      _sedOpts = o.copy();
      await ConfigStore.savePatch(o.toConfig());
    }

    String fmtName(String f) => {
          'json': 'JSON',
          'ini': 'INI/CFG',
          'xml': 'XML',
          'plist': tr('Property-List'),
          'sqlite': tr('SQLite-Datenbank'),
          'registry': 'Registry',
          'text': tr('Text'),
          'hex': tr('Hex-Ansicht (rohe Bytes)'),
        }[f] ??
        f;

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        void refresh() {
          final d = doc;
          if (d == null) {
            shown = [];
            return;
          }
          if (hits != null) return;
          var entries = d.entries();
          if (queryCtrl.text.isNotEmpty && d.fmt != 'hex') {
            try {
              entries = [for (final (e, _) in SaveEditor.search(entries, queryCtrl.text, o)) e];
            } on SedError catch (e) {
              status = tr('Suche nicht möglich: {0}', ['$e']);
              return;
            }
          }
          shown = entries.length > showMax ? entries.sublist(0, showMax) : entries;
          status = tr('{0} Werte.', ['${entries.length}']) +
              (entries.length > showMax ? ' ${tr('Es werden die ersten {0} gezeigt – mit Suchen eingrenzen.', ['$showMax'])}' : '');
        }

        Future<void> loadFiles() async {
          await apply();
          final places = <(String, String, String)>[
            for (final l in save?.locations ?? const <LudLocation>[]) (l.portable.isNotEmpty ? l.portable : l.path, l.path, l.kind),
          ];
          final list = save == null ? <SedFile>[] : SaveEditor.listFiles(cloud: save.path, places: places, options: o);
          final other = otherCtrl.text.trim();
          if (other.isNotEmpty && File(other).existsSync()) {
            final st = File(other).statSync();
            list.add(SedFile(other, tr('Andere Datei'), other, st.size, st.modified, SaveEditor.guessFormat(other, o)));
          }
          regKeys
            ..clear()
            ..addAll([if (o.registry && Platform.isWindows) for (final r in save?.registry ?? const <LudRegistryKey>[]) r.key]);
          setD(() {
            files = list;
            status = list.isEmpty && regKeys.isEmpty
                ? tr('Für dieses Spiel wurden keine Spielstand-Dateien gefunden. „Andere Datei öffnen…“ bearbeitet jede beliebige Datei.')
                : tr('{0} Dateien gefunden.', ['${list.length}']);
          });
        }

        Future<bool> discardOk() async {
          final d = doc;
          if (d == null || !d.dirty) return true;
          return _confirm(
              title: tr('Savegame-Editor – {0}', [title]),
              message: tr('{0} Änderungen sind noch nicht gespeichert. Verwerfen?', ['${d.changes.length}']),
              danger: true);
        }

        Future<void> openItem(String kind, String target, [String fmt = '']) async {
          if (!await discardOk()) return;
          await apply();
          try {
            final d = kind == 'registry' ? SaveEditor.openRegistry(target, o) : SaveEditor.openFile(target, o, fmt);
            if (locked.isNotEmpty) d.readonly = true;
            setD(() {
              doc = d;
              hits = null;
              refresh();
            });
          } catch (e) {
            setD(() => status = tr('Die Datei ließ sich nicht öffnen:\n{0}', ['$e']));
          }
        }

        Future<void> editEntry(SedEntry e) async {
          final d = doc;
          if (d == null) return;
          if (d.readonly || !e.editable) {
            setD(() => status = tr('Dieser Wert lässt sich hier nicht ändern.'));
            return;
          }
          final b64 = e.kind == 'str' ? SaveEditor.b64View(e.text()) : null;
          final multi = (e.kind == 'str' || e.kind == 'bytes') && (e.text().length > 60 || e.text().contains('\n'));
          final v = await _sedAsk(tr('Wert ändern'), '${e.path} (${e.kind})\n${tr('Jetzt: {0}', [e.text()])}', e.text(),
              multi: multi, hint: b64 == null ? null : tr('Sieht nach Base64 aus, entschlüsselt: {0}', [b64]));
          if (v == null) return;
          try {
            String? kind;
            if (!o.keepTypes && v.trim().isNotEmpty) {
              final (_, k) = SaveEditor.parseValue(v, e.kind, keepTypes: false);
              if (k != e.kind) kind = k;
            }
            d.set(e, v, kind);
          } on SedError catch (err) {
            setD(() => status = tr('Geht nicht: {0}', ['$err']));
            return;
          }
          setD(refresh);
        }

        Future<void> editHit((int, String, Uint8List) h) async {
          final d = doc;
          if (d is! HexDoc) return;
          final off = h.$1.toRadixString(16).toUpperCase().padLeft(8, '0');
          final isText = ['utf8', 'utf16', 'hex'].contains(h.$2);
          final v = await _sedAsk(
              tr('Wert ändern'),
              isText ? tr('Neuer Text bei {0} (gleiche Länge):', [off]) : tr('Neuer Wert bei {0} ({1}):', [off, h.$2]),
              '');
          if (v == null) return;
          try {
            if (isText) {
              final enc = {for (final (l, b) in SaveEditor.encodeNeedle(v, h.$2, o.endian)) l: b}[h.$2]!;
              if (enc.length != h.$3.length) {
                setD(() => status = tr('Der neue Text muss genau {0} Bytes haben.', ['${h.$3.length}']));
                return;
              }
              d.patch(h.$1, enc);
            } else {
              SaveEditor.hexReplace(d, h.$1, h.$2, v);
            }
          } catch (err) {
            setD(() => status = tr('Geht nicht: {0}', ['$err']));
            return;
          }
          setD(() => status = tr('Bei {0} geändert – Speichern drücken, um es zu schreiben.', [off]));
        }

        Future<void> doSearch() async {
          final d = doc;
          if (d == null) return;
          await apply();
          setD(() {
            if (d is HexDoc && queryCtrl.text.trim().isNotEmpty) {
              try {
                hits = SaveEditor.hexSearch(d, queryCtrl.text, hexType);
                status = tr('{0} Stellen gefunden – eine doppelt anklicken, um sie zu ändern.', ['${hits!.length}']);
              } catch (e) {
                status = tr('Suche nicht möglich: {0}', ['$e']);
              }
              return;
            }
            hits = null;
            refresh();
          });
        }

        Future<void> replaceAll() async {
          final d = doc;
          if (d == null || d.fmt == 'hex' || queryCtrl.text.isEmpty) return;
          await apply();
          final (n, errors) = SaveEditor.replaceAll(d, queryCtrl.text, replCtrl.text, o);
          setD(() {
            refresh();
            status = tr('{0} Werte ersetzt (noch nicht gespeichert).', ['$n']) +
                (errors.isEmpty ? '' : ' ${tr('Übersprungen: {0}', [errors.take(5).join('; ')])}');
          });
        }

        Future<void> doSave() async {
          final d = doc;
          if (d == null || !d.dirty) {
            setD(() => status = tr('Noch nichts geändert.'));
            return;
          }
          await apply();
          if (o.confirm &&
              !await _confirm(
                  title: tr('Savegame-Editor – {0}', [title]),
                  message: tr('{0} Änderungen schreiben?\n\n{1}', ['${d.changes.length}', SaveEditor.describeChanges(d, 25)]),
                  okLabel: tr('💾 Speichern'))) {
            return;
          }
          if (o.fullBackup && save != null && !fullDone) {
            try {
              await Savegames.backup(save, _saveDirPath, tag: 'before-edit', keep: _saveKeep);
              fullDone = true;
            } catch (e) {
              _addLog(tr('Spielstände: Sicherung von {0} ({1}) fehlgeschlagen: {2}', [title, '$appid', '$e']),
                  tag: 'savegames', severity: 'warn');
            }
          }
          final n = d.changes.length;
          try {
            final made = d.save(backupRoot: _saveEditorRoot, appid: appid);
            final msg = tr('Savegame-Editor: {0} Änderungen in {1} geschrieben (Sicherung: {2}).',
                ['$n', d.label.isNotEmpty ? d.label : d.path!.split(RegExp(r'[\\/]')).last, made ?? '–']);
            _addLog(msg, tag: 'savegames');
            setD(() {
              refresh();
              status = msg;
            });
          } on SedChangedOnDisk {
            setD(() => status = tr(
                'Die Datei hat sich seit dem Öffnen geändert (läuft das Spiel noch?). Es wurde nichts geschrieben – Neu laden drücken und noch einmal ändern.'));
          } catch (e) {
            setD(() => status = tr('Speichern fehlgeschlagen, die alte Datei ist unverändert:\n{0}', ['$e']));
          }
        }

        Future<void> undoLast() async {
          final d = doc;
          if (d == null || d.path == null) return;
          if (!await _confirm(
              title: tr('Savegame-Editor – {0}', [title]),
              message: tr('Die Datei wiederherstellen, wie sie vor dem letzten Speichern war?'))) {
            return;
          }
          final done = await SaveEditor.restoreLast(_saveEditorRoot, d.path!, appid);
          if (done == null) {
            setD(() => status = tr('Von dieser Datei gibt es noch keine Sicherung.'));
            return;
          }
          d.changes.clear();
          final name = d.path!.split(RegExp(r'[\\/]')).last;
          _addLog(tr('Savegame-Editor: {0} aus der letzten Sicherung wiederhergestellt.', [name]), tag: 'savegames');
          await openItem('file', d.path!, d.fmt == 'hex' ? 'hex' : '');
          setD(() => status = tr('Savegame-Editor: {0} aus der letzten Sicherung wiederhergestellt.', [name]));
        }

        if (!started) {
          started = true;
          Future.microtask(() async {
            await loadFiles();
            if (save == null && file != null) await openItem('file', file);
          });
        }
        TextStyle cell([Color? c]) => TextStyle(color: c ?? p.text, fontSize: 12);
        Widget check(String label, bool value, void Function(bool) set, {Key? key}) => Row(mainAxisSize: MainAxisSize.min, children: [
              Checkbox(key: key, value: value, onChanged: (v) => setD(() => set(v == true))),
              Text(label, style: cell()),
              const SizedBox(width: 8),
            ]);
        Widget num(String label, TextEditingController c) => SizedBox(
            width: 190,
            child: TextField(
                controller: c,
                style: cell(),
                keyboardType: TextInputType.number,
                decoration: InputDecoration(labelText: label, isDense: true)));
        Widget pick(String label, String value, List<String> values, void Function(String) set) =>
            Row(mainAxisSize: MainAxisSize.min, children: [
              Text(label, style: cell()),
              const SizedBox(width: 4),
              DropdownButton<String>(
                value: value,
                dropdownColor: p.surface,
                style: cell(),
                items: [for (final v in values) DropdownMenuItem(value: v, child: Text(v))],
                onChanged: (v) => setD(() => set(v ?? value)),
              ),
              const SizedBox(width: 12),
            ]);
        final d = doc;
        final docInfo = d == null
            ? tr('Links eine Datei wählen.')
            : '${d.label.isNotEmpty ? d.label : d.path}\n${[
                fmtName(d.fmt),
                if (d.wrap.isNotEmpty) tr('gepackt mit {0}', [d.wrap]),
                if (d.readonly) locked.isNotEmpty ? '🔒' : tr('nur lesen (zu groß)'),
                if (d.dirty) tr('{0} ungespeicherte Änderungen', ['${d.changes.length}']),
              ].join(' · ')}';
        final groups = <String, List<SedFile>>{};
        for (final f in files) {
          groups.putIfAbsent(f.root, () => []).add(f);
        }
        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(tr('Savegame-Editor – {0}', [title]), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 1180,
            height: 740,
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                  locked.isNotEmpty ? '🔒 ${cheatDefs.text('locked_$locked', L10n.language)}' : tr('Links eine Datei wählen, einen Wert doppelt anklicken und ändern, dann Speichern drücken. Jede Datei wird vor dem Schreiben kopiert (Rückgängig holt sie zurück). Spiel vorher schließen – ein laufendes Spiel überschreibt deine Änderungen oder bemerkt sie. JSON, INI/CFG, XML, plist, SQLite, die Registry (Unity-PlayerPrefs) und gzip/zlib-gepackte Spielstände werden in ihrem eigenen Format bearbeitet, alles andere öffnet die Hex-Ansicht.'),
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
              Wrap(crossAxisAlignment: WrapCrossAlignment.center, children: [
                check(tr('Datei vor jedem Speichern sichern (empfohlen)'), o.backup, (v) => o.backup = v, key: const ValueKey('sed_backup')),
                check(tr('Änderungen zeigen und vor dem Speichern fragen'), o.confirm, (v) => o.confirm = v),
                check(tr('Werttypen beibehalten (eine Zahl bleibt eine Zahl)'), o.keepTypes, (v) => o.keepTypes = v),
              ]),
              Theme(
                data: Theme.of(ctx).copyWith(dividerColor: Colors.transparent),
                child: ExpansionTile(
                  key: const ValueKey('sed_advanced'),
                  dense: true,
                  tilePadding: EdgeInsets.zero,
                  title: Text(tr('Erweitert'), style: cell(p.accent)),
                  onExpansionChanged: (_) => unawaited(apply()),
                  children: [
                    Wrap(crossAxisAlignment: WrapCrossAlignment.center, children: [
                      check(tr('Komplette ZIP-Sicherung des Spiels vor dem ersten Speichern'), o.fullBackup, (v) => o.fullBackup = v),
                      check(tr('Abbrechen, wenn das Spiel die Datei inzwischen geändert hat'), o.checkChanged, (v) => o.checkChanged = v),
                      check(tr('gzip/zlib-Spielstände entpacken'), o.decompress, (v) => o.decompress = v),
                      check(tr('Unbekannte Dateien in der Hex-Ansicht öffnen'), o.hexFallback, (v) => o.hexFallback = v),
                      check(tr('Registry-Schlüssel bearbeiten (Windows)'), o.registry, (v) => o.registry = v),
                      check(tr('Alle Dateien auflisten'), o.listAll, (v) => o.listAll = v),
                    ]),
                    Wrap(spacing: 12, children: [
                      num(tr('Sicherungen pro Spiel (0 = alle):'), keepCtrl),
                      num(tr('Nur lesen ab (MB):'), maxMbCtrl),
                      num(tr('SQLite-Zeilen pro Tabelle:'), rowsCtrl),
                      num(tr('Hex-Bytes pro Zeile:'), widthCtrl),
                    ]),
                    Wrap(crossAxisAlignment: WrapCrossAlignment.center, children: [
                      pick(tr('JSON-Einrückung:'), o.jsonIndent, kSedIndents, (v) => o.jsonIndent = v),
                      pick(tr('Text-Kodierung:'), o.encoding, kSedEncodings, (v) => o.encoding = v),
                      pick(tr('Byte-Reihenfolge:'), o.endian, kSedEndians, (v) => o.endian = v),
                    ]),
                    TextField(
                        controller: mapCtrl,
                        style: cell(),
                        decoration: InputDecoration(labelText: tr('Eigene Regeln:'), isDense: true)),
                    const SizedBox(height: 4),
                    Text(
                        tr('Eigene Regeln ordnen einer Dateiendung ein Format zu, z. B. „sav=json; dat=hex“. JSON-Einrückung „auto“ ändert nur die bearbeiteten Werte und lässt den Rest der Datei Byte für Byte, wie er war. Little Endian benutzt fast jedes PC-Spiel.'),
                        style: TextStyle(color: p.muted, fontSize: 11)),
                  ],
                ),
              ),
              Expanded(
                child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  SizedBox(
                    width: 320,
                    child: Column(children: [
                      Expanded(
                        child: ListView(key: const ValueKey('sed_files'), children: [
                          for (final MapEntry(key: root, value: list) in groups.entries) ...[
                            Padding(
                                padding: const EdgeInsets.only(top: 6, bottom: 2),
                                child: Text(root, style: cell(p.accent))),
                            for (final f in list)
                              ListTile(
                                key: ValueKey('sed_file_${f.rel}'),
                                dense: true,
                                selected: d?.path == f.path,
                                title: Text(f.rel, style: cell()),
                                trailing: Text('${f.fmt.isEmpty ? '?' : f.fmt} · ${StorageScan.humanSize(f.size)}', style: cell(p.muted)),
                                onTap: () => unawaited(openItem('file', f.path)),
                              ),
                          ],
                          if (regKeys.isNotEmpty) ...[
                            Padding(padding: const EdgeInsets.only(top: 6, bottom: 2), child: Text(tr('Registry'), style: cell(p.accent))),
                            for (final k in regKeys)
                              ListTile(dense: true, title: Text(k, style: cell()), onTap: () => unawaited(openItem('registry', k))),
                          ],
                        ]),
                      ),
                      Row(children: [
                        Expanded(
                            child: TextField(
                                controller: otherCtrl,
                                style: cell(),
                                decoration: InputDecoration(labelText: tr('Datei (kompletter Pfad)'), isDense: true))),
                        TextButton(
                            onPressed: () async {
                              final path = otherCtrl.text.trim();
                              if (path.isEmpty) return;
                              await loadFiles();
                              await openItem('file', path);
                            },
                            child: Text(tr('Andere Datei öffnen…'))),
                      ]),
                    ]),
                  ),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Text(docInfo, key: const ValueKey('sed_doc'), style: cell()),
                      Row(children: [
                        Expanded(
                            child: TextField(
                                key: const ValueKey('sed_query'),
                                controller: queryCtrl,
                                style: cell(),
                                decoration: InputDecoration(labelText: tr('Suchen:'), isDense: true),
                                onSubmitted: (_) => unawaited(doSearch()))),
                        if (d is HexDoc) ...[
                          const SizedBox(width: 8),
                          DropdownButton<String>(
                            value: hexType,
                            dropdownColor: p.surface,
                            style: cell(),
                            items: [for (final v in kSedHexTypes) DropdownMenuItem(value: v, child: Text(v))],
                            onChanged: (v) => setD(() => hexType = v ?? 'auto'),
                          ),
                        ],
                        TextButton(onPressed: () => unawaited(doSearch()), child: Text(tr('Suchen'))),
                      ]),
                      Wrap(crossAxisAlignment: WrapCrossAlignment.center, children: [
                        check(tr('Groß/klein beachten'), o.matchCase, (v) {
                          o.matchCase = v;
                          refresh();
                        }),
                        check(tr('Regulärer Ausdruck'), o.regex, (v) {
                          o.regex = v;
                          refresh();
                        }),
                        check(tr('In Namen suchen'), o.keys, (v) {
                          o.keys = v;
                          refresh();
                        }),
                        check(tr('In Werten suchen'), o.values, (v) {
                          o.values = v;
                          refresh();
                        }),
                        check(tr('Ganzer Wert'), o.whole, (v) {
                          o.whole = v;
                          refresh();
                        }),
                      ]),
                      Row(children: [
                        Expanded(
                            child: TextField(
                                key: const ValueKey('sed_repl'),
                                controller: replCtrl,
                                style: cell(),
                                decoration: InputDecoration(labelText: tr('Ersetzen durch:'), isDense: true))),
                        TextButton(
                            key: const ValueKey('sed_replace_all'),
                            onPressed: () => unawaited(replaceAll()),
                            child: Text(tr('Alle ersetzen'))),
                      ]),
                      const SizedBox(height: 4),
                      Expanded(
                        child: hits != null
                            ? ListView.builder(
                                itemCount: hits!.length > showMax ? showMax : hits!.length,
                                itemBuilder: (_, i) {
                                  final h = hits![i];
                                  return ListTile(
                                    dense: true,
                                    title: Text('${h.$1.toRadixString(16).toUpperCase().padLeft(8, '0')} · ${h.$2}', style: cell()),
                                    subtitle: Text(h.$3.map((b) => b.toRadixString(16).padLeft(2, '0')).join(' '), style: cell(p.muted)),
                                    onTap: () => unawaited(editHit(h)),
                                  );
                                })
                            : ListView.builder(
                                key: const ValueKey('sed_entries'),
                                itemCount: shown.length,
                                itemBuilder: (_, i) {
                                  final e = shown[i];
                                  var text = e.text();
                                  if (d is HexDoc) text = '$text   ${HexDoc.ascii(e.value as List<int>)}';
                                  if (text.length > 300) text = '${text.substring(0, 300)}…';
                                  return InkWell(
                                    key: ValueKey('sed_entry_$i'),
                                    onDoubleTap: () => unawaited(editEntry(e)),
                                    onTap: () => unawaited(editEntry(e)),
                                    child: Padding(
                                      padding: const EdgeInsets.symmetric(vertical: 4, horizontal: 4),
                                      child: Row(children: [
                                        Expanded(flex: 4, child: Text(e.path, style: cell(), overflow: TextOverflow.ellipsis)),
                                        SizedBox(width: 60, child: Text(e.kind, style: cell(p.muted))),
                                        Expanded(
                                            flex: 5,
                                            child: Text(text.replaceAll('\n', '⏎'),
                                                style: cell(e.editable ? p.text : p.muted), overflow: TextOverflow.ellipsis)),
                                      ]),
                                    ),
                                  );
                                }),
                      ),
                    ]),
                  ),
                ]),
              ),
              const SizedBox(height: 6),
              Text(status, key: const ValueKey('sed_status'), style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
          actions: [
            TextButton(
                onPressed: () async {
                  final dir = '$_saveEditorRoot${Platform.pathSeparator}${appid > 0 ? appid : 'files'}';
                  await Directory(dir).create(recursive: true);
                  _openFolder(dir);
                },
                child: Text(tr('Sicherungsordner'))),
            TextButton(
                onPressed: d == null
                    ? null
                    : () => unawaited(d.path != null ? openItem('file', d.path!, d.fmt == 'hex' ? 'hex' : '') : openItem('registry', d.label)),
                child: Text(tr('Neu laden'))),
            TextButton(
                onPressed: d?.path == null ? null : () => unawaited(openItem('file', d!.path!, 'hex')),
                child: Text(tr('Als Hex öffnen'))),
            TextButton(
                onPressed: d?.path == null ? null : () => unawaited(undoLast()), child: Text(tr('↶ Letztes Speichern rückgängig'))),
            ElevatedButton(
                key: const ValueKey('sed_save'),
                onPressed: () => unawaited(doSave()),
                child: Text(tr('💾 Speichern'), style: const TextStyle(fontWeight: FontWeight.w800))),
            TextButton(
                onPressed: () async {
                  if (!await discardOk()) return;
                  await apply();
                  if (ctx.mounted) Navigator.of(ctx).pop();
                },
                child: Text(tr('Schließen'))),
          ],
        );
      }),
    );
    for (final c in [keepCtrl, maxMbCtrl, rowsCtrl, widthCtrl, mapCtrl, queryCtrl, replCtrl, otherCtrl]) {
      c.dispose();
    }
  }

  // -- Library tidy-up: Steam collections (D) -----------------------------------

  Future<void> _openCollections() async {
    final steamDir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (!mounted) return;
    if (steamDir == null) {
      _showToast(tr('Steam-Ordner oder Steam-Konto nicht gefunden.'));
      return;
    }
    var account = Savegames.accountId(await _wishSteamId());
    if (account == 0) {
      final ud = Directory([steamDir.path, 'userdata'].join(Platform.pathSeparator));
      final ids = <int>[];
      if (await ud.exists()) {
        await for (final e in ud.list()) {
          final n = int.tryParse(e.path.split(RegExp(r'[\\/]')).last);
          if (e is Directory && n != null && n > 0) ids.add(n);
        }
      }
      if (ids.length == 1) account = ids.first;
    }
    if (!mounted) return;
    if (account == 0) {
      _showToast(tr('Steam-Ordner oder Steam-Konto nicht gefunden.'));
      return;
    }
    final folder = CollectionsTidy.cloudDir(steamDir.path, account);
    if (!await File('$folder${Platform.pathSeparator}${CollectionsTidy.nsFile}').exists()) {
      _showToast(tr('Keine Steam-Sammlungsdatei für Konto {0} gefunden. Bitte Steam einmal mit diesem Konto öffnen.', ['$account']));
      return;
    }
    final installed = await CollectionsTidy.installedAppIds(steamDir.path);
    final played = await SteamVdfReader.readLastPlayed(
        File([Directory(folder).parent.path, 'localconfig.vdf'].join(Platform.pathSeparator)));
    if (!mounted) return;
    await showDialog<void>(
      context: context,
      builder: (_) => CollectionsDialog(
        palette: AppPalette.of(widget.preset),
        rules: _collRules,
        autoRules: _collAutoRules,
        prefix: _collPrefix,
        minSize: _collMinSize,
        host: CollectionsHost(
          folder: folder,
          dataDir: _dataDir,
          installed: installed,
          games: [
            for (final g in _games)
              TidyGame(g.appid,
                  name: g.name,
                  playtimeMinutes: g.playtimeMinutes,
                  isFree: g.isFree,
                  isFamily: g.isFamily,
                  achTotal: g.achTotal < 0 ? null : g.achTotal,
                  achUnlocked: g.achUnlocked,
                  achProtected: g.achProtected)
          ],
          tagNames: _ssTagNames(),
          tagLanguage: _ssTagLanguage(),
          knownStore: {...?_catalog?.apps, ..._collStore},
          loadStore: (ids, {known = const {}, shouldStop, onProgress}) async {
            final got = await collLoadStore(ids, known: known, shouldStop: shouldStop, onProgress: onProgress);
            _collStore.addAll(got);
            return got;
          },
          save: (patch) {
            _collRules = (patch['collections_rules'] as List<String>?) ?? _collRules;
            _collPrefix = (patch['collections_prefix'] as String?) ?? _collPrefix;
            _collMinSize = (patch['collections_min_size'] as int?) ?? _collMinSize;
            _collAutoRules = (patch['collections_auto_rules'] as List<CollRule>?) ?? _collAutoRules;
            unawaited(ConfigStore.savePatch(patch));
          },
          confirm: _confirm,
          toast: _showToast,
          log: (msg) => _addLog(msg, tag: 'collections'),
          steamRunning: Savegames.steamRunning,
          facts: _factOptions,
          played: played,
        ),
      ),
    );
  }

  /// v4.0.6: screenshots and Workshop files of this PC.
  Future<void> _openMedia() async {
    final steamDir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (!mounted) return;
    if (steamDir == null) {
      _showToast(tr('Steam-Ordner nicht gefunden – bitte in den Einstellungen angeben.'));
      return;
    }
    final account = Savegames.accountId(await _wishSteamId());
    final names = <int, String>{};
    for (final lib in await StorageScan.libraryFolders(steamDir.path)) {
      final (found, _) = await StorageScan.scanLibrary(lib, sizeOf: (_) async => 0);
      for (final a in found.apps) {
        names[a.appid] = a.name;
      }
    }
    for (final g in _games) {
      names[g.appid] = g.name;
    }
    if (!mounted) return;
    final age = cacheMaxAge(cacheRuleFor(_cacheRules, 'workshop_details'), 'workshop_details');
    await showDialog<void>(
      context: context,
      builder: (_) => MediaDialog(
        palette: AppPalette.of(widget.preset),
        options: _mediaOpts,
        host: MediaHost(
          steam: steamDir.path,
          account: account,
          dataDir: _dataDir,
          cacheFile: '${CacheDir.of(_dataDir)}${Platform.pathSeparator}workshop_details.json',
          cacheDays: age == null ? 7 : age / 86400,
          names: names,
          save: (patch) {
            _mediaOpts = _mediaOpts.patched(patch);
            _saveUiPref(patch);
          },
          confirm: _confirm,
          toast: _showToast,
          log: (msg) => _addLog(msg, tag: 'media'),
          openPath: _openFolder,
          openUrl: _openWebUrl,
        ),
      ),
    );
  }

  // -- Wishlist and deal alarm (E) --------------------------------------------

  Future<String> _wishSteamId() async {
    final sid = _userConfig.steamId.trim();
    if (RegExp(r'^\d{17}$').hasMatch(sid)) return sid;
    try {
      final dir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
      if (dir != null) {
        final local = await SteamVdfReader.detectSteamId64(dir);
        if (local != null && local.isNotEmpty) return local;
      }
    } catch (_) {}
    final fromLogin = _cardSteamId;
    return fromLogin == null ? '' : '$fromLogin';
  }

  void _maybeRunWishlistCheck() {
    if (!_usingRealSteam || _wishHours <= 0 || _wishBusy || _holds('scans')) return;
    final last = _wishLastCheck;
    if (last == null) {
      _wishBusy = true;
      unawaited(Wishlist.loadAlerts(_userConfig.dataDirPath).then((v) {
        _wishLastCheck = v.$2;
        _wishBusy = false;
      }));
      return;
    }
    if (Wishlist.isDue(last, _wishHours)) unawaited(_runWishlistCheck());
  }

  /// Loads wishlist + prices, logs new deals. Returns (all items sorted, new deals, error text).
  Future<(List<WishItem>, List<WishItem>, String)> _runWishlistCheck({bool manual = false}) async {
    if (_wishBusy) return (<WishItem>[], <WishItem>[], tr('läuft schon …'));
    _wishBusy = true;
    try {
      final sid = await _wishSteamId();
      if (sid.isEmpty) return (<WishItem>[], <WishItem>[], tr('Keine SteamID64 gefunden – bitte in den Einstellungen eintragen.'));
      final now = DateTime.now().millisecondsSinceEpoch / 1000;
      _wishLastCheck = now;
      final wish = await Wishlist.fetchWishlist(sid, _userConfig.apiKey);
      if (wish == null) return (<WishItem>[], <WishItem>[], tr('Wunschliste konnte nicht geladen werden (Netzwerk?).'));
      if (wish.isEmpty) {
        return (
          <WishItem>[],
          <WishItem>[],
          tr('Wunschliste ist leer oder privat – in Steam › Profil › Privatsphäre öffentlich stellen oder einen Web-API-Key eintragen.')
        );
      }
      final country = _wishCountry.isNotEmpty ? _wishCountry : Wishlist.defaultCountry();
      final prices = await Wishlist.fetchPrices([for (final w in wish) w.appid], country,
          language: L10n.steamLanguage);
      final items = Wishlist.sortItems(Wishlist.merge(wish, prices));
      Kept.saveWishlist(CacheDir.of(_cacheDataDir), sid, items);
      final (reported, _) = await Wishlist.loadAlerts(_userConfig.dataDirPath);
      final (deals, updated) = Wishlist.newDeals(items, reported, _wishMinDiscount, _wishMaxPrice);
      await Wishlist.saveAlerts(_userConfig.dataDirPath, updated, now);
      _addLog(tr('Wunschliste: {0} Spiele, {1} im Angebot, {2} neue(s) Angebot(e).',
          ['${items.length}', '${items.where((i) => i.onSale).length}', '${deals.length}']), tag: 'wishlist');
      for (final d in deals.take(25)) {
        _addLog(tr('Angebot auf deiner Wunschliste: {0} −{1} % für {2} (sonst {3}).',
            [d.displayName, '${d.discountPct}', d.priceText, d.originalText.isEmpty ? '–' : d.originalText]),
            tag: 'wishlist', severity: 'warn');
      }
      if (deals.isNotEmpty && !manual && mounted) {
        _showToast(tr('🏷 {0} neue(s) Angebot(e) auf deiner Wunschliste', ['${deals.length}']));
      }
      return (items, deals, '');
    } finally {
      _wishBusy = false;
    }
  }

  /// The wishlist of the last time (v4.5.7).
  Future<(List<WishItem>, double)> _keptWishlist() async => Kept.loadWishlist(CacheDir.of(_cacheDataDir), await _wishSteamId());

  Future<void> _openWishlist() async {
    final p = AppPalette.of(widget.preset);
    final hoursCtrl = TextEditingController(text: '$_wishHours');
    final discCtrl = TextEditingController(text: '$_wishMinDiscount');
    final priceCtrl = TextEditingController(text: _wishMaxPrice == 0 ? '0' : '$_wishMaxPrice');
    final ccCtrl = TextEditingController(text: _wishCountry);
    var items = <WishItem>[];
    var busy = false;
    var status = tr('„Jetzt prüfen“ drücken, um die Wunschliste zu laden.');
    final (kept, keptAt) = await _keptWishlist();
    if (!mounted) return;
    if (kept.isNotEmpty) {
      items = kept;
      status = keptAge(keptAt);
    }

    void saveOpts() {
      _wishHours = Wishlist.normalizeHours(hoursCtrl.text);
      _wishMinDiscount = Wishlist.normalizeDiscount(discCtrl.text);
      _wishMaxPrice = Wishlist.normalizePrice(priceCtrl.text);
      _wishCountry = Wishlist.normalizeCountry(ccCtrl.text);
      _saveUiPref({
        'wishlist_check_hours': _wishHours,
        'wishlist_min_discount': _wishMinDiscount,
        'wishlist_max_price': _wishMaxPrice,
        'wishlist_country': _wishCountry,
      });
    }

    Widget field(String label, TextEditingController c, double w, String key) => Row(mainAxisSize: MainAxisSize.min, children: [
          Text(label, style: TextStyle(color: p.text, fontSize: 12)),
          const SizedBox(width: 4),
          SizedBox(
            width: w,
            child: TextField(
              key: ValueKey(key),
              controller: c,
              style: TextStyle(color: p.text, fontSize: 12),
              decoration: const InputDecoration(isDense: true),
            ),
          ),
        ]);

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        Future<void> check() async {
          saveOpts();
          setD(() {
            busy = true;
            status = tr('lade Wunschliste und Preise …');
          });
          final (got, deals, err) = await _runWishlistCheck(manual: true);
          if (!ctx.mounted) return;
          setD(() {
            busy = false;
            if (got.isNotEmpty) items = got;
            status = err.isNotEmpty
                ? err
                : tr('Wunschliste: {0} Spiele, {1} im Angebot, {2} neue(s) Angebot(e).',
                    ['${got.length}', '${got.where((i) => i.onSale).length}', '${deals.length}']);
          });
        }

        String ends(WishItem i) {
          if (i.discountEnd <= 0) return '';
          final d = DateTime.fromMillisecondsSinceEpoch(i.discountEnd * 1000);
          String two(int v) => v.toString().padLeft(2, '0');
          return '${two(d.day)}.${two(d.month)}. ${two(d.hour)}:${two(d.minute)}';
        }

        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(tr('Wunschliste und Angebots-Alarm'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 820,
            height: 520,
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                  tr('Deine Steam-Wunschliste mit den heutigen Preisen. Die App meldet ein Spiel einmal, wenn sein Rabatt deinen Prozentwert erreicht oder der Angebotspreis auf deine Grenze fällt (0 = diese Regel ignorieren). Mit einem Prüf-Abstand schaut die App selbst nach und schreibt neue Angebote ins Protokoll. Die Wunschliste muss öffentlich sein oder ein Web-API-Key eingetragen. Doppelklick öffnet die Store-Seite.'),
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
              const SizedBox(height: 8),
              Wrap(spacing: 14, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
                field(tr('Prüfen alle (Std., 0 = aus)'), hoursCtrl, 44, 'wish_hours'),
                field(tr('ab Rabatt %'), discCtrl, 44, 'wish_discount'),
                field(tr('oder Preis ≤'), priceCtrl, 60, 'wish_price'),
                field('${tr('Land')} (${Wishlist.defaultCountry()})', ccCtrl, 36, 'wish_country'),
              ]),
              const SizedBox(height: 8),
              Expanded(
                child: ListView.builder(
                  itemCount: items.length,
                  itemBuilder: (_, i) {
                    final it = items[i];
                    final deal = Wishlist.isDeal(it, _wishMinDiscount, _wishMaxPrice);
                    return InkWell(
                      key: ValueKey('wish_${it.appid}'),
                      onDoubleTap: () => _openSteamUrl(it.url),
                      child: Padding(
                        padding: const EdgeInsets.symmetric(vertical: 5, horizontal: 4),
                        child: Row(children: [
                          Expanded(
                              child: Text(it.displayName,
                                  overflow: TextOverflow.ellipsis,
                                  style: TextStyle(color: deal ? p.success : p.text, fontSize: 12.5))),
                          SizedBox(
                              width: 70,
                              child: Text(it.onSale ? '-${it.discountPct} %' : '',
                                  style: TextStyle(color: deal ? p.success : p.muted, fontSize: 12))),
                          SizedBox(width: 90, child: Text(it.priceText, style: TextStyle(color: p.text, fontSize: 12))),
                          SizedBox(
                              width: 90,
                              child: Text(it.onSale ? it.originalText : '',
                                  style: TextStyle(color: p.muted, fontSize: 11.5, decoration: TextDecoration.lineThrough))),
                          SizedBox(width: 110, child: Text(ends(it), style: TextStyle(color: p.muted, fontSize: 11.5))),
                        ]),
                      ),
                    );
                  },
                ),
              ),
              const SizedBox(height: 6),
              Text(status, key: const ValueKey('wish_status'), style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
          actions: [
            TextButton(
              key: const ValueKey('wish_check'),
              onPressed: busy ? null : () => unawaited(check()),
              child: Text(tr('Jetzt prüfen')),
            ),
            TextButton(
                onPressed: () {
                  saveOpts();
                  Navigator.of(ctx).pop();
                },
                child: Text(tr('Schließen'))),
          ],
        );
      }),
    );
    hoursCtrl.dispose();
    discCtrl.dispose();
    priceCtrl.dispose();
    ccCtrl.dispose();
  }

  String _keyStateLabel(KeyState s) => switch (s) {
        KeyState.redeemed => tr('✔ eingelöst'),
        KeyState.owned => tr('schon im Besitz'),
        KeyState.invalid => tr('ungültiger Key'),
        KeyState.used => tr('schon benutzt'),
        KeyState.baseGame => tr('Basisspiel fehlt'),
        KeyState.region => tr('Region gesperrt'),
        KeyState.rateLimit => tr('Steam-Limit erreicht'),
        KeyState.auth => tr('nicht angemeldet'),
        KeyState.failed => tr('Fehler'),
        KeyState.waiting => tr('wartet'),
      };

  /// Checklist item G: paste any text, every Steam key in it is redeemed one after another.
  Future<void> _openKeyRedeem() async {
    if (!_usingRealSteam || !_userConfig.hasFreeSession) {
      _showToast(tr('Bitte zuerst bei Free Packages anmelden (Steam-Login).'));
      return;
    }
    final p = AppPalette.of(widget.preset);
    final cfg = _userConfig;
    final input = TextEditingController();
    var keys = <String>[];
    final results = <String, KeyResult>{};
    var busy = false;
    var stop = false;
    var status = tr('Text mit Keys einfügen – egal wie formatiert.');

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        Future<void> start() async {
          if (keys.isEmpty) return;
          final ok = await _confirm(
            title: tr('Keys einlösen'),
            message: tr('{0} Key(s) jetzt in deinem Steam-Konto einlösen? Steam erlaubt nur eine begrenzte Zahl Versuche pro Stunde; bei Erreichen des Limits hält die App an.',
                ['${keys.length}']),
            okLabel: tr('Einlösen'),
          );
          if (!ok || !ctx.mounted) return;
          setD(() {
            busy = true;
            stop = false;
            results.clear();
          });
          final marks = Map.of(_stopMarks);
          _keysBusy = true;
          final all = await KeyRedeem.redeemAll(
            List.of(keys),
            (k) => KeyRedeem.redeem(cfg, k),
            shouldStop: () => stop || _stoppedSince(marks, 'tools'),
            onResult: (r) {
              final pkg = r.title.isEmpty ? '' : ' – ${r.title}';
              _addLog(tr('Keys: {0} → {1}{2}', [KeyRedeem.mask(r.key), _keyStateLabel(r.state), pkg]),
                  tag: 'free', severity: r.state == KeyState.redeemed || r.state == KeyState.waiting ? 'info' : 'warn');
              if (ctx.mounted) {
                setD(() {
                  results[r.key] = r;
                  status = tr('{0} von {1} bearbeitet …', ['${results.length}', '${keys.length}']);
                });
              }
            },
          );
          _keysBusy = false;
          await KeyRedeem.appendHistory(cfg.dataDirPath, all);
          final sum = KeyRedeem.summary(all);
          var msg = tr('Keys: {0} eingelöst, {1} nicht eingelöst, {2} wartend.', [
            '${sum[KeyState.redeemed] ?? 0}',
            '${all.length - (sum[KeyState.redeemed] ?? 0) - (sum[KeyState.waiting] ?? 0)}',
            '${sum[KeyState.waiting] ?? 0}',
          ]);
          if ((sum[KeyState.rateLimit] ?? 0) > 0) {
            msg += ' ${tr('Steam-Limit erreicht – den Rest in etwa einer Stunde erneut versuchen.')}';
          }
          _addLog(msg, tag: 'free');
          if (!ctx.mounted) return;
          setD(() {
            busy = false;
            status = msg;
          });
        }

        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(tr('Keys einlösen'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 760,
            height: 500,
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(
                  tr('Füge hier beliebigen Text ein (Mail, Bundle-Seite, Liste). Die App findet jeden Steam-Key darin und löst ihn nacheinander mit ein paar Sekunden Abstand ein. Im Verlauf werden Keys nur gekürzt gespeichert.'),
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
              const SizedBox(height: 8),
              SizedBox(
                height: 120,
                child: TextField(
                  key: const ValueKey('keys_input'),
                  controller: input,
                  enabled: !busy,
                  maxLines: null,
                  expands: true,
                  style: TextStyle(color: p.text, fontSize: 12, fontFamily: 'monospace'),
                  decoration: InputDecoration(isDense: true, hintText: 'AAAAA-BBBBB-CCCCC'),
                  onChanged: (v) => setD(() => keys = KeyRedeem.extractKeys(v)),
                ),
              ),
              const SizedBox(height: 6),
              Text(tr('{0} Key(s) gefunden', ['${keys.length}']),
                  key: const ValueKey('keys_found'), style: TextStyle(color: p.text, fontSize: 12)),
              const SizedBox(height: 6),
              Expanded(
                child: ListView.builder(
                  itemCount: keys.length,
                  itemBuilder: (_, i) {
                    final k = keys[i];
                    final r = results[k];
                    final color = r == null
                        ? p.muted
                        : (r.state == KeyState.redeemed
                            ? p.success
                            : (r.state == KeyState.waiting || r.state == KeyState.owned ? p.warning : p.danger));
                    return ListTile(
                      dense: true,
                      title: Text(KeyRedeem.mask(k), style: TextStyle(color: p.text, fontSize: 12.5, fontFamily: 'monospace')),
                      subtitle: r == null || r.title.isEmpty ? null : Text(r.title, style: TextStyle(color: p.muted, fontSize: 11)),
                      trailing: Text(r == null ? '–' : _keyStateLabel(r.state), style: TextStyle(color: color, fontSize: 12)),
                    );
                  },
                ),
              ),
              const SizedBox(height: 6),
              Text(status, style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
          actions: [
            TextButton(
              key: const ValueKey('keys_start'),
              onPressed: busy || keys.isEmpty ? null : () => unawaited(start()),
              child: Text(tr('Einlösen')),
            ),
            TextButton(onPressed: busy ? () => setD(() => stop = true) : null, child: Text(tr('Stopp'))),
            TextButton(onPressed: busy ? null : () => Navigator.of(ctx).pop(), child: Text(tr('Schließen'))),
          ],
        );
      }),
    );
    input.dispose();
  }

  /// v3.8.0: why a planned stat change is held back or flagged, in words.
  String _statReasonText(String code) => switch (code) {
        'unknown' => tr('unbekannte Statistik'),
        'avgrate' => tr('Durchschnittswert (nur lesbar)'),
        'protected' => tr('geschützt (nur der Spiel-Server darf sie ändern)'),
        'below_min' => tr('unter dem Minimum'),
        'above_max' => tr('über dem Maximum'),
        'increment_only' => tr('darf nur steigen'),
        'max_change' => tr('größerer Sprung als das Spiel pro Speichern erlaubt'),
        'big_percent' => tr('sehr große Änderung (Prozent)'),
        'big_absolute' => tr('sehr große Änderung (absolut)'),
        'unchanged' => tr('unverändert'),
        _ => code,
      };

  String _statKindText(String kind) => switch (kind) {
        kStatFloat => tr('Kommazahl'),
        kStatAvgRate => tr('Durchschnitt'),
        _ => tr('Ganzzahl'),
      };

  /// v3.8.0: the stats editor ("Statistiken bearbeiten"), like SAM / SGI: read every stat of a
  /// game, type new values, check them against the game's own limits, back up, save.
  Future<void> _openStatsEditor(PreviewGame g) async {
    final opts = Map<String, Object>.of(_editorOpts);
    if (opts['stats_editor_enabled'] == false) {
      _showToast(tr('Der Statistik-Editor ist in den Einstellungen ausgeschaltet.'));
      return;
    }
    final worker = NativeWorkerManager.findWorkerExe();
    final dll = _steamDllPath;
    if (worker == null || dll == null) {
      _showToast(tr('⚠ Steamworks-DLL oder steam_worker.exe nicht gefunden.'));
      return;
    }
    final steamDir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (!mounted) return;
    final steamPath = steamDir?.path ?? '';
    final p = AppPalette.of(widget.preset);
    final decimals = (opts['stats_float_decimals'] as num?)?.toInt() ?? 2;
    final saveWait = (opts['stats_save_wait_seconds'] as num?)?.toInt() ?? 5;
    var rows = <StatRow>[];
    final pending = <String, double>{};
    var busy = true;
    var status = tr('Lese die Statistiken von {0} aus Steam …', [g.name]);
    var needle = '';
    var show = 'all';
    var started = false;

    String fmt(double? v, String kind) => StatsEditor.formatValue(v, kind, decimals);

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        Future<void> load() async {
          setD(() {
            busy = true;
            status = tr('Lese die Statistiken von {0} aus Steam …', [g.name]);
          });
          final res = await StatsEditor.runWorker(
              workerExe: worker, appid: g.appid, dllPath: dll, listAll: true, steamPath: steamPath);
          if (!ctx.mounted) return;
          setD(() {
            busy = false;
            rows = res.rows;
            pending.removeWhere((n, _) => !rows.any((r) => r.name == n));
            if (res.error.isNotEmpty && rows.isEmpty) {
              status = tr('Steam hat nicht geantwortet: {0}', [res.error]);
            } else if (rows.isEmpty) {
              status = tr('{0} hat keine Statistiken (oder Steam hat keine geschickt).', [g.name]);
            } else {
              status = tr('{0}: {1} Statistiken', [g.name, rows.length]);
            }
          });
        }

        Future<void> editRow(StatRow r) async {
          final why = StatsEditor.readonlyReason(r, opts);
          if (why.isNotEmpty) {
            _showToast(tr('{0} kann nicht geändert werden: {1}', [r.display, _statReasonText(why)]));
            return;
          }
          final ctrl = TextEditingController(text: fmt(pending[r.name] ?? r.value, r.kind));
          final range = [
            if (r.min != null) tr('min. {0}', [fmt(r.min, r.kind)]),
            if (r.max != null) tr('max. {0}', [fmt(r.max, r.kind)]),
            if (r.incrementOnly) tr('darf nur steigen'),
            if (r.maxChange > 0) tr('max. Sprung {0}', [fmt(r.maxChange, r.kind)]),
          ].join(' · ');
          final result = await showDialog<String>(
            context: ctx,
            builder: (c2) => AlertDialog(
              backgroundColor: p.surface,
              title: Text(r.display, style: TextStyle(color: p.text)),
              content: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    tr('{0} · jetzt: {1} · Standard: {2}', [_statKindText(r.kind), fmt(r.value, r.kind), fmt(r.defaultValue, r.kind)]),
                    style: TextStyle(color: p.muted, fontSize: 12),
                  ),
                  if (range.isNotEmpty) Text(range, style: TextStyle(color: p.muted, fontSize: 12)),
                  const SizedBox(height: 8),
                  TextField(
                    key: const ValueKey('stats_value_input'),
                    controller: ctrl,
                    autofocus: true,
                    style: TextStyle(color: p.text),
                    decoration: InputDecoration(labelText: tr('Neuer Wert')),
                    onSubmitted: (v) => Navigator.of(c2).pop(v),
                  ),
                ],
              ),
              actions: [
                TextButton(
                  onPressed: () => Navigator.of(c2).pop('\u0000default'),
                  child: Text(tr('Standardwert'), style: TextStyle(color: p.accent)),
                ),
                TextButton(onPressed: () => Navigator.of(c2).pop(), child: Text(tr('Abbrechen'))),
                ElevatedButton(
                  key: const ValueKey('stats_value_ok'),
                  onPressed: () => Navigator.of(c2).pop(ctrl.text),
                  child: Text(tr('Übernehmen')),
                ),
              ],
            ),
          );
          ctrl.dispose();
          if (result == null || !ctx.mounted) return;
          final double? v = result == '\u0000default' ? r.defaultValue : StatsEditor.parseValue(result, r.kind);
          if (v == null) {
            _showToast(r.kind == kStatInt
                ? tr('"{0}" ist keine gültige Ganzzahl.', [result])
                : tr('"{0}" ist keine gültige Zahl.', [result]));
            return;
          }
          setD(() {
            if (v == r.value) {
              pending.remove(r.name);
            } else {
              pending[r.name] = v;
            }
          });
        }

        Future<void> save() async {
          final plan = StatsEditor.plan(rows, pending, opts);
          final good = StatsEditor.sendable(plan);
          final blocked = plan.where((c) => c.verdict == 'block').toList();
          if (good.isEmpty) {
            _showToast(blocked.isEmpty
                ? tr('Nichts zu speichern: tippe zuerst neue Werte ein.')
                : tr('Nichts zu speichern: alle Änderungen sind gesperrt ({0}).',
                    [blocked.map((c) => '${c.display}: ${c.reasons.map(_statReasonText).join(', ')}').join('; ')]));
            return;
          }
          if (StatsEditor.needsConfirm(plan, opts)) {
            final lines = [
              for (final c in good)
                '${c.verdict == 'warn' ? '⚠ ' : ''}${c.display}: ${fmt(c.oldValue, c.kind)} → ${fmt(c.newValue, c.kind)}'
                    '${c.reasons.isEmpty ? '' : ' (${c.reasons.map(_statReasonText).join(', ')})'}',
              if (blocked.isNotEmpty) '',
              for (final c in blocked) '⛔ ${c.display}: ${c.reasons.map(_statReasonText).join(', ')}',
            ];
            final ok = await _confirm(
              title: tr('Statistiken speichern?'),
              message: tr('{0} Wert(e) von {1} bei Steam speichern? Steam übernimmt das sofort in dein Profil.\n\n{2}',
                  [good.length, g.name, lines.join('\n')]),
              okLabel: tr('Ja, speichern'),
              danger: good.any((c) => c.verdict == 'warn'),
            );
            if (!ok || !ctx.mounted) return;
          }
          setD(() {
            busy = true;
            status = tr('Speichere die Statistiken bei Steam …');
          });
          if (opts['stats_backup'] != false) {
            await StatsEditor.saveBackup(_dataDir, g.appid, g.name, rows,
                keep: (opts['stats_backup_keep'] as num?)?.toInt() ?? 20, reason: 'edit');
          }
          final res = await StatsEditor.runWorker(
              workerExe: worker, appid: g.appid, dllPath: dll, plan: good, saveWait: saveWait, steamPath: steamPath);
          final done = res.changes.where((c) => c.$2 == 'set').length;
          final msg = res.error.isNotEmpty && done == 0
              ? tr('Steam hat nicht geantwortet: {0}', [res.error])
              : tr('{0}: {1} von {2} Statistik(en) gespeichert.', [g.name, done, good.length]);
          DebugLogger.instance.info('stats', msg);
          _showToast(msg);
          if (!ctx.mounted) return;
          setD(() {
            for (final c in res.changes) {
              if (c.$2 == 'set' || c.$2 == 'unchanged') pending.remove(c.$1);
            }
            for (final r in res.rows) {
              final i = rows.indexWhere((x) => x.name == r.name);
              if (i >= 0) rows[i] = r;
            }
          });
          await load();
        }

        Future<void> restoreBackup() async {
          final backups = await StatsEditor.listBackups(_dataDir, g.appid);
          if (!ctx.mounted) return;
          if (backups.isEmpty) {
            _showToast(tr('Für {0} gibt es noch keine Sicherung.', [g.name]));
            return;
          }
          final pick = await showDialog<StatsBackup>(
            context: ctx,
            builder: (c2) => SimpleDialog(
              backgroundColor: p.surface,
              title: Text(tr('Sicherung wählen'), style: TextStyle(color: p.text)),
              children: [
                for (final b in backups)
                  SimpleDialogOption(
                    onPressed: () => Navigator.of(c2).pop(b),
                    child: Text(
                      tr('{0} · {1} Werte · {2}', [
                        DateTime.fromMillisecondsSinceEpoch(b.time * 1000).toString().substring(0, 19),
                        b.values.length,
                        b.reason,
                      ]),
                      style: TextStyle(color: p.text, fontSize: 13),
                    ),
                  ),
              ],
            ),
          );
          if (pick == null || !ctx.mounted) return;
          final back = StatsEditor.pendingFromBackup(rows, pick);
          setD(() => pending.addAll(back));
          _showToast(tr('{0} Wert(e) aus der Sicherung vorgemerkt. Mit "Speichern" zu Steam schicken.', [back.length]));
        }

        Future<void> resetAll() async {
          final withAch = opts['stats_reset_achievements_too'] == true;
          final ok = await _confirm(
            title: tr('ALLE Statistiken zurücksetzen?'),
            message: withAch
                ? tr('Setzt ALLE Statistiken UND ALLE Achievements von {0} auf Anfang. Das kann Steam nicht rückgängig machen (die Sicherung enthält nur die Statistiken).', [g.name])
                : tr('Setzt ALLE Statistiken von {0} auf ihren Standardwert. Achievements bleiben. Eine Sicherung wird vorher angelegt, falls eingeschaltet.', [g.name]),
            okLabel: tr('Ja, zurücksetzen'),
            danger: true,
          );
          if (!ok || !ctx.mounted) return;
          setD(() {
            busy = true;
            status = tr('Setze die Statistiken zurück …');
          });
          if (opts['stats_backup'] != false) {
            await StatsEditor.saveBackup(_dataDir, g.appid, g.name, rows,
                keep: (opts['stats_backup_keep'] as num?)?.toInt() ?? 20, reason: 'reset');
          }
          final res = await StatsEditor.runWorker(
              workerExe: worker,
              appid: g.appid,
              dllPath: dll,
              reset: true,
              resetAchievements: withAch,
              saveWait: saveWait,
              steamPath: steamPath);
          final msg = res.reset == 'ok'
              ? tr('{0}: Statistiken zurückgesetzt.', [g.name])
              : tr('Zurücksetzen fehlgeschlagen: {0}', [res.error.isNotEmpty ? res.error : res.reset]);
          DebugLogger.instance.info('stats', msg);
          _showToast(msg);
          pending.clear();
          if (ctx.mounted) await load();
        }

        if (!started) {
          started = true;
          unawaited(Future<void>.microtask(load));
        }
        final visible = StatsEditor.visibleRows(rows, opts, needle: needle, show: show, pending: pending);
        Widget filterChip(String key, String label) => Padding(
              padding: const EdgeInsets.only(left: 6),
              child: ChoiceChip(
                label: Text(label, style: TextStyle(fontSize: 12, color: show == key ? p.bg : p.text)),
                selected: show == key,
                selectedColor: p.accent,
                backgroundColor: p.card,
                onSelected: (_) => setD(() => show = key),
              ),
            );
        return AlertDialog(
          backgroundColor: p.surface,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(p.cardRadius),
            side: BorderSide(color: p.cardBorder),
          ),
          title: Text(tr('Statistiken – {0}', [g.name]), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 900,
            height: 540,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  pending.isEmpty ? status : tr('{0} · {1} Änderung(en) vorgemerkt', [status, pending.length]),
                  key: const ValueKey('stats_status'),
                  style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w600),
                ),
                const SizedBox(height: 4),
                Text(
                  tr('Zeile antippen und neuen Wert eintragen; erst "Speichern" schickt alles zu Steam. 🔒 = geschützt (nur der Spiel-Server darf sie ändern), ⌀ = Durchschnittswert (nur lesbar), ↑ = darf nur steigen. Vor jedem Speichern wird eine Sicherung angelegt (abschaltbar).'),
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35),
                ),
                const SizedBox(height: 8),
                Row(
                  children: [
                    SizedBox(
                      width: 240,
                      child: TextField(
                        style: TextStyle(color: p.text, fontSize: 13),
                        decoration: InputDecoration(
                          isDense: true,
                          prefixIcon: Icon(Icons.search_rounded, size: 18, color: p.muted),
                          hintText: tr('Suche …'),
                          hintStyle: TextStyle(color: p.muted),
                        ),
                        onChanged: (v) => setD(() => needle = v),
                      ),
                    ),
                    const SizedBox(width: 8),
                    filterChip('all', tr('Alle')),
                    filterChip('changed', tr('Vorgemerkt')),
                    filterChip('nondefault', tr('Nicht Standard')),
                  ],
                ),
                const SizedBox(height: 6),
                if (busy) LinearProgressIndicator(color: p.accent, backgroundColor: p.card, minHeight: 2),
                Expanded(
                  child: ListView.builder(
                    itemCount: visible.length,
                    itemBuilder: (_, i) {
                      final r = visible[i];
                      final hasNew = pending.containsKey(r.name);
                      final flags = [
                        if (r.protectedStat) '🔒',
                        if (r.kind == kStatAvgRate) '⌀',
                        if (r.incrementOnly) '↑',
                      ].join();
                      final range = [
                        if (r.min != null || r.max != null) '${fmt(r.min, r.kind)} … ${fmt(r.max, r.kind)}',
                        tr('Standard {0}', [fmt(r.defaultValue, r.kind)]),
                      ].join(' · ');
                      return Material(
                        color: hasNew ? p.accent.withValues(alpha: 0.14) : Colors.transparent,
                        child: ListTile(
                          key: ValueKey('stat_${r.name}'),
                          dense: true,
                          enabled: !busy,
                          onTap: () => editRow(r),
                          leading: SizedBox(width: 34, child: Text(flags, style: const TextStyle(fontSize: 14))),
                          title: Row(children: [
                            Expanded(
                                child: Text(r.display,
                                    style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w600))),
                            IconButton(
                              key: ValueKey('guide_${r.name}'),
                              tooltip: extrasT('xt_guide_btn'),
                              visualDensity: VisualDensity.compact,
                              icon: Icon(Icons.travel_explore_rounded, size: 17, color: p.accent),
                              onPressed: () => _openWebUrl(AchExtras.guideUrl(g.appid, g.name, r.display, _extraOpts)),
                            ),
                          ]),
                          subtitle: Text('${r.name} · ${_statKindText(r.kind)} · $range',
                              style: TextStyle(color: p.muted, fontSize: 11.5)),
                          trailing: Text(
                            hasNew ? '${fmt(r.value, r.kind)} → ${fmt(pending[r.name], r.kind)}' : fmt(r.value, r.kind),
                            style: TextStyle(
                                color: hasNew ? p.accent : p.text, fontSize: 13, fontWeight: FontWeight.w700),
                          ),
                        ),
                      );
                    },
                  ),
                ),
              ],
            ),
          ),
          actions: [
            ElevatedButton.icon(
              key: const ValueKey('stats_save'),
              style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
              onPressed: busy || pending.isEmpty ? null : save,
              icon: const Icon(Icons.save_rounded, size: 16),
              label: Text(tr('Speichern')),
            ),
            TextButton(
              onPressed: busy || pending.isEmpty ? null : () => setD(pending.clear),
              child: Text(tr('Verwerfen'), style: TextStyle(color: p.muted)),
            ),
            TextButton(
              onPressed: busy ? null : restoreBackup,
              child: Text(tr('Sicherung …'), style: TextStyle(color: p.accent)),
            ),
            if (opts['stats_reset_enabled'] == true)
              TextButton(
                key: const ValueKey('stats_reset'),
                onPressed: busy ? null : resetAll,
                child: Text(tr('Alles zurücksetzen …'), style: TextStyle(color: p.danger)),
              ),
            TextButton(
              onPressed: busy ? null : load,
              child: Text(tr('↻ Neu laden'), style: TextStyle(color: p.accent)),
            ),
            TextButton(
              onPressed: () => Navigator.of(ctx).pop(),
              child: Text(tr('Schließen'), style: TextStyle(color: p.muted)),
            ),
          ],
        );
      }),
    );
  }

  Future<void> _openAchievementView(PreviewGame g) async {
    final worker = NativeWorkerManager.findWorkerExe();
    final dll = _steamDllPath;
    if (worker == null || dll == null) {
      _showToast(tr('⚠ Steamworks-DLL oder steam_worker.exe nicht gefunden.'));
      return;
    }
    final steamDir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (!mounted) return;
    final steamPath = steamDir?.path ?? '';
    final p = AppPalette.of(widget.preset);
    var rows = <AchievementRow>[];
    final selected = <String>{};
    var busy = true;
    var status = tr('Lese die Achievements von {0} aus Steam … (Steam zeigt das Spiel ein paar Sekunden als laufend)', [g.name]);
    var needle = '';
    final opts = Map<String, Object>.of(_editorOpts);
    final allowProtected = opts['achv_allow_protected'] == true;
    var show = '${opts['achv_default_filter'] ?? 'all'}';
    var started = false;

    String summaryText() {
      final (got, total, prot) = AchievementView.summary(rows);
      return tr('{0}: {1} von {2} freigeschaltet · {3} geschützt', [g.name, got, total, prot]);
    }

    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        Future<void> load() async {
          setD(() {
            busy = true;
            status = tr('Lese die Achievements von {0} aus Steam … (Steam zeigt das Spiel ein paar Sekunden als laufend)', [g.name]);
          });
          final res = await AchievementView.runWorker(
              workerExe: worker, appid: g.appid, dllPath: dll, listAll: true, steamPath: steamPath);
          if (res.rows.isNotEmpty && opts['achv_fetch_percent'] != false) {
            AchievementView.applyPercentages(
                res.rows, await _extras.ratesOf(g.appid, _extraOpts['ach_rates_days']! as num));
          }
          if (res.rows.isNotEmpty && mounted) {
            // v4.6.1: the exact number from Steam's client, also when it is lower (locked again)
            final (got, total, _) = AchievementView.summary(res.rows);
            setState(() {
              for (final item in _games.where((x) => x.appid == g.appid)) {
                item.achReached = 0;
                item.achUnlocked = got;
                item.achTotal = total;
              }
            });
          }
          if (!ctx.mounted) return;
          setD(() {
            busy = false;
            rows = res.rows;
            selected.removeWhere((n) => !rows.any((r) => r.name == n));
            if (res.error.isNotEmpty && rows.isEmpty) {
              status = tr('Steam hat nicht geantwortet: {0}', [res.error]);
            } else if (rows.isEmpty) {
              status = tr('{0} hat keine Achievements (oder Steam hat keine geschickt).', [g.name]);
            } else {
              status = summaryText();
            }
          });
        }

        Future<void> change(bool unlock) async {
          final names = AchievementView.planChanges(rows, selected, unlock: unlock, allowProtected: allowProtected);
          if (names.isEmpty) {
            _showToast(tr('Nichts zu ändern: markiere Achievements, die noch nicht in diesem Zustand sind (geschützte werden ausgelassen).'));
            return;
          }
          final ok = opts['achv_confirm'] == false || await _confirm(
            title: unlock ? tr('Achievements freischalten?') : tr('Achievements wieder sperren?'),
            message: unlock
                ? tr('{0} Achievement(s) von {1} freischalten? Steam speichert das sofort in deinem Profil.', [names.length, g.name])
                : tr('{0} Achievement(s) von {1} wieder sperren? Das Freischalt-Datum geht verloren; Steam speichert das sofort.', [names.length, g.name]),
            okLabel: unlock ? tr('Ja, freischalten') : tr('Ja, sperren'),
            danger: true,
          );
          if (!ok || !ctx.mounted) return;
          setD(() {
            busy = true;
            status = tr('Speichere die Änderung bei Steam …');
          });
          final res = await AchievementView.runWorker(
            workerExe: worker,
            appid: g.appid,
            dllPath: dll,
            unlock: unlock ? names : const [],
            lock: unlock ? const [] : names,
            steamPath: steamPath,
            allowProtected: allowProtected,
          );
          final msg = res.error.isNotEmpty
              ? tr('Steam hat nicht geantwortet: {0}', [res.error])
              : tr('{0}: {1} von {2} Achievement(s) geändert.', [g.name, res.changedCount, names.length]);
          DebugLogger.instance.info('achview', msg);
          _showToast(msg);
          if (ctx.mounted) await load();
        }

        if (!started) {
          started = true;
          unawaited(Future<void>.microtask(load));
        }
        final visible = rows.where((r) => AchievementView.matches(r, needle, show)).toList();
        Widget filterChip(String key, String label) => Padding(
              padding: const EdgeInsets.only(left: 6),
              child: ChoiceChip(
                label: Text(label, style: TextStyle(fontSize: 12, color: show == key ? p.bg : p.text)),
                selected: show == key,
                selectedColor: p.accent,
                backgroundColor: p.card,
                onSelected: (_) => setD(() => show = key),
              ),
            );
        return AlertDialog(
          backgroundColor: p.surface,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(p.cardRadius),
            side: BorderSide(color: p.cardBorder),
          ),
          title: Text(tr('Achievements – {0}', [g.name]), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 860,
            height: 520,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(status, style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w600)),
                const SizedBox(height: 4),
                Text(
                  tr('Eine oder mehrere Zeilen markieren und freischalten oder wieder sperren. 🔒 = geschützt: nur der Server des Spiels darf es ändern, Steam ignoriert die App. In den automatischen Läufen bleiben Achievements aus – dieses Fenster ändert nur, was du markierst.'),
                  style: TextStyle(color: p.muted, fontSize: 12, height: 1.35),
                ),
                const SizedBox(height: 8),
                Row(
                  children: [
                    SizedBox(
                      width: 260,
                      child: TextField(
                        style: TextStyle(color: p.text, fontSize: 13),
                        decoration: InputDecoration(
                          isDense: true,
                          prefixIcon: Icon(Icons.search_rounded, size: 18, color: p.muted),
                          hintText: tr('Suche …'),
                          hintStyle: TextStyle(color: p.muted),
                        ),
                        onChanged: (v) => setD(() => needle = v),
                      ),
                    ),
                    const SizedBox(width: 8),
                    filterChip('all', tr('Alle')),
                    filterChip('unlocked', tr('Freigeschaltet')),
                    filterChip('locked', tr('Gesperrt')),
                    const Spacer(),
                    TextButton(
                      onPressed: busy ? null : () => setD(() => selected.addAll(visible.map((r) => r.name))),
                      child: Text(tr('Alle sichtbaren markieren'), style: TextStyle(color: p.accent, fontSize: 12)),
                    ),
                    TextButton(
                      onPressed: busy
                          ? null
                          : () => setD(() {
                                for (final r in visible) {
                                  if (!selected.remove(r.name)) selected.add(r.name);
                                }
                              }),
                      child: Text(tr('Umkehren'), style: TextStyle(color: p.accent, fontSize: 12)),
                    ),
                    TextButton(
                      onPressed: busy ? null : () => setD(selected.clear),
                      child: Text(tr('Markierung aufheben'), style: TextStyle(color: p.muted, fontSize: 12)),
                    ),
                  ],
                ),
                const SizedBox(height: 6),
                if (busy) LinearProgressIndicator(color: p.accent, backgroundColor: p.card, minHeight: 2),
                Expanded(
                  child: ListView.builder(
                    itemCount: visible.length,
                    itemBuilder: (_, i) {
                      final r = visible[i];
                      final sel = selected.contains(r.name);
                      final desc = r.desc.isNotEmpty ? r.desc : (r.hidden ? tr('(verstecktes Achievement)') : '');
                      final when = AchievementView.formatUnlockTime(r.unlockTime);
                      final pct = r.percent == null ? '' : '${r.percent!.toStringAsFixed(1)} %';
                      return Material(
                        color: sel ? p.accent.withValues(alpha: 0.14) : Colors.transparent,
                        child: CheckboxListTile(
                          key: ValueKey('ach_${r.name}'),
                          dense: true,
                          value: sel,
                          activeColor: p.accent,
                          enabled: !busy,
                          onChanged: (v) => setD(() => v == true ? selected.add(r.name) : selected.remove(r.name)),
                          secondary: Text(
                            '${r.protectedAch ? '🔒' : ''}${r.achieved ? '✓' : '✗'}',
                            style: TextStyle(color: r.achieved ? p.success : p.muted, fontSize: 16),
                          ),
                          title: Text(r.display, style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w600)),
                          subtitle: Text(
                            [desc, if (when.isNotEmpty) tr('freigeschaltet am {0}', [when]), if (pct.isNotEmpty) tr('{0} der Spieler', [pct])]
                                .where((e) => e.isNotEmpty)
                                .join(' · '),
                            style: TextStyle(color: p.muted, fontSize: 12),
                          ),
                        ),
                      );
                    },
                  ),
                ),
              ],
            ),
          ),
          actions: [
            ElevatedButton.icon(
              key: const ValueKey('achview_unlock'),
              style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
              onPressed: busy ? null : () => change(true),
              icon: const Icon(Icons.lock_open_rounded, size: 16),
              label: Text(tr('Markierte freischalten')),
            ),
            ElevatedButton.icon(
              key: const ValueKey('achview_lock'),
              style: ElevatedButton.styleFrom(backgroundColor: p.danger, foregroundColor: p.bg),
              onPressed: busy ? null : () => change(false),
              icon: const Icon(Icons.lock_rounded, size: 16),
              label: Text(tr('Markierte wieder sperren')),
            ),
            if (opts['stats_editor_enabled'] != false)
              TextButton(
                key: const ValueKey('achview_stats'),
                onPressed: busy
                    ? null
                    : () {
                        Navigator.of(ctx).pop();
                        unawaited(_openStatsEditor(g));
                      },
                child: Text(tr('📊 Statistiken …'), style: TextStyle(color: p.accent)),
              ),
            TextButton(
              onPressed: busy ? null : load,
              child: Text(tr('↻ Neu laden'), style: TextStyle(color: p.accent)),
            ),
            TextButton(
              onPressed: () => Navigator.of(ctx).pop(),
              child: Text(tr('Schließen'), style: TextStyle(color: p.muted)),
            ),
          ],
        );
      }),
    );
  }

  Future<void> _unskipFreePackage(PreviewFreePackage pkg, {bool quiet = false}) async {
    if (_usingRealSteam) {
      await FreePackagesService.unskipPackage(_userConfig.dataDirPath, pkg);
    }
    if (!mounted) return;
    setState(() {
      pkg.state = FreePkgState.waiting;
      pkg.detail = 'Entsperrt – bereit';
    });
    if (!quiet) _showToast(tr('↻ {0} wieder freigegeben!', [pkg.name]));
  }

  String get _dataDir =>
      _userConfig.dataDirPath.isNotEmpty ? _userConfig.dataDirPath : ConfigStore.activeDataDir();

  void _openSteamStore(int appid) =>
      _openSteamUrl('https://store.steampowered.com/app/$appid/');

  void _openSteamUrl(String url) {
    _openWebUrl(url);
    _showToast(tr('🌐 Öffne Steam Store …'));
  }

  void _openWebUrl(String url) {
    if (Platform.isWindows) {
      // not through cmd: there an "&" in the address ends the command
      unawaited(_openOutside('rundll32', ['url.dll,FileProtocolHandler', url]));
    } else if (Platform.isMacOS) {
      unawaited(_openOutside('open', [url]));
    } else {
      unawaited(_openOutside('xdg-open', [url]));
    }
  }

  Future<void> _loadRealSteamLibrary({bool silentIfEmpty = false}) async {
    setState(() => _loadingSteam = true);
    try {
      if (!_accRecovered) {
        _accRecovered = true;
        final store = ProfileStore(ConfigStore.activeDataDir());
        await store.recover(); // v4.0.2: finish an account switch that a crash interrupted
        _accActive = await store.active();
      }
      final userState = await ConfigStore.loadReadOnly(asBaseline: true);
      DebugLogger.instance.showDebugInWindow = userState.config.debugShowInWindow;
      DebugLogger.instance.setSecrets([
        userState.config.apiKey,
        userState.config.freeSessionId,
        userState.config.freeSteamLoginSecure,
        userState.config.remoteToken,
        userState.config.remotePairSecret,
        userState.config.itadKey,
        userState.config.igdbClientSecret,
        userState.config.sgdbKey,
        _phonePush.text('push_topic'),
        _phonePush.text('push_token'),
        _phoneRelay.text('remote_relay_access'),
        _phoneRelay.text('remote_relay_key'),
        userState.config.ladderKey,
      ]);
      DebugLogger.instance.setRotation(userState.config.logRotateMb, userState.config.logKeepFiles);
      await DebugLogger.instance.configure(
        logFilePath:
            userState.config.logFilePath,
        level: userState.config.debugLogLevel,
        appVersion: kAppVersion,
        settingsSummary: userState.config.formatSafeSummary(),
      );
      CoverCache.instance.configure(
        mode: userState.config.coverCacheMode,
        options: userState.config.pictureOptions,
        key: userState.config.sgdbKey,
      );
      await CacheStore.warmUp(CacheDir.of(userState.config.dataDirPath)); // v4.1.0: before the first cache read
      _eta = await EtaEngine.load(userState.config.dataDirPath);
      final sz = await DebugLogger.instance.fileSizeLabel();
      unawaited(_storePictures.count());
      _packages.lookUp();
      if (!_usingRealSteam || _games.isEmpty) {
        final (kept, at) = await SteamLibraryService.keptLibrary(userState);
        if (mounted && kept.isNotEmpty) {
          setState(() {
            _keptGames = kept;
            _keptAt = at;
          });
        }
      }
      final res = await SteamLibraryService.loadRealLibrary(userState);
      final dll = await SteamworksFinder.findDll(
          customSteamPath: userState.config.steamPath, mode: userState.config.steamLibrary);
      final ownedIds = {for (final g in res.games) if (!g.isFamily) g.appid};
      final freeRes = await FreePackagesService.loadCachedPackages(
        userState.config.dataDirPath,
        ownedIds,
      );
      if (!mounted) return;
      _userConfig = userState.config;
      _keptGames = null; // drawn again below
      _steamDllPath = dll;
      _doneIds
        ..clear()
        ..addAll(userState.doneAppIds);
      _achDoneIds
        ..clear()
        ..addAll(userState.achDoneAppIds);
      for (final g in res.games) {
        if (_achDoneIds.contains(g.appid)) {
          g.achCheckedProtected = true;
        }
      }
      // Restore saved Flutter UI preferences
      final savedPreset = AppStylePreset.values.firstWhere(
        (e) => e.name == userState.config.uiTheme,
        orElse: () => widget.preset,
      );
      if (savedPreset != widget.preset) {
        widget.onPresetChanged(savedPreset);
      }
      if (res.games.isNotEmpty) {
        setState(() {
          if (_playtimeRunning || _achRunning) {
            // Never wipe running games (e.g. after "Speichern" during a run).
            RunControl.mergeLibrary(_games, res.games,
                doneIds: _doneIds, achDoneIds: _achDoneIds, cfg: userState.config);
          } else {
            _games = res.games;
            _storePictures.refresh();
          }
          if (freeRes.packages.isNotEmpty) {
            _freePackages = freeRes.packages;
          }
          _usingRealSteam = true;
          _librarySourceLabel = res.sourceLabel;
          _playtimeSlots = userState.config.maxParallel;
          _pl = userState.config.playlists;
          _achSlots = userState.config.achievementsMaxParallel;
          _osdSafeMode = userState.config.uiOsdSafe;
          _osdSidebarTopPad = userState.config.uiOsdSidebarPad;
          _osdMainTopPad = userState.config.uiOsdMainPad;
          _ambientEnabled = userState.config.uiAmbientEnabled;
          _debugLevel = DebugLogger.normalizeLevel(userState.config.debugLogLevel);
          _debugShowInWindow = userState.config.debugShowInWindow;
          _logSplitOn = userState.config.logRotateMb > 0;
          _logRotateMbCtrl.text = '${userState.config.logRotateMb > 0 ? userState.config.logRotateMb : 10}';
          _logKeepCtrl.text = '${userState.config.logKeepFiles}';
          _coverCacheMode = userState.config.coverCacheMode;
          _language = userState.config.language;
          _langFallback = userState.config.languageFallback;
          _textDirection = userState.config.textDirection;
          _numberFormat = userState.config.numberFormat;
          _storeLanguage = userState.config.storeLanguage;
          L10n.setOptions(
              fallback: _langFallback, direction: _textDirection, numberFormat: _numberFormat, storeLanguage: _storeLanguage);
          L10n.setLanguage(_language);
          _checkUpdates = userState.config.checkUpdates;
          _setupLiveUpdate = userState.config.setupLiveUpdate;
          _setupLiveWait = userState.config.setupLiveWaitMinutes;
          _autostartResume = userState.config.autostartResume;
          _autostartMinimized = userState.config.autostartMinimized;
          _autostartDelay = userState.config.autostartDelay;
          _closeAction = userState.config.closeAction;
          _minimizeToTray = userState.config.minimizeToTray;
          _trayAlways = userState.config.trayAlways;
          _rememberWindow = userState.config.rememberWindow;
          if (!_desktopStarted) {
            _desktopStarted = true;
            unawaited(_desktop.init());
          }
          _remoteEnabled = userState.config.remoteEnabled;
          _remotePort = userState.config.remotePort;
          _remoteToken = userState.config.remoteToken;
          _logFileSize = sz;
          _includeGames = userState.config.includeGames;
          _includeFree = userState.config.includeFree;
          _includeApps = userState.config.includeApps;
          _includeExtra = userState.config.includeExtra;
          _watchForNewGames = userState.config.watchForNewGames;
          _cleanupSteamLeftovers = userState.config.cleanupSteamLeftovers;
          _freeIncludeGames = userState.config.freeIncludeGames;
          _freeIncludeDemos = userState.config.freeIncludeDemos;
          _freeIncludeDlc = userState.config.freeIncludeDlc;
          _freeIncludeSoftware = userState.config.freeIncludeSoftware;
          _freeIncludeSoundtracks = userState.config.freeIncludeSoundtracks;
          _freeIncludeMods = userState.config.freeIncludeMods;
          _freeOnlyAchievements = userState.config.freeOnlyAchievements;
          _freeOnlyTradingCards = userState.config.freeOnlyTradingCards;
          _freeSkipOwned = userState.config.freeSkipOwned;
          _freeOwnedFromSteam = userState.config.freeOwnedFromSteam;
          _freePrecheck = userState.config.freePrecheck;
          _freeSkipIgnored = userState.config.freeSkipIgnored;
          _freeReloadSearch = userState.config.freeReloadSearch;
          _freeReloadDetails = userState.config.freeReloadDetails;
          _freeReloadAutoSkips = userState.config.freeReloadAutoSkips;
          _freeReloadManualSkips = userState.config.freeReloadManualSkips;
          _freeOnlyWishlist = userState.config.freeOnlyWishlist;
          _freeOnlyPromos = userState.config.freeOnlyPromos;
          _ffOpts = ffNormalize(userState.config.freeFilter);
          _flOpts = userState.config.freeLive;
          _ff.setOptions(RefineOptions(_ffOpts));
          _freeWatchHours = userState.config.freeWatchHours;
          _freeWatchClaim = userState.config.freeWatchClaim;
          _saveDir = userState.config.savegameDir;
          _saveKeep = userState.config.savegameKeep;
          _ludOpts = LudOptions.fromConfig(userState.config.savegameLudusavi);
          _sedOpts = SedOptions.fromConfig(userState.config.saveEditor);
          _svtOpts = SaveTabOptions.fromConfig(userState.config.saveTab);
          _cheatOpts = cheatOptions(userState.config.cheats);
          _ssOpts = SsOptions.fromConfig(userState.config.storeSearch);
          _packs.useConfig(userState.config.packs);
          _pkgOpts = packageOptions(userState.config.packages);
          _ssQuery = SsQuery.fromJson(_ssOpts.query);
          _ssTextCtrl.text = _ssQuery.text;
          _ssFormGen++;
          _collRules = userState.config.collectionsRules;
          _collPrefix = userState.config.collectionsPrefix;
          _collAutoRules = userState.config.collectionsAutoRules;
          _collMinSize = userState.config.collectionsMinSize;
          _wishHours = userState.config.wishlistCheckHours;
          _wishMinDiscount = userState.config.wishlistMinDiscount;
          _wishMaxPrice = userState.config.wishlistMaxPrice;
          _wishCountry = userState.config.wishlistCountry;
          _cardsParallel = userState.config.cardsParallel;
          _cardsCheckMinutes = userState.config.cardsCheckMinutes;
          _cardsOrder = userState.config.cardsOrder;
          _cardsWarmupHours = userState.config.cardsWarmupHours;
          _cardsWarmupParallel = userState.config.cardsWarmupParallel;
          _marketOpts = Map.of(userState.config.marketOptions);
          _inventoryOpts = Map.of(userState.config.inventoryOptions);
          _deskOpts = null;
          _pauseWhenPlaying = userState.config.pauseWhenPlaying;
          _accOpts = userState.config.accounts ?? AccOptions.defaults;
          _events.setOptions(userState.config.events ?? EvOptions.defaults);
          _morning.setOptions(userState.config.morning ?? MrOptions.defaults);
          _phonePush.setOptions(userState.config.push);
          _phoneRelay.setOptions(userState.config.relay);
          _phoneLogin.setOptions(userState.config.phoneLogin);
          _tripwire.setOptions(userState.config.tripwire);
          _mediaOpts = userState.config.media ?? MediaOptions.defaults;
          _odOpts = userState.config.otherDevice;
          _odSkipCtrl.text = _odOpts.skipDevices.join(', ');
          _odShowNumbers();
          _schedEnabled = userState.config.scheduleEnabled;
          _schedRules = userState.config.scheduleRules;
          _schedModes = scheduleModeOptionsFromJson(
              scheduleModeOptionsToJson(userState.config.scheduleModes)); // fills missing functions
          _schedLog = userState.config.scheduleLog;
          _schedApplyParallel = userState.config.scheduleApplyParallel;
          _pauseIgnoreCtrl.text = (userState.config.pauseIgnore.toList()..sort()).join(', ');
          _gameDllDebug = userState.config.steamLibrary == 'game';
          _freeWatchHoursCtrl.text = '$_freeWatchHours';
          unawaited(FreeWatchState.load(userState.config.dataDirPath).then((st) {
            if (mounted) setState(() => _freeWatchState = st);
          }));
          unawaited(_live.reread().then((_) => _liveMerge()));
          _refundGuard = userState.config.refundGuard;
          _refundGuardDays = userState.config.refundGuardDays;
          _refundGuardHours = userState.config.refundGuardHours;
          _refundDaysCtrl.text = '$_refundGuardDays';
          _licenceOpts = Map.of(userState.config.licenceOptions);
          _licenceDaysCtrl.text = '${_licenceOpts['licence_retry_days']}';
          _ptTargetMode = PriceTarget.normalizeMode(userState.config.targetMode);
          _ptPriceSource = PriceTarget.normalizeSource(userState.config.priceSource);
          _priceGoalCtrl.text = userState.config.priceGoal.toStringAsFixed(2);
          _priceMaxCtrl.text = userState.config.priceMaxHours.toStringAsFixed(0);
          _priceCountryCtrl.text = userState.config.priceCountry;
          _itadKeyCtrl.text = userState.config.itadKey;
          _igdbIdCtrl.text = userState.config.igdbClientId;
          _igdbSecretCtrl.text = userState.config.igdbClientSecret;
          _beatOpts = Map.of(userState.config.beatOptions);
          _protonOpts = userState.config.protonOptions;
          _beatFormGen++;
          _refundHoursCtrl.text = _refundGuardHours.toStringAsFixed(1);
          _libraryOwnedIds = ownedIds;
          _freeSortBy = _normalizeFreeSort(userState.config.freeSortBy);
          _freeStoreSort = const ['', 'Released_DESC', 'Reviews_DESC'].contains(userState.config.freeStoreSortBy)
              ? userState.config.freeStoreSortBy
              : '';
          _freeStoreTermCtrl.text = userState.config.freeSearchTerm;
          _freeSaveCookies = userState.config.freeSaveCookies;
          _pipelineLoop = userState.config.pipelineLoop;
          _cooldownProbeEnabled = userState.config.freeCooldownProbeEnabled;
          _cooldownProbeSeconds = userState.config.freeCooldownProbeSeconds;
          _maxItemRejections = userState.config.freeMaxItemRejections;
          _achOrder = _normalizeAchOrder(userState.config.achievementsOrder);
          _ptOrder = RunControl.normalizePlaytimeOrder(userState.config.playtimeOrder);
          _apiKeyCtrl.text = userState.config.apiKey;
          _steamIdCtrl.text = userState.config.steamId;
          _steamPathCtrl.text = userState.config.steamPath;
          _testAppIdCtrl.text = '${userState.config.testAppId}';
          _extraAppIdsCtrl.text = userState.config.extraAppIds.join(', ');
          _nameFilterCtrl.text = userState.config.nameFilter;
          _autoRefreshCtrl.text = '${userState.config.autoRefreshMinutes}';
          _targetHoursCtrl.text = userState.config.skipAboveHours.toStringAsFixed(1);
          _maxHoursCtrl.text = userState.config.hoursPerGame.toStringAsFixed(1);
          _achMaxCtrl.text = '${userState.config.achievementsMax}';
          _achDelayCtrl.text = userState.config.achievementsDelaySeconds.toStringAsFixed(1);
          _achDelayMaxCtrl.text = userState.config.achievementsDelayMaxSeconds.toStringAsFixed(1);
          _achNatural = userState.config.achievementsNatural;
          _achCountLibrary = userState.config.achCountLibrary;
          _achCountSteam = userState.config.achCountSteam;
          _editorOpts = Map.of(userState.config.editorOptions);
          _paceOpts = Map.of(userState.config.paceOptions);
          _extraOpts = Map.of(userState.config.extrasOptions);
          _shareOpts = Map.of(userState.config.shareOptions);
          _limitOpts = Map.of(userState.config.limitOptions);
          _reachOpts = Map.of(userState.config.reachOptions);
          _stopOpts = Map.of(userState.config.stopOptions);
          _familyOpts = Map.of(userState.config.familyOptions);
          _pictureOpts = Map.of(userState.config.pictureOptions);
          _spicOpts = Map.of(userState.config.storePictureOptions);
          _spicPlace = userState.config.storePicturePlace;
          CoverCache.instance.setMemory(_spicOpts['qt_pic_memory_mb']! as int);
          _updateOpts = Map.of(userState.config.updateOptions);
          _sgdbKeyCtrl.text = userState.config.sgdbKey;
          _rankOpts = Map.of(userState.config.rankOptions);
          _ladderKeyCtrl.text = userState.config.ladderKey;
          _catalogCache = userState.config.catalogCache;
          _cacheStorage = userState.config.cacheStorage;
          _cacheRules = Map<String, dynamic>.of(userState.config.cacheRefresh);
          _catalogPrices = userState.config.catalogPrices;
          _profileScanScope = userState.config.profileScanScope;
          _profilePageDelay = userState.config.profilePageDelay;
          _profileDelayCtrl.text = _delayText(_profilePageDelay);
          _excludedCtrl.text = (userState.config.excluded.toList()..sort()).join(', ');
          _freeBatchCtrl.text = '${userState.config.freeBatchSize}';
          _freeCooldownCtrl.text = '${userState.config.freeCooldownMinutes}';
          _freeWindowLimitCtrl.text = '${userState.config.freeWindowLimit}';
          _freeWindowMinCtrl.text = '${userState.config.freeWindowMinutes}';
          _freeProbeSecCtrl.text = '${userState.config.freeCooldownProbeSeconds}';
          _freeMaxRejCtrl.text = '${userState.config.freeMaxItemRejections}';
          _freeReqDelayCtrl.text = userState.config.freeRequestDelay.toStringAsFixed(1);
          _freeSessionIdCtrl.text = userState.config.freeSessionId;
          _freeLoginSecureCtrl.text = userState.config.freeSteamLoginSecure;
          _loadingSteam = false;
        });
        _ffSoon();
        _syncAmbientController();
        unawaited(_updateRefundGuard(announce: true));
        unawaited(_refreshPriceTargets());
        unawaited(_loginRestore = _restoreLoginFromProfile());
        _refreshCacheOverview();
        _showToast(
          freeRes.packages.isNotEmpty
              ? tr('📂 {0} + {1} Free Packages geladen!', [trDyn(res.sourceLabel), freeRes.packages.length])
              : tr('📂 {0} geladen!', [trDyn(res.sourceLabel)]),
        );
        // Background-enrich cached Free Packages whose achievement count is still
        // unknown (works with AND without API key – keyless public fallback).
        unawaited(_ensureFreeAchEnrichment());
        // Load real per-game achievement counts in background (no more 1/1 placeholders!)
        if (userState.config.hasWebApi) {
          final withStats = res.games.where((g) => g.achTotal < 0).map((g) => g.appid).toList();
          if (withStats.isNotEmpty) {
            setState(() {
              _loadingAchStats = true;
              _achLoadedCount = 0;
              _achTotalToLoad = withStats.length;
            });
            final counts = <int, (int, int)>{};
            unawaited(
              SteamLibraryService.fetchAchievementProgress(
                cfg: userState.config,
                appIds: withStats,
                isCancelled: () => _disposed || !_usingRealSteam,
                onBatch: (batch) {
                  counts.addAll(batch);
                  if (!mounted) return;
                  setState(() {
                    for (final g in _games) {
                      final p = batch[g.appid];
                      if (p != null) {
                        g.achUnlocked = RunControl.achKnown(g, p.$1);
                        g.achTotal = p.$2;
                      }
                    }
                    _achLoadedCount += batch.length;
                  });
                },
              ).whenComplete(() {
                unawaited(SteamLibraryService.keepCounts(userState.config, counts));
                if (mounted) {
                  setState(() => _loadingAchStats = false);
                  _addLog(tr('🏆 Echte Achievement-Zahlen für {0} Spiele geladen.', [_achLoadedCount]));
                  unawaited(_startProfileScan());
                }
              }),
            );
          } else {
            unawaited(_startProfileScan());
          }
        }
      } else {
        if (_usingRealSteam) Problems.note(Problems.library);
        setState(() => _loadingSteam = false);
        if (!silentIfEmpty) {
          _showToast(tr('ℹ️ Keine lokale Steam-Bibliothek gefunden – Demo aktiv.'));
        }
      }
    } catch (_) {
      Problems.note(Problems.library);
      if (mounted) setState(() => _loadingSteam = false);
    } finally {
      if (_keptGames != null && mounted) setState(() => _keptGames = null);
    }
  }

  Future<void> _toggleSteamLibrary() async {
    if (_usingRealSteam) {
      setState(() {
        _usingRealSteam = false;
        _librarySourceLabel = 'Demo-Bibliothek';
        _keptGames = null;
        _games = buildDemoGames();
      });
      _showToast(tr('🎮 Zurück zu Demo-Spielen gewechselt.'));
      return;
    }
    await _loadRealSteamLibrary();
  }

  static String _normalizeAchOrder(String raw) {
    const valid = {
      'progress',
      'most_achievements',
      'least_achievements',
      'most_open',
      'name_asc',
      'name_desc',
      'random',
    };
    return valid.contains(raw) ? raw : 'most_achievements';
  }

  static String _normalizeFreeSort(String raw) {
    final s = raw.trim();
    if (s == 'Released_DESC') return 'appid_desc';
    if (s.isEmpty || s == 'Reviews_DESC') return 'achievements_desc';
    const valid = {
      'achievements_desc',
      'achievements_asc',
      'name_asc',
      'name_desc',
      'appid_desc',
      'appid_asc',
      'status',
      'random',
    };
    return valid.contains(s) ? s : 'achievements_desc';
  }

  FreeScanOptions _currentFreeScanOptions() {
    return FreeScanOptions(
      includeGames: _freeIncludeGames,
      includeDemos: _freeIncludeDemos,
      includeDlc: _freeIncludeDlc,
      includeSoftware: _freeIncludeSoftware,
      includeSoundtracks: _freeIncludeSoundtracks,
      includeMods: _freeIncludeMods,
      includePlaytests: _ffOpts['free_include_playtests'] == true,
      onlyAchievements: _freeOnlyAchievements,
      onlyTradingCards: _freeOnlyTradingCards,
      skipOwned: _freeSkipOwned,
      sortBy: _freeSortBy,
      storeSortBy: _freeStoreSort,
      searchTerm: _freeStoreTermCtrl.text.trim().isNotEmpty ? _freeStoreTermCtrl.text.trim() : _search.trim(),
    );
  }

  void _applyFreePreset(String preset) {
    setState(() {
      switch (preset) {
        case 'all':
          _freeIncludeGames = true;
          _freeIncludeDemos = true;
          _freeIncludeDlc = true;
          _freeIncludeSoftware = true;
          _freeIncludeSoundtracks = true;
          _freeIncludeMods = true;
          _freeOnlyAchievements = false;
          _freeOnlyTradingCards = false;
          break;
        case 'no_demos':
          _freeIncludeGames = true;
          _freeIncludeDemos = false;
          _freeIncludeDlc = true;
          _freeIncludeSoftware = true;
          _freeIncludeSoundtracks = true;
          _freeIncludeMods = true;
          _freeOnlyAchievements = false;
          _freeOnlyTradingCards = false;
          break;
        case 'games_ach':
          _freeIncludeGames = true;
          _freeIncludeDemos = false;
          _freeIncludeDlc = false;
          _freeIncludeSoftware = false;
          _freeIncludeSoundtracks = false;
          _freeIncludeMods = false;
          _freeOnlyAchievements = true;
          _freeOnlyTradingCards = false;
          break;
        default: // 'no_demos_ach'
          _freeIncludeGames = true;
          _freeIncludeDemos = false;
          _freeIncludeDlc = true;
          _freeIncludeSoftware = true;
          _freeIncludeSoundtracks = false;
          _freeIncludeMods = false;
          _freeOnlyAchievements = true;
          _freeOnlyTradingCards = false;
          break;
      }
    });
    _saveUiPref({
      'free_include_games': _freeIncludeGames,
      'free_include_demos': _freeIncludeDemos,
      'free_include_dlc': _freeIncludeDlc,
      'free_include_software': _freeIncludeSoftware,
      'free_include_soundtracks': _freeIncludeSoundtracks,
      'free_include_mods': _freeIncludeMods,
      'free_only_achievements': _freeOnlyAchievements,
      'free_only_trading_cards': _freeOnlyTradingCards,
    });
  }

  String _activeFreePresetId() {
    if (_freeIncludeGames &&
        _freeIncludeDemos &&
        _freeIncludeDlc &&
        _freeIncludeSoftware &&
        _freeIncludeSoundtracks &&
        _freeIncludeMods &&
        !_freeOnlyAchievements &&
        !_freeOnlyTradingCards) {
      return 'all';
    }
    if (_freeIncludeGames &&
        !_freeIncludeDemos &&
        _freeIncludeDlc &&
        _freeIncludeSoftware &&
        _freeIncludeSoundtracks &&
        _freeIncludeMods &&
        !_freeOnlyAchievements &&
        !_freeOnlyTradingCards) {
      return 'no_demos';
    }
    if (_freeIncludeGames &&
        !_freeIncludeDemos &&
        _freeIncludeDlc &&
        _freeIncludeSoftware &&
        !_freeIncludeSoundtracks &&
        !_freeIncludeMods &&
        _freeOnlyAchievements &&
        !_freeOnlyTradingCards) {
      return 'no_demos_ach';
    }
    if (_freeIncludeGames &&
        !_freeIncludeDemos &&
        !_freeIncludeDlc &&
        !_freeIncludeSoftware &&
        !_freeIncludeSoundtracks &&
        !_freeIncludeMods &&
        _freeOnlyAchievements &&
        !_freeOnlyTradingCards) {
      return 'games_ach';
    }
    return 'custom';
  }

  void _onNativeWorkerStatus(int appid, String owner, String status, String detail) {
    if (!mounted) return;
    setState(() {
      for (final g in _games) {
        if (g.appid != appid) continue;
        if (owner == 'idle') {
          if (status == 'running') {
            g.state = GameRunState.running;
          } else if (status == 'finished') {
            g.state = GameRunState.done;
            _plFinished.add(appid);
            if (!_pl.ignoresDone) _doneIds.add(appid);
            if (_usingRealSteam && !_pl.ignoresDone) {
              unawaited(ConfigStore.saveIdSet('done.json', _doneIds));
            }
          } else if (status == 'stopped') {
            // Stopped early (Stop button / app closing): NOT done – the time it
            // ran is already counted, the rest follows on the next start.
            if (g.state == GameRunState.running) g.state = GameRunState.queued;
          } else if (status == 'error' && g.state == GameRunState.running) {
            g.state = GameRunState.queued;
          }
          // v4.5.1: a game of the exclude list that only a playlist let run
          if (g.state == GameRunState.queued && g.ptHold.isNotEmpty && _userConfig.excluded.contains(appid)) {
            g.state = GameRunState.excluded;
          }
        }
      }
    });
    if (status == Licence.noLicence) {
      // before the slot is refilled, or the same game would start again
      status = _licenceRefused(appid) ? 'stopped' : 'error';
      if (status == 'error' && owner == 'achievements') _achLastError[appid] = licT('fam_hold_no_licence');
    }
    if (status == 'error') {
      Problems.note(Problems.game, _games.where((g) => g.appid == appid).firstOrNull?.name ?? '$appid');
    }
    if (status != 'running') {
      _shareStopping.remove(appid);
      _limitStopping.remove(appid);
    }
    // A finished/failed worker frees a slot: refill it right away (the
    // playtime loop also re-checks every few seconds).
    if (owner == 'idle' && status != 'running' && _playtimeRunning) {
      unawaited(_pumpPlaytimeSlots());
    }
    if (status == 'error' && owner == 'achievements') {
      _onAchWorkerError(appid, detail);
      return;
    }
    if (status == 'error') {
      _showToast(tr('⚠ Steamworks App {0} ({1}): {2}', [appid, owner, detail]));
    }
  }

  /// Counts the time a Playtime worker really ran, so a game that stops or
  /// fails early is restarted only for what is still missing – never again
  /// for the full time from the old playtime (that made games run far past
  /// the target, e.g. 34 h with a 26 h target).
  void _onNativeRunEnded(int appid, String owner, double elapsedSeconds) {
    if (owner != 'idle') return;
    final start = _ptStartMinutes.remove(appid);
    _ptStartedAt.remove(appid);
    _ptRunSeconds.remove(appid);
    if (start == null) return;
    for (final g in _games) {
      if (g.appid != appid) continue;
      final before = g.playtimeMinutes;
      g.playtimeMinutes = RunControl.creditedPlaytimeMinutes(g.playtimeMinutes, start, elapsedSeconds);
      DebugLogger.instance.debug(
        'sched',
        'credited appid=$appid ran=${(elapsedSeconds / 60).toStringAsFixed(1)}min '
            'playtime ${before.toStringAsFixed(0)} -> ${g.playtimeMinutes.toStringAsFixed(0)} min',
      );
    }
  }

  /// One clear message per failed game instead of a toast storm, and the game
  /// is parked for this run so the loop moves on to the next one.
  void _onAchWorkerError(int appid, String detail) {
    if (!detail.startsWith('exit=')) {
      _achLastError[appid] = detail;
      return; // the exit event follows right after and reports once
    }
    final reason = _achLastError.remove(appid) ?? detail;
    final firstTime = _achFailedIds.add(appid);
    if (!firstTime) return;
    final name = _games.where((g) => g.appid == appid).map((g) => g.name).firstOrNull ?? 'App $appid';
    final initFailed = reason.contains('SteamAPI_Init');
    final msg = initFailed
        ? tr('⚠ Steam hat die Achievements für „{0}“ abgelehnt und das Spiel wird in diesem Durchlauf übersprungen. Häufige Gründe: Das Spiel ist gerade geöffnet, es ist nur über Family Sharing / geliehen, oder dein Konto besitzt die Lizenz nicht (mehr).', [name])
        : tr('⚠ Achievements für „{0}“ fehlgeschlagen ({1}) – wird in diesem Durchlauf übersprungen.', [name, reason]);
    _addLog(msg, tag: 'ach');
    _showToast(msg);
  }

  bool get _canRunNativeSteamworks =>
      _usingRealSteam && _steamDllPath != null && NativeWorkerManager.findWorkerExe() != null;

  Future<void> _toggleSingleGameIdle(PreviewGame g) async {
    if (_listNotFresh) return;
    if (_takeoverBlocks('playtime')) return;
    final isRunning = g.state == GameRunState.running;
    if (!isRunning) {
      _byHandAgain('playtime');
      _licenceRetry([g]);
    }
    if (_canRunNativeSteamworks) {
      if (isRunning) {
        await _workerMgr.stopGame(g.appid);
        setState(() => g.state = GameRunState.queued);
        _showToast(tr('⏹ {0} gestoppt.', [g.name]));
      } else {
        final ok = await _workerMgr.startGame(
          appid: g.appid,
          dllPath: _steamDllPath!,
          seconds: math.max(60, (g.targetMinutes - g.playtimeMinutes) * 60),
        );
        if (ok) {
          _ptStartMinutes[g.appid] = g.playtimeMinutes;
          _ptStartedAt[g.appid] = DateTime.now();
          _byHand.add(g.appid);
          setState(() {
            g.state = GameRunState.running;
            _playtimeRunning = true;
          });
          _showToast(tr('▶ Steamworks live gestartet: {0} (App {1})', [g.name, g.appid]));
        } else {
          _showToast(tr('⚠ Konnte {0} nicht starten (32-Slot-Pool voll?).', [g.name]));
        }
      }
      return;
    }
    setState(() {
      g.state = isRunning ? GameRunState.queued : GameRunState.running;
      if (g.state == GameRunState.running) _playtimeRunning = true;
    });
  }

  /// True (with a hint) while games of the previous version are being taken over.
  bool _takeoverBlocks(String mode) {
    final n = _takeover[mode] ?? 0;
    if (n == 0) return false;
    _showToast(tr('{0} Spiel(e) laufen weiter und werden gerade von der vorigen Version übernommen …', [n]));
    return true;
  }

  Future<void> _togglePlaytimeBatch() async {
    if (_listNotFresh) return;
    if (_takeoverBlocks('playtime')) return;
    if (_playtimeRunning) {
      // Strictly stop ONLY Playtime workers – NEVER disturb running Achievements!
      await _workerMgr.stopOwner('idle');
      unawaited(Autostart.markStopped(_dataDir, 'playtime'));
      setState(() {
        _playtimeRunning = false;
        _playtimeStandby = false;
        for (final g in _games) {
          if (g.state == GameRunState.running) g.state = GameRunState.queued;
        }
        _plSettle();
      });
      _showToast(tr('⏹ Spielzeit gestoppt (Achievements bleiben unberührt).'));
      unawaited(_afterRunCleanup());
      return;
    }
    if (_accBlocked()) return;
    _byHandAgain('playtime');
    _plFinished.clear();
    if (_pl.options != null) {
      setState(() => _plSettle(refresh: true));
      _plAnnounce();
      if (_pl.waitsForPrices) unawaited(_plLoadPrices());
    }
    if (_canRunNativeSteamworks) {
      unawaited(Autostart.markRunning(_dataDir, 'playtime'));
      setState(() {
        _playtimeRunning = true;
        _playtimeStandby = false;
      });
      _lastAutoRefresh = DateTime.now();
      unawaited(_runRealPlaytimeLoop());
      return;
    }
    setState(() => _playtimeRunning = true);
  }

  /// Keeps the playtime slots filled until the queue is empty: starts the
  /// next queued games whenever a worker finishes, honours "Standby / auf neue
  /// Spiele warten" and the automatic library refresh.
  Future<void> _runRealPlaytimeLoop() async {
    _shareSwappedIn.clear();
    while (_playtimeRunning && !_disposed) {
      await _pumpPlaytimeSlots();
      if (!_playtimeRunning) break;
      await _maybeAutoRefresh();
      await Future<void>.delayed(const Duration(seconds: 3));
    }
  }

  Future<void> _pumpPlaytimeSlots() async {
    if (!_playtimeRunning || !_canRunNativeSteamworks || _disposed || _playtimePumpBusy || _ptPaused) return;
    if (_pl.waitsForPrices) return; // nobody knows yet which games cost money
    _playtimePumpBusy = true;
    try {
      await _shareGive();
      final room = _ptSlotsNow - _workerMgr.activeCountForOwner('idle');
      if (room == 0) await _shareSwap();
      final todo = RunControl.nextPlaytimeGames(
        _games,
        room,
        _slotPool.isRunning,
        cfg: _runConfig,
        order: _ptOrder,
        seed: _ptRandomSeed,
        skip: _shareWanted,
        first: _shareOpts['slot_share_resume'] == 'first' ? _shareLent : const {},
        borrowed: Family.room(_workerMgr.runningAppIdsForOwner('idle'), _familyOpts),
      );
      var started = 0;
      var atTarget = 0;
      for (final g in todo) {
        if (!_playtimeRunning || _disposed) break;
        if (RunControl.alreadyAtTarget(g, _runConfig)) {
          // Target playtime already reached: never start an accidental endless run.
          g.state = GameRunState.done;
          if (_pl.ignoresDone) continue;
          _doneIds.add(g.appid);
          atTarget++;
          continue;
        }
        final runSeconds = EtaEngine.runSecondsForGame(g, _runConfig);
        final ok = await _workerMgr.startGame(
          appid: g.appid,
          dllPath: _steamDllPath!,
          seconds: runSeconds,
          owner: 'idle',
        );
        if (ok) {
          _shareLent.remove(g.appid);
          _ptRunSeconds[g.appid] = runSeconds;
          _ptStartMinutes[g.appid] = g.playtimeMinutes;
          _ptStartedAt[g.appid] = DateTime.now();
          g.state = GameRunState.running;
          started++;
        }
      }
      if (atTarget > 0 && _usingRealSteam) {
        unawaited(ConfigStore.saveIdSet('done.json', _doneIds));
      }
      if (!mounted || _disposed || !_playtimeRunning) return;
      if (started > 0) {
        _showToast(tr('▶ {0} echte Steam-Spiele gestartet (32-Slot-Pool: {1}/32).', [started, _slotPool.activeCount]));
      }
      final decision = RunControl.playtimeIdle(
        queuedLeft: _games.where((g) => g.state == GameRunState.queued && g.ptHold.isEmpty).length,
        activeWorkers: _workerMgr.activeCountForOwner('idle'),
        watchForNewGames: _watchForNewGames,
      );
      switch (decision) {
        case PlaytimeIdleDecision.keepRunning:
          if (_playtimeStandby) setState(() => _playtimeStandby = false);
        case PlaytimeIdleDecision.standby:
          if (!_playtimeStandby) {
            setState(() => _playtimeStandby = true);
            _showToast(tr('⏸ Spielzeit im Standby – wartet automatisch auf neue Spiele (Stop beendet).'));
          }
        case PlaytimeIdleDecision.finished:
          setState(() {
            _playtimeRunning = false;
            _playtimeStandby = false;
          });
          _showToast(tr('✔ Spielzeit fertig – alle Spiele der Warteschlange abgearbeitet!'));
          unawaited(_afterRunCleanup());
      }
    } finally {
      _playtimePumpBusy = false;
    }
  }

  /// Setting "Auto-Refresh (Min.)": reloads the Steam library in the
  /// background while a run is active, so new games join the queue.
  Future<void> _maybeAutoRefresh() async {
    if (!_usingRealSteam || _disposed) return;
    final minutes = int.tryParse(_autoRefreshCtrl.text.trim()) ?? _userConfig.autoRefreshMinutes;
    if (minutes <= 0) return;
    final last = _lastAutoRefresh;
    final now = DateTime.now();
    if (last == null) {
      _lastAutoRefresh = now;
      return;
    }
    if (now.difference(last).inSeconds < minutes * 60) return;
    _lastAutoRefresh = now;
    await _refreshLibraryLive(reason: 'Auto-Refresh');
  }

  /// Reloads the Steam library without disturbing running games: only new
  /// games are added, playtime/achievement numbers are updated.
  Future<int> _refreshLibraryLive({required String reason}) async {
    if (_liveRefreshBusy || !_usingRealSteam) return 0;
    _liveRefreshBusy = true;
    try {
      final userState = await ConfigStore.loadReadOnly();
      final res = await SteamLibraryService.loadRealLibrary(userState);
      if (!mounted || res.games.isEmpty) return 0;
      var added = 0;
      setState(() {
        added = RunControl.mergeLibrary(
          _games,
          res.games,
          doneIds: _doneIds,
          achDoneIds: _achDoneIds,
        );
      });
      _addLog(tr('🔄 {0}: Bibliothek aktualisiert ({1} Titel, +{2} neu).', [reason, res.games.length, added]));
      await _updateRefundGuard(announce: added > 0);
      await _refreshPriceTargets();
      if (added > 0) _showToast(tr('🔄 {0}: {1} neue Spiele gefunden und eingereiht.', [reason, added]));
      return added;
    } catch (e) {
      _addLog(tr('⚠ {0} fehlgeschlagen: {1}', [reason, e]));
      return 0;
    } finally {
      _liveRefreshBusy = false;
    }
  }

  /// Setting "Steam-Reste automatisch bereinigen": once no run is active any
  /// more, removes leftovers (empty shader folders, orphaned registry keys).
  Future<void> _afterRunCleanup() async {
    if (!_cleanupSteamLeftovers || !_usingRealSteam) return;
    if (_playtimeRunning || _achRunning) return;
    try {
      final res = await SteamCleanupService.cleanLeftovers(customSteamPath: _userConfig.steamPath);
      if (res.total > 0) {
        _addLog(tr('🧹 Auto-Cleanup: {0} Shader-Ordner + {1} Registry-Reste entfernt.', [res.removedShaderDirs, res.removedRegistryKeys]));
      }
    } catch (e) {
      _addLog(tr('⚠ Auto-Cleanup fehlgeschlagen: {0}', [e]));
    }
  }

  bool _loginRestoreTried = false;

  /// v3.7.0: no Steam cookies at start (after an update, other PC …) but the Mini-Browser
  /// profile still holds a Steam login -> read the cookies from it silently, same path as the
  /// overnight renewal. Runs once per start.
  /// [renew] replaces an expired login the same way (v3.9.5, for the device list).
  Future<void> _restoreLoginFromProfile({bool renew = false}) async {
    if ((_loginRestoreTried && !renew) || _loginActive || !_usingRealSteam) return;
    _loginRestoreTried = true;
    final expired = renew ? _userConfig.freeSteamLoginSecure : '';
    bool hasLogin() =>
        _userConfig.freeSessionId.isNotEmpty &&
        _userConfig.freeSteamLoginSecure.isNotEmpty &&
        _userConfig.freeSteamLoginSecure != expired;
    if (hasLogin()) return;
    final profileDir = '$_dataDir${Platform.pathSeparator}steam_login_profile';
    if (!await Directory(profileDir).exists()) return;
    setState(() => _loginActive = true);
    SteamLoginResult res;
    try {
      res = await SteamMiniBrowserLogin.refreshCookiesHeadless(profileDir: profileDir, oldSteamLoginSecure: expired);
    } catch (e) {
      res = SteamLoginResult(ok: false, message: '$e');
    }
    if (!mounted) return;
    setState(() => _loginActive = false);
    if (!res.ok) {
      DebugLogger.instance.info('login', 'restore from profile: not signed in there (${res.message})');
      return;
    }
    if (hasLogin()) return;
    await ConfigStore.savePatch({
      'free_sessionid': res.sessionId,
      'free_steam_login_secure': res.steamLoginSecure,
    });
    final fresh = await ConfigStore.loadReadOnly();
    if (!mounted) return;
    setState(() {
      _userConfig = fresh.config;
      _freeSessionIdCtrl.text = fresh.config.freeSessionId;
      _freeLoginSecureCtrl.text = fresh.config.freeSteamLoginSecure;
    });
    DebugLogger.instance.setSecrets([
      _userConfig.apiKey,
      _userConfig.freeSessionId,
      _userConfig.freeSteamLoginSecure,
      _userConfig.remoteToken,
      _userConfig.remotePairSecret,
      _userConfig.itadKey,
      _userConfig.igdbClientSecret,
      _userConfig.sgdbKey,
      _phonePush.text('push_topic'),
      _phonePush.text('push_token'),
      _phoneRelay.text('remote_relay_access'),
      _phoneRelay.text('remote_relay_key'),
      _userConfig.ladderKey,
    ]);
    _addLog(tr('🔑 Steam-Anmeldung aus dem Mini-Browser wiederhergestellt.'), tag: 'login');
  }

  /// A new Steam login goes into the settings; Free Packages that waits for it goes on by itself.
  Future<void> _useSteamLogin(String sessionId, String secure) async {
    await ConfigStore.savePatch({'free_sessionid': sessionId, 'free_steam_login_secure': secure});
    final fresh = await ConfigStore.loadReadOnly();
    if (mounted) {
      setState(() {
        _userConfig = fresh.config;
        _freeSessionIdCtrl.text = fresh.config.freeSessionId;
        _freeLoginSecureCtrl.text = fresh.config.freeSteamLoginSecure;
      });
    }
    DebugLogger.instance.setSecrets([
      _userConfig.apiKey,
      _userConfig.freeSessionId,
      _userConfig.freeSteamLoginSecure,
      _userConfig.remoteToken,
      _userConfig.remotePairSecret,
      _userConfig.itadKey,
      _userConfig.igdbClientSecret,
      _userConfig.sgdbKey,
      _phonePush.text('push_topic'),
      _phonePush.text('push_token'),
      _phoneRelay.text('remote_relay_access'),
      _phoneRelay.text('remote_relay_key'),
      _userConfig.ladderKey,
    ]);
  }

  Future<void> _runSteamMiniBrowserLogin() async {
    if (_loginActive || _accBlocked()) return;
    setState(() => _loginActive = true);
    final profileDir =
        '$_dataDir${Platform.pathSeparator}steam_login_profile';
    _showToast(tr('🔑 Öffne Steam Mini-Browser – bitte dort einloggen …'));
    SteamLoginResult res;
    try {
      res = await SteamMiniBrowserLogin.runLogin(
        profileDir: profileDir,
        oldSteamLoginSecure: _userConfig.freeSteamLoginSecure,
        isCancelled: () => _disposed,
        onStatus: (m) => _addLog('Login: ${trDyn(m)}', tag: 'login'),
      );
    } catch (e) {
      // v3.7.0: a closed window must never leave the login button stuck.
      res = SteamLoginResult(ok: false, message: tr('Mini-Browser geschlossen ({0}).', [e]));
    }
    if (!mounted) return;
    setState(() => _loginActive = false);
    if (res.ok) {
      await _useSteamLogin(res.sessionId, res.steamLoginSecure);
      _showToast(tr('✔ Frische Steam-Web-Session gespeichert! Free Packages einsatzbereit.'));
      if (!res.remembered) {
        _addLog(tr('ℹ Steam hat sich diese Anmeldung nicht gemerkt, sie kann sich also nicht selbst erneuern. Beim nächsten Anmelden „Angemeldet bleiben“ ankreuzen.'), tag: 'login');
      }
    } else {
      _showToast('⚠ ${trDyn(res.message)}');
    }
  }

  Future<void> _toggleAchBatch({bool confirmed = false}) async {
    if (_listNotFresh) return;
    if (_takeoverBlocks('achievements')) return;
    if (_achRunning) {
      setState(() {
        _achRunning = false;
        _achStandby = false;
      });
      // Strictly stop ONLY Achievements workers – NEVER disturb running Playtime!
      unawaited(Autostart.markStopped(_dataDir, 'achievements'));
      await _workerMgr.stopOwner('achievements');
      _showToast(tr('⏹ Achievements gestoppt (Spielzeit bleibt unberührt).'));
      unawaited(_afterRunCleanup());
      return;
    }
    if (_accBlocked()) return;
    if (_canRunNativeSteamworks && !_freeRunning && !confirmed) {
      final maxTxt = _userConfig.achievementsMax > 0 ? tr('max. {0} pro Spiel', [_userConfig.achievementsMax]) : tr('alle pro Spiel');
      final pace = _userConfig.paceOptions;
      final paceNote = UnlockPacing.isActive(pace)
          ? '${paceT('pace_mode')} ${paceT('pace_mode_${pace['ach_pace_mode']}')}\n'
              '${pacePreview(pace, maxCount: _userConfig.achievementsMax)}\n\n'
          : '';
      final ok = await _confirm(
        title: tr('Achievements freischalten?'),
        message: paceNote + tr('Für jedes Spiel mit offenen Achievements werden diese freigeschaltet ({0} parallel, {1}, {2} s Pause).\n\nDas sieht man auf deinem Steam-Profil und es ist kaum rückgängig zu machen. Fortfahren?', [_achSlots, maxTxt, _userConfig.achievementsDelaySeconds.toStringAsFixed(1)]),
        okLabel: tr('Ja, freischalten'),
        danger: true,
      );
      if (!ok) return;
    }
    _byHandAgain('achievements');
    setState(() {
      _achRunning = true;
      _achStandby = false;
      _achFailedIds.clear();
      _achLastError.clear();
    });
    if (!_canRunNativeSteamworks) {
      _showToast(tr('🏆 Achievements-Demo gestartet.'));
      return;
    }
    unawaited(Autostart.markRunning(_dataDir, 'achievements'));
    _showToast(tr('🏆 Echter Dart-FFI Achievements-Durchlauf gestartet ({0} parallel)!', [_achSlots]));
    _lastAutoRefresh ??= DateTime.now();
    unawaited(_runRealAchLoop());
  }

  // -- Shared places (v4.0.9) --------------------------------------------------
  void _shareChanged(Map<String, Object> next) {
    setState(() => _shareOpts = next);
    _saveUiPref(next);
    if (_playtimeRunning) unawaited(_pumpPlaytimeSlots());
  }

  /// v4.1.1: the picture sources count at once; pictures that were missing are looked for again.
  void _storePicturesChanged(Map<String, Object> next) {
    final starts = next['spic_on'] == true && next['spic_paused'] != true && (_spicOpts['spic_on'] != true || _spicOpts['spic_paused'] == true);
    if (starts) _byHandAgain('pictures');
    setState(() => _spicOpts = next);
    CoverCache.instance.setMemory(next['qt_pic_memory_mb']! as int);
    _saveUiPref(next);
  }

  /// By hand: from the cache options or the pack search.
  void _startPackages({bool full = false}) {
    _byHandAgain('scans');
    _packages.start(full: full);
  }

  void _packagesChanged(Map<String, Object> next) {
    final starts = next['pkgs_on'] == true && _pkgOpts['pkgs_on'] != true;
    setState(() => _pkgOpts = next);
    _saveUiPref(next);
    _packages.optionsChanged();
    if (starts) _startPackages(); // the switch is the start
  }

  /// The whole store is known only from the catalog.
  Future<bool> _catalogForPictures() async {
    await _catalogUpdateClicked(rebuild: false);
    return _hasCatalogKey;
  }

  void _picturesChanged(Map<String, Object> next) {
    setState(() => _pictureOpts = next);
    final key = _sgdbKeyCtrl.text.trim();
    CoverCache.instance.configure(mode: _coverCacheMode, options: next, key: key);
    _saveUiPref({...next, 'sgdb_key': key});
  }

  /// Places Playtime may use right now (0 while Achievements needs all of them).
  int get _sharePlaytimePlaces {
    final ach = _slotPool.activeForOwner('achievements');
    final others = _slotPool.activeCount - ach - _slotPool.activeForOwner('idle') + _slotPool.asked;
    return SlotShare.playtimeLimit(math.min(SlotShare.total(_shareOpts), _slotPool.maxSlots), others, math.max(ach, _shareLoan.borrowed));
  }

  void _shareEnd() {
    _shareLoan.reset();
    _shareWanted = {};
  }

  double _achRunSeconds(PreviewGame g) {
    final open = g.achTotal > 0 ? math.max(1, g.achTotal - g.achUnlocked) : 20;
    final pace = _userConfig.paceOptions;
    if (UnlockPacing.isActive(pace)) {
      return UnlockPacing.estimateSeconds(open, g.achTotal, pace, _userConfig.achievementsMax);
    }
    final most = _userConfig.achievementsMax;
    return (most > 0 ? math.min(open, most) : open) * _userConfig.achievementsDelaySeconds;
  }

  /// Achievements with shared places: says how many places it needs and returns the games that may
  /// start now, out of the [open] ones.
  List<PreviewGame> _shareAsk(List<PreviewGame> open) {
    final o = _shareOpts;
    final activeIds = _workerMgr.runningAppIdsForOwner('achievements');
    final active = activeIds.length;
    final limit = _achSlotsNow;
    final need = math.max(limit, o['slot_share_batch']! as int);
    final slowMax = o['slot_share_slow_max']! as int;
    bool slow(PreviewGame g) => SlotShare.isSlow(_achRunSeconds(g), o);
    var slowRoom = slowMax > 0
        ? math.max(0, slowMax - _games.where((g) => activeIds.contains(g.appid) && slow(g)).length)
        : -1;
    final waiting = <PreviewGame>[];
    for (final g in open) {
      if (waiting.length >= need) break;
      final owner = _slotPool.ownerOf(g.appid);
      if (owner != null && !(owner == 'idle' && o['slot_share_same_game'] == true)) continue;
      if (slowRoom >= 0 && slow(g)) {
        if (slowRoom == 0) continue;
        slowRoom--;
      }
      waiting.add(g);
    }
    _shareLoan.update(DateTime.now().millisecondsSinceEpoch / 1000, active, waiting.length, limit, o);
    final next = waiting.take(math.max(0, limit - active)).toList();
    _shareWanted = _shareLoan.open ? next.map((g) => g.appid).toSet() : {};
    // A place Playtime is just letting go stays reserved for that very game.
    return next
        .where((g) => !_slotPool.isRunning(g.appid))
        .take(math.max(0, SlotShare.total(o) - _slotPool.activeCount))
        .toList();
  }

  ShareRunning _shareRunning(int id, DateTime now) {
    final total = _ptRunSeconds[id] ?? 0;
    final ran = now.difference(_ptStartedAt[id] ?? now).inMilliseconds / 1000;
    return ShareRunning(id, math.max(0, total - ran), ran, endless: total <= 0);
  }

  /// Playtime: pauses games until Achievements has the places it needs.
  Future<void> _shareGive() async {
    if (!_playtimeRunning || _ptPaused || _disposed) return;
    if (!SlotShare.isOn(_shareOpts)) {
      if (_shareWasOn) {
        _shareWasOn = false;
        await _stopSurplus();
      }
      return;
    }
    _shareWasOn = true;
    final now = DateTime.now();
    final active = [
      for (final id in _workerMgr.runningAppIdsForOwner('idle'))
        if (!_shareStopping.contains(id)) id
    ];
    final picked = SlotShare.pickToPause([
      for (final id in active) _shareRunning(id, now)
    ], active.length - _sharePlaytimePlaces, _shareOpts, _shareWanted);
    if (picked.isEmpty) return;
    _shareStopping.addAll(picked);
    _shareLent.addAll(picked);
    for (final id in picked) {
      final name = _games.where((g) => g.appid == id).map((g) => g.name).firstOrNull ?? 'App $id';
      _addLog(shareT('share_log_paused', {'name': name}), tag: 'sched');
      await _workerMgr.stopGame(id);
    }
  }

  /// v4.6.9: while a place is lent, the game furthest from its target waits, not one that is nearly
  /// done (after a restart, or when a game joins the list). One pair at a time.
  Future<void> _shareSwap() async {
    final cfg = _runConfig;
    if (!SlotShare.isOn(_shareOpts) ||
        _shareLoan.borrowed <= 0 ||
        RunControl.normalizePlaytimeOrder(_ptOrder) != 'least_left' ||
        (cfg is RunConfig && cfg.ranks.isNotEmpty)) {
      return;
    }
    final running = _workerMgr.runningAppIdsForOwner('idle');
    if (running.any((id) => _shareStopping.contains(id) || _limitStopping.contains(id))) return;
    final near = RunControl.nextPlaytimeGames(
      _games,
      1,
      _slotPool.isRunning,
      cfg: cfg,
      skip: {..._shareWanted, ..._shareSwappedIn},
      borrowed: Family.room(running, _familyOpts),
    ).where((g) => !RunControl.alreadyAtTarget(g, cfg));
    final now = DateTime.now();
    final swap = SlotShare.pickSwap([
      for (final id in running)
        if (!_byHand.contains(id)) _shareRunning(id, now)
    ], [
      for (final g in near) (g.appid, EtaEngine.runSecondsForGame(g, cfg))
    ], _shareOpts);
    if (swap == null) return;
    final (far, next) = swap;
    _shareStopping.add(far);
    _shareSwappedIn.add(next);
    _shareLent.addAll([far, next]); // both go first, the closer one before the other
    _addLog(shareT('share_log_paused', {'name': _gameName(far)}), tag: 'sched');
    await _workerMgr.stopGame(far);
  }

  /// v4.1.3: shared places were switched off while more games run than Playtime may have on its own.
  /// Without this Achievements waited until the extra games were done.
  Future<void> _stopSurplus() async {
    final active = [
      for (final id in _workerMgr.runningAppIdsForOwner('idle'))
        if (!_shareStopping.contains(id)) id
    ];
    final extra = active.skip(math.max(1, _ptSlotsNow)).toList();
    _shareStopping.addAll(extra);
    for (final id in extra) {
      await _workerMgr.stopGame(id);
    }
  }

  Future<void> _runRealAchLoop() async {
    try {
      await _runAchRounds();
    } finally {
      _shareEnd(); // Playtime gets its places back
    }
  }

  Future<void> _runAchRounds() async {
    while (_achRunning && !_disposed) {
      final activeAch = _workerMgr.activeCountForOwner('achievements');
      final room = _achPaused ? 0 : _achSlotsNow - activeAch;
      if (_achPaused) {
        _shareEnd();
        await Future<void>.delayed(const Duration(seconds: 2));
        continue;
      }
      final shared = SlotShare.isOn(_shareOpts);
      if (!shared) _shareEnd();
      if (room > 0 || shared) {
        // every place busy: nothing can start, so the (long) list need not be sorted
        final open = (room > 0 ? _sortedAchievementGames() : const <PreviewGame>[])
            .where((g) =>
                g.hasOpenAchievements &&
                !g.achCheckedProtected &&
                !_achFailedIds.contains(g.appid) &&
                !RefundGuard.isHeld(g.appid) &&
                g.achHold.isEmpty &&
                g.state != GameRunState.excluded &&
                (shared || !_slotPool.isRunning(g.appid)))
            .toList();
        final candidates = shared ? _shareAsk(open) : open.take(room).toList();
        if (shared) await _shareGive();
        if (open.isEmpty && activeAch == 0) {
          if (_watchForNewGames) {
            if (mounted && !_achStandby) {
              setState(() => _achStandby = true);
              _showToast(tr('⏸ Achievements im Standby – wartet automatisch auf neue Spiele.'));
            }
          } else {
            if (mounted) {
              setState(() => _achRunning = false);
              _showToast(tr('✔ Alle offenen Achievements abgearbeitet!'));
            }
            unawaited(_afterRunCleanup());
            break;
          }
        } else {
          if (mounted && _achStandby) setState(() => _achStandby = false);
          for (final g in candidates) {
            await _unlockSingleGameAch(g);
          }
        }
      }
      if (!_playtimeRunning) await _maybeAutoRefresh();
      await Future<void>.delayed(const Duration(milliseconds: 650));
    }
  }

  /// [note]: go on where the previous version stopped, and sit out what is left of Steam's limit.
  Future<void> _toggleFreeAutoClaim([FreeNote? note]) async {
    if (_freeRunning) {
      setState(() => _freeRunning = false);
      _showToast(tr('⏹ Free Packages Pipeline gestoppt.'));
      return;
    }
    if (_accBlocked()) return;
    _byHandAgain('free');
    setState(() {
      _freeRunning = true;
      _freeClaimPauseReason = note?.reason ?? '';
      _freeClaimPauseUntil = note?.until;
      if (note != null) _freeClaimedSession += note.claimed;
    });
    if (!_usingRealSteam || !_userConfig.hasFreeSession) {
      _showToast(tr('🎁 Free Packages Demo gestartet (für Echtbetrieb bitte Steam-Login nutzen).'));
      return;
    }
    _showToast(tr('🚀 Free Packages gestartet – holt nur Pakete (Achievements und Spielzeit startest du in ihren Tabs).'));
    _freeLoopActive = true;
    unawaited(_runRealFreeLoop(note).whenComplete(() => _freeLoopActive = false));
  }

  /// Waits [duration] while showing [reason] plus a live countdown in the
  /// Free Packages info line. Ends early when Auto-Claim is stopped.
  Future<void> _freeClaimPause(String reason, Duration duration) async {
    final until = DateTime.now().add(duration);
    if (mounted) {
      setState(() {
        _freeClaimPauseReason = reason;
        _freeClaimPauseUntil = until;
      });
    }
    while (_freeRunning && !_disposed && DateTime.now().isBefore(until)) {
      await Future<void>.delayed(const Duration(seconds: 1));
      if (mounted) setState(() {});
    }
    if (mounted) {
      setState(() {
        _freeClaimPauseReason = '';
        _freeClaimPauseUntil = null;
      });
    }
  }

  String _freeClaimPauseLine() {
    if (_freeClaimPauseReason.isEmpty) return '';
    final until = _freeClaimPauseUntil;
    if (until == null) return _freeClaimPauseReason;
    final left = until.difference(DateTime.now());
    final secs = left.isNegative ? 0 : left.inSeconds;
    final mm = (secs ~/ 60).toString().padLeft(2, '0');
    final ss = (secs % 60).toString().padLeft(2, '0');
    return tr('{0} – nächster Versuch in {1}:{2}', [_freeClaimPauseReason, mm, ss]);
  }

  int get _liveFreeBatchSize =>
      (int.tryParse(_freeBatchCtrl.text.trim()) ?? _userConfig.freeBatchSize).clamp(0, 50);
  int get _liveFreeCooldownMinutes =>
      (int.tryParse(_freeCooldownCtrl.text.trim()) ?? _userConfig.freeCooldownMinutes).clamp(1, 1440);
  int get _liveFreeWindowLimit =>
      (int.tryParse(_freeWindowLimitCtrl.text.trim()) ?? _userConfig.freeWindowLimit).clamp(0, 200);
  int get _liveFreeWindowMinutes =>
      (int.tryParse(_freeWindowMinCtrl.text.trim()) ?? _userConfig.freeWindowMinutes).clamp(1, 1440);
  double get _liveFreeRequestDelay =>
      double.tryParse(_freeReqDelayCtrl.text.replaceAll(',', '.').trim()) ?? _userConfig.freeRequestDelay;

  /// Free Packages pipeline (same steps as the Python app):
  /// 1. Claim (up to "Batch-Größe" per round, 0 = non-stop),
  /// 2. reload the library, 3. start achievements, 4. start playtime,
  /// 5. "Endlos-Schleife": wait "Cooldown (Min.)" and start the next round.
  Future<void> _runRealFreeLoop([FreeNote? note]) async {
    var round = 0;
    var claimedThisRound = 0;
    _freeActivations = await FreePackagesService.loadActivations(_userConfig.dataDirPath);
    await _refreshStoreUserdata();
    _freeBaseTried.clear();
    _freeCostHits.clear();
    await _reviveFreeBaseGameSkips();
    await _revivePlaytests();
    _applyFreeListFilters();
    final until = note?.until;
    if (until != null) await _freeClaimPause(note!.reason, until.difference(DateTime.now()));
    while (_freeRunning && !_disposed) {
      if (_pipelineClaim) {
        final next = _filteredFreePackages(overrideStatusFilter: 'waiting')
            .where((x) => x.state == FreePkgState.waiting)
            .toList();
        if (next.isNotEmpty) {
          // Own limit counter: pause before Steam starts refusing.
          final limit = _liveFreeWindowLimit;
          final winMin = _liveFreeWindowMinutes.toDouble();
          if (limit > 0 && ClaimWindow.count(_freeActivations, winMin) >= limit) {
            final now = ClaimWindow.nowSeconds();
            final waitSec = (ClaimWindow.resumeAt(_freeActivations, limit, winMin, now: now) - now + 15).ceil();
            await _freeClaimPause(
              tr('⏳ Eigenes Limit erreicht: {0} Aktivierungen in {1} Min. – warte, bis Steam wieder Platz hat', [limit, _liveFreeWindowMinutes]),
              Duration(seconds: waitSec < 15 ? 15 : waitSec),
            );
            _freeActivations = await FreePackagesService.loadActivations(_userConfig.dataDirPath);
            continue;
          }
          final r = await _freeClaimStep(next.first);
          if (r == 'stop') break;
          if (r == 'ok') claimedThisRound++;
          if (!RunControl.batchReached(claimedThisRound, _liveFreeBatchSize)) continue;
        }
      }
      if (!_freeRunning || _disposed) break;
      // Round finished (batch full or nothing left to claim).
      round++;
      claimedThisRound = 0;
      if (!_freeRunning || _disposed) break;
      if (!_pipelineLoop) {
        if (mounted) setState(() => _freeRunning = false);
        _showToast(tr('🎁 Free Packages Pipeline fertig (Runde {0}, ohne Endlos-Schleife).', [round]));
        break;
      }
      await _freeClaimPause(
        tr('🔁 Pipeline-Runde {0} fertig – nächste Runde startet automatisch (Einstellung „Cooldown“: {1} Min.)', [round, _liveFreeCooldownMinutes]),
        RunControl.cooldown(_liveFreeCooldownMinutes),
      );
    }
    // running seconds are recorded every tick (_etaTick); just persist what was learned
    unawaited(_eta.save(_userConfig.dataDirPath));
  }

  /// Claims one package and handles login expiry / Steam's hourly limit.
  /// Returns 'stop' (end the pipeline), 'next' (try the next package now)
  /// or the claim outcome ('ok', 'owned', 'skipped', …).
  /// Owned apps: library + (optionally) what the Steam account reports.
  Set<int> get _ownedAppsForFree {
    final out = <int>{..._libraryOwnedIds};
    final ud = _storeUserdata;
    if (_freeOwnedFromSteam && ud != null) out.addAll(ud.ownedApps);
    return out;
  }

  /// Reads owned / wishlist / ignored from the Steam account (at most every 15 minutes) and marks
  /// the list: owned packages as already there, filtered ones as skipped (not saved).
  Future<void> _refreshStoreUserdata({bool force = false}) async {
    if (!_usingRealSteam || !_userConfig.hasFreeSession) return;
    if (!(_freeOwnedFromSteam || _freeSkipIgnored || _freeOnlyWishlist)) return;
    final cur = _storeUserdata;
    if (force || cur == null || cur.isStale) {
      final fresh = await fetchStoreUserData(
        sessionId: _userConfig.freeSessionId,
        steamLoginSecure: _userConfig.freeSteamLoginSecure,
      );
      if (fresh != null) {
        _storeUserdata = fresh;
        _addLog(
          tr('Free Packages: Steam-Konto gelesen – {0} Apps und {1} Pakete im Besitz, {2} auf der Wunschliste, {3} ignoriert.',
              [fresh.ownedApps.length, fresh.ownedSubs.length, fresh.wishlist.length, fresh.ignoredApps.length]),
          tag: 'free',
        );
      }
    }
    _applyFreeListFilters();
  }

  /// Marks what the filters leave out: owned / ignored / wishlist from the Steam account and the
  /// fine filter. Nothing of this is saved – relax a filter and the title waits again.
  void _applyFreeListFilters() {
    if (!mounted) return;
    final ud = _storeUserdata;
    if (ud == null && !_ff.options.active && !_ffMarked) return;
    setState(() {
      for (final pkg in _freePackages) {
        if (pkg.state != FreePkgState.waiting && !(pkg.state == FreePkgState.skipped && pkg.detail.startsWith('⚑ '))) {
          continue;
        }
        if (_freeCostHits.contains(pkg.key)) continue;
        if (ud != null && _freeOwnedFromSteam && _freeSkipOwned &&
            ((pkg.appid > 0 && ud.ownedApps.contains(pkg.appid)) || (pkg.subid > 0 && ud.ownedSubs.contains(pkg.subid)))) {
          pkg.state = FreePkgState.claimed;
          pkg.detail = tr('Bereits im Besitz (laut Steam-Konto)');
          continue;
        }
        final hit = ud == null
            ? null
            : listFilterReason(pkg.filterAppid, pkg.subid, ud,
                skipIgnored: _freeSkipIgnored, onlyWishlist: _freeOnlyWishlist);
        final fine = hit == null ? _ff.reason(pkg.filterAppid) : null;
        if (hit != null) {
          pkg.state = FreePkgState.skipped;
          pkg.detail = '⚑ ${tr(hit.$2)}';
        } else if (fine != null) {
          pkg.state = FreePkgState.skipped;
          pkg.detail = '⚑ ${tr(fine.$1, fine.$2)}';
        } else if (pkg.state == FreePkgState.skipped) {
          pkg.state = FreePkgState.waiting; // filter switched off again
          pkg.detail = '';
        }
      }
    });
    _ffMarked = _ff.options.active;
  }

  // -- Fine filter, playtests and the pause while you play (v3.9.4) ----------------
  void _ffChanged(Map<String, Object> next) {
    final o = ffNormalize(next);
    final patch = {
      for (final e in o.entries)
        if ('${e.value}' != '${_ffOpts[e.key]}') e.key: e.value
    };
    if (patch.isEmpty) return;
    final filterChanged = _ff.setOptions(RefineOptions(o));
    setState(() => _ffOpts = o);
    _saveUiPref(patch);
    if (!filterChanged) return;
    _applyFreeListFilters();
    unawaited(_ffLoadMissing());
  }

  /// New titles in the list: filter them in a moment (a scan delivers them in many small batches).
  void _ffSoon() {
    if (!_ff.options.active || (_ffTimer?.isActive ?? false)) return;
    _ffTimer = Timer(const Duration(milliseconds: 600), () {
      if (!mounted) return;
      _applyFreeListFilters();
      unawaited(_ffLoadMissing());
    });
  }

  /// Asks Steam in the background about listed titles the catalog cannot answer yet.
  Future<void> _ffLoadMissing() async {
    if (_ffLoading || !_usingRealSteam || !mounted) return;
    _ffLoading = true;
    var ok = true;
    try {
      if (_catalogCache) await _ensureCatalog(); // what it knows need not be asked again
      while (ok && mounted && _ff.options.active) {
        final signature = _ff.options.signature;
        final ids = _freePackages.map((x) => x.filterAppid).toList();
        if (_ff.missing(ids).isEmpty) break;
        ok = await _ff.load(ids, shouldStop: () => !mounted || _ff.options.signature != signature,
            onBatch: (done, total) {
          if (!mounted) return;
          _ffStatus = ffT('ff_loading', {'done': _fmtNum(done), 'total': _fmtNum(total)});
          _applyFreeListFilters();
        });
      }
    } finally {
      _ffLoading = false;
      if (mounted) {
        setState(() => _ffStatus = ok ? '' : ffT('ff_load_failed'));
        _applyFreeListFilters();
      }
    }
  }

  /// Right before a claim: the fine filter's verdict, asked from Steam when it is not known yet.
  Future<String?> _ffVerdictNow(PreviewFreePackage pkg) async {
    final app = pkg.filterAppid;
    if (app <= 0 || !_ff.options.active) return null;
    if (!_ff.known(app) && !await _ff.load([app], delay: Duration.zero)) {
      return tr('Bewertung, Tags und Sprachen ließen sich nicht lesen – beim nächsten Lauf noch einmal');
    }
    final hit = _ff.reason(app);
    return hit == null ? null : tr(hit.$1, hit.$2);
  }

  Set<int> get _ownWorkerApps => {
        for (final owner in const ['idle', 'achievements', 'cards', 'test']) ..._workerMgr.runningAppIdsForOwner(owner),
      };

  Set<int> get _playIgnored =>
      {...PlayDetect.defaultIgnored, ...PlayDetect.parseIgnoreList(_pauseIgnoreCtrl.text)};

  /// Looks at most every ten seconds whether a game runs that this app did not start.
  Future<void> _ffCheckPlay() async {
    if (_ffOpts['free_pause_when_playing'] != true) {
      _ffDetector.reset();
      _ffGate.open();
      return;
    }
    final now = DateTime.now();
    if (now.difference(_ffLastCheck) < PlayDetect.checkEvery) return;
    _ffLastCheck = now;
    _ffDetector.ignored = _playIgnored;
    final (action, playing) = await _ffDetector.check(_ownWorkerApps);
    if (playing.isNotEmpty) {
      if (_ffGate.playing(playing)) _addLog(_ffPauseText(), tag: 'free');
    } else if (action == PlayAction.resume) {
      _ffGate.quiet(_ffOpts['free_pause_resume_minutes']! as int);
    }
  }

  String _ffPauseText() {
    final left = _ffGate.left;
    if (left > Duration.zero) {
      final clock = '${left.inMinutes}:${(left.inSeconds % 60).toString().padLeft(2, '0')}';
      return '⏸ ${ffT('ff_pause_buffer', {'clock': clock})}';
    }
    final names = (_ffGate.games.toList()..sort()).map(_gameName).join(', ');
    return '⏸ ${ffT('ff_pause_status', {'games': names})}';
  }

  /// Holds the claim run back while you play. False = the run was stopped meanwhile.
  Future<bool> _ffWaitWhilePlaying() async {
    await _ffCheckPlay();
    if (!_ffGate.blocked) return _freeRunning && !_disposed;
    while (_freeRunning && !_disposed && _ffGate.blocked) {
      if (mounted) {
        setState(() {
          _freeClaimPauseReason = _ffPauseText();
          _freeClaimPauseUntil = null;
        });
      }
      await Future<void>.delayed(const Duration(seconds: 1));
      await _ffCheckPlay();
    }
    if (mounted) setState(() => _freeClaimPauseReason = '');
    if (!_freeRunning || _disposed) return false;
    _addLog(ffT('ff_pause_done'), tag: 'free');
    return true;
  }

  /// Joins a playtest: no licence, so it neither counts as an activation nor enters the library list.
  Future<String> _claimPlaytest(PreviewFreePackage pkg, {required bool fromAuto}) async {
    setState(() {
      pkg.state = FreePkgState.claiming;
      pkg.detail = tr('Trete dem Playtest bei …');
    });
    final (outcome, state) = await FreePackagesService.joinPlaytest(
      pkg.playtestOf,
      sessionId: _userConfig.freeSessionId,
      steamLoginSecure: _userConfig.freeSteamLoginSecure,
      requestAccess: !fromAuto || _ffOpts['free_playtest_request'] == true,
    );
    final dataDir = _userConfig.dataDirPath;
    if (state.isNotEmpty) {
      await FreePackagesService.recordPlaytest(dataDir, pkg, state);
    } else if (outcome.status == 'skipped') {
      await FreePackagesService.recordHistory(
          dataDir: dataDir, pkg: pkg, claimed: false, reason: outcome.detail, category: 'no_free_sub');
    }
    if (!mounted) return outcome.status;
    setState(() {
      pkg.detail = tr(outcome.detail);
      pkg.state = switch (outcome.status) {
        'ok' || 'owned' => FreePkgState.claimed,
        'rate_limited' => FreePkgState.cooldown,
        'auth_error' || 'offline' => FreePkgState.waiting,
        _ => FreePkgState.skipped,
      };
    });
    if (outcome.status == 'ok') _eta.recordFreeProgress(claimed: 1);
    if (outcome.status == 'skipped' || outcome.status == 'error') _eta.recordFreeProgress(processed: 1);
    _addLog('Free Packages: 🧪 ${pkg.name} – ${tr(outcome.detail)}', tag: 'free');
    return outcome.status;
  }

  /// "Only giveaways" / "no demos" from the store details (#7); not saved as a skip.
  Future<String?> _freeCostFilter(PreviewFreePackage pkg) async {
    if (pkg.appid <= 0 || !(_freeOnlyPromos || (_freePrecheck && !_freeIncludeDemos))) return null;
    _appDetailsCache ??= _newAppDetailsCache();
    final cache = _appDetailsCache!;
    var info = cache.get(pkg.appid);
    if (info == null) {
      info = await fetchAppDetails(pkg.appid);
      if (info != null) {
        cache.put(pkg.appid, info);
        cache.save();
      }
    }
    return costFilterReason(info, onlyPromos: _freeOnlyPromos, includeDemos: _freeIncludeDemos)?.$2;
  }

  /// Store pre-check right before a claim; a verdict is saved like a Steam answer.
  Future<String?> _freePrecheckVerdict(PreviewFreePackage pkg) async {
    if (!_freePrecheck || pkg.appid <= 0) return null;
    _appDetailsCache ??= _newAppDetailsCache();
    final cache = _appDetailsCache!;
    if (pkg.subid <= 0) {
      // Found by the "free" store search but it has a price (free weekend, trial): no free
      // licence to add, so do not even look for a SubID (3.3.6).
      var info = cache.get(pkg.appid);
      if (info == null) {
        info = await fetchAppDetails(pkg.appid);
        if (info != null) {
          cache.put(pkg.appid, info);
          cache.save();
        }
      }
      final paid = paidReason(info);
      if (paid != null) return '$paid – vorab geprüft';
    }
    final hit = await precheckReason(pkg.appid, _ownedAppsForFree, cache, fetchAppDetails,
        fetchParent: fetchStoreParent);
    cache.save();
    return hit?.$2;
  }

  /// After a reason-less refusal (bare HTTP 500): is a missing base game the real cause?
  /// Runs even with the pre-check off – it only explains an error Steam already gave.
  Future<String?> _freePostcheckVerdict(PreviewFreePackage pkg) async {
    if (pkg.appid <= 0) return null;
    _appDetailsCache ??= _newAppDetailsCache();
    final cache = _appDetailsCache!;
    final hit = await precheckReason(pkg.appid, _ownedAppsForFree, cache, fetchAppDetails,
        fetchParent: fetchStoreParent, after: true);
    cache.save();
    if (hit == null || hit.$1 != kPreBaseGame) return null;
    return hit.$2;
  }

  /// The missing base game as a package when it costs nothing itself (Simutrans, free to play,
  /// -100 % giveaway), else null (3.3.6).
  Future<PreviewFreePackage?> _freeBaseOf(String reason) async {
    final baseId = baseAppIdFromReason(reason);
    if (baseId == null) return null;
    _appDetailsCache ??= _newAppDetailsCache();
    final cache = _appDetailsCache!;
    var info = cache.get(baseId);
    if (info == null) {
      info = await fetchAppDetails(baseId);
      if (info == null) return null;
      cache.put(baseId, info);
      cache.save();
    }
    if (!baseGameIsFree(info)) return null;
    final m = RegExp(r'Basisspiel (.+?) \(AppID').firstMatch(reason);
    return PreviewFreePackage(appid: baseId, subid: 0, name: m?.group(1) ?? 'App $baseId',
        achievements: 0, isDemo: false);
  }

  final Set<int> _freeBaseTried = {};

  /// Adds a DLC's free base game first. 'owned' = the base game is there now; otherwise why not.
  Future<String> _claimFreeBaseFirst(PreviewFreePackage dlc, PreviewFreePackage base) async {
    if (_ownedAppsForFree.contains(base.appid)) return 'owned';
    if (_freeBaseTried.contains(base.appid)) return 'Kein kostenloser SubID auf Store-Seite';
    _freeBaseTried.add(base.appid);
    if (mounted) setState(() => dlc.detail = tr('Hole zuerst das kostenlose Basisspiel {0} …', [base.name]));
    _addLog(tr('Free Packages: 🧩 {0} braucht {1} – das Basisspiel ist kostenlos, wird zuerst geholt …',
        [dlc.name, base.name]), tag: 'free');
    final out = await FreePackagesService.claimPackage(base, _userConfig);
    if (out.status == 'ok') {
      _onRealtimeFreeClaimSuccess(base, out.detail);
      return 'owned';
    }
    if (out.status == 'owned') {
      unawaited(FreePackagesService.recordHistory(dataDir: _userConfig.dataDirPath, pkg: base, claimed: true));
      return 'owned';
    }
    return out.detail;
  }

  String _baseNotAddedReason(String reason, String why) {
    if (why.toLowerCase().contains('subid')) {
      return '$reason; ${tr('das Basisspiel ist kostenlos, aber Steam fügt es nur im Steam-Client hinzu (Rechtsklick → Basisspiel in Steam hinzufügen) – der DLC kommt danach von selbst zurück')}';
    }
    return '$reason; ${tr('das kostenlose Basisspiel ließ sich nicht zuerst holen ({0})', [why])}';
  }

  /// Skipped DLCs whose base game you own now come back to "Open" (3.3.6).
  Future<void> _reviveFreeBaseGameSkips() async {
    final owned = _ownedAppsForFree;
    final back = _freePackages.where((x) {
      if (x.state != FreePkgState.skipped || FreePackagesService.skipCategory(x.detail) != 'base_game') return false;
      final id = baseAppIdFromReason(x.detail);
      return id != null && owned.contains(id);
    }).toList();
    for (final x in back) {
      await _unskipFreePackage(x, quiet: true);
    }
    if (back.isNotEmpty) {
      _addLog(tr('Free Packages: ↻ {0} übersprungene DLCs zurück in der Liste – das Basisspiel ist jetzt da.',
          [back.length]), tag: 'free');
    }
  }

  /// Playtests that were closed a week ago (or only took requests, which are allowed now) wait again.
  Future<void> _revivePlaytests() async {
    final keys = await FreePackagesService.loadRevivablePlaytests(_userConfig.dataDirPath,
        requestAccess: _ffOpts['free_playtest_request'] == true);
    for (final x in _freePackages) {
      if (x.state == FreePkgState.skipped && keys.contains(x.key)) await _unskipFreePackage(x, quiet: true);
    }
  }

  /// Rides out an internet outage: shows "no internet for mm:ss" in the info line, checks
  /// every 10–60 s and returns as soon as Steam answers again (or the pipeline is stopped).
  Future<void> _freeWaitForInternet(PreviewFreePackage pkg) async {
    final started = DateTime.now();
    _addLog(tr('Free Packages: 📡 Internetverbindung weg – warte. Das aktuelle Paket wird automatisch erneut versucht, sobald die Verbindung zurück ist.'),
        tag: 'free', severity: 'warn');
    _showToast(tr('📡 Kein Internet – Free Packages warten und machen automatisch weiter.'));
    var interval = 10;
    while (_freeRunning && !_disposed) {
      final until = DateTime.now().add(Duration(seconds: interval));
      while (_freeRunning && !_disposed && DateTime.now().isBefore(until)) {
        final off = DateTime.now().difference(started).inSeconds;
        final clock = '${off ~/ 3600}:${(off % 3600 ~/ 60).toString().padLeft(2, '0')}:${(off % 60).toString().padLeft(2, '0')}';
        if (mounted) {
          setState(() {
            _freeClaimPauseReason = tr(
                '📡 Seit {0} keine Internetverbindung – warte und mache automatisch weiter, sobald sie zurück ist (nichts wird als Fehler abgehakt)',
                [clock]);
            _freeClaimPauseUntil = null;
          });
        }
        await Future<void>.delayed(const Duration(seconds: 1));
      }
      if (!_freeRunning || _disposed) break;
      if (await FreePackagesService.internetAvailable()) {
        final off = DateTime.now().difference(started).inSeconds;
        final clock = '${off ~/ 3600}:${(off % 3600 ~/ 60).toString().padLeft(2, '0')}:${(off % 60).toString().padLeft(2, '0')}';
        _addLog(tr('Free Packages: 📶 Internet ist zurück (war {0} weg) – mache weiter.', [clock]), tag: 'free');
        _showToast(tr('📶 Internet ist zurück – Free Packages machen weiter.'));
        break;
      }
      interval = math.min(60, (interval * 1.5).round());
    }
    if (mounted) {
      setState(() {
        _freeClaimPauseReason = '';
        _freeClaimPauseUntil = null;
        if (pkg.state == FreePkgState.waiting) pkg.detail = '';
      });
    }
  }

  Future<String> _freeClaimStep(PreviewFreePackage pkg) async {
    if (!await _ffWaitWhilePlaying()) return 'stop';
    if (pkg.state != FreePkgState.waiting) return 'next'; // filtered or claimed by hand meanwhile
    final outcome = await _claimFreePackage(pkg, fromAuto: true);
    if (!_freeRunning || _disposed) return 'stop';
    final pkgKey = pkg.key;

    if (outcome == 'offline') {
      if (!await FreePackagesService.internetAvailable()) {
        await _freeWaitForInternet(pkg);
        return _freeRunning && !_disposed ? 'next' : 'stop';
      }
      // The internet works – a one-off hiccup. Retry the same package twice, then give up on it.
      final blips = (_freeOfflineBlips[pkgKey] ?? 0) + 1;
      _freeOfflineBlips[pkgKey] = blips;
      if (blips <= 2) {
        await Future<void>.delayed(const Duration(seconds: 3));
        return 'next';
      }
      _freeOfflineBlips.remove(pkgKey);
      if (mounted) {
        setState(() {
          pkg.state = FreePkgState.skipped;
          pkg.detail = tr('Netzwerkfehler bei diesem Paket – „Abgelehnte erneut versuchen“ holt es zurück');
        });
      }
      return 'error';
    }
    _freeOfflineBlips.remove(pkgKey);

    if (outcome == 'auth_error') {
      final nowDt = DateTime.now();
      _freeRenewTimes.removeWhere((t) => nowDt.difference(t) > const Duration(minutes: 10));
      if (_freeRenewTimes.length >= 3) {
        if (mounted) {
          setState(() {
            _freeRunning = false;
            _freeClaimPauseReason = tr(
                '⛔ Notbremse: schon {0} Session-Erneuerungen in 10 Min. – Steam lehnt etwas anderes ab als den Login. Pipeline gestoppt.',
                [_freeRenewTimes.length]);
            _freeClaimPauseUntil = null;
          });
        }
        _showToast(tr('⛔ Notbremse gezogen – Free-Packages-Pipeline gestoppt, damit Steam nicht überrannt wird.'));
        return 'stop';
      }
      _freeRenewTimes.add(nowDt);
      final profileDir =
          '$_dataDir${Platform.pathSeparator}steam_login_profile';
      final dead = _userConfig.freeSteamLoginSecure;
      Future<bool> renew() async {
        final renewed = await SteamMiniBrowserLogin.refreshCookiesHeadless(
          profileDir: profileDir,
          oldSteamLoginSecure: dead,
        );
        if (!renewed.ok) return false;
        await ConfigStore.savePatch({
          'free_sessionid': renewed.sessionId,
          'free_steam_login_secure': renewed.steamLoginSecure,
        });
        final fresh = await ConfigStore.loadReadOnly();
        if (mounted) setState(() => _userConfig = fresh.config);
        return true;
      }

      if (await renew()) {
        _showToast(tr('🔄 Steam-Session automatisch im Hintergrund erneuert – mache weiter!'));
        pkg.state = FreePkgState.waiting;
        return 'next';
      }
      // v4.4.3: only Free Packages waits, and goes on by itself after the sign-in
      final paused = tr(
          '🔑 Die Steam-Anmeldung ist abgelaufen. Nur Free Packages macht Pause, Spielzeit und Achievements laufen weiter. Auf der Seite Free Packages auf „Steam-Login“ klicken, danach geht es von selbst weiter.');
      if (mounted) {
        setState(() {
          _freeLoginWait = true;
          _freeClaimPauseReason = paused;
          _freeClaimPauseUntil = null;
          pkg.state = FreePkgState.waiting;
        });
      }
      DebugLogger.instance.warn('free', 'Free Packages wait for a new Steam sign-in');
      _phoneLogin.needed();
      Problems.note(Problems.login);
      _showToast(paused);
      final back = await waitForLogin(
        dead: dead,
        running: () => _freeRunning && !_disposed,
        current: () => _userConfig.freeSteamLoginSecure,
        accept: () async => (await FreePackagesService.verifySession(
          sessionId: _userConfig.freeSessionId,
          steamLoginSecure: _userConfig.freeSteamLoginSecure,
        ))
            .$1,
        renew: renew,
        online: FreePackagesService.internetAvailable,
      );
      if (mounted) {
        setState(() {
          _freeLoginWait = false;
          _freeClaimPauseReason = '';
        });
      }
      if (!back) return 'stop';
      _showToast(tr('🔑 Die Steam-Anmeldung klappt wieder, Free Packages macht weiter.'));
      return 'next';
    }

    if (outcome == 'rate_limited') {
      final origKey = pkg.key;
      final probeItem = FreePackagesService.pickRandomDeepProbe(
        _freePackages,
        excludeKeys: {origKey},
        failCounts: _freeFailCounts,
      );
      ClaimOutcome? probeOutcome;
      if (probeItem != null) {
        probeOutcome = await FreePackagesService.claimPackage(probeItem, _userConfig);
        if (probeOutcome.status == 'offline') {
          probeOutcome = null; // no answer from Steam says nothing about the limit
        } else if (probeOutcome.status == 'ok') {
          _onRealtimeFreeClaimSuccess(probeItem, probeOutcome.detail);
        }
      }
      final decision = FreePackagesService.resolveRejectionWithProbe(
        original: pkg,
        probeItem: probeItem,
        probeOutcome: probeOutcome,
        failCounts: _freeFailCounts,
        maxItemRejections: _maxItemRejections,
      );
      if (decision.autoSkippedOriginal) {
        await FreePackagesService.recordHistory(
          dataDir: _userConfig.dataDirPath,
          pkg: pkg,
          claimed: false,
          reason: pkg.detail,
          category: 'rejected',
        );
        if (mounted) setState(() {});
        _showToast(tr('↷ {0} nach {1}× Ablehnung automatisch übersprungen.', [pkg.name, _maxItemRejections]));
        return 'next';
      }
      if (!decision.isRealCooldown) {
        if (mounted) setState(() {});
        return 'next';
      }
      if (mounted) setState(() {});
      if (_liveFreeWindowLimit > 0) {
        _freeActivations = ClaimWindow.fill(
            _freeActivations, _liveFreeWindowLimit, _liveFreeWindowMinutes.toDouble());
        unawaited(FreePackagesService.saveActivations(_userConfig.dataDirPath, _freeActivations));
      }
      final waitFor = _cooldownProbeEnabled
          ? Duration(seconds: _cooldownProbeSeconds)
          : RunControl.cooldown(_liveFreeCooldownMinutes);
      _showToast(_cooldownProbeEnabled
          ? tr('⏳ Steam-Limit erkannt – prüfe automatisch alle {0} s …', [_cooldownProbeSeconds])
          : tr('⏳ Steam-Limit erkannt – warte {0} Min. …', [_liveFreeCooldownMinutes]));
      await _freeClaimPause(
        tr('⏳ Auto-Claim pausiert: Steam-Limit für neue Gratis-Lizenzen erreicht (etwa 30 pro 90 Min., bei „{0}“)', [pkg.name]),
        waitFor,
      );
      pkg.state = FreePkgState.waiting;
    } else {
      await Future<void>.delayed(RunControl.requestDelay(_liveFreeRequestDelay));
    }
    return outcome;
  }

  void _onRealtimeFreeClaimSuccess(PreviewFreePackage pkg, String detail) {
    _freeActivations = ClaimWindow.prune([..._freeActivations, ClaimWindow.nowSeconds()]);
    unawaited(FreePackagesService.recordHistory(
      dataDir: _userConfig.dataDirPath,
      pkg: pkg,
      claimed: true,
      countActivation: true,
    ));
    _eta.recordFreeProgress(claimed: 1);
    if (!mounted) return;
    setState(() {
      pkg.state = FreePkgState.claimed;
      pkg.detail = '$detail • ⚡ Echtzeit-Sync';
      _freeClaimedSession++;
      if (pkg.appid > 0 && !_games.any((g) => g.appid == pkg.appid)) {
        _games.insert(
          0,
          PreviewGame(
            appid: pkg.appid,
            name: pkg.name,
            playtimeMinutes: 0,
            targetMinutes: _userConfig.targetMinutes,
            achUnlocked: 0,
            achTotal: pkg.achievements,
            state: GameRunState.queued,
            isFree: true,
            justAddedRealtime: true,
          ),
        );
      }
    });
    if (_playtimeRunning) {
      Timer(const Duration(milliseconds: 2500), () => unawaited(_pumpPlaytimeSlots()));
    }
    _showToast(tr('⚡ Echtzeit-Sync: {0} direkt an Spielzeit & Achievements gesendet!', [pkg.name]));
  }

  Future<void> _manualSkipFreePackage(PreviewFreePackage pkg) async {
    setState(() {
      pkg.state = FreePkgState.skipped;
      pkg.detail = 'Manuell übersprungen';
    });
    if (_usingRealSteam) {
      await FreePackagesService.recordHistory(
        dataDir: _userConfig.dataDirPath,
        pkg: pkg,
        claimed: false,
        reason: 'Manuell übersprungen',
        category: 'manual',
      );
    }
    _showToast(tr('↷ {0} manuell übersprungen.', [pkg.name]));
  }

  void _onSimTick() {
    _etaTick();
    _historyTick();
    if (!_playtimeRunning && !_achRunning && !_freeRunning) return;
    _tickCount++;
    setState(() {
      if (_playtimeRunning && _canRunNativeSteamworks && _ptStartedAt.isNotEmpty) {
        // Real workers: show the hours of running games live (start + time run),
        // so the sorted list moves them up as they gain time.
        final now = DateTime.now();
        for (final g in _games) {
          if (g.state != GameRunState.running) continue;
          final start = _ptStartMinutes[g.appid];
          final at = _ptStartedAt[g.appid];
          if (start == null || at == null) continue;
          g.playtimeMinutes = RunControl.creditedPlaytimeMinutes(
              g.playtimeMinutes, start, now.difference(at).inMilliseconds / 1000.0);
        }
      }
      if (_playtimeRunning && !_canRunNativeSteamworks) {
        final running = _games.where((g) => g.state == GameRunState.running).toList();
        if (running.isEmpty) {
          for (final g in _games.where((g) => g.state == GameRunState.queued).take(2)) {
            g.state = GameRunState.running;
          }
        }
        for (final g in _games.where((g) => g.state == GameRunState.running)) {
          g.playtimeMinutes += 6;
          if (g.playtimeMinutes >= g.targetMinutes) {
            g.playtimeMinutes = g.targetMinutes;
            g.state = GameRunState.done;
          }
        }
      }

      if (_achRunning && !_canRunNativeSteamworks) {
        final sorted = _sortedAchievementGames()
            .where((g) => g.achTotal > 0 && g.achUnlocked < g.achTotal && g.state != GameRunState.excluded)
            .toList();
        if (sorted.isNotEmpty) {
          final target = sorted.first;
          target.achUnlocked = math.min(target.achTotal, target.achUnlocked + 1);
          if (_tickCount % 2 == 0) {
            _showToast(tr('🏆 {0}: {1}/{2} freigeschaltet!', [target.name, target.achUnlocked, target.achTotal]));
          }
        }
      }

      if (_freeRunning && (!_usingRealSteam || !_userConfig.hasFreeSession) && _tickCount % 2 == 0) {
        final next = _filteredFreePackages(overrideStatusFilter: 'waiting')
            .where((p) => p.state == FreePkgState.waiting)
            .toList();
        if (next.isNotEmpty) {
          _claimFreePackage(next.first, fromAuto: true);
        } else {
          _freeRunning = false;
          _showToast(tr('🎁 Alle sichtbaren Free Packages verarbeitet!'));
        }
      }
    });
  }

  Future<void> _unlockSingleGameAch(PreviewGame g) async {
    _byHandAgain('achievements'); // a run cannot get here while its part is held
    _licenceRetry([g]);
    // A manual retry outside a run gets a fresh chance (and a fresh message).
    if (!_achRunning) _achFailedIds.remove(g.appid);
    if (_canRunNativeSteamworks) {
      final steamDir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
      final ok = await _workerMgr.startGame(
        appid: g.appid,
        dllPath: _steamDllPath!,
        seconds: 60,
        owner: 'achievements',
        achievementsOnly: true,
        steamPath: steamDir?.path ?? '',
        achievementsMax: _userConfig.achievementsMax,
        achievementsDelay: _userConfig.achievementsDelaySeconds,
        achievementsDelayMax: _userConfig.achievementsDelayMaxSeconds,
        achievementsNatural: _userConfig.achievementsNatural,
        pacing: UnlockPacing.isActive(_userConfig.paceOptions) ? UnlockPacing.encode(_userConfig.paceOptions) : '',
        pacingKey: UnlockPacing.isFriend(_userConfig.paceOptions) ? _userConfig.apiKey : '',
        onAchProgress: _onAchProgress,
        onAchDone: _onAchDone,
      );
      if (ok) {
        if (g.achHold.isNotEmpty) _byHand.add(g.appid); // the run itself never takes such a game
        _addLog(tr('🏆 Dart-FFI Achievements gestartet für {0} (App {1})', [g.name, g.appid]), tag: 'ach');
      }
      return;
    }
    setState(() {
      g.achUnlocked = math.min(g.achTotal > 0 ? g.achTotal : 10, g.achUnlocked + 3);
    });
    _showToast(tr('🏆 {0}: +3 Achievements (Demo)!', [g.name]));
  }

  Future<String> _claimFreePackage(PreviewFreePackage pkg, {bool fromAuto = false}) async {
    if (_usingRealSteam && _userConfig.hasFreeSession && pkg.state == FreePkgState.waiting) {
      final fine = fromAuto ? await _ffVerdictNow(pkg) : null;
      if (fine != null) {
        if (mounted) {
          setState(() {
            pkg.state = FreePkgState.skipped;
            pkg.detail = '⚑ $fine';
          });
        }
        _eta.recordFreeProgress(processed: 1);
        _addLog(tr('Free Packages: ⏭ {0} – {1}', [pkg.name, fine]), tag: 'free');
        return 'skipped';
      }
      if (pkg.isPlaytest) return _claimPlaytest(pkg, fromAuto: fromAuto);
      final filtered = await _freeCostFilter(pkg);
      if (filtered != null) {
        _freeCostHits.add(pkg.key);
        if (mounted) {
          setState(() {
            pkg.state = FreePkgState.skipped;
            pkg.detail = '⚑ ${tr(filtered)}';
          });
        }
        _eta.recordFreeProgress(processed: 1);
        _addLog(tr('Free Packages: ⏭ {0} – {1}', [pkg.name, tr(filtered)]), tag: 'free');
        return 'skipped';
      }
      var verdict = await _freePrecheckVerdict(pkg);
      if (verdict != null && FreePackagesService.skipCategory(verdict) == 'base_game') {
        final base = await _freeBaseOf(verdict);
        if (base != null) {
          final got = await _claimFreeBaseFirst(pkg, base);
          verdict = got == 'owned' ? null : _baseNotAddedReason(verdict, got);
        }
      }
      final skipWhy = verdict;
      if (skipWhy != null) {
        unawaited(FreePackagesService.recordHistory(
          dataDir: _userConfig.dataDirPath,
          pkg: pkg,
          claimed: false,
          reason: skipWhy,
        ));
        if (mounted) {
          setState(() {
            pkg.state = FreePkgState.skipped;
            pkg.detail = skipWhy;
          });
        }
        _eta.recordFreeProgress(processed: 1);
        _addLog(tr('Free Packages: ⏭ {0} – {1}', [pkg.name, skipWhy]), tag: 'free');
        return 'skipped';
      }
      setState(() {
        pkg.state = FreePkgState.claiming;
        pkg.detail = 'Sende AddFreeLicense …';
      });
      var outcome = await FreePackagesService.claimPackage(pkg, _userConfig);
      if ((outcome.status == 'rate_limited' || outcome.status == 'error') && outcome.detail.startsWith('HTTP 5')) {
        // Steam gave no reason. A DLC / soundtrack / mod without its base game is refused like
        // this, too – then it is skipped for good instead of being kept as a "cooldown".
        var why = await _freePostcheckVerdict(pkg);
        if (why != null) {
          final base = await _freeBaseOf(why);
          if (base != null) {
            final got = await _claimFreeBaseFirst(pkg, base);
            if (got == 'owned') {
              outcome = await FreePackagesService.claimPackage(pkg, _userConfig);
              why = null;
            } else {
              why = _baseNotAddedReason(why, got);
            }
          }
        }
        if (why != null) {
          outcome = ClaimOutcome('skipped', '$why (Steam: ${outcome.detail})', resolvedSubId: outcome.resolvedSubId);
        }
      }
      if (!mounted) return outcome.status;
      if (outcome.status == 'ok') {
        _onRealtimeFreeClaimSuccess(pkg, outcome.detail);
      } else if (outcome.status == 'owned') {
        unawaited(FreePackagesService.recordHistory(
          dataDir: _userConfig.dataDirPath,
          pkg: pkg,
          claimed: true,
        ));
        setState(() {
          pkg.state = FreePkgState.claimed;
          pkg.detail = outcome.detail;
        });
      } else if (outcome.status == 'rate_limited') {
        setState(() {
          pkg.state = FreePkgState.cooldown;
          pkg.detail = outcome.detail;
        });
      } else if (outcome.status == 'auth_error') {
        setState(() {
          pkg.state = FreePkgState.waiting;
          pkg.detail = outcome.detail;
        });
      } else if (outcome.status == 'offline') {
        // No internet: the package stays waiting and is retried, nothing is marked as failed.
        setState(() {
          pkg.state = FreePkgState.waiting;
          pkg.detail = tr('📡 Kein Internet – wird automatisch erneut versucht');
        });
      } else {
        if (outcome.status == 'skipped') {
          // Persist with Steam's reason so the package is not retried every run.
          unawaited(FreePackagesService.recordHistory(
            dataDir: _userConfig.dataDirPath,
            pkg: pkg,
            claimed: false,
            reason: outcome.detail,
            category: FreePackagesService.skipCategory(outcome.detail),
          ));
        }
        setState(() {
          pkg.state = FreePkgState.skipped;
          pkg.detail = outcome.detail;
        });
        _eta.recordFreeProgress(processed: 1);
      }
      return outcome.status;
    }

    _onRealtimeFreeClaimSuccess(pkg, 'SubID ${pkg.subid} hinzugefügt');
    return 'ok';
  }

  List<PreviewGame> _filteredGames([List<PreviewGame>? of]) {
    final q = _search.trim().toLowerCase();
    return (of ?? _games).where((g) {
      if (q.isNotEmpty && !g.name.toLowerCase().contains(q) && !g.appid.toString().contains(q)) {
        return false;
      }
      return switch (_statusFilter) {
        StatusFilter.all => true,
        StatusFilter.running => g.state == GameRunState.running,
        StatusFilter.open => g.isOpen,
        StatusFilter.done => g.state == GameRunState.done,
      };
    }).toList();
  }

  List<PreviewGame> _sortedAchievementGames([List<PreviewGame>? of]) {
    final list = List<PreviewGame>.from(_filteredGames(of));
    // Rank groups 1:1 with start queue: open (0) -> checked protected (1) -> 100% done (2) -> no ach (3)
    int bucket(PreviewGame g) {
      if (g.achTotal == 0) return 3;
      if (g.achTotal > 0 && g.achUnlocked >= g.achTotal) return 2;
      if (g.achCheckedProtected) return 1;
      return 0;
    }

    int hashId(int id) => ((id * 2654435761) ^ _achRandomSeed) & 0x7FFFFFFF;

    list.sort((a, b) {
      final ba = bucket(a);
      final bb = bucket(b);
      if (ba != bb) return ba.compareTo(bb);
      switch (_achOrder) {
        case 'most_achievements':
          final c = b.achTotal.compareTo(a.achTotal);
          return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'least_achievements':
          final ta = a.achTotal < 0 ? 1 << 20 : a.achTotal;
          final tb = b.achTotal < 0 ? 1 << 20 : b.achTotal;
          final c = ta.compareTo(tb);
          return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'most_open':
          final oa = a.achTotal > 0 ? (a.achTotal - a.achUnlocked) : -1;
          final ob = b.achTotal > 0 ? (b.achTotal - b.achUnlocked) : -1;
          final c = ob.compareTo(oa);
          return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'name_asc':
          return a.name.toLowerCase().compareTo(b.name.toLowerCase());
        case 'name_desc':
          return b.name.toLowerCase().compareTo(a.name.toLowerCase());
        case 'random':
          return hashId(a.appid).compareTo(hashId(b.appid));
        default: // 'progress'
          final c = b.achProgress.compareTo(a.achProgress);
          return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
      }
    });
    return list;
  }

  /// Fills in real achievement counts for every Free Package that still shows
  /// "unknown" (-1). Runs once at a time in the background, picks up rows that a
  /// running Store scan adds meanwhile, persists results to `free_cache.json`
  /// and never re-queries an AppID twice in the same run.
  Future<void> _ensureFreeAchEnrichment() async {
    if (_enrichingFreeAch || !_usingRealSteam || _disposed) return;
    final attempted = <int>{};
    var enrichedTotal = 0;
    setState(() {
      _enrichingFreeAch = true;
      _freeAchEnrichedCount = 0;
      _freeAchToEnrich = 0;
    });
    try {
      while (mounted && !_disposed && _usingRealSteam) {
        final missing = <int>[];
        for (final pkg in _filteredFreePackages(overrideStatusFilter: 'all')) {
          if (pkg.appid > 0 && pkg.achievements < 0 && !attempted.contains(pkg.appid)) {
            missing.add(pkg.appid);
          }
        }
        for (final pkg in _freePackages) {
          if (pkg.appid > 0 && pkg.achievements < 0 && !attempted.contains(pkg.appid) &&
              !missing.contains(pkg.appid)) {
            missing.add(pkg.appid);
          }
        }
        if (missing.isEmpty) break;
        final chunk = missing.take(300).toList();
        attempted.addAll(chunk);
        if (mounted) {
          setState(() => _freeAchToEnrich = _freeAchEnrichedCount + missing.length);
        }
        final found = <int, int>{};
        await FreePackagesService.fetchAchievementCounts(
          appIds: chunk,
          apiKey: _userConfig.apiKey,
          steamId: _userConfig.steamId,
          isCancelled: () => _disposed || !_usingRealSteam,
          onBatchCounts: (batchMap) {
            found.addAll(batchMap);
            if (!mounted) return;
            setState(() {
              for (final pkg in _freePackages) {
                final c = batchMap[pkg.appid];
                if (c == null) continue;
                pkg.achievements = c;
                if (pkg.state == FreePkgState.waiting) {
                  pkg.detail = c > 0 ? '$c Achievements • Steam Store' : 'Ohne Achievements • Steam Store';
                }
              }
              _freeAchEnrichedCount += batchMap.length;
            });
          },
        );
        // Rows that stayed unknown (network error / rate limit) are counted as
        // processed so the progress counter still reaches its end.
        if (mounted) {
          setState(() => _freeAchEnrichedCount += chunk.length - chunk.where(found.containsKey).length);
        }
        if (found.isNotEmpty) {
          enrichedTotal += found.length;
          await FreePackagesService.saveAchievementCountsToCache(_userConfig.dataDirPath, found);
        }
      }
    } finally {
      if (mounted) {
        setState(() => _enrichingFreeAch = false);
        if (enrichedTotal > 0) {
          _addLog(tr('🏆 Free Packages: Achievement-Zahlen für {0} Pakete ergänzt.', [enrichedTotal]));
        }
      }
    }
  }

  List<PreviewFreePackage> _filteredFreePackages({String? overrideStatusFilter}) {
    final rows = FreePackagesService.filterAndSort(
      _freePackages,
      options: _currentFreeScanOptions(),
      statusFilter: overrideStatusFilter ?? _freeStatusFilter,
      searchQuery: _search,
      randomSeed: _freeRandomSeed,
    );
    return findsFirst(rows, _live.front());
  }

  void _clearRowSelection() {
    if (_selectedAppId != null || _selectedAchAppId != null || _selectedFreeKey != null) {
      setState(() {
        _selectedAppId = null;
        _selectedAchAppId = null;
        _selectedFreeKey = null;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.palette;
    return Scaffold(
      body: AnimatedContainer(
        duration: const Duration(milliseconds: 300),
        curve: Curves.easeOutCubic,
        decoration: BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: [p.bg, p.bgGradientEnd],
          ),
        ),
        child: Stack(
          children: [
            Row(
              children: [
                Listener(
                  behavior: HitTestBehavior.translucent,
                  onPointerDown: (_) => _clearRowSelection(),
                  child: _buildSidebar(p),
                ),
                Expanded(
                  child: Column(
                    children: [
                      Listener(
                        behavior: HitTestBehavior.translucent,
                        onPointerDown: (_) => _clearRowSelection(),
                        child: _buildTopBar(p),
                      ),
                      StopBar(palette: p, state: _stopState, onResume: _stopResume),
                      UpdateNoticeBar(palette: p, notice: _updateNotice),
                      Expanded(
                        child: AnimatedSwitcher(
                          duration: const Duration(milliseconds: 180),
                          child: KeyedSubtree(
                            key: ValueKey(_tab.name),
                            child: switch (_tab) {
                              NavTab.playtime => _buildPlaytimeView(p),
                              NavTab.achievements => _buildAchievementsView(p),
                              NavTab.freePackages => _buildFreePackagesView(p),
                              NavTab.stats => _buildStatsView(p),
                              NavTab.saves => _buildSavesView(p),
                              NavTab.storeSearch => _buildStoreSearchView(p),
                              NavTab.inventory => _buildInventoryView(p),
                              NavTab.logs => _buildLogView(p),
                              NavTab.settings => _buildSettingsView(p),
                            },
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            if (_toastText != null)
              Positioned(
                right: 20,
                bottom: 20,
                child: _buildToast(p, _toastText!),
              ),
          ],
        ),
      ),
    );
  }

  Color _poolColor(AppPalette p, int slots) => slots > 32 ? p.danger : (slots == 32 ? p.warning : p.success);

  Widget _buildSidebar(AppPalette p) {
    final shared = SlotShare.isOn(_shareOpts);
    final totalSlots = shared ? _ptSlotsMax : _playtimeSlots + _achSlots;
    final poolColor = shared ? p.accent : _poolColor(p, totalSlots);

    return AnimatedContainer(
      duration: const Duration(milliseconds: 260),
      width: 224,
      decoration: BoxDecoration(
        color: p.surface.withValues(alpha: 0.94),
        border: Border(right: BorderSide(color: p.cardBorder, width: 1)),
      ),
      padding: EdgeInsets.fromLTRB(12, _osdSafeMode ? _osdSidebarTopPad : 14, 12, 12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              AnimatedBuilder(
                animation: _ambientCtrl,
                builder: (_, child) {
                  final pulse = _ambientEnabled ? (0.65 + 0.35 * _ambientCtrl.value) : 0.7;
                  return Container(
                    width: 34,
                    height: 34,
                    decoration: BoxDecoration(
                      gradient: LinearGradient(colors: [p.accent, p.accentSecondary]),
                      borderRadius: BorderRadius.circular(10),
                      boxShadow: p.glowStrength > 0
                          ? [
                              BoxShadow(
                                color: p.accent.withValues(alpha: p.glowStrength * pulse),
                                blurRadius: 10 + 6 * _ambientCtrl.value,
                              )
                            ]
                          : null,
                    ),
                    child: child,
                  );
                },
                child: Icon(Icons.videogame_asset_rounded, color: p.bg, size: 19),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Steam Idle',
                      style: TextStyle(color: p.text, fontWeight: FontWeight.w800, fontSize: 15),
                    ),
                    Row(
                      children: [
                        AnimatedBuilder(
                          animation: _ambientCtrl,
                          builder: (_, _) => Container(
                            width: 6,
                            height: 6,
                            margin: const EdgeInsets.only(right: 5),
                            decoration: BoxDecoration(
                              shape: BoxShape.circle,
                              color: p.success.withValues(
                                alpha: _ambientEnabled ? (0.45 + 0.55 * _ambientCtrl.value) : 0.9,
                              ),
                            ),
                          ),
                        ),
                        Flexible(
                          child: Text(
                            'v$kAppVersion · ${AppUpdater.edition}',
                            overflow: TextOverflow.ellipsis,
                            style: TextStyle(color: p.accent, fontSize: 11, fontWeight: FontWeight.w600),
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            ],
          ),
          if (_updateInfo != null && (_updateZipPath != null || _updateDownloading)) ...[
            const SizedBox(height: 12),
            SizedBox(
              width: double.infinity,
              child: ElevatedButton.icon(
                key: const ValueKey('update_ready_button'),
                style: ElevatedButton.styleFrom(
                  backgroundColor: p.accent,
                  foregroundColor: p.bg,
                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 10),
                ),
                onPressed: _updateZipPath == null ? null : () => _showUpdateDialog(_updateInfo!),
                icon: const Icon(Icons.system_update_alt_rounded, size: 16),
                label: Text(
                  _updateZipPath == null
                      ? tr('⬇ Update lädt … {0} %', [_updatePercent < 0 ? 0 : _updatePercent])
                      : tr('⟳ v{0} – Jetzt aktualisieren', [_updateInfo!.version]),
                  overflow: TextOverflow.ellipsis,
                  style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 12),
                ),
              ),
            ),
          ],
          const SizedBox(height: 18),
          // A low window scrolls the pages; the buttons below always stay in sight.
          Expanded(
            child: SingleChildScrollView(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                _navItem(p, NavTab.playtime, Icons.timer_rounded, tr('Spielzeit'), _listed.length, _playtimeRunning || (_takeover['playtime'] ?? 0) > 0),
                _navItem(
                  p,
                  NavTab.achievements,
                  Icons.emoji_events_rounded,
                  tr('Achievements'),
                  _listed.where((g) => g.hasOpenAchievements).length,
                  _achRunning,
                ),
                _navItem(
                  p,
                  NavTab.freePackages,
                  Icons.card_giftcard_rounded,
                  tr('Free Packages'),
                  _freePackages.where((x) => x.state == FreePkgState.waiting).length,
                  _freeRunning,
                ),
                _navItem(p, NavTab.stats, Icons.insights_rounded, tr('Statistik'), null, false),
                _navItem(p, NavTab.saves, Icons.save_rounded, tr('Spielstände'), null, false),
                _navItem(p, NavTab.storeSearch, Icons.travel_explore_rounded,
                    ssT('ss_tab').replaceFirst(RegExp(r'^\S+\s+'), ''), null, _ssBusy),
                _navItem(p, NavTab.inventory, Icons.inventory_2_rounded, marketT('mk_tab_items'), null,
                    _marketDesk?.busy.isNotEmpty ?? false),
                const SizedBox(height: 6),
                Divider(color: p.cardBorder),
                const SizedBox(height: 6),
                _navItem(p, NavTab.logs, Icons.terminal_rounded, 'Live-Log', _logs.length, false),
                _navItem(p, NavTab.settings, Icons.palette_rounded, tr('Themes & Settings'), null, false),
                ],
              ),
            ),
          ),
          // Compact 32-Slot Steam Pool
          Container(
            padding: const EdgeInsets.all(11),
            decoration: BoxDecoration(
              color: p.card,
              borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
              border: Border.all(color: poolColor.withValues(alpha: 0.5)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Icon(Icons.memory_rounded, size: 14, color: poolColor),
                    const SizedBox(width: 5),
                    Expanded(
                      child: Text(
                        '32-Slot-Pool',
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: TextStyle(color: p.text, fontSize: 11.5, fontWeight: FontWeight.w700),
                      ),
                    ),
                    const SizedBox(width: 4),
                    Text(
                      '$totalSlots/32',
                      style: TextStyle(color: poolColor, fontSize: 11.5, fontWeight: FontWeight.w800),
                    ),
                  ],
                ),
                const SizedBox(height: 6),
                ClipRRect(
                  borderRadius: BorderRadius.circular(5),
                  child: LinearProgressIndicator(
                    value: (totalSlots / 32).clamp(0.0, 1.0),
                    minHeight: 5,
                    backgroundColor: p.bg,
                    color: poolColor,
                  ),
                ),
                const SizedBox(height: 5),
                Text(
                  shared
                      ? shareT('share_note', {'total': totalSlots, 'ach': math.min(_achSlots, totalSlots)})
                      : totalSlots > 32
                      ? tr('⛔ Über 32er-Steam-Limit!')
                      : (totalSlots == 32
                          ? tr('⚠ Voll: Echte Spiele ohne Zeit!')
                          : tr('{0} Idle + {1} Ach ({2} frei)', [_playtimeSlots, _achSlots, 32 - totalSlots])),
                  style: TextStyle(
                    color: !shared && totalSlots >= 32 ? poolColor : p.muted,
                    fontSize: 10.5,
                    fontWeight: !shared && totalSlots >= 32 ? FontWeight.w700 : FontWeight.w400,
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 8),
          StopButtons(
            palette: p,
            shown: _stopOpts['stop_all_buttons'],
            onStop: _stopQuitting ? null : () => unawaited(stopEverything()),
            onQuit: _stopQuitting ? null : () => unawaited(stopEverythingAndQuit()),
          ),
          SizedBox(
            width: double.infinity,
            child: OutlinedButton.icon(
              onPressed: _loadingSteam ? null : _toggleSteamLibrary,
              style: OutlinedButton.styleFrom(
                foregroundColor: p.accent,
                side: BorderSide(color: p.cardBorder),
                padding: const EdgeInsets.symmetric(vertical: 9, horizontal: 8),
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(p.cardRadius * 0.65),
                ),
              ),
              icon: Icon(
                _usingRealSteam ? Icons.restart_alt_rounded : Icons.folder_open_rounded,
                size: 15,
              ),
              label: Text(
                _loadingSteam
                    ? tr('Lade Bibliothek…')
                    : (_usingRealSteam ? tr('Demo-Daten') : tr('Echte Bibliothek')),
                style: const TextStyle(fontSize: 11.5, fontWeight: FontWeight.w600),
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _navItem(
    AppPalette p,
    NavTab tab,
    IconData icon,
    String label,
    int? count,
    bool activeRun,
  ) {
    final selected = _tab == tab;
    return Padding(
      padding: const EdgeInsets.only(bottom: 4),
      child: Material(
        color: Colors.transparent,
        child: InkWell(
          borderRadius: BorderRadius.circular(p.cardRadius * 0.65),
          onTap: () {
            setState(() => _tab = tab);
            if (tab == NavTab.stats) {
              _loadStatsCache();
              unawaited(_findExtrasSid());
            }
            if (tab == NavTab.saves && _svtOpts.autoscan) unawaited(_svtScan());
            if (tab == NavTab.storeSearch) _ssOnShown();
          },
          child: AnimatedContainer(
            duration: const Duration(milliseconds: 180),
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 9),
            decoration: BoxDecoration(
              color: selected ? p.accent.withValues(alpha: 0.16) : Colors.transparent,
              borderRadius: BorderRadius.circular(p.cardRadius * 0.65),
              border: Border.all(
                color: selected ? p.accent.withValues(alpha: 0.5) : Colors.transparent,
              ),
            ),
            child: Row(
              children: [
                Icon(icon, size: 17, color: selected ? p.accent : p.muted),
                const SizedBox(width: 9),
                Expanded(
                  child: Text(
                    label,
                    style: TextStyle(
                      color: selected ? p.text : p.muted,
                      fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
                      fontSize: 13,
                    ),
                  ),
                ),
                if (activeRun)
                  Container(
                    width: 7,
                    height: 7,
                    margin: const EdgeInsets.only(right: 6),
                    decoration: BoxDecoration(
                      color: p.success,
                      shape: BoxShape.circle,
                      boxShadow: [BoxShadow(color: p.success, blurRadius: 6)],
                    ),
                  ),
                if (count != null)
                  Text(
                    '$count',
                    style: TextStyle(
                      color: selected ? p.accent : p.muted,
                      fontSize: 11,
                      fontWeight: FontWeight.w700,
                    ),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _buildTopBar(AppPalette p) {
    return AnimatedContainer(
      duration: const Duration(milliseconds: 220),
      padding: EdgeInsets.fromLTRB(16, _osdSafeMode ? _osdMainTopPad : 10, 16, 10),
      decoration: BoxDecoration(
        color: p.surface.withValues(alpha: 0.62),
        border: Border(bottom: BorderSide(color: p.cardBorder, width: 1)),
      ),
      child: Row(
        children: [
          SizedBox(
            width: 220,
            height: 34,
            child: TextField(
              onChanged: (v) => setState(() => _search = v),
              style: TextStyle(color: p.text, fontSize: 12.5),
              decoration: InputDecoration(
                hintText: tr('Suchen (Name oder AppID)…'),
                hintStyle: TextStyle(color: p.muted, fontSize: 12.5),
                prefixIcon: Icon(Icons.search_rounded, size: 16, color: p.muted),
                contentPadding: const EdgeInsets.symmetric(horizontal: 10),
              ),
            ),
          ),
          const SizedBox(width: 8),
          Flexible(
            child: Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
              decoration: BoxDecoration(
                color: p.card,
                borderRadius: BorderRadius.circular(10),
                border: Border.all(color: p.cardBorder),
              ),
              child: Row(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Icon(
                    _usingRealSteam ? Icons.cloud_done_rounded : Icons.science_rounded,
                    size: 13,
                    color: _usingRealSteam ? p.success : p.accent,
                  ),
                  const SizedBox(width: 6),
                  Flexible(
                    child: Text(
                      _keptGames != null ? '${cacheNameOf('library_cache')} · ${keptAge(_keptAt)}' : trDyn(_librarySourceLabel),
                      key: const ValueKey('library_source'),
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: TextStyle(color: p.muted, fontSize: 11.5, fontWeight: FontWeight.w600),
                    ),
                  ),
                ],
              ),
            ),
          ),
          const SizedBox(width: 10),
          Tooltip(
            message: tr('Bilder-Cache erneuern (hängende Cover neu laden)'),
            child: InkWell(
              borderRadius: BorderRadius.circular(10),
              onTap: () => unawaited(_refreshStuckCovers()),
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 6),
                decoration: BoxDecoration(
                  color: p.card,
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: p.cardBorder),
                ),
                child: Icon(Icons.refresh_rounded, size: 15, color: p.accent),
              ),
            ),
          ),
          const SizedBox(width: 6),
          Tooltip(
            message: tr('MSI Afterburner / OSD-Safe-Zone (schiebt UI unter das Overlay)'),
            child: InkWell(
              borderRadius: BorderRadius.circular(10),
              onTap: () => setState(() => _osdSafeMode = !_osdSafeMode),
              child: AnimatedContainer(
                duration: const Duration(milliseconds: 180),
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                decoration: BoxDecoration(
                  color: _osdSafeMode ? p.warning.withValues(alpha: 0.22) : p.card,
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: _osdSafeMode ? p.warning : p.cardBorder),
                ),
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Icon(
                      Icons.monitor_heart_rounded,
                      size: 14,
                      color: _osdSafeMode ? p.warning : p.muted,
                    ),
                    const SizedBox(width: 5),
                    Text(
                      'OSD-Safe',
                      style: TextStyle(
                        color: _osdSafeMode ? p.warning : p.muted,
                        fontSize: 11.5,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
          const SizedBox(width: 8),
          // Live 3-Theme Switcher
          Container(
            padding: const EdgeInsets.all(3),
            decoration: BoxDecoration(
              color: p.bg.withValues(alpha: 0.7),
              borderRadius: BorderRadius.circular(12),
              border: Border.all(color: p.cardBorder),
            ),
            child: Row(
              mainAxisSize: MainAxisSize.min,
              children: AppStylePreset.values.map((preset) {
                final active = preset == widget.preset;
                return Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 1.5),
                  child: InkWell(
                    borderRadius: BorderRadius.circular(9),
                    onTap: () {
                      widget.onPresetChanged(preset);
                      _saveUiPref({'ui_theme': preset.name});
                    },
                    child: AnimatedContainer(
                      duration: const Duration(milliseconds: 200),
                      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
                      decoration: BoxDecoration(
                        color: active ? p.accent : Colors.transparent,
                        borderRadius: BorderRadius.circular(9),
                      ),
                      child: Row(
                        children: [
                          Icon(preset.icon, size: 14, color: active ? p.bg : p.muted),
                          const SizedBox(width: 5),
                          Text(
                            preset.label,
                            style: TextStyle(
                              color: active ? p.bg : p.muted,
                              fontWeight: active ? FontWeight.w800 : FontWeight.w600,
                              fontSize: 11.5,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                );
              }).toList(),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildPlaytimeView(AppPalette p) {
    final games = RunControl.sortPlaytimeView(_filteredGames(_listed), _runConfig, _ptOrder, seed: _ptRandomSeed);
    final running = _listed.where((g) => g.state == GameRunState.running).length;
    final open = _listed.where((g) => g.isOpen).length;
    final done = _listed.where((g) => g.state == GameRunState.done).length;
    final avgProgress = _listed.isEmpty
        ? 0.0
        : _listed.map((g) => g.playtimeProgress).reduce((a, b) => a + b) / _listed.length;

    final playtimeEta = _eta.estimatePlaytime(_listed, _runConfig, _ptSlotsMax,
        running: _playtimeRunning, inflow: _freeInflow());
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Listener(
            behavior: HitTestBehavior.translucent,
            onPointerDown: (_) => _clearRowSelection(),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // Slim responsive KPI + action bar (never overflows at any window width!)
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  crossAxisAlignment: WrapCrossAlignment.center,
                  children: [
                    _miniKpi(p, tr('Fortschritt'), '${(avgProgress * 100).round()} %', '$done/${_listed.length}', p.accent),
                    _miniKpi(
                      p,
                      tr('Laufend'),
                      '${_takeover['playtime'] ?? running}',
                      (_takeover['playtime'] ?? 0) > 0
                          ? tr('wird übernommen')
                          : (_playtimeStandby ? tr('⏸ Standby') : (_playtimeRunning ? tr('Live') : tr('Bereit'))),
                      _playtimeStandby ? p.warning : p.success,
                    ),
                    _miniKpi(p, tr('Offen'), '$open', tr('Queue'), p.warning),
                    _etaTip(playtimeEta, _miniKpi(p, 'ETA', playtimeEta.label, playtimeEta.subLabel, p.accentSecondary)),
                    _totalEtaKpi(p),
                    Tooltip(
                      message: tr('Sammelkarten farmen: Spiele mit übrigen Karten-Drops laufen lassen'),
                      child: TextButton.icon(
                        key: const ValueKey('cards_open'),
                        onPressed: () => unawaited(_openCardFarming()),
                        icon: Icon(Icons.style_outlined, size: 16, color: _cardFarmer != null ? p.success : p.muted),
                        label: Text(_cardFarmer != null ? tr('Sammelkarten (läuft)') : tr('Sammelkarten'),
                            style: TextStyle(color: _cardFarmer != null ? p.success : p.muted, fontSize: 12)),
                      ),
                    ),
                    TextButton.icon(
                      key: const ValueKey('market_open'),
                      onPressed: () => unawaited(_openMarket()),
                      icon: Icon(Icons.storefront_outlined, size: 16, color: p.muted),
                      label: Text(marketT('mk_open'), style: TextStyle(color: p.muted, fontSize: 12)),
                    ),
                    _playlistBox(p),
                    _ptSortDropdown(p),
                    if (_ptOrder == 'random')
                      Tooltip(
                        message: tr('Zufällige Reihenfolge neu mischen'),
                        child: IconButton(
                          onPressed: () => setState(() => _ptRandomSeed = math.Random().nextInt(1 << 30)),
                          icon: Icon(Icons.shuffle_rounded, size: 18, color: p.accent),
                        ),
                      ),
                    _densitySwitcher(p),
                    Tooltip(
                      message: tr('Zeigt alle offenen Spiele mit Laufzeit und geschätzter Gesamtdauer'),
                      child: OutlinedButton.icon(
                        onPressed: () => _openQueueListDialog(p, achievements: false),
                        style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
                        icon: const Icon(Icons.list_alt_rounded, size: 15),
                        label: Text(tr('Liste anzeigen'), style: TextStyle(fontSize: 12)),
                      ),
                    ),
                    if ((_takeover['playtime'] ?? 0) > 0)
                      _takeoverButton(p, 'playtime')
                    else
                    _actionButton(
                      p: p,
                      label: _playtimeRunning ? tr('Stoppen') : tr('Starten'),
                      icon: _playtimeRunning ? Icons.stop_rounded : Icons.play_arrow_rounded,
                      color: _playtimeRunning ? p.danger : p.accent,
                      onTap: () => unawaited(_togglePlaytimeBatch()),
                    ),
                  ],
                ),
                const SizedBox(height: 10),
                // Status filter strip
                Row(
                  children: [
                    _statusPill(p, StatusFilter.all, tr('Alle ({0})', [_listed.length])),
                    const SizedBox(width: 6),
                    _statusPill(p, StatusFilter.running, '${tr('Laufend')} ($running)'),
                    const SizedBox(width: 6),
                    _statusPill(p, StatusFilter.open, tr('Offen ({0})', [open])),
                    const SizedBox(width: 6),
                    _statusPill(p, StatusFilter.done, tr('Fertig ({0})', [done])),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        tr('Klick = markieren • Doppelklick = Steam Store • {0} angezeigt', [games.length]),
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        textAlign: TextAlign.right,
                        style: TextStyle(color: p.muted, fontSize: 11),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),
          const SizedBox(height: 8),
          Expanded(
            child: switch (_density) {
              ViewDensity.compactTable => _buildCompactGameTable(p, games),
              ViewDensity.mediumCards => _buildMediumCardGrid(p, games),
              ViewDensity.largeCovers => _buildLargeCoverGrid(p, games),
            },
          ),
        ],
      ),
    );
  }

  Widget _buildCompactGameTable(AppPalette p, List<PreviewGame> games) {
    final showBeat = _userConfig.beatOptions['beat_column'] == true && BeatTimes.anyShown;
    final cf = _cfQueries('pt');
    if (!showBeat) cf.remove('beat'); // no hidden filter
    final showOwner = Family.showsOwner(_familyOpts);
    if (!showOwner) cf.remove('owner');
    if (filtersActive(cf)) {
      games = games
          .where((g) => rowMatches(cf, {
                'name': g.name,
                'appid': '${g.appid}',
                'time': _ptTimeText(g),
                'beat': BeatTimes.text(BeatTimes.shown(g.appid)),
                'owner': Family.ownerText(g.appid),
                'ach': g.achLabel,
                'status': _ptStatusText(g),
              }))
          .toList();
    }
    return Container(
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
        border: Border.all(color: p.cardBorder),
      ),
      clipBehavior: Clip.antiAlias,
      child: Column(
        children: [
          // Sticky dense table header
          Container(
            height: 30,
            padding: const EdgeInsets.symmetric(horizontal: 12),
            decoration: BoxDecoration(
              color: p.surface,
              border: Border(bottom: BorderSide(color: p.cardBorder)),
            ),
            child: Row(
              children: [
                SizedBox(width: 34, child: Text('#', style: _thStyle(p))),
                const SizedBox(width: 62),
                Expanded(flex: 4, child: Text(tr('Spiel'), style: _thStyle(p))),
                SizedBox(width: 78, child: Text('AppID', style: _thStyle(p))),
                Expanded(flex: 3, child: Text(tr('Spielzeit / Ziel'), style: _thStyle(p))),
                if (showBeat)
                  SizedBox(
                    width: 108,
                    child: Text(beatT('col_beat'), maxLines: 1, overflow: TextOverflow.ellipsis, style: _thStyle(p)),
                  ),
                if (showOwner)
                  SizedBox(
                    width: 108,
                    child: Text(famT('col_owner'), maxLines: 1, overflow: TextOverflow.ellipsis, style: _thStyle(p)),
                  ),
                SizedBox(width: 108, child: Text(tr('Achievements'), style: _thStyle(p))),
                SizedBox(width: 108, child: Text(tr('Status'), style: _thStyle(p))),
                SizedBox(width: 84, child: Align(alignment: Alignment.centerRight, child: Text(tr('Aktion'), style: _thStyle(p)))),
              ],
            ),
          ),
          _cfBar(p, 'pt', [
            const SizedBox(width: 34),
            const SizedBox(width: 62),
            Expanded(flex: 4, child: _cfField(p, 'pt', 'name')),
            SizedBox(width: 78, child: _cfField(p, 'pt', 'appid')),
            Expanded(flex: 3, child: _cfField(p, 'pt', 'time')),
            if (showBeat) SizedBox(width: 108, child: _cfField(p, 'pt', 'beat')),
            if (showOwner) SizedBox(width: 108, child: _cfField(p, 'pt', 'owner')),
            SizedBox(width: 108, child: _cfField(p, 'pt', 'ach')),
            SizedBox(width: 108, child: _cfField(p, 'pt', 'status')),
            _cfClearButton(p, 'pt', 84),
          ]),
          Expanded(
            child: Scrollbar(
              controller: _playtimeScrollCtrl,
              thumbVisibility: true,
              child: ListView.builder(
                controller: _playtimeScrollCtrl,
                itemCount: games.length,
                itemExtent: 38,
                itemBuilder: (ctx, i) {
                  final g = games[i];
                  final selected = _selectedAppId == g.appid;
                  final isRunning = g.state == GameRunState.running;
                  final rowBg = selected
                      ? p.accent.withValues(alpha: 0.22)
                      : (i.isEven ? Colors.transparent : p.bg.withValues(alpha: 0.22));
                  final statusColor = switch (g.state) {
                    GameRunState.running => p.success,
                    GameRunState.done => p.accent,
                    GameRunState.excluded => p.danger,
                    GameRunState.queued => p.muted,
                  };
                  final statusText = switch (g.state) {
                    GameRunState.running => tr('▶ Läuft'),
                    GameRunState.done => tr('✔ Fertig'),
                    GameRunState.excluded => tr('⊘ Ausgeschl.'),
                    GameRunState.queued => g.ptHold.isEmpty ? tr('⏳ Wartet') : Family.holdTag(g.ptHold),
                  };
                  final held = g.state == GameRunState.queued && g.ptHold.isNotEmpty;

                  return GestureDetector(
                    behavior: HitTestBehavior.opaque,
                    onTapDown: (_) => setState(() => _selectedAppId = g.appid),
                    onDoubleTap: () => _openSteamStore(g.appid),
                    onSecondaryTapDown: (d) {
                      setState(() => _selectedAppId = g.appid);
                      unawaited(_showGameContextMenu(d.globalPosition, g, achievements: false));
                    },
                    child: Container(
                      decoration: BoxDecoration(
                        color: rowBg,
                        border: selected
                            ? Border(left: BorderSide(color: p.accent, width: 3))
                            : null,
                      ),
                      padding: EdgeInsets.fromLTRB(selected ? 9 : 12, 0, 12, 0),
                      child: Row(
                        children: [
                          SizedBox(
                            width: 34,
                            child: Text(
                              '${i + 1}',
                              style: TextStyle(color: p.muted, fontSize: 11.5),
                            ),
                          ),
                          SteamCoverImage(
                            appid: g.appid,
                            width: 52,
                            height: 24,
                            placeholderColor: p.surface,
                            iconColor: p.muted,
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            flex: 4,
                            child: Row(
                              children: [
                                Flexible(
                                  child: Text(
                                    g.name,
                                    maxLines: 1,
                                    overflow: TextOverflow.ellipsis,
                                    style: TextStyle(
                                      color: p.text,
                                      fontSize: 12.5,
                                      fontWeight: (isRunning || selected) ? FontWeight.w700 : FontWeight.w500,
                                    ),
                                  ),
                                ),
                                if (g.justAddedRealtime) ...[
                                  const SizedBox(width: 6),
                                  _tinyTag(p, tr('⚡ Live'), p.accentSecondary),
                                ],
                              ],
                            ),
                          ),
                          SizedBox(
                            width: 78,
                            child: Text(
                              '${g.appid}',
                              style: TextStyle(
                                color: selected ? p.text : p.muted,
                                fontSize: 11,
                                fontFamily: 'Consolas',
                              ),
                            ),
                          ),
                          Expanded(
                            flex: 3,
                            child: Row(
                              children: [
                                Expanded(
                                  child: ClipRRect(
                                    borderRadius: BorderRadius.circular(4),
                                    child: LinearProgressIndicator(
                                      value: g.playtimeProgress,
                                      minHeight: 5,
                                      backgroundColor: p.bg,
                                      color: isRunning ? p.success : p.accent,
                                    ),
                                  ),
                                ),
                                const SizedBox(width: 8),
                                SizedBox(
                                  width: 76,
                                  child: Text(
                                    '${(g.playtimeMinutes / 60).toStringAsFixed(1)}h / ${(g.targetMinutes / 60).toStringAsFixed(0)}h',
                                    style: TextStyle(color: p.muted, fontSize: 11),
                                  ),
                                ),
                              ],
                            ),
                          ),
                          if (showBeat)
                            SizedBox(
                              width: 108,
                              child: Tooltip(
                                message: BeatTimes.tip(g.appid),
                                child: Text(
                                  BeatTimes.text(BeatTimes.shown(g.appid)),
                                  style: TextStyle(color: p.muted, fontSize: 11.5),
                                ),
                              ),
                            ),
                          if (showOwner)
                            SizedBox(
                              width: 108,
                              child: Tooltip(
                                message: Family.tip(g.appid),
                                child: Text(
                                  Family.ownerText(g.appid),
                                  maxLines: 1,
                                  overflow: TextOverflow.ellipsis,
                                  style: TextStyle(color: p.muted, fontSize: 11.5),
                                ),
                              ),
                            ),
                          SizedBox(
                            width: 108,
                            child: Text(
                              '🏆 ${g.achLabel}',
                              style: TextStyle(color: p.muted, fontSize: 11.5),
                            ),
                          ),
                          SizedBox(
                            width: 108,
                            child: Align(
                              alignment: Alignment.centerLeft,
                              child: held
                                  ? Tooltip(
                                      message: Family.holdTip(g, g.ptHold), child: _tinyTag(p, statusText, statusColor))
                                  : _tinyTag(p, statusText, statusColor),
                            ),
                          ),
                          SizedBox(
                            width: 84,
                            child: Align(
                              alignment: Alignment.centerRight,
                              child: g.state == GameRunState.excluded
                                  ? const SizedBox.shrink()
                                  : InkWell(
                                      borderRadius: BorderRadius.circular(6),
                                      onTap: () => unawaited(_toggleSingleGameIdle(g)),
                                      child: Container(
                                        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                                        decoration: BoxDecoration(
                                          color: (isRunning ? p.warning : p.accent).withValues(alpha: 0.16),
                                          borderRadius: BorderRadius.circular(6),
                                        ),
                                        child: Text(
                                          isRunning ? tr('Pause') : tr('▶ Idlen'),
                                          style: TextStyle(
                                            color: isRunning ? p.warning : p.accent,
                                            fontSize: 11,
                                            fontWeight: FontWeight.w700,
                                          ),
                                        ),
                                      ),
                                    ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  );
                },
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildMediumCardGrid(AppPalette p, List<PreviewGame> games) {
    return GridView.builder(
      gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
        maxCrossAxisExtent: 260,
        mainAxisExtent: 122,
        crossAxisSpacing: 10,
        mainAxisSpacing: 10,
      ),
      itemCount: games.length,
      itemBuilder: (ctx, i) {
        final g = games[i];
        final isRunning = g.state == GameRunState.running;
        return GestureDetector(
          onDoubleTap: () => _openSteamStore(g.appid),
          onSecondaryTapDown: (d) => unawaited(_showGameContextMenu(d.globalPosition, g, achievements: false)),
          child: Container(
            padding: const EdgeInsets.all(10),
            decoration: BoxDecoration(
              color: p.card,
              borderRadius: BorderRadius.circular(p.cardRadius * 0.8),
              border: Border.all(
                color: isRunning ? p.success.withValues(alpha: 0.7) : p.cardBorder,
              ),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    SteamCoverImage(
                      appid: g.appid,
                      width: 68,
                      height: 32,
                      borderRadius: 5,
                      placeholderColor: p.surface,
                      iconColor: p.muted,
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            g.name,
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                            style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700),
                          ),
                          Text(
                            '${(g.playtimeMinutes / 60).toStringAsFixed(1)} h • 🏆 ${g.achLabel}',
                            style: TextStyle(color: p.muted, fontSize: 10.5),
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
                const Spacer(),
                ClipRRect(
                  borderRadius: BorderRadius.circular(4),
                  child: LinearProgressIndicator(
                    value: g.playtimeProgress,
                    minHeight: 5,
                    backgroundColor: p.bg,
                    color: isRunning ? p.success : p.accent,
                  ),
                ),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Flexible(
                      child: _tinyTag(
                          p,
                          isRunning
                              ? tr('▶ Läuft')
                              : g.ptHold.isEmpty
                                  ? tr('⏳ Wartet')
                                  : Family.holdTag(g.ptHold),
                          isRunning ? p.success : p.muted),
                    ),
                    const Spacer(),
                    InkWell(
                      onTap: () => unawaited(_toggleSingleGameIdle(g)),
                      child: Text(
                        isRunning ? tr('Pause') : tr('▶ Idlen'),
                        style: TextStyle(color: p.accent, fontSize: 11, fontWeight: FontWeight.w700),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),
        );
      },
    );
  }

  Widget _buildLargeCoverGrid(AppPalette p, List<PreviewGame> games) {
    return GridView.builder(
      gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
        maxCrossAxisExtent: 310,
        mainAxisExtent: 178,
        crossAxisSpacing: 12,
        mainAxisSpacing: 12,
      ),
      itemCount: games.length,
      itemBuilder: (ctx, i) {
        final g = games[i];
        final isRunning = g.state == GameRunState.running;
        return GestureDetector(
          onDoubleTap: () => _openSteamStore(g.appid),
          onSecondaryTapDown: (d) => unawaited(_showGameContextMenu(d.globalPosition, g, achievements: false)),
          child: Container(
            decoration: BoxDecoration(
              color: p.card,
              borderRadius: BorderRadius.circular(p.cardRadius),
              border: Border.all(
                color: isRunning ? p.success.withValues(alpha: 0.75) : p.cardBorder,
              ),
            ),
            clipBehavior: Clip.antiAlias,
            child: Column(
              children: [
                SizedBox(
                  height: 86,
                  width: double.infinity,
                  child: Stack(
                    fit: StackFit.expand,
                    children: [
                      SteamCoverImage(
                        appid: g.appid,
                        width: 310,
                        height: 86,
                        borderRadius: 0,
                        placeholderColor: p.surface,
                        iconColor: p.muted,
                        icon: Icons.sports_esports_rounded,
                      ),
                      Container(
                        decoration: BoxDecoration(
                          gradient: LinearGradient(
                            begin: Alignment.topCenter,
                            end: Alignment.bottomCenter,
                            colors: [Colors.transparent, p.bg.withValues(alpha: 0.85)],
                          ),
                        ),
                      ),
                      Positioned(
                        left: 10,
                        right: 10,
                        bottom: 6,
                        child: Text(
                          g.name,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(color: p.text, fontWeight: FontWeight.w800, fontSize: 13),
                        ),
                      ),
                    ],
                  ),
                ),
                Padding(
                  padding: const EdgeInsets.all(10),
                  child: Column(
                    children: [
                      Row(
                        children: [
                          Text(
                            '${(g.playtimeMinutes / 60).toStringAsFixed(1)} h / ${(g.targetMinutes / 60).toStringAsFixed(0)} h',
                            style: TextStyle(color: p.text, fontSize: 11.5, fontWeight: FontWeight.w600),
                          ),
                          const Spacer(),
                          Text('🏆 ${g.achLabel}', style: TextStyle(color: p.muted, fontSize: 11)),
                        ],
                      ),
                      const SizedBox(height: 6),
                      ClipRRect(
                        borderRadius: BorderRadius.circular(5),
                        child: LinearProgressIndicator(
                          value: g.playtimeProgress,
                          minHeight: 5,
                          backgroundColor: p.bg,
                          color: isRunning ? p.success : p.accent,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        );
      },
    );
  }

  Widget _buildAchievementsView(AppPalette p) {
    final allSorted = _sortedAchievementGames(_listed);
    final tabCounts = RunControl.countAchievementTabs(allSorted);
    var games = _achTab == 'all'
        ? allSorted
        : allSorted.where((g) => RunControl.achievementTabOf(g) == _achTab).toList();
    final cf = _cfQueries('ach');
    if (filtersActive(cf)) {
      games = games
          .where((g) => rowMatches(cf, {
                'name': g.name,
                'appid': '${g.appid}',
                'progress': '${(g.achProgress * 100).round()} %',
                'stand': '${g.achLabel} ${g.achHold == Licence.noLicence ? licT('lic_checked') : g.achCheckedProtected ? tr('✔ geprüft') : ''}'
                    '${g.achHold.isEmpty || g.achHold == Licence.noLicence ? '' : ' ${famT('st_kind_family')}'}',
              }))
          .toList();
    }
    final knownTotal = _listed.where((g) => g.achTotal > 0).fold<int>(0, (s, g) => s + g.achTotal);
    final unlocked = _listed.where((g) => g.achTotal > 0).fold<int>(0, (s, g) => s + g.achUnlocked);

    final achEta = _eta.estimateAchievements(_listed, _userConfig, _achSlots, running: _achRunning, inflow: _freeInflow());
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Listener(
            behavior: HitTestBehavior.translucent,
            onPointerDown: (_) => _clearRowSelection(),
            child: Wrap(
              spacing: 8,
              runSpacing: 8,
              crossAxisAlignment: WrapCrossAlignment.center,
              children: [
                if (_achCountLibrary)
                  Tooltip(
                    message: tr('Ganze Bibliothek: jedes Achievement jedes Spiels, das du besitzt.'),
                    child: _miniKpi(
                      p,
                      tr('Freigeschaltet (Bibliothek)'),
                      '$unlocked / $knownTotal',
                      _loadingAchStats ? tr('Lade {0}/{1}…', [_achLoadedCount, _achTotalToLoad]) : tr('Echte Steam-Daten'),
                      p.accentSecondary,
                    ),
                  ),
                if (_achCountSteam) _steamProfileKpi(p),
                _achPotentialKpi(p),
                _miniKpi(
                  p,
                  p.playfulBadges ? 'Hunter-Level' : tr('Offene Spiele'),
                  p.playfulBadges
                      ? 'LVL ${(unlocked ~/ 25) + 1}'
                      : '${_listed.where((g) => g.hasOpenAchievements && !g.achCheckedProtected).length}',
                  _achStandby
                      ? tr('⏸ Standby')
                      : (p.playfulBadges ? '${unlocked * 10} XP ✨' : tr('Mit Stats')),
                  p.warning,
                ),
                _etaTip(achEta, _miniKpi(p, 'ETA', achEta.label, achEta.subLabel, p.accent)),
                _totalEtaKpi(p),
                _sortDropdown(p),
                if (_achOrder == 'random')
                  Tooltip(
                    message: tr('Zufällige Reihenfolge neu mischen'),
                    child: IconButton(
                      onPressed: () => setState(() => _achRandomSeed = math.Random().nextInt(1 << 30)),
                      icon: Icon(Icons.shuffle_rounded, size: 18, color: p.accent),
                    ),
                  ),
                if ((_takeover['achievements'] ?? 0) > 0)
                  _takeoverButton(p, 'achievements')
                else
                _actionButton(
                  p: p,
                  label: _achRunning ? tr('Stoppen') : tr('Starten'),
                  icon: _achRunning ? Icons.stop_rounded : Icons.emoji_events_rounded,
                  color: _achRunning ? p.danger : p.accentSecondary,
                  onTap: () => unawaited(_toggleAchBatch()),
                ),
              ],
            ),
          ),
          const SizedBox(height: 10),
          if (_reachOpts['ach_table_on'] == true && MediaQuery.sizeOf(context).height >= 640) ...[
            ReachCard(achReachNow(), p, key: const ValueKey('ach_table')),
            const SizedBox(height: 10),
          ],
          // Status tabs (All / Open / Done / Checked / Skipped) like
          // the Free Packages tabs; they replace the old "Liste anzeigen" window.
          Wrap(
            spacing: 6,
            runSpacing: 6,
            children: [
              _achTabPill(p, 'all', tr('Alle ({0})', [tabCounts['all']])),
              _achTabPill(p, 'open', tr('Offen ({0})', [tabCounts['open']])),
              _achTabPill(p, 'done', tr('Fertig ({0})', [tabCounts['done']])),
              _achTabPill(p, 'checked', tr('Geprüft ({0})', [tabCounts['checked']])),
              _achTabPill(p, 'skipped', tr('Übersprungen ({0})', [tabCounts['skipped']])),
              if (MediaQuery.sizeOf(context).height >= 640)
                Tooltip(
                  message: reachT('ach_table_on'),
                  child: _miniToggleChip(p, reachT('ar_btn'), _reachOpts['ach_table_on'] == true, (v) {
                    setState(() => _reachOpts = {..._reachOpts, 'ach_table_on': v});
                    _saveUiPref({'ach_table_on': v});
                  }),
                ),
              // Like "Übersprungene erneut versuchen" in Free Packages: only on the
              // checked tab, set apart from the pills and without a count (the
              // count is in its menu). Single titles: right-click › "Wieder in die
              // Achievement-Liste".
              if (_achTab == 'checked') ...[
                const SizedBox(width: 10),
                PopupMenuButton<String>(
                  key: const ValueKey('ach_retry_protected_menu'),
                  enabled: (tabCounts['checked'] ?? 0) > 0,
                  tooltip: tr('Erneut versuchen'),
                  onSelected: (v) {
                    if (v == 'all') unawaited(_retryProtectedAch());
                  },
                  itemBuilder: (_) => [
                    PopupMenuItem(
                      value: 'all',
                      child: Text(tr('Alle geprüften Titel ({0})', [tabCounts['checked']])),
                    ),
                    PopupMenuItem(
                      enabled: false,
                      child: Text(tr('Einzelner Titel: in der Liste rechtsklicken')),
                    ),
                  ],
                  child: Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 5),
                    child: Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Icon(Icons.replay_rounded, size: 15, color: p.warning),
                        const SizedBox(width: 4),
                        Text(tr('Erneut versuchen ▾'), style: TextStyle(color: p.warning, fontSize: 11.5)),
                      ],
                    ),
                  ),
                ),
              ],
            ],
          ),
          const SizedBox(height: 10),
          Expanded(
            child: Container(
              decoration: BoxDecoration(
                color: p.card,
                borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
                border: Border.all(color: p.cardBorder),
              ),
              clipBehavior: Clip.antiAlias,
              child: Column(
                children: [
                  Container(
                    height: 30,
                    padding: const EdgeInsets.symmetric(horizontal: 12),
                    decoration: BoxDecoration(
                      color: p.surface,
                      border: Border(bottom: BorderSide(color: p.cardBorder)),
                    ),
                    child: Row(
                      children: [
                        SizedBox(width: 34, child: Text('#', style: _thStyle(p))),
                        const SizedBox(width: 62),
                        Expanded(flex: 4, child: Text(tr('Spiel'), style: _thStyle(p))),
                        SizedBox(width: 78, child: Text('AppID', style: _thStyle(p))),
                        Expanded(flex: 3, child: Text(tr('Trophäen-Fortschritt'), style: _thStyle(p))),
                        SizedBox(width: 100, child: Text(tr('Stand'), style: _thStyle(p))),
                        SizedBox(width: 112, child: Align(alignment: Alignment.centerRight, child: Text(tr('Aktion'), style: _thStyle(p)))),
                      ],
                    ),
                  ),
                  _cfBar(p, 'ach', [
                    const SizedBox(width: 34),
                    const SizedBox(width: 62),
                    Expanded(flex: 4, child: _cfField(p, 'ach', 'name')),
                    SizedBox(width: 78, child: _cfField(p, 'ach', 'appid')),
                    Expanded(flex: 3, child: _cfField(p, 'ach', 'progress')),
                    SizedBox(width: 100, child: _cfField(p, 'ach', 'stand')),
                    _cfClearButton(p, 'ach', 112),
                  ]),
                  Expanded(
                    child: Scrollbar(
                      controller: _achScrollCtrl,
                      thumbVisibility: true,
                      child: ListView.builder(
                        controller: _achScrollCtrl,
                        itemCount: games.length,
                        itemExtent: 38,
                        itemBuilder: (ctx, i) {
                          final g = games[i];
                          final full = g.achTotal > 0 && g.achUnlocked >= g.achTotal;
                          final selected = _selectedAchAppId == g.appid;
                          return GestureDetector(
                            behavior: HitTestBehavior.opaque,
                            onTapDown: (_) => setState(() => _selectedAchAppId = g.appid),
                            onDoubleTap: () => _openSteamStore(g.appid),
                            onSecondaryTapDown: (d) {
                              setState(() => _selectedAchAppId = g.appid);
                              unawaited(_showGameContextMenu(d.globalPosition, g, achievements: true));
                            },
                            child: Container(
                              decoration: BoxDecoration(
                                color: selected
                                    ? p.accent.withValues(alpha: 0.22)
                                    : (i.isEven ? Colors.transparent : p.bg.withValues(alpha: 0.22)),
                                border: selected
                                    ? Border(left: BorderSide(color: p.accent, width: 3))
                                    : null,
                              ),
                              padding: EdgeInsets.fromLTRB(selected ? 9 : 12, 0, 12, 0),
                              child: Row(
                                children: [
                                  SizedBox(width: 34, child: Text('${i + 1}', style: TextStyle(color: p.muted, fontSize: 11.5))),
                                  SteamCoverImage(
                                    appid: g.appid,
                                    width: 52,
                                    height: 24,
                                    placeholderColor: p.surface,
                                    iconColor: p.warning,
                                    icon: Icons.emoji_events_rounded,
                                  ),
                                  const SizedBox(width: 10),
                                  Expanded(
                                    flex: 4,
                                    child: Text(
                                      g.name,
                                      maxLines: 1,
                                      overflow: TextOverflow.ellipsis,
                                      style: TextStyle(
                                        color: p.text,
                                        fontSize: 12.5,
                                        fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
                                      ),
                                    ),
                                  ),
                                  SizedBox(
                                    width: 78,
                                    child: Text(
                                      '${g.appid}',
                                      style: TextStyle(
                                        color: selected ? p.text : p.muted,
                                        fontSize: 11,
                                        fontFamily: 'Consolas',
                                      ),
                                    ),
                                  ),
                                  Expanded(
                                    flex: 3,
                                    child: ClipRRect(
                                      borderRadius: BorderRadius.circular(4),
                                      child: LinearProgressIndicator(
                                        value: g.achProgress,
                                        minHeight: 5,
                                        backgroundColor: p.bg,
                                        color: full ? p.success : p.accentSecondary,
                                      ),
                                    ),
                                  ),
                                  const SizedBox(width: 12),
                                  SizedBox(
                                    width: 88,
                                    child: Text(
                                      '🏆 ${g.achLabel}',
                                      style: TextStyle(
                                        color: full ? p.success : p.text,
                                        fontSize: 11.5,
                                        fontWeight: FontWeight.w700,
                                      ),
                                    ),
                                  ),
                                  SizedBox(
                                    width: 112,
                                    child: Align(
                                      alignment: Alignment.centerRight,
                                      child: full || g.achTotal == 0
                                          ? _tinyTag(p, full ? '✔ 100 %' : '—', full ? p.success : p.muted)
                                          : g.achHold.isNotEmpty
                                          ? Tooltip(
                                              message: Family.holdTip(g, g.achHold),
                                              child: _tinyTag(p, Family.holdTag(g.achHold), p.muted))
                                          : (g.achCheckedProtected
                                              ? Row(
                                                  mainAxisSize: MainAxisSize.min,
                                                  children: [
                                                    _tinyTag(p, tr('✔ geprüft'), p.muted),
                                                    const SizedBox(width: 4),
                                                    Tooltip(
                                                      message: tr('Erneut für Achievements prüfen'),
                                                      child: InkWell(
                                                        onTap: () {
                                                          setState(() {
                                                            g.achCheckedProtected = false;
                                                            _achDoneIds.remove(g.appid);
                                                          });
                                                          if (_usingRealSteam) {
                                                            unawaited(ConfigStore.saveIdSet(
                                                                'achievements_done.json', _achDoneIds));
                                                          }
                                                          unawaited(_unlockSingleGameAch(g));
                                                        },
                                                        child: _tinyTag(p, '↻', p.accent),
                                                      ),
                                                    ),
                                                  ],
                                                )
                                              : InkWell(
                                                  onTap: () => unawaited(_unlockSingleGameAch(g)),
                                                  child: _tinyTag(
                                                    p,
                                                    _canRunNativeSteamworks ? tr('🏆 Unlock') : tr('+3 testen'),
                                                    p.accentSecondary,
                                                  ),
                                                )),
                                    ),
                                  ),
                                ],
                              ),
                            ),
                          );
                        },
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildFreePackagesView(AppPalette p) {
    var pkgs = _filteredFreePackages();
    final cfFree = _cfQueries('free');
    if (filtersActive(cfFree)) {
      pkgs = pkgs
          .where((pkg) => rowMatches(cfFree, {
                'name': pkg.name,
                'id': '${pkg.appid} ${pkg.subid}',
                'ach': pkg.achievements > 0 ? '${pkg.achievements}' : '—',
                'detail': _freeDetail(pkg),
                'status': _freeStatusText(pkg),
              }))
          .toList();
    }
    final totalLoaded = _freePackages.length;
    final totalOpen = _freePackages
        .where((x) => x.state == FreePkgState.waiting || x.state == FreePkgState.claiming)
        .length;
    final totalClaimed = _freePackages.where((x) => x.state == FreePkgState.claimed).length;
    final totalSkipped = _freePackages.where((x) => x.state == FreePkgState.skipped).length;
    final totalCooldown = _freePackages.where((x) => x.state == FreePkgState.cooldown).length;
    final filteredOpen = _filteredFreePackages(overrideStatusFilter: 'waiting').length;
    final freeEta = _eta.estimateFreePackages(filteredOpen, cfg: _userConfig, running: _freeRunning);
    _lastFreeEta = freeEta;
    final handledCount = totalClaimed + totalSkipped;
    final progressRatio = totalLoaded <= 0 ? 0.0 : (handledCount / totalLoaded).clamp(0.0, 1.0);
    final progressPct = (progressRatio * 100).round();

    final claimPauseLine = _freeClaimPauseLine();
    final isPausedNow = _freeScanPaused || claimPauseLine.isNotEmpty;
    final phaseLabel = _scanningFreeStore
        ? (_freeScanPaused
            ? tr('⏸ Scan pausiert')
            : (_freeScanStoreTotal > 0
                ? tr('🔍 Scan S.{0} (~{1}/{2})', [_freeScanPage, _freeScanPage * 100, _freeScanStoreTotal])
                : tr('🔍 Scannt Seite {0} (+{1} neu)…', [_freeScanPage, _freeScanAddedSession])))
        : (_enrichingFreeAch
            ? tr('🏆 Lade Trophäen ({0}/{1})…', [_freeAchEnrichedCount, _freeAchToEnrich])
            : (_freeRunning
                ? (claimPauseLine.isNotEmpty || totalCooldown > 0 ? tr('⏳ Auto-Claim pausiert') : tr('🚀 Auto-Claim aktiv'))
                : (_freeScanPaused && _freeScanStatusReason.isNotEmpty ? tr('⏸ Scan gestoppt') : tr('✔ Bereit'))));
    final phaseColor = _scanningFreeStore
        ? (_freeScanPaused ? p.warning : p.accent)
        : (_enrichingFreeAch
            ? p.accentSecondary
            : (_freeRunning
                ? (totalCooldown > 0 ? p.warning : p.success)
                : (_freeScanPaused ? p.warning : p.muted)));

    final withAchCount = _freePackages.where((x) => x.achievements > 0).length;
    final scanInfoLine = claimPauseLine.isNotEmpty
        ? claimPauseLine
        : _freeScanStatusReason.isNotEmpty
        ? _freeScanStatusReason
        : (_enrichingFreeAch
            ? tr('🏆 Ergänze echte Achievement-Zahlen im Hintergrund ({0} / {1} Pakete)…', [_freeAchEnrichedCount, _freeAchToEnrich])
            : tr('ℹ️ Cache: {0} Pakete ({1} mit Achievements) • Klick = markieren • Doppelklick = Steam Store', [totalLoaded, withAchCount]));

    final activeTypes = <String>[
      if (_freeIncludeGames) tr('Spiele'),
      if (_freeIncludeDemos) tr('Demos'),
      if (_freeIncludeDlc) 'DLCs',
      if (_freeIncludeSoftware) tr('Software'),
      if (_freeIncludeSoundtracks) tr('Soundtracks'),
      if (_freeIncludeMods) tr('Mods'),
    ];
    final filterSummary = [
      activeTypes.length == 6
          ? tr('Alle Typen')
          : (activeTypes.isEmpty ? tr('Alle Typen') : activeTypes.join(', ')),
      if (_ffOpts['free_include_playtests'] == true) ffT('free_type_playtests'),
      if (_freeOnlyAchievements) tr('Nur Achievements'),
      if (_freeOnlyTradingCards) tr('Nur Sammelkarten'),
      if (_freeSkipOwned) tr('Besessene aus'),
    ].join(' • ');

    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 10, 16, 10),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Listener(
            behavior: HitTestBehavior.translucent,
            onPointerDown: (_) => _clearRowSelection(),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // Row 1: Compact Statistics & Overview KPI cards
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  crossAxisAlignment: WrapCrossAlignment.center,
                  children: [
                    InkWell(
                      borderRadius: BorderRadius.circular(10),
                      onTap: () => setState(() => _freeStatusFilter = 'all'),
                      child: _miniKpi(
                        p,
                        tr('Geladen'),
                        '$totalLoaded',
                        _scanningFreeStore
                            ? tr('Scan S.{0} (+{1})', [_freeScanPage, _freeScanAddedSession])
                            : tr('{0} sichtbar', [pkgs.length]),
                        p.accent,
                      ),
                    ),
                    InkWell(
                      borderRadius: BorderRadius.circular(10),
                      onTap: () => setState(() => _freeStatusFilter = 'waiting'),
                      child: _miniKpi(
                        p,
                        tr('Offen'),
                        '$filteredOpen',
                        totalOpen == filteredOpen ? tr('im Filter') : tr('gesamt {0}', [totalOpen]),
                        p.accentSecondary,
                      ),
                    ),
                    InkWell(
                      borderRadius: BorderRadius.circular(10),
                      onTap: () => setState(() => _freeStatusFilter = 'claimed'),
                      child: _miniKpi(
                        p,
                        tr('Hinzugefügt'),
                        '$totalClaimed',
                        tr('+{0} Session ⚡', [_freeClaimedSession]),
                        p.success,
                      ),
                    ),
                    InkWell(
                      borderRadius: BorderRadius.circular(10),
                      onTap: () => setState(() => _freeStatusFilter = 'skipped'),
                      child: _miniKpi(
                        p,
                        tr('Übersprungen'),
                        '$totalSkipped',
                        'Details →',
                        p.warning,
                      ),
                    ),
                    _etaTip(
                      freeEta,
                      _miniKpi(
                        p,
                        tr('ETA ({0} offen)', [filteredOpen]),
                        freeEta.label,
                        totalCooldown > 0 ? tr('⏳ Cooldown') : freeEta.subLabel,
                        p.accent,
                      ),
                    ),
                    _totalEtaKpi(p),
                  ],
                ),
                const SizedBox(height: 8),

                // Compact Overview Progress Bar + live phase & scan pause reason
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                  decoration: BoxDecoration(
                    color: p.card,
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(
                      color: isPausedNow ? p.warning.withValues(alpha: 0.7) : p.cardBorder,
                    ),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        children: [
                          _tinyTag(p, phaseLabel, phaseColor),
                          const SizedBox(width: 8),
                          Expanded(
                            child: Text(
                              tr('Übersicht: {0} geladen • {1} im Filter • {2} offen • {3} hinzugefügt • {4} übersprungen', [totalLoaded, pkgs.length, filteredOpen, totalClaimed, totalSkipped]),
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(color: p.muted, fontSize: 11.5),
                            ),
                          ),
                          const SizedBox(width: 8),
                          Text(
                            '$progressPct %',
                            style: TextStyle(color: p.text, fontSize: 11.5, fontWeight: FontWeight.w800),
                          ),
                        ],
                      ),
                      const SizedBox(height: 5),
                      ClipRRect(
                        borderRadius: BorderRadius.circular(4),
                        child: LinearProgressIndicator(
                          value: progressRatio,
                          minHeight: 5,
                          backgroundColor: p.surface,
                          valueColor: AlwaysStoppedAnimation<Color>(p.success),
                        ),
                      ),
                      const SizedBox(height: 4),
                      Text(
                        scanInfoLine,
                        maxLines: 2,
                        overflow: TextOverflow.ellipsis,
                        style: TextStyle(
                          color: isPausedNow ? p.warning : p.muted,
                          fontSize: 11,
                          fontWeight: isPausedNow ? FontWeight.w700 : FontWeight.w400,
                        ),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 8),

                // Row 2: Status Filter Pills, Sort Dropdown, Scan Panel Toggle & Actions
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  crossAxisAlignment: WrapCrossAlignment.center,
                  children: [
                    _freeStatusPill(p, 'all', tr('Alle ({0})', [totalLoaded])),
                    _freeStatusPill(p, 'waiting', tr('Offen ({0})', [totalOpen])),
                    _freeStatusPill(p, 'claimed', tr('Hinzugefügt ({0})', [totalClaimed])),
                    _freeStatusPill(p, 'skipped', tr('Überspr. ({0})', [totalSkipped])),
                    if (_freeStatusFilter == 'skipped')
                      Tooltip(
                        message: tr('Alle übersprungenen erneut versuchen (außer „bereits vorhanden“ und manuell übersprungene)'),
                        child: TextButton.icon(
                          onPressed: () => unawaited(_retryRejectedFreePackages()),
                          icon: Icon(Icons.replay_rounded, size: 16, color: p.warning),
                          label: Text(tr('Übersprungene erneut versuchen'),
                              style: TextStyle(color: p.warning, fontSize: 12)),
                        ),
                      ),
                    Tooltip(
                      message: tr('Gratis-Lizenzen aus deinem Steam-Konto entfernen (nur was du markierst)'),
                      child: TextButton.icon(
                        key: const ValueKey('license_cleanup_open'),
                        onPressed: () => unawaited(_openLicenseCleanup()),
                        icon: Icon(Icons.cleaning_services_outlined, size: 16, color: p.muted),
                        label: Text(tr('Gratis-Lizenzen aufräumen …'), style: TextStyle(color: p.muted, fontSize: 12)),
                      ),
                    ),
                    Tooltip(
                      message: tr('Viele Steam-Keys auf einmal einlösen'),
                      child: TextButton.icon(
                        key: const ValueKey('keys_open'),
                        onPressed: () => unawaited(_openKeyRedeem()),
                        icon: Icon(Icons.vpn_key_outlined, size: 16, color: p.muted),
                        label: Text(tr('Keys einlösen …'), style: TextStyle(color: p.muted, fontSize: 12)),
                      ),
                    ),
                    Tooltip(
                      message: tr('Wunschliste mit heutigen Preisen und Angebots-Alarm'),
                      child: TextButton.icon(
                        key: const ValueKey('wish_open'),
                        onPressed: () => unawaited(_openWishlist()),
                        icon: Icon(Icons.local_offer_outlined, size: 16, color: p.muted),
                        label: Text(tr('Wunschliste …'), style: TextStyle(color: p.muted, fontSize: 12)),
                      ),
                    ),
                    _freeSortDropdown(p),
                    if (_freeSortBy == 'random')
                      Tooltip(
                        message: tr('Zufällige Reihenfolge neu mischen'),
                        child: IconButton(
                          constraints: const BoxConstraints(minWidth: 32, minHeight: 32),
                          padding: EdgeInsets.zero,
                          onPressed: () {
                            setState(() => _freeRandomSeed = math.Random().nextInt(1 << 30));
                            if (_freeScrollCtrl.hasClients) _freeScrollCtrl.jumpTo(0);
                          },
                          icon: Icon(Icons.shuffle_rounded, size: 17, color: p.accent),
                        ),
                      ),
                    OutlinedButton.icon(
                      onPressed: () => setState(() => _freeScanPanelExpanded = !_freeScanPanelExpanded),
                      style: OutlinedButton.styleFrom(
                        foregroundColor: _freeScanPanelExpanded ? p.accent : p.muted,
                        side: BorderSide(color: _freeScanPanelExpanded ? p.accent : p.cardBorder),
                        padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 8),
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                      ),
                      icon: Icon(
                        _freeScanPanelExpanded ? Icons.tune_rounded : Icons.expand_more_rounded,
                        size: 15,
                      ),
                      label: Text(
                        _freeScanPanelExpanded ? tr('Scan-Filter ▴') : tr('Scan-Filter ▾'),
                        style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w700),
                      ),
                    ),
                    Tooltip(
                      message: tr('SteamDB SubID-Liste importieren'),
                      child: OutlinedButton.icon(
                        onPressed: () => _openSubIdImportDialog(p),
                        style: OutlinedButton.styleFrom(
                          foregroundColor: p.accentSecondary,
                          side: BorderSide(color: p.cardBorder),
                          padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 8),
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                        ),
                        icon: const Icon(Icons.playlist_add_rounded, size: 15),
                        label: const Text('SubIDs', style: TextStyle(fontSize: 11, fontWeight: FontWeight.w700)),
                      ),
                    ),
                    OutlinedButton.icon(
                      onPressed: () async {
                        if (_scanningFreeStore) {
                          setState(() {
                            _scanningFreeStore = false;
                            _freeScanPaused = true;
                            _freeScanStatusReason =
                                tr('⏹ Scan manuell gestoppt (Seite {0}, +{1} neu gecacht)', [_freeScanPage, _freeScanAddedSession]);
                          });
                          _showToast(tr('⏹ Store-Scan gestoppt.'));
                          return;
                        }
                        _byHandAgain('scans');
                        await _startFreeStoreScan(filterSummary);
                      },
                      style: OutlinedButton.styleFrom(
                        foregroundColor: _scanningFreeStore ? p.danger : p.accent,
                        side: BorderSide(color: _scanningFreeStore ? p.danger : p.cardBorder),
                        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 8),
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                      ),
                      icon: Icon(_scanningFreeStore ? Icons.stop_rounded : Icons.radar_rounded, size: 15),
                      label: Text(
                        _scanningFreeStore ? tr('Stopp') : tr('Scan'),
                        style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w700),
                      ),
                    ),
                    OutlinedButton.icon(
                      // "Alles neu laden": every Free Packages cache goes, counters start at 0.
                      onPressed: _scanningFreeStore
                          ? null
                          : () {
                              _byHandAgain('scans');
                              unawaited(_startFreeStoreScan(filterSummary, wipe: true));
                            },
                      style: OutlinedButton.styleFrom(
                        foregroundColor: p.accent,
                        side: BorderSide(color: p.cardBorder),
                        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 8),
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                      ),
                      icon: const Icon(Icons.refresh_rounded, size: 15),
                      label: Text(tr('Neu laden'), style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w700)),
                    ),
                    OutlinedButton.icon(
                      onPressed: _loginActive ? null : () => unawaited(_runSteamMiniBrowserLogin()),
                      style: OutlinedButton.styleFrom(
                        foregroundColor: _userConfig.hasFreeSession ? p.success : p.warning,
                        side: BorderSide(color: p.cardBorder),
                        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                      ),
                      icon: const Icon(Icons.vpn_key_rounded, size: 15),
                      label: Text(
                        _loginActive
                            ? 'Login…'
                            : (_userConfig.hasFreeSession ? 'Session ✔' : 'Steam-Login'),
                        style: const TextStyle(fontSize: 11.5, fontWeight: FontWeight.w700),
                      ),
                    ),
                    _actionButton(
                      p: p,
                      label: _freeRunning ? tr('Stoppen') : 'Auto-Claim',
                      icon: _freeRunning ? Icons.stop_rounded : Icons.rocket_launch_rounded,
                      color: _freeRunning ? p.danger : p.success,
                      onTap: () => unawaited(_toggleFreeAutoClaim()),
                    ),
                  ],
                ),

                // Row 3: Scan Settings & Presets directly above the list (collapsible)
                if (_freeScanPanelExpanded) ...[
                  const SizedBox(height: 8),
                  Container(
                    width: double.infinity,
                    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
                    decoration: BoxDecoration(
                      color: p.card,
                      borderRadius: BorderRadius.circular(10),
                      border: Border.all(color: p.cardBorder),
                    ),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Wrap(
                          spacing: 6,
                          runSpacing: 6,
                          crossAxisAlignment: WrapCrossAlignment.center,
                          children: [
                            Text('Presets:', style: TextStyle(color: p.muted, fontSize: 11, fontWeight: FontWeight.w700)),
                            _freePresetButton(p, 'all', tr('Alle (ALLE)')),
                            _freePresetButton(p, 'no_demos', tr('Ohne Demos')),
                            _freePresetButton(p, 'no_demos_ach', tr('Ohne Demos + Ach.')),
                            _freePresetButton(p, 'games_ach', tr('Nur Spiele + Ach.')),
                            const SizedBox(width: 6),
                            Text(
                              'Aktiv: $filterSummary',
                              style: TextStyle(color: p.muted, fontSize: 11),
                            ),
                          ],
                        ),
                        const SizedBox(height: 6),
                        Wrap(
                          spacing: 6,
                          runSpacing: 6,
                          crossAxisAlignment: WrapCrossAlignment.center,
                          children: [
                            Text(tr('Scan & Filter:'), style: TextStyle(color: p.muted, fontSize: 11, fontWeight: FontWeight.w700)),
                            _tinyScanChip(p, tr('Spiele'), _freeIncludeGames, (v) {
                              setState(() => _freeIncludeGames = v);
                              _saveUiPref({'free_include_games': v});
                            }),
                            _tinyScanChip(p, tr('Demos'), _freeIncludeDemos, (v) {
                              setState(() => _freeIncludeDemos = v);
                              _saveUiPref({'free_include_demos': v});
                            }),
                            _tinyScanChip(p, 'DLCs', _freeIncludeDlc, (v) {
                              setState(() => _freeIncludeDlc = v);
                              _saveUiPref({'free_include_dlc': v});
                            }),
                            _tinyScanChip(p, tr('Software'), _freeIncludeSoftware, (v) {
                              setState(() => _freeIncludeSoftware = v);
                              _saveUiPref({'free_include_software': v});
                            }),
                            _tinyScanChip(p, tr('Soundtracks'), _freeIncludeSoundtracks, (v) {
                              setState(() => _freeIncludeSoundtracks = v);
                              _saveUiPref({'free_include_soundtracks': v});
                            }),
                            _tinyScanChip(p, tr('Mods'), _freeIncludeMods, (v) {
                              setState(() => _freeIncludeMods = v);
                              _saveUiPref({'free_include_mods': v});
                            }),
                            _tinyScanChip(p, ffT('free_type_playtests'), _ffOpts['free_include_playtests'] == true,
                                (v) => _ffChanged({..._ffOpts, 'free_include_playtests': v})),
                            Text('•', style: TextStyle(color: p.muted)),
                            _tinyScanChip(p, tr('🏆 Nur Achievements'), _freeOnlyAchievements, (v) {
                              setState(() => _freeOnlyAchievements = v);
                              _saveUiPref({'free_only_achievements': v});
                            }),
                            _tinyScanChip(p, tr('🃏 Sammelkarten'), _freeOnlyTradingCards, (v) {
                              setState(() => _freeOnlyTradingCards = v);
                              _saveUiPref({'free_only_trading_cards': v});
                            }),
                            _tinyScanChip(p, tr('Besessene ausblenden'), _freeSkipOwned, (v) {
                              setState(() => _freeSkipOwned = v);
                              _saveUiPref({'free_skip_owned': v});
                            }),
                            Text('•', style: TextStyle(color: p.muted)),
                            _tinyScanChip(p, tr('Besitz vom Steam-Konto'), _freeOwnedFromSteam, (v) {
                              setState(() => _freeOwnedFromSteam = v);
                              _saveUiPref({'free_owned_from_steam': v});
                              unawaited(_refreshStoreUserdata());
                            }),
                            _tinyScanChip(p, tr('Vorab-Prüfung'), _freePrecheck, (v) {
                              setState(() => _freePrecheck = v);
                              _saveUiPref({'free_precheck': v});
                            }),
                            _tinyScanChip(p, tr('Ignorierte weglassen'), _freeSkipIgnored, (v) {
                              setState(() => _freeSkipIgnored = v);
                              _saveUiPref({'free_skip_ignored': v});
                              unawaited(_refreshStoreUserdata());
                            }),
                            _tinyScanChip(p, tr('Nur Wunschliste'), _freeOnlyWishlist, (v) {
                              setState(() => _freeOnlyWishlist = v);
                              _saveUiPref({'free_only_wishlist': v});
                              unawaited(_refreshStoreUserdata());
                            }),
                            _tinyScanChip(p, tr('Nur Gratis-Aktionen (−100 %)'), _freeOnlyPromos, (v) {
                              setState(() {
                                _freeOnlyPromos = v;
                                if (!v) {
                                  _freeCostHits.clear();
                                  for (final pkg in _freePackages) {
                                    if (pkg.state == FreePkgState.skipped && pkg.detail.startsWith('⚑ ')) {
                                      pkg.state = FreePkgState.waiting;
                                      pkg.detail = '';
                                    }
                                  }
                                }
                              });
                              _saveUiPref({'free_only_promos': v});
                              if (!v) unawaited(_refreshStoreUserdata());
                              if (!v) _applyFreeListFilters();
                            }),
                            Text('•', style: TextStyle(color: p.muted)),
                            Tooltip(
                              message: tr('Reihenfolge, in der der Steam Store die Gratis-Titel beim Scan liefert'),
                              child: DropdownButtonHideUnderline(
                                child: DropdownButton<String>(
                                  value: _freeStoreSort,
                                  isDense: true,
                                  dropdownColor: p.surface,
                                  style: TextStyle(color: p.text, fontSize: 11),
                                  items: [
                                    DropdownMenuItem(value: '', child: Text(tr('Store: Relevanz'))),
                                    DropdownMenuItem(value: 'Released_DESC', child: Text(tr('Store: Neueste'))),
                                    DropdownMenuItem(value: 'Reviews_DESC', child: Text(tr('Store: Beste Bewertungen'))),
                                  ],
                                  onChanged: (v) {
                                    if (v == null) return;
                                    setState(() => _freeStoreSort = v);
                                    _saveUiPref({'free_store_sort_by': v});
                                  },
                                ),
                              ),
                            ),
                            SizedBox(
                              width: 170,
                              height: 30,
                              child: TextField(
                                controller: _freeStoreTermCtrl,
                                style: TextStyle(color: p.text, fontSize: 11.5),
                                decoration: InputDecoration(
                                  isDense: true,
                                  hintText: tr('Store-Suchbegriff (optional)'),
                                ),
                                onSubmitted: (v) => _saveUiPref({'free_search_term': v.trim()}),
                              ),
                            ),
                          ],
                        ),
                        const SizedBox(height: 4),
                        FreeFilterBox(
                          palette: p,
                          options: _ffOpts,
                          tags: _ssTagNames(),
                          status: _ffStatus,
                          onChanged: _ffChanged,
                          onOpened: () => unawaited(_ssRefreshTags()),
                        ),
                        const SizedBox(height: 4),
                        FreeLiveBox(
                          palette: p,
                          options: _flOpts,
                          onChanged: _liveOptions,
                          onLook: () {
                            _byHandAgain('free');
                            unawaited(_live.lookNow());
                          },
                          busy: _live.busy || !_usingRealSteam,
                          status: liveStatus(_live),
                        ),
                        const SizedBox(height: 4),
                        _freeWatchRow(p),
                      ],
                    ),
                  ),
                ],
              ],
            ),
          ),
          const SizedBox(height: 8),
          Expanded(
            child: Container(
              decoration: BoxDecoration(
                color: p.card,
                borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
                border: Border.all(color: p.cardBorder),
              ),
              clipBehavior: Clip.antiAlias,
              child: Column(
                children: [
                  Container(
                    height: 30,
                    padding: const EdgeInsets.symmetric(horizontal: 12),
                    decoration: BoxDecoration(
                      color: p.surface,
                      border: Border(bottom: BorderSide(color: p.cardBorder)),
                    ),
                    child: Row(
                      children: [
                        SizedBox(width: 44, child: Text('#', style: _thStyle(p))),
                        const SizedBox(width: 62),
                        Expanded(flex: 4, child: Text(tr('Paket / Spiel'), style: _thStyle(p))),
                        SizedBox(width: 96, child: Text('AppID', style: _thStyle(p))),
                        SizedBox(width: 86, child: Text(tr('Trophäen'), style: _thStyle(p))),
                        Expanded(flex: 3, child: Text(tr('Detail'), style: _thStyle(p))),
                        SizedBox(width: 100, child: Text(tr('Status'), style: _thStyle(p))),
                        SizedBox(width: 92, child: Align(alignment: Alignment.centerRight, child: Text(tr('Aktion'), style: _thStyle(p)))),
                      ],
                    ),
                  ),
                  _cfBar(p, 'free', [
                    const SizedBox(width: 44),
                    const SizedBox(width: 62),
                    Expanded(flex: 4, child: _cfField(p, 'free', 'name')),
                    SizedBox(width: 96, child: _cfField(p, 'free', 'id')),
                    SizedBox(width: 86, child: _cfField(p, 'free', 'ach')),
                    Expanded(flex: 3, child: _cfField(p, 'free', 'detail')),
                    SizedBox(width: 100, child: _cfField(p, 'free', 'status')),
                    _cfClearButton(p, 'free', 92),
                  ]),
                  Expanded(
                    child: Scrollbar(
                      controller: _freeScrollCtrl,
                      thumbVisibility: true,
                      child: ListView.builder(
                        controller: _freeScrollCtrl,
                        itemCount: pkgs.length,
                        itemExtent: 38,
                        itemBuilder: (ctx, i) {
                          final pkg = pkgs[i];
                          final rowKey = pkg.key;
                          final selected = _selectedFreeKey == rowKey;
                          final idLabel = pkg.isPlaytest
                              ? '🧪 ${pkg.playtestOf}'
                              : (pkg.appid > 0 ? '${pkg.appid}' : tr('Sub {0}', [pkg.subid]));
                          final idTooltip = pkg.appid > 0 && pkg.subid > 0
                              ? tr('AppID: {0} • SubID: {1}', [pkg.appid, pkg.subid])
                              : (pkg.filterAppid > 0 ? 'AppID: ${pkg.filterAppid}' : 'SubID: ${pkg.subid}');
                          final achText = pkg.achievements > 0
                              ? '🏆 ${pkg.achievements}'
                              : (pkg.achievements < 0 ? '…' : '—');
                          final stColor = switch (pkg.state) {
                            FreePkgState.claimed => p.success,
                            FreePkgState.skipped => p.warning,
                            FreePkgState.cooldown => p.danger,
                            FreePkgState.claiming => p.warning,
                            FreePkgState.waiting => p.accent,
                          };
                          final stText = switch (pkg.state) {
                            FreePkgState.claimed => tr('✔ Hinzugefügt'),
                            FreePkgState.skipped => tr('↷ Überspr.'),
                            FreePkgState.cooldown => tr('⏳ Cooldown'),
                            FreePkgState.claiming => tr('▶ Läuft…'),
                            FreePkgState.waiting => tr('Bereit'),
                          };
                          return GestureDetector(
                            behavior: HitTestBehavior.opaque,
                            onTapDown: (_) => setState(() => _selectedFreeKey = rowKey),
                            onSecondaryTapDown: (d) {
                              setState(() => _selectedFreeKey = rowKey);
                              unawaited(_showFreeContextMenu(d.globalPosition, pkg));
                            },
                            onDoubleTap: () => pkg.filterAppid > 0
                                ? _openSteamStore(pkg.filterAppid)
                                : _openSteamUrl('https://store.steampowered.com/sub/${pkg.subid}/'),
                            child: Container(
                              decoration: BoxDecoration(
                                color: selected
                                    ? p.accent.withValues(alpha: 0.22)
                                    : (i.isEven ? Colors.transparent : p.bg.withValues(alpha: 0.22)),
                                border: selected
                                    ? Border(left: BorderSide(color: p.accent, width: 3))
                                    : null,
                              ),
                              padding: EdgeInsets.fromLTRB(selected ? 9 : 12, 0, 12, 0),
                              child: Row(
                                children: [
                                  SizedBox(width: 44, child: Text('${i + 1}', style: TextStyle(color: p.muted, fontSize: 11.5))),
                                  if (_spicOpts['pic_store_lists'] == true)
                                    SteamCoverImage(
                                      appid: pkg.filterAppid,
                                      width: 52,
                                      height: 24,
                                      isOwned: false,
                                      placeholderColor: p.surface,
                                      iconColor: p.accent,
                                      icon: Icons.card_giftcard_rounded,
                                    ),
                                  const SizedBox(width: 10),
                                  Expanded(
                                    flex: 4,
                                    child: Text(
                                      pkg.name,
                                      maxLines: 1,
                                      overflow: TextOverflow.ellipsis,
                                      style: TextStyle(
                                        color: p.text,
                                        fontSize: 12.5,
                                        fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
                                      ),
                                    ),
                                  ),
                                  SizedBox(
                                    width: 96,
                                    child: Tooltip(
                                      message: idTooltip,
                                      child: Text(
                                        idLabel,
                                        maxLines: 1,
                                        overflow: TextOverflow.ellipsis,
                                        style: TextStyle(
                                          color: selected ? p.text : p.muted,
                                          fontSize: 11,
                                          fontFamily: 'Consolas',
                                        ),
                                      ),
                                    ),
                                  ),
                                  SizedBox(
                                    width: 86,
                                    child: Text(
                                      achText,
                                      style: TextStyle(
                                        color: pkg.achievements > 0 ? p.accentSecondary : p.muted,
                                        fontSize: 11.5,
                                        fontWeight: pkg.achievements > 0 ? FontWeight.w700 : FontWeight.w400,
                                      ),
                                    ),
                                  ),
                                  Expanded(
                                    flex: 3,
                                    child: Text(
                                      _freeDetail(pkg),
                                      maxLines: 1,
                                      overflow: TextOverflow.ellipsis,
                                      style: TextStyle(color: p.muted, fontSize: 11.5),
                                    ),
                                  ),
                                  SizedBox(
                                    width: 100,
                                    child: Align(
                                      alignment: Alignment.centerLeft,
                                      child: _tinyTag(p, stText, stColor),
                                    ),
                                  ),
                                  SizedBox(
                                    width: 92,
                                    child: Align(
                                      alignment: Alignment.centerRight,
                                      child: pkg.state == FreePkgState.waiting
                                          ? Row(
                                              mainAxisSize: MainAxisSize.min,
                                              children: [
                                                InkWell(
                                                  onTap: () => unawaited(_claimFreePackage(pkg)),
                                                  child: _tinyTag(p, '➕', p.accent),
                                                ),
                                                const SizedBox(width: 5),
                                                Tooltip(
                                                  message: tr('Manuell überspringen'),
                                                  child: InkWell(
                                                    onTap: () => unawaited(_manualSkipFreePackage(pkg)),
                                                    child: _tinyTag(p, '↷', p.warning),
                                                  ),
                                                ),
                                              ],
                                            )
                                          : const SizedBox.shrink(),
                                    ),
                                  ),
                                ],
                              ),
                            ),
                          );
                        },
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }

  // -- v3.5.2: achievement counts like the Steam profile ---------------------------
  String _fmtNum(int v) {
    final sep = L10n.thousandsSeparator;
    final s = '$v';
    final b = StringBuffer();
    for (var i = 0; i < s.length; i++) {
      if (i > 0 && (s.length - i) % 3 == 0) b.write(sep);
      b.write(s[i]);
    }
    return b.toString();
  }

  Widget _steamProfileKpi(AppPalette p) {
    final c = pfSteamCounts(_games.map((g) => (g.appid, g.achUnlocked, g.achTotal)), _profileStatuses);
    final lib = pfSummarize({for (final g in _games) if (g.achTotal > 0) g.appid: g.achTotal}, _profileStatuses);
    final sub = (_profileScanRunning && lib.open > 0)
        ? tr('prüfe {0} / {1} Spiele …', [_fmtNum(lib.checked), _fmtNum(lib.total)])
        : tr('{0} perfekt · {1} zählen nicht', [_fmtNum(c.perfect), _fmtNum(c.limited)]);
    return Tooltip(
      message: tr('Wie das Steam-Profil: Spiele mit „Steam is learning about this game“ zählt Steam nicht mit.'),
      child: InkWell(
        onTap: _explainAchCounts,
        child: _miniKpi(p, tr('Steam-Profil'), '${_fmtNum(c.unlocked)} / ${_fmtNum(c.total)}', sub, p.accent),
      ),
    );
  }

  String _profileCachePath() {
    final dir = _userConfig.dataDirPath.isNotEmpty ? _userConfig.dataDirPath : ConfigStore.activeDataDir();
    return CacheDir.file(dir, kPfCacheFile);
  }

  Future<void> _startProfileScan() async {
    if (_holds('scans')) return;
    if (!_achCountSteam || _profileScanRunning || _games.isEmpty) return;
    final cache = await _ensureProfileCache();
    if (!mounted || !_achCountSteam || _profileScanRunning || _games.isEmpty) return;
    _applyCacheRules();
    final totals = <int, int?>{for (final g in _games) if (g.achTotal > 0) g.appid: g.achTotal};
    if (totals.isEmpty) return;
    if (_catalogCache && _catalog != null && _profileScanScope == 'catalog') {
      // v3.8.9: "only my library" stops here
      // v3.6.2: the rest of Steam after the own games (map order = library first)
      // v3.6.3: only apps that really have achievements (store details)
      _catalog!.profileCandidates().forEach((a, c) => totals.putIfAbsent(a, () => c));
    }
    _profileScanAgain = false;
    unawaited(_maybeStartCatalog());
    final marks = Map.of(_stopMarks);
    final gen = _profileScanGen;
    _profileScanRunning = true;
    if (mounted) setState(() => _profileStatuses = cache.statuses());
    final (todo, _) = pfPlan(totals, cache);
    if (todo.isNotEmpty) {
      _addLog(tr('Steam-Profil-Zählung: prüfe {0} Spiele im Steam-Store (einmalig, danach gemerkt) …', [todo.length]));
    }
    var last = DateTime.fromMillisecondsSinceEpoch(0);
    var restart = false;
    try {
      await pfScan(totals, cache,
          pageDelay: Duration(milliseconds: (_profilePageDelay * 1000).round()),
          shouldStop: () =>
              _disposed || !_achCountSteam || gen != _profileScanGen || _profileScanAgain || _stoppedSince(marks, 'scans'),
          onProgress: (pr) {
            final now = DateTime.now();
            if (pr.running && now.difference(last).inSeconds < 3) return;
            last = now;
            if (!mounted || gen != _profileScanGen) return;
            setState(() {
              _profileStatuses = cache.statuses();
            });
          });
      if (!mounted) return;
      if (gen != _profileScanGen || _profileScanAgain) {
        restart = true; // "start over" was pressed / the catalog grew while this scan ran
        return;
      }
      if (_stoppedSince(marks, 'scans')) return; // what is known is kept, the rest follows later
      final statuses = cache.statuses();
      final limited = totals.keys.where((a) => statuses[a] == kPfLimited).length;
      setState(() {
        _profileStatuses = statuses;
      });
      if (todo.isNotEmpty) {
        _addLog(tr('Steam-Profil-Zählung: fertig – {0} von {1} Spielen mit Achievements zählt Steam nicht („Steam is learning about this game“).',
            [limited, totals.length]));
      }
    } finally {
      _profileScanRunning = false;
      if (restart && mounted) {
        setState(() {});
        unawaited(_startProfileScan());
      }
    }
  }

  /// v3.5.6: one line for the settings – how far the Steam-profile check is.
  String _profileStatusText() {
    if (!_achCountSteam) return tr('Steam-Profil-Prüfung: aus (oben „wie das Steam-Profil“ einschalten).');
    final totals = <int, int?>{for (final g in _games) if (g.achTotal > 0) g.appid: g.achTotal};
    if (totals.isEmpty) return tr('Steam-Profil-Prüfung: wartet auf die Bibliothek und ihre Achievement-Zahlen.');
    final sum = pfSummarize(totals, _profileStatuses);
    if (_profileScanRunning && sum.open > 0) {
      final done = sum.checked; // v3.6.2: library only, the catalog has its own line
      final total = sum.total;
      final left = total - done;
      final minutes = (pfRemainingSeconds(left, pageDelay: _pfDelay) / 60).round().clamp(1, 1 << 30);
      return tr('Steam-Profil-Prüfung: {0} von {1} Spielen geprüft – läuft, höchstens noch etwa {2} Min.',
          [_fmtNum(done), _fmtNum(total), _fmtNum(minutes)]);
    }
    if (sum.open > 0) {
      return tr('Steam-Profil-Prüfung: {0} von {1} Spielen geprüft – der Rest folgt beim nächsten Laden der Bibliothek.',
          [_fmtNum(sum.checked), _fmtNum(sum.total)]);
    }
    return tr('Steam-Profil-Prüfung: alle {0} Spiele mit Achievements geprüft – {1} zählen, {2} zählt Steam nicht, {3} ohne Store-Seite (werden mitgezählt).',
        [_fmtNum(sum.total), _fmtNum(sum.full), _fmtNum(sum.limited), _fmtNum(sum.unknown)]);
  }

  /// v3.5.6: forget every answer (profile_features_cache.json) and check all games again.
  Future<void> _restartProfileScan() async {
    final ok = await _confirm(
      title: tr('Steam-Profil-Prüfung neu starten?'),
      message: tr(kPfRestartConfirmDe),
      okLabel: tr('Neu starten'),
      danger: true,
    );
    if (!ok || !mounted) return;
    _byHandAgain('scans');
    _profileScanGen++; // a scan still running stops and its answers are dropped
    _profileCache?.detach(); // …and it may not write the old file back
    _profileCache = null;
    pfDeleteCache(_profileCachePath());
    setState(() {
      _profileStatuses = {};
    });
    _addLog(tr('Steam-Profil-Prüfung: Cache gelöscht, alle Spiele werden neu geprüft …'));
    if (!_profileScanRunning) unawaited(_startProfileScan()); // else the old scan starts the new one
  }

  // -- v3.6.2: whole Steam catalog ------------------------------------------------------

  String get _cacheDataDir =>
      _userConfig.dataDirPath.isNotEmpty ? _userConfig.dataDirPath : ConfigStore.activeDataDir();

  String _catalogPath() => CacheDir.file(_cacheDataDir, kCatalogFile);

  bool get _hasCatalogKey =>
      _apiKeyCtrl.text.trim().length == 32 && int.tryParse(_steamIdCtrl.text.trim()) != null;

  Future<SteamCatalog>? _catalogLoading;
  Future<ProfileFeaturesCache>? _profileCacheLoading;

  /// The catalog, read in the background the first time (v4.1.0). Everyone who asks
  /// meanwhile waits for the same read.
  Future<SteamCatalog> _ensureCatalog() async {
    final have = _catalog;
    if (have != null) return have;
    try {
      return await (_catalogLoading ??= _loadCatalog());
    } finally {
      _catalogLoading = null;
    }
  }

  Future<SteamCatalog> _loadCatalog() async {
    while (true) {
      final gen = _catalogGen;
      final path = _catalogPath();
      final watch = Stopwatch()..start();
      final cat = await SteamCatalog.loadInBackground(path);
      if (gen != _catalogGen || path != _catalogPath()) continue; // deleted or moved meanwhile
      DebugLogger.instance.info('catalog', '${cat.apps.length} apps read in ${watch.elapsedMilliseconds} ms');
      _catalog = cat;
      if (mounted) setState(() {});
      return cat;
    }
  }

  /// The answers of the Steam-profile check, read in the background the first time.
  Future<ProfileFeaturesCache> _ensureProfileCache() async {
    final have = _profileCache;
    if (have != null) return have;
    try {
      return await (_profileCacheLoading ??= _loadProfileCache());
    } finally {
      _profileCacheLoading = null;
    }
  }

  Future<ProfileFeaturesCache> _loadProfileCache() async {
    while (true) {
      final gen = _profileScanGen;
      final path = _profileCachePath();
      final cache = await ProfileFeaturesCache.loadInBackground(path);
      if (gen != _profileScanGen || path != _profileCachePath()) continue;
      return _profileCache = cache;
    }
  }

  /// App-details cache; with the whole-Steam catalog on, the catalog answers first (v3.6.3).
  AppDetailsCache _newAppDetailsCache() {
    final cache = AppDetailsCache.load(CacheDir.file(_userConfig.dataDirPath, 'appdetails_cache.json'));
    if (_catalogCache) {
      cache.fallback = (appid) {
        final cat = _catalog;
        return cat == null ? null : catalogAppInfo(cat, appid);
      };
    }
    return cache;
  }

  /// v3.6.3: free items the whole-Steam catalog knows but the store search did not list.
  int _mergeCatalogFreeCandidates() {
    final cat = _catalog;
    if (!_catalogCache || cat == null || !_usingRealSteam) return 0;
    final o = _currentFreeScanOptions();
    final kinds = <int>{
      if (o.includeGames) kCatFreeKinds['games']!,
      if (o.includeDemos) kCatFreeKinds['demos']!,
      if (o.includeDlc) kCatFreeKinds['dlc']!,
      if (o.includeSoftware) kCatFreeKinds['software']!,
      if (o.includeSoundtracks) kCatFreeKinds['soundtracks']!,
      if (o.includeMods) kCatFreeKinds['mods']!,
    };
    final found = catalogFreeCandidates(cat, kinds,
        onlyAchievements: o.onlyAchievements, onlyCards: o.onlyTradingCards, term: o.searchTerm);
    if (found.isEmpty) return 0;
    final owned = {for (final g in _games) if (!g.isFamily) g.appid};
    final seen = {for (final x in _freePackages) x.appid};
    const typeOf = {0: 'game', 1: 'demo', 2: 'mod', 4: 'dlc', 6: 'software', 11: 'soundtrack'};
    final add = <PreviewFreePackage>[];
    for (final (appid, package, name) in found) {
      if (seen.contains(appid) || (o.skipOwned && owned.contains(appid))) continue;
      final e = cat.apps[appid]!;
      add.add(PreviewFreePackage(
        appid: appid,
        subid: package,
        name: name.isEmpty ? 'App $appid' : name,
        achievements: e.achievements ?? 0,
        isDemo: e.kind == 1,
        itemType: typeOf[e.kind] ?? 'unknown',
        hasTradingCards: e.cards,
      ));
    }
    if (add.isEmpty) return 0;
    setState(() => _freePackages.addAll(add));
    _ffSoon();
    _addLog(tr('Katalog: {0} weitere kostenlose Einträge ergänzt, die die Store-Suche nicht gezeigt hat.', [_fmtNum(add.length)]),
        tag: 'catalog');
    return add.length;
  }

  Future<void> _maybeStartCatalog() async {
    if (!_catalogCache || _catalogRunning || !_usingRealSteam || _holds('scans')) return;
    final firstLoad = _catalog == null;
    final cat = await _ensureCatalog();
    if (!mounted || !_catalogCache || _catalogRunning) return;
    if (firstLoad) _mergeCatalogFreeCandidates();
    final after = catalogRefreshAfter(cacheRuleFor(_cacheRules, 'steam_catalog'));
    if (cat.isDue(refreshAfter: after) && _hasCatalogKey) unawaited(_startCatalogUpdate());
  }

  void _restartProfileScanSoft() {
    if (_profileScanRunning) {
      _profileScanAgain = true;
    } else {
      unawaited(_startProfileScan());
    }
  }

  Future<void> _catalogUpdateClicked({required bool rebuild}) async {
    if (!_hasCatalogKey) {
      _showToast(tr('Der Steam-Katalog braucht deinen Steam-Web-API-Key und deine SteamID64 (Einstellungen → Konto).'));
      return;
    }
    if (rebuild) {
      final ok = await _confirm(
        title: tr('Steam-Katalog neu erstellen?'),
        message: tr(kCatalogRebuildConfirmDe),
        okLabel: tr('Neu erstellen'),
        danger: true,
      );
      if (!ok || !mounted) return;
      _byHandAgain('scans');
      _catalogGen++;
      _catalog?.detach();
      _catalog = null;
      pfDeleteCache(_catalogPath());
      _profileScanGen++;
      _profileCache?.detach();
      _profileCache = null;
      pfDeleteCache(_profileCachePath());
      setState(() {
        _profileStatuses = {};
      });
      _addLog(tr('Steam-Katalog und Profil-Cache gelöscht – alles wird neu aufgebaut.'), tag: 'catalog');
    }
    _byHandAgain('scans');
    if (!_catalogCache) {
      setState(() => _catalogCache = true);
      _saveUiPref({'catalog_cache': true});
    }
    unawaited(_startCatalogUpdate());
    if (rebuild && !_profileScanRunning) unawaited(_startProfileScan());
  }

  Future<void> _startCatalogUpdate() async {
    if (_catalogRunning) return;
    _catalogRunning = true;
    _catalogStop = false;
    final cat = await _ensureCatalog();
    if (!mounted) return;
    final gen = _catalogGen;
    var last = DateTime.fromMillisecondsSinceEpoch(0);
    var phase = kCatPhaseIdle;
    _addLog(tr('Steam-Katalog: lade neue und geänderte Apps …'), tag: 'catalog');
    CatalogProgress prog;
    try {
      prog = await catalogUpdate(cat, _apiKeyCtrl.text, _steamIdCtrl.text,
          shouldStop: () => _disposed || _catalogStop || gen != _catalogGen, onProgress: (pr) {
        // v3.7.1: the counts are in – the Steam-profile check takes the whole catalog now,
        // not only after the (long) store-details phase
        if (phase == kCatPhaseCounts && pr.phase != kCatPhaseCounts && mounted &&
            gen == _catalogGen && _catalogCache) {
          _restartProfileScanSoft();
        }
        phase = pr.phase;
        final now = DateTime.now();
        if (pr.running && now.difference(last).inSeconds < 2) return;
        last = now;
        if (!mounted || gen != _catalogGen) return;
        setState(() => _catalogProg = pr.copy());
      });
    } catch (e) {
      DebugLogger.instance.error('catalog', 'catalog update failed: $e');
      prog = CatalogProgress(phase: kCatPhaseDone, error: kCatErrNetwork);
    }
    _catalogRunning = false;
    if (!mounted) return;
    if (gen != _catalogGen) {
      unawaited(_startCatalogUpdate()); // "rebuild" was pressed while this one ran
      return;
    }
    setState(() => _catalogProg = prog);
    if (prog.error == kCatErrNoKey) {
      _addLog(tr('Der Steam-Katalog braucht deinen Steam-Web-API-Key und deine SteamID64 (Einstellungen → Konto).'), tag: 'catalog');
    } else if (prog.error.isNotEmpty) {
      _addLog(tr('Steam-Katalog: Steam nicht erreichbar – beim nächsten Mal geht es dort weiter, wo es aufgehört hat.'), tag: 'catalog', severity: 'warn');
    } else if (!_catalogStop) {
      _addLog(tr('Steam-Katalog fertig: {0} Apps, {1} mit Achievements ({2} neu oder geändert).',
          [_fmtNum(prog.apps), _fmtNum(prog.withAchievements), _fmtNum(prog.newOrChanged)]), tag: 'catalog');
    }
    // Free Packages: every known count need not be asked again
    unawaited(FreePackagesService.saveAchievementCountsToCache(_cacheDataDir, cat.knownCounts(), onlyMissing: true));
    _appDetailsCache = null; // picks up the catalog as its first source
    _mergeCatalogFreeCandidates();
    _storePictures.refresh();
    if (_catalogCache && !_catalogStop) _restartProfileScanSoft();
  }

  /// v3.6.3: rows of the catalog statistics (also used by tests).
  List<(String, String)> catalogStatsRows() {
    var cat = _catalog;
    if (cat == null) {
      unawaited(_ensureCatalog()); // redraws when it is there
      cat = SteamCatalog(null);
    }
    final st = catalogStats(cat, owned: {for (final g in _games) if (!g.isFamily) g.appid});
    final dec = L10n.decimalSeparator;
    String pct(int part, int whole) =>
        whole == 0 ? _fmtNum(part) : '${_fmtNum(part)} (${(part * 100 / whole).toStringAsFixed(1).replaceAll('.', dec)} %)';
    final rows = <(String, String)>[
      (tr('Apps im Katalog'), _fmtNum(st.apps)),
      (tr('… davon mit Store-Details'), pct(st.withDetails, st.apps)),
      for (final e in st.byKind.entries) ('   ${tr(kCatKindNamesDe[e.key] ?? e.key)}', pct(e.value, st.apps)),
      (tr('Gerade kostenlos (Free-to-Play + 0-€-Angebote)'), _fmtNum(st.freeNow)),
      (tr('Free-to-Play / immer kostenlos'), _fmtNum(st.freeToPlay)),
      (tr('Gerade -100 %-Aktionen'), _fmtNum(st.giveaways)),
      (tr('Gerade im Angebot'), _fmtNum(st.discounted)),
      (tr('Mit Achievements'), pct(st.withAchievements, st.apps)),
      (tr('Achievements auf ganz Steam'), _fmtNum(st.achievementsTotal)),
      (tr('Mit Sammelkarten'), pct(st.withCards, st.apps)),
      (tr('Davon in deiner Bibliothek'), pct(st.owned, st.apps)),
      (tr('Davon deine Spiele mit Achievements'), pct(st.ownedWithAchievements, st.withAchievements)),
    ];
    if (_achCountSteam) {
      final sum = pfSummarize({for (final e in cat.profileCandidates().entries) e.key: e.value}, _profileStatuses);
      rows.add((tr('Steam-Profil-Prüfung erledigt'), pct(sum.checked, sum.checked + sum.open)));
      rows.add((tr('„Steam lernt dieses Spiel noch kennen“'), _fmtNum(sum.limited)));
    }
    final synced = st.syncedAt > 0
        ? DateTime.fromMillisecondsSinceEpoch((st.syncedAt * 1000).round()).toString().substring(0, 16)
        : '–';
    rows.add((tr('Letzter Abgleich der App-Liste'), synced));
    return rows;
  }

  /// v3.6.3: achievements with every free package redeemed (library + Free Packages + catalog).
  AchievementPotential achievementPotentialNow() {
    final owned = <int, (int, int)>{for (final g in _games) if (!g.isFamily) g.appid: (g.achUnlocked, g.achTotal)};
    final free = <(int, String, int)>[for (final f in _freePackages) (f.appid, f.name, f.achievements)];
    final cat = _catalog;
    if (cat != null && cat.apps.isNotEmpty) {
      for (final (appid, _, name) in catalogFreeOfEveryKind(cat)) {
        final e = cat.apps[appid]!;
        free.add((appid, name, e.achievements ?? (e.storeAch == false ? 0 : -1)));
      }
    }
    return achievementPotential(owned, free);
  }

  Beyond? _reachRest;
  Object? _reachKey;
  DateTime _reachAt = DateTime(0);

  /// v4.6.4: library, with every free package, all of Steam. The walk through the catalog is remembered for a minute.
  ReachTable achReachNow() {
    final cat = _catalogCache && (_catalog?.apps.isNotEmpty ?? false) ? _catalog : null;
    final gone = _reachOpts['ach_table_gone'] == true, onlyGames = _reachOpts['ach_table_only_games'] == true;
    final key = (_games.length, _freePackages.length, cat, gone, onlyGames, _profileStatuses.isEmpty);
    if (_reachRest == null || key != _reachKey || DateTime.now().difference(_reachAt).inSeconds >= 60) {
      _reachRest = reachBeyond(
        {for (final g in _games) if (!g.isFamily) g.appid},
        [
          for (final f in _freePackages) (f.appid, f.achievements),
          if (cat != null) for (final (appid, _, _) in catalogFreeOfEveryKind(cat)) (appid, cat.apps[appid]?.achievements ?? -1),
        ],
        cat?.apps ?? const {},
        _profileStatuses,
        gone: gone,
        onlyGames: onlyGames,
        complete: cat?.complete ?? true,
      );
      _reachKey = key;
      _reachAt = DateTime.now();
    }
    return reachTable(
      _reachOpts,
      reachOwn([for (final g in _games) if (!g.isFamily) (g.appid, g.achUnlocked, g.achTotal)], _profileStatuses),
      _reachRest!,
      !_catalogCache ? 'off' : (cat == null ? 'wait' : 'ready'),
      _fmtNum,
      steam: _achCountSteam,
      wholeSteamChecked: _profileScanScope == 'catalog',
    );
  }

  /// v3.6.3: rows of the achievement potential dialog (also used by tests).
  List<(String, String)> achPotentialRows(AchievementPotential pot) {
    final dec = L10n.decimalSeparator;
    return [
      (tr('Deine Achievements (freigeschaltet / gesamt)'), '${_fmtNum(pot.ownedUnlocked)} / ${_fmtNum(pot.ownedTotal)}'),
      (tr('Deine Spiele mit Achievements'), _fmtNum(pot.ownedGames)),
      (tr('Free Packages, die du noch nicht besitzt'), _fmtNum(pot.freeApps)),
      (tr('Davon mit Achievements'), _fmtNum(pot.freeWithAch)),
      (tr('Deren Achievements'), '+${_fmtNum(pot.freeAchievements)}'),
      if (pot.freeUnknown > 0) (tr('Davon Achievement-Zahl noch unbekannt'), _fmtNum(pot.freeUnknown)),
      (tr('Insgesamt möglich (alles eingelöst)'), _fmtNum(pot.total)),
      (tr('Noch freizuschalten'), _fmtNum(pot.open)),
      (tr('Schon freigeschaltet vom Möglichen'), '${(pot.fraction * 100).toStringAsFixed(1).replaceAll('.', dec)} %'),
    ];
  }

  Widget _achPotentialKpi(AppPalette p) {
    final pot = achievementPotentialNow();
    return Tooltip(
      message: tr('Annahme: Jedes Free Package aus der Free-Packages-Liste (und mit ganzem Steam-Katalog jede kostenlose App im Katalog) wird eingelöst, und jedes Achievement darin lässt sich freischalten. Apps, die du schon besitzt, zählen nur einmal.'),
      child: InkWell(
        key: const ValueKey('ach_potential'),
        onTap: () => unawaited(_showAchPotential()),
        child: _miniKpi(p, tr('Möglich mit allen Free Packages'), _fmtNum(pot.total),
            '+${_fmtNum(pot.freeAchievements)} ${tr('aus {0} Free Packages', [_fmtNum(pot.freeWithAch)])}', p.accent),
      ),
    );
  }

  Future<void> _showAchPotential() async {
    final p = AppPalette.of(widget.preset);
    var asked = false;
    await showDialog<void>(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (ctx, setD) {
          if (!asked && _catalogCache && _catalog == null) {
            asked = true; // shows the numbers without the catalog until it is read
            unawaited(_ensureCatalog().then((_) {
              if (ctx.mounted) setD(() {});
            }));
          }
          final pot = achievementPotentialNow();
          TextStyle num() => TextStyle(color: p.text, fontSize: 13, fontFeatures: const [FontFeature.tabularFigures()]);
          Widget line(String a, String b) => Padding(
                padding: const EdgeInsets.symmetric(vertical: 3),
                child: Row(children: [
                  Expanded(child: Text(a, style: TextStyle(color: p.text, fontSize: 13))),
                  Text(b, style: num()),
                ]),
              );
          return AlertDialog(
            backgroundColor: p.surface,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(p.cardRadius),
              side: BorderSide(color: p.cardBorder),
            ),
            title: Text(tr('Achievement-Potenzial mit allen Free Packages'), style: TextStyle(color: p.text)),
            content: SizedBox(
              width: 560,
              child: SingleChildScrollView(
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    for (final (what, count) in achPotentialRows(pot)) line(what, count),
                    if (pot.top.isNotEmpty) ...[
                      const SizedBox(height: 10),
                      Text(tr('Free Packages mit den meisten Achievements:'),
                          style: TextStyle(color: p.muted, fontSize: 12, fontWeight: FontWeight.w600)),
                      for (final (ach, _, name) in pot.top) line(name, _fmtNum(ach)),
                    ],
                    const SizedBox(height: 8),
                    Text(tr('Annahme: Jedes Free Package aus der Free-Packages-Liste (und mit ganzem Steam-Katalog jede kostenlose App im Katalog) wird eingelöst, und jedes Achievement darin lässt sich freischalten. Apps, die du schon besitzt, zählen nur einmal.'),
                        style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
                  ],
                ),
              ),
            ),
            actions: [
              TextButton(onPressed: () => setD(() {}), child: Text(tr('Aktualisieren'))),
              TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Schließen'))),
            ],
          );
        },
      ),
    );
  }

  String _catalogStatusText() {
    if (!_catalogCache) return tr('Aus – nur die Spiele deiner Bibliothek werden geprüft und gecacht.');
    if (!_hasCatalogKey) {
      return tr('Der Steam-Katalog braucht deinen Steam-Web-API-Key und deine SteamID64 (Einstellungen → Konto).');
    }
    final pr = _catalogProg;
    if (_catalogRunning && pr != null && pr.phase == kCatPhaseList) {
      return tr('Lade die App-Liste von Steam: bisher {0} Apps …', [_fmtNum(pr.done)]);
    }
    if (_catalogRunning && pr != null && pr.phase == kCatPhaseDetails) {
      final minutes = (catalogSecondsLeft(pr) / 60).round().clamp(1, 1 << 30);
      return tr('Lese Store-Details: {0} von {1} Apps (noch etwa {2} Min.) …',
          [_fmtNum(pr.done), _fmtNum(pr.total), _fmtNum(minutes)]);
    }
    if (_catalogRunning && pr != null && pr.phase == kCatPhaseCounts) {
      final minutes = (catalogSecondsLeft(pr) / 60).round().clamp(1, 1 << 30);
      return tr('Zähle Achievements: {0} von {1} Apps (noch etwa {2} Min.) …',
          [_fmtNum(pr.done), _fmtNum(pr.total), _fmtNum(minutes)]);
    }
    final cat = _catalog;
    if (cat == null || cat.apps.isEmpty) return tr('Noch nicht geladen – „Katalog aktualisieren“ drücken.');
    // v3.8.9: only the catalog itself here – the profile check has its own two lines (③)
    return tr('Katalog: {0} Apps, davon {1} mit Achievements – vollständig.',
        [_fmtNum(cat.apps.length), _fmtNum(cat.profileCandidates().length)]);
  }

  Duration get _pfDelay => Duration(milliseconds: (_profilePageDelay * 1000).round());

  String _delayText(double v) {
    final t = v == v.roundToDouble() ? '${v.round()}' : '$v';
    return L10n.decimalComma ? t.replaceAll('.', ',') : t;
  }

  String _leftText(double secs) => secs >= 5400
      ? tr('{0} Std.', [_fmtNum((secs / 3600).round())])
      : tr('{0} Min.', [_fmtNum((secs / 60).round())]);

  /// v3.8.9: second line of the profile check – the rest of the Steam catalog (own games excluded).
  String _profileCatalogStatusText() {
    if (!_achCountSteam) return '';
    if (!_catalogCache) return tr('Rest von Steam: wird nicht geprüft – der Steam-Katalog (②) ist aus.');
    if (_profileScanScope != 'catalog') {
      return tr('Rest von Steam: wird nicht geprüft – „nur meine Bibliothek“ ist gewählt.');
    }
    final cat = _catalog;
    if (cat == null || cat.apps.isEmpty) return tr('Rest von Steam: wartet, bis der Steam-Katalog geladen ist.');
    final owned = {for (final g in _games) if (!g.isFamily) g.appid};
    final rest = <int, int?>{
      for (final e in cat.profileCandidates().entries)
        if (!owned.contains(e.key)) e.key: e.value
    };
    final sum = pfSummarize(rest, _profileStatuses);
    if (sum.open == 0) {
      return tr('Rest von Steam: alle {0} Spiele mit Achievements geprüft – {1} zählt Steam nicht.',
          [_fmtNum(sum.total), _fmtNum(sum.limited)]);
    }
    final left = _leftText(pfRemainingSeconds(sum.open, pageDelay: _pfDelay));
    final libOpen = pfSummarize({for (final g in _games) if (g.achTotal > 0) g.appid: g.achTotal}, _profileStatuses).open;
    return libOpen > 0
        ? tr('Rest von Steam: {0} von {1} Spielen geprüft ({2} zählt Steam nicht) · geht weiter, sobald deine Bibliothek durch ist · noch etwa {3}.',
            [_fmtNum(sum.checked), _fmtNum(sum.total), _fmtNum(sum.limited), left])
        : tr('Rest von Steam: {0} von {1} Spielen geprüft ({2} zählt Steam nicht) · noch etwa {3}.',
            [_fmtNum(sum.checked), _fmtNum(sum.total), _fmtNum(sum.limited), left]);
  }

  /// v3.8.9: scope or pause changed – save it and let the running check start again with it.
  void _setProfileScanOptions({String? scope, double? delay}) {
    final newScope = scope == null ? _profileScanScope : normalizeProfileScope(scope);
    final newDelay = delay == null ? _profilePageDelay : normalizeProfilePageDelay(delay);
    _profileDelayCtrl.text = _delayText(newDelay);
    if (newScope == _profileScanScope && newDelay == _profilePageDelay) {
      setState(() {});
      return;
    }
    setState(() {
      _profileScanScope = newScope;
      _profilePageDelay = newDelay;
    });
    _saveUiPref({'profile_scan_scope': newScope, 'profile_page_delay': newDelay});
    DebugLogger.instance.info('profile', 'scope $newScope, page delay $newDelay');
    _restartProfileScanSoft();
  }

  // -- v3.7.4: cache overview (every cache in steam_cache.db) -------------------------

  String _cacheName(String doc) => cacheNameOf(doc);

  static String cacheNameOf(String doc) => doc == kCachePackages ? packagesT('cache_name_$doc') : kKeptDe.containsKey('cache_name_$doc') ? keptT('cache_name_$doc') : tr(const {
        'steam_catalog': 'Steam-Katalog',
        'profile_features_cache': 'Steam-Profil-Prüfung',
        'free_cache': 'Free-Packages-Suche',
        'appdetails_cache': 'Store-Details (Apps)',
        'prices_cache': 'Preise',
        'beat_times': 'Durchspielzeiten',
        'protondb_cache': 'ProtonDB-Noten',
        'store_tags_cache': 'Store-Tags',
        'license_kinds_cache': 'Lizenzarten',
        'ludusavi_manifest': 'Ludusavi-Spielstandpfade',
        'steam_tags': 'Tag-Namen (Store-Suche)',
        'store_bundles': 'Spielepakete',
        'workshop_details': 'Workshop-Namen und -Versionen',
        'ach_extras_cache': 'Freischaltzeiten und weltweite Quoten',
        'changelog_cache': 'Changelog (alle Versionen)',
      }[doc] ??
      doc);

  String _cacheUnitLabel(String unit) => tr(const {
        kCacheUnitAuto: 'Automatisch (wie bisher)',
        kCacheUnitNever: 'Nie (nur von Hand)',
        'minutes': 'Minuten',
        'hours': 'Stunden',
        'days': 'Tage',
      }[unit] ??
      unit);

  String _cacheRuleText(String doc) {
    final rule = cacheRuleFor(_cacheRules, doc);
    if (rule.unit == kCacheUnitAuto || rule.unit == kCacheUnitNever) return _cacheUnitLabel(rule.unit);
    final span = cacheIntervalSeconds(doc, rule) ?? 0;
    var text = tr('alle {0} {1}', [_fmtNum(rule.every), _cacheUnitLabel(rule.unit)]);
    if (span > rule.every * kCacheUnitSeconds[rule.unit]!) {
      text += span >= 86400 && span % 86400 == 0
          ? tr(' (mindestens {0} Tage)', [_fmtNum(span ~/ 86400)]) // v3.8.9: profile check
          : tr(' (mindestens {0} Min.)', [_fmtNum(span ~/ 60)]);
    }
    return text;
  }

  Map<String, bool> _cacheBusy() => {
        'steam_catalog': _catalogRunning,
        'profile_features_cache': _profileScanRunning,
        'free_cache': _scanningFreeStore || _freeRunning,
        'prices_cache': _catalogPricesRunning,
        'ach_extras_cache': _extras.running,
        'library_cache': _loadingSteam,
        'wishlist_cache': _wishBusy,
        'inventory_cache': _marketDesk?.busy.isNotEmpty ?? false,
        kCachePictures: _storePictures.running,
        kCachePackages: _packages.running,
      };

  bool _cacheOverviewBusy = false;
  bool _cacheOverviewAgain = false;

  /// v4.1.0: counted in the background, one look at a time (it reads the whole database).
  Future<void> _refreshCacheOverview() async {
    if (_cacheOverviewBusy) {
      _cacheOverviewAgain = true;
      return;
    }
    _cacheOverviewBusy = true;
    try {
      do {
        _cacheOverviewAgain = false;
        final (info, size, legacy) =
            await CacheStore.overview(CacheDir.of(_cacheDataDir), [for (final d in kCaches) '$d.json']);
        final pictures = await _storePictures.overview();
        _cacheInfo = {...info, if (pictures.isNotEmpty) kCachePictures: pictures};
        _cacheDbSize = size;
        _cacheLegacy = legacy;
      } while (_cacheOverviewAgain && mounted);
    } catch (e) {
      DebugLogger.instance.warn('cache', 'overview failed: $e');
    } finally {
      _cacheOverviewBusy = false;
    }
    if (mounted) setState(() {});
  }

  void _cacheMarkRefreshed(String doc) {
    try {
      CacheStore.setMeta(CacheDir.of(_cacheDataDir), '$kCacheMetaRefreshed$doc',
          (DateTime.now().millisecondsSinceEpoch / 1000).toStringAsFixed(1));
    } catch (_) {}
  }

  double _cacheRefreshedAt(String doc) {
    try {
      return double.tryParse(CacheStore.getMeta(CacheDir.of(_cacheDataDir), '$kCacheMetaRefreshed$doc', '0')) ?? 0;
    } catch (_) {
      return 0;
    }
  }

  /// Rules that act through the caches' own timers (the age of profile answers).
  void _applyCacheRules() {
    _profileCache?.maxAge = cacheMaxAge(cacheRuleFor(_cacheRules, 'profile_features_cache'), 'profile_features_cache');
  }

  Future<void> _setCacheRule(String doc, String unit, int every) async {
    final rule = CacheRule.from({'unit': unit, 'every': every});
    final rules = normalizeCacheRules({..._cacheRules, doc: rule.toJson()});
    if (jsonEncode(rules) == jsonEncode(normalizeCacheRules(_cacheRules))) return;
    setState(() => _cacheRules = rules);
    await ConfigStore.savePatch({'cache_refresh': rules});
    if (kCacheUnitSeconds.containsKey(rule.unit)) _cacheMarkRefreshed(doc); // count from now, no burst
    DebugLogger.instance.info('cache', 'rule $doc: ${rule.unit} ${rule.every}');
    _applyCacheRules();
    _refreshCacheOverview();
  }

  /// Every minute: refresh the caches whose rule is due (only complete, idle caches).
  void _cacheTick() {
    if (_disposed || _holds('scans')) return;
    try {
      if (_cacheRules.isNotEmpty) {
        final refreshed = <String, double>{};
        for (final doc in _cacheRules.keys) {
          final stamp = _cacheRefreshedAt(doc);
          if (stamp <= 0 && kCacheUnitSeconds.containsKey(cacheRuleFor(_cacheRules, doc).unit)) {
            _cacheMarkRefreshed(doc); // first look: count from now
          }
          refreshed[doc] = stamp;
        }
        final complete = {'steam_catalog': _catalog != null && _catalog!.complete};
        for (final doc in dueCaches(_cacheRules, refreshed, complete: complete, busy: _cacheBusy())) {
          DebugLogger.instance.info('cache', '$doc: refresh by rule');
          unawaited(_refreshCache(doc, manual: false));
        }
      }
      unawaited(_maybeStartCatalogPrices());
    } catch (e) {
      DebugLogger.instance.warn('cache', 'timer: $e');
    }
  }

  void _forgetCacheObjects(String doc) {
    switch (doc) {
      case 'appdetails_cache':
        _appDetailsCache = null;
      case 'profile_features_cache':
        _profileScanGen++;
        _profileCache?.detach();
        _profileCache = null;
        _profileStatuses = {};
      case 'steam_catalog':
        _catalogGen++;
        _catalogStop = true;
        _catalog?.detach();
        _catalog = null;
      case 'prices_cache':
        _catalogPricesStop = true;
      case 'ludusavi_manifest':
        _ludManifest = null;
      case 'ach_extras_cache':
        _extras.forget();
      case 'store_bundles':
        BdShelf.forget();
      case kCachePackages:
        _packages.forget();
      case 'inventory_cache':
        // the open list goes too: what is shown must not be written back
        if (_marketDesk?.busy.isEmpty ?? false) _marketDesk = null;
    }
  }

  /// Refresh one cache the way that fits it (see [kCacheAction]). True when something started.
  Future<bool> _refreshCache(String doc, {bool manual = true}) async {
    final action = kCacheAction[doc];
    final dir = CacheDir.of(_cacheDataDir);
    if (manual) _byHandAgain('scans');
    _cacheMarkRefreshed(doc);
    switch (action) {
      case kCacheActionCatalog:
        if (manual) {
          await _catalogUpdateClicked(rebuild: false);
          return true;
        }
        if (!_catalogCache || !_hasCatalogKey) return false;
        unawaited(_startCatalogUpdate());
        return true;
      case kCacheActionProfile:
        final cache = await _ensureProfileCache();
        if (manual) {
          cache.expireAll();
          cache.save();
        }
        _restartProfileScanSoft();
        return true;
      case kCacheActionFree:
        if (_scanningFreeStore || _freeRunning) return false;
        // v3.7.7: keep the list, walk the Store again and add what is new
        unawaited(_startFreeStoreScan(tr('Cache-Regel')));
        return true;
      case kCacheActionLudusavi:
        if (!manual && !_ludOpts.enabled) return false;
        return _ludUpdate();
      case kCacheActionLibrary:
        if (_loadingSteam || !_usingRealSteam) return false;
        unawaited(_loadRealSteamLibrary(silentIfEmpty: !manual));
        return true;
      case kCacheActionWishlist:
        if (_wishBusy || !_usingRealSteam) return false;
        unawaited(_runWishlistCheck());
        return true;
      case kCacheActionPictures:
        await _storePictures.lookAgain();
        CoverCache.instance.forget();
        return true;
      case kCacheActionPackages:
        if (!manual) return false; // a walk that is due by its rule starts by itself
        if (_pkgOpts['pkgs_on'] != true) {
          _showToast(packagesT('pk_off'));
          return false;
        }
        _startPackages();
        return true;
    }
    // caches that fill themselves on demand: keep them, mark every entry old (v3.7.7) –
    // the next use asks Steam again; only "Löschen" empties a cache
    _forgetCacheObjects(doc);
    CacheStore.expire('$dir${Platform.pathSeparator}$doc.json');
    return true;
  }

  Future<void> _onCacheRefresh(String doc) async {
    if (await _refreshCache(doc)) _addLog(tr('Cache „{0}“ wird aktualisiert.', [_cacheName(doc)]), tag: 'cache');
    Timer(const Duration(milliseconds: 1500), _refreshCacheOverview);
  }

  Future<void> _onCacheRefreshAll() async {
    final ok = await _confirm(
      title: tr('Alle Caches aktualisieren?'),
      message: tr('Jeder Cache wird so erneuert, wie es zu ihm passt: der Katalog holt Neues, die Profil-Prüfung läuft neu, die Free-Packages-Suche geht den Store erneut durch und ergänzt Neues (die Liste bleibt), die übrigen Caches behalten ihre Einträge, gelten aber als alt. Gelöscht wird nichts. Das kann eine Weile dauern.'),
      okLabel: tr('Aktualisieren'),
    );
    if (!ok || !mounted) return;
    var started = 0;
    for (final doc in kCacheTable) {
      if (await _refreshCache(doc)) started++;
    }
    _addLog(tr('{0} Caches werden aktualisiert.', [started]), tag: 'cache');
    Timer(const Duration(milliseconds: 1500), _refreshCacheOverview);
  }

  /// Asks with the number and the size; the bulk loader is off afterwards, or it would start again at once.
  Future<void> _deletePictures() async {
    final s = _storePictures.status;
    final ok = await _confirm(
        title: storePictureT('spic_title'),
        message: storePictureT('spic_delete_ask', {'files': _fmtNum(s.files), 'size': describeBytes(s.size)}),
        okLabel: tr('Löschen'),
        danger: true);
    if (!ok || !mounted) return;
    _storePicturesChanged({..._spicOpts, 'spic_on': false, 'spic_paused': false});
    try {
      await _storePictures.delete();
      _showToast(storePictureT('spic_deleted'));
    } catch (e) {
      _showToast('$e');
    }
    _refreshCacheOverview();
  }

  Future<void> _onCacheDelete(String doc) async {
    if (doc == kCachePictures) return _deletePictures();
    final name = _cacheName(doc);
    final ok = await _confirm(
      title: tr('Cache löschen?'),
      message: doc == kCachePackages
          ? packagesT('pk_delete_ask')
          : tr('„{0}“ wird aus steam_cache.db gelöscht. Er baut sich beim nächsten Gebrauch neu auf.', [name]),
      okLabel: tr('Löschen'),
      danger: true,
    );
    if (!ok || !mounted) return;
    final dir = CacheDir.of(_cacheDataDir);
    _forgetCacheObjects(doc);
    CacheStore.delete('$dir${Platform.pathSeparator}$doc.json');
    CacheStore.vacuum(dir);
    if (doc == 'free_cache') setState(() => _freePackages = []);
    DebugLogger.instance.info('cache', '$doc deleted by user');
    _addLog(tr('Cache „{0}“ gelöscht.', [name]), tag: 'cache');
    _refreshCacheOverview();
  }

  Future<void> _onCacheDeleteCatalog() async {
    final ok = await _confirm(
      title: tr('Katalog löschen?'),
      message: tr('Der Steam-Katalog wird gelöscht und Platz frei. Ist der Katalog-Cache an, baut er sich beim nächsten Start neu auf – wer nur im Arbeitsspeicher arbeiten will, stellt oben „Nur Arbeitsspeicher“ ein.'),
      okLabel: tr('Katalog löschen'),
      danger: true,
    );
    if (!ok || !mounted) return;
    final dir = CacheDir.of(_cacheDataDir);
    _forgetCacheObjects('steam_catalog');
    CacheStore.delete(_catalogPath());
    CacheStore.vacuum(dir);
    DebugLogger.instance.info('cache', 'catalog deleted by user');
    _addLog(tr('Cache „{0}“ gelöscht.', [_cacheName('steam_catalog')]), tag: 'cache');
    _refreshCacheOverview();
  }

  Future<void> _onCacheDeleteAll() async {
    final ok = await _confirm(
      title: tr('Alle Caches löschen?'),
      message: tr('Alle Caches in steam_cache.db werden gelöscht (Katalog, Profil-Prüfung, Free-Packages-Suche, Store-Details, Preise, Tags, Lizenzarten). Deine Einstellungen, Logins und Listen bleiben.'),
      okLabel: tr('Alle löschen'),
      danger: true,
    );
    if (!ok || !mounted) return;
    final dir = CacheDir.of(_cacheDataDir);
    for (final doc in kCaches) {
      _forgetCacheObjects(doc);
      CacheStore.delete('$dir${Platform.pathSeparator}$doc.json'); // left-over JSON files too
    }
    final n = CacheStore.deleteAll(dir);
    setState(() => _freePackages = []);
    DebugLogger.instance.info('cache', 'all caches deleted by user ($n)');
    _addLog(tr('Alle Caches gelöscht ({0} Einträge).', [_fmtNum(n)]), tag: 'cache');
    _refreshCacheOverview();
  }

  void _savePendingCaches() {
    try {
      _catalog?.save();
      _profileCache?.save();
    } catch (_) {}
  }

  /// Export as readable JSON into `<cache folder>\export\<cache>.json`.
  Future<void> _onCacheExport(String doc) async {
    _savePendingCaches();
    final dir = CacheDir.of(_cacheDataDir);
    final sep = Platform.pathSeparator;
    final outDir = Directory('$dir${sep}export');
    final target = '${outDir.path}$sep$doc.json';
    try {
      outDir.createSync(recursive: true);
      final ok = CacheStore.exportJson('$dir$sep$doc.json', target);
      if (!ok) {
        _showToast(tr('Dieser Cache ist leer – nichts zu exportieren.'));
        return;
      }
    } catch (e) {
      _showToast(tr('Export fehlgeschlagen: {0}', ['$e']));
      return;
    }
    _addLog(tr('Cache als JSON exportiert: {0}', [target]), tag: 'cache');
    _showToast(tr('📤 Exportiert: {0}', [target]));
    _openFolder(outDir.path);
  }

  Future<void> _onCacheStorage(String value) async {
    value = normalizeCacheStorage(value);
    if (value == _cacheStorage) return;
    final memory = value == kCacheStorageMemory;
    var deleteFile = false;
    if (memory) {
      final choice = await showDialog<String>(
        context: context,
        builder: (ctx) {
          final p = AppPalette.of(widget.preset);
          return AlertDialog(
            backgroundColor: p.surface,
            title: Text(tr('Nur im Arbeitsspeicher arbeiten?'), style: TextStyle(color: p.text)),
            content: SizedBox(
              width: 460,
              child: Text(
                  tr('Ab jetzt schreibt die App keinen Cache mehr auf die Platte; bei jedem Start baut sich alles neu auf (auch der Fortschritt der Steam-Profil-Prüfung). Soll die vorhandene steam_cache.db gelöscht werden, um Platz zu sparen?'),
                  style: TextStyle(color: p.muted, fontSize: 13, height: 1.4)),
            ),
            actions: [
              TextButton(onPressed: () => Navigator.of(ctx).pop(''), child: Text(tr('Abbrechen'))),
              TextButton(onPressed: () => Navigator.of(ctx).pop('keep'), child: Text(tr('Datei behalten'))),
              ElevatedButton(
                style: ElevatedButton.styleFrom(backgroundColor: p.danger, foregroundColor: p.bg),
                onPressed: () => Navigator.of(ctx).pop('delete'),
                child: Text(tr('Datei löschen')),
              ),
            ],
          );
        },
      );
      if (choice == null || choice.isEmpty || !mounted) return;
      deleteFile = choice == 'delete';
    }
    _savePendingCaches();
    try {
      CacheStore.switchStorage(CacheDir.of(_cacheDataDir), memory, deleteFile: deleteFile);
    } catch (e) {
      _showToast('$e');
      return;
    }
    setState(() => _cacheStorage = value);
    await ConfigStore.savePatch({'cache_storage': value});
    DebugLogger.instance.info('cache', 'storage -> $value (file deleted: $deleteFile)');
    _addLog(
        memory
            ? tr('Caches liegen jetzt nur im Arbeitsspeicher.')
            : tr('Caches liegen jetzt wieder in steam_cache.db.'),
        tag: 'cache');
    _refreshCacheOverview();
  }

  Future<void> _onCatalogPricesToggle(bool on) async {
    setState(() => _catalogPrices = on);
    await ConfigStore.savePatch({'catalog_prices': on});
    if (on) {
      _byHandAgain('scans');
      unawaited(_maybeStartCatalogPrices());
    } else {
      _catalogPricesStop = true;
    }
  }

  /// Fill prices_cache for every paid app of the catalog, slowly, once a day at most.
  Future<void> _maybeStartCatalogPrices() async {
    final cat = _catalog;
    if (_holds('scans') || !_catalogPrices || _catalogPricesRunning || cat == null || !cat.complete || _catalogRunning) return;
    final now = DateTime.now().millisecondsSinceEpoch / 1000;
    final last = _cacheRefreshedAt('catalog_prices');
    if (last > 0 && now - last < PriceTarget.cacheMaxAge) return;
    final itad = _userConfig.itadKey.trim();
    _catalogPricesRunning = true; // the read below takes a moment
    Map<int, StorePrice> have = {};
    try {
      have = await PriceTarget.loadWholeCache(_cacheDataDir);
    } catch (_) {}
    _catalogPricesRunning = false;
    if (_disposed || !_catalogPrices || _holds('scans')) return;
    final fresh = {
      for (final e in have.entries)
        if (now - e.value.fetched < PriceTarget.cacheMaxAge && (e.value.lowestCents != null || itad.isEmpty)) e.key
    };
    final todo = [for (final a in catalogPriceApps(cat.apps, have.keys)) if (!fresh.contains(a)) a];
    if (todo.isEmpty) {
      _cacheMarkRefreshed('catalog_prices');
      return;
    }
    final source = itad.isNotEmpty ? PriceTarget.sourceLowest : PriceTarget.sourceRegular;
    _catalogPricesRunning = true;
    _catalogPricesStop = false;
    DebugLogger.instance.info('cache', 'catalog prices: ${todo.length} apps ($source)');
    var done = 0;
    try {
      for (var start = 0; start < todo.length; start += kCatalogPriceChunk) {
        if (_disposed || _catalogPricesStop || !_catalogPrices) break;
        final chunk = todo.sublist(start, math.min(todo.length, start + kCatalogPriceChunk));
        await PriceTarget.refreshPrices(chunk, _cacheDataDir,
            source: source,
            country: _userConfig.priceCountry,
            itadKey: itad,
            log: (m) => DebugLogger.instance.debug('cache', m));
        done += chunk.length;
        await Future<void>.delayed(const Duration(milliseconds: kCatalogPricePauseMs));
      }
    } catch (e) {
      DebugLogger.instance.warn('cache', 'catalog prices: $e');
    }
    _catalogPricesRunning = false;
    if (done >= todo.length) _cacheMarkRefreshed('catalog_prices');
    DebugLogger.instance.info('cache', 'catalog prices: $done of ${todo.length} apps');
    if (!_disposed) _refreshCacheOverview();
  }

  /// The cache overview of the settings card (v3.7.4).
  List<Widget> _cacheOverviewWidgets(AppPalette p) {
    final busy = _cacheBusy();
    final rule = cacheRuleFor(_cacheRules, _cacheSel);
    final dir = CacheDir.of(_cacheDataDir);
    final dbFile = CacheStore.dbPath(dir);
    var where = CacheStore.memoryOnly
        ? tr('nur im Arbeitsspeicher')
        : tr('{0} in {1}', [describeBytes(_cacheDbSize), dbFile]);
    if (_cacheLegacy > 0) where += tr(' • {0} alte JSON-Datei(en) werden beim nächsten Gebrauch übernommen', [_cacheLegacy]);
    // v3.7.6: the SQLite inside the app (compiled from third_party/sqlite, always the newest)
    where += tr(' • SQLite {0} · Datenbank-Format {1}', [CacheStore.sqliteVersion, CacheStore.schemaVersion]);
    final small = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    final head = TextStyle(color: p.muted, fontSize: 11, fontWeight: FontWeight.w700);
    Widget cell(String t, {int flex = 2, TextAlign align = TextAlign.left, Color? color, FontWeight? w}) => Expanded(
        flex: flex,
        child: Text(t,
            textAlign: align,
            overflow: TextOverflow.ellipsis,
            style: TextStyle(color: color ?? p.text, fontSize: 12, fontWeight: w)));
    return [
      const SizedBox(height: 10),
      Wrap(
        spacing: 8,
        runSpacing: 6,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          Text(tr('Speicherort:'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
          for (final item in [
            (kCacheStorageFile, tr('Datei (steam_cache.db)')),
            (kCacheStorageMemory, tr('Nur Arbeitsspeicher')),
          ])
            ChoiceChip(
              key: ValueKey('cache_storage_${item.$1}'),
              label: Text(item.$2, style: const TextStyle(fontSize: 11.5)),
              selected: _cacheStorage == item.$1,
              onSelected: (_) => unawaited(_onCacheStorage(item.$1)),
            ),
        ],
      ),
      const SizedBox(height: 4),
      Text(
          tr('Alle Caches liegen in einer Datei, steam_cache.db (SQLite), im selben Format. Mit „Nur Arbeitsspeicher“ landet nichts auf der Platte; nach jedem Start baut sich alles neu auf.'),
          style: small),
      // ② the whole Steam catalog
      _cacheSectionTitle(p, tr('② Steam-Katalog – alle Apps auf Steam')),
      Wrap(
        spacing: 8,
        runSpacing: 8,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          _miniToggleChip(p, tr('Ganzen Steam-Katalog cachen (alle Apps auf Steam, nicht nur meine Bibliothek)'),
              _catalogCache, (v) {
            setState(() => _catalogCache = v);
            _saveUiPref({'catalog_cache': v});
            if (v) {
              _byHandAgain('scans');
              unawaited(_maybeStartCatalog());
              _restartProfileScanSoft();
            } else {
              _catalogStop = true;
            }
          }),
          TextButton(
            key: const ValueKey('catalog_update'),
            onPressed: () => unawaited(_catalogUpdateClicked(rebuild: false)),
            child: Text(tr('Katalog aktualisieren'), style: TextStyle(color: p.accent, fontSize: 12)),
          ),
          TextButton(
            key: const ValueKey('catalog_rebuild'),
            onPressed: () => unawaited(_catalogUpdateClicked(rebuild: true)),
            child: Text(tr('Katalog neu erstellen …'), style: TextStyle(color: p.accent, fontSize: 12)),
          ),
        ],
      ),
      const SizedBox(height: 4),
      Text(_catalogStatusText(), key: const ValueKey('catalog_status'), style: TextStyle(color: p.text, fontSize: 12)),
      const SizedBox(height: 4),
      Text(tr(kCatalogHintDe, [CacheDir.of(_cacheDataDir)]), style: small),
      SwitchListTile(
        key: const ValueKey('catalog_prices'),
        contentPadding: EdgeInsets.zero,
        activeThumbColor: p.accent,
        title: Text(tr('Preise (aktuell + historisch tiefster) für den ganzen Katalog speichern'),
            style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w600)),
        value: _catalogPrices,
        onChanged: (v) => unawaited(_onCatalogPricesToggle(v)),
      ),
      Text(
          tr('Holt langsam (200 Apps, dann 2 Sekunden Pause) für jede kostenpflichtige App des Katalogs den Preis, höchstens einmal am Tag. Den historisch tiefsten Preis gibt es nur mit IsThereAnyDeal-Key. Braucht den fertigen Steam-Katalog.'),
          style: small),
      _cacheSectionTitle(p, packagesT('pk_title')),
      PackagesCard(
        palette: p,
        options: _pkgOpts,
        catalog: _packages,
        confirm: (title, text, {danger = false}) => _confirm(title: title, message: text, danger: danger),
        onStart: _startPackages,
        onDelete: () => unawaited(_onCacheDelete(kCachePackages)),
        onChanged: _packagesChanged,
      ),
      // ③ the Steam-profile check: ONE run, own library first, then the rest of the catalog
      _cacheSectionTitle(p, tr('③ Steam-Profil-Prüfung – welche Spiele das Steam-Profil mitzählt')),
      Wrap(
        spacing: 8,
        runSpacing: 6,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          Text(tr('Prüfen:'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
          for (final item in [
            ('library', tr('nur meine Bibliothek')),
            ('catalog', tr('erst meine Bibliothek, dann den Rest des Steam-Katalogs (empfohlen)')),
          ])
            ChoiceChip(
              key: ValueKey('profile_scope_${item.$1}'),
              label: Text(item.$2, style: const TextStyle(fontSize: 11.5)),
              selected: _profileScanScope == item.$1,
              onSelected: (_) => _setProfileScanOptions(scope: item.$1),
            ),
        ],
      ),
      const SizedBox(height: 6),
      Text(_profileStatusText(), key: const ValueKey('profile_scan_status'), style: TextStyle(color: p.text, fontSize: 12)),
      if (_profileCatalogStatusText().isNotEmpty) ...[
        const SizedBox(height: 2),
        Text(_profileCatalogStatusText(),
            key: const ValueKey('profile_catalog_status'), style: TextStyle(color: p.text, fontSize: 12)),
      ],
      Align(
        alignment: AlignmentDirectional.centerStart,
        child: TextButton(
          key: const ValueKey('profile_rescan'),
          onPressed: _restartProfileScan,
          child: Text(tr('Prüfung neu starten …'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
      ),
      Text(
          tr('Das ist EINE Prüfung in zwei Etappen, nicht zwei Prüfungen gleichzeitig: erst deine eigenen Spiele (erste Zeile), dann alle anderen Spiele auf Steam mit Achievements (zweite Zeile) – wie eine Volkszählung, die zuerst deine Straße zählt und danach den Rest des Landes. Die zweite Etappe braucht nur die Katalog-Statistik und das Achievement-Potenzial der Free Packages; für die Profil-Zahl im Achievements-Reiter reicht „nur meine Bibliothek“. Antworten gelten mindestens 7 Tage als frisch, auch wenn eine kürzere Aktualisierungsregel eingestellt ist – sonst finge die Prüfung wieder bei deiner Bibliothek an, bevor sie je beim Rest von Steam ankommt.'),
          style: small),
      const SizedBox(height: 4),
      Text(tr(kPfScanHintDe), style: small),
      // ④ catalog statistics, right here instead of an extra window
      Theme(
        data: Theme.of(context).copyWith(dividerColor: Colors.transparent),
        child: ExpansionTile(
          key: const ValueKey('catalog_stats_tile'),
          tilePadding: EdgeInsets.zero,
          childrenPadding: const EdgeInsets.only(bottom: 6),
          expandedCrossAxisAlignment: CrossAxisAlignment.start,
          iconColor: p.accent,
          collapsedIconColor: p.muted,
          title: Text(tr('④ Katalog-Statistik'),
              style: TextStyle(color: p.text, fontSize: 13.5, fontWeight: FontWeight.w800)),
          children: [
            if (!_catalogCache)
              Text(tr('Aus – nur die Spiele deiner Bibliothek werden geprüft und gecacht.'), style: small)
            else ...[
              for (final (what, count) in catalogStatsRows())
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 2),
                  child: Row(children: [
                    Expanded(child: Text(what, style: TextStyle(color: p.text, fontSize: 12))),
                    Text(count,
                        style: TextStyle(color: p.text, fontSize: 12, fontFeatures: const [FontFeature.tabularFigures()])),
                  ]),
                ),
              const SizedBox(height: 4),
              Text(tr('Alles stammt aus steam_catalog.json im Cache-Ordner. Preise und Rabatte sind die des deutschen Stores und werden einmal am Tag neu gelesen.'),
                  style: small),
            ],
            Wrap(spacing: 8, children: [
              TextButton(
                onPressed: () => setState(() {}),
                child: Text(tr('Aktualisieren'), style: TextStyle(color: p.accent, fontSize: 12)),
              ),
              TextButton(
                onPressed: () => unawaited(_showAchPotential()),
                child: Text(tr('Achievement-Potenzial …'), style: TextStyle(color: p.accent, fontSize: 12)),
              ),
            ]),
          ],
        ),
      ),
      // ⑤ every cache in one table, with what the selected one is for
      _cacheSectionTitle(p, tr('⑤ Alle Caches im Überblick (Zeile anklicken für eine Erklärung)')),
      const SizedBox(height: 8),
      Row(children: [
        cell(tr('Cache'), flex: 4, color: p.muted, w: FontWeight.w700),
        cell(tr('Einträge'), align: TextAlign.right, color: p.muted, w: FontWeight.w700),
        cell(tr('Größe'), align: TextAlign.right, color: p.muted, w: FontWeight.w700),
        cell(tr('Geändert'), align: TextAlign.right, color: p.muted, w: FontWeight.w700),
        const SizedBox(width: 10),
        cell(tr('Aktualisieren'), flex: 4, color: p.muted, w: FontWeight.w700),
      ]),
      DefaultTextStyle(
        style: head,
        child: Column(children: [
          for (final doc in kCacheTable)
            InkWell(
              key: ValueKey('cache_row_$doc'),
              onTap: () => setState(() {
                _cacheSel = doc;
                _cacheEveryCtrl.text = '${cacheRuleFor(_cacheRules, doc).every}';
              }),
              child: Container(
                padding: const EdgeInsets.symmetric(vertical: 5, horizontal: 4),
                decoration: BoxDecoration(
                  color: _cacheSel == doc ? p.accent.withValues(alpha: 0.15) : null,
                  borderRadius: BorderRadius.circular(6),
                ),
                child: Row(children: [
                  cell(_cacheName(doc), flex: 4, w: FontWeight.w600),
                  cell(_cacheInfo[doc] == null ? '–' : _fmtNum((_cacheInfo[doc]!['rows'] ?? 0).toInt()),
                      align: TextAlign.right),
                  cell(_cacheInfo[doc] == null ? '–' : describeBytes((_cacheInfo[doc]!['bytes'] ?? 0).toInt()),
                      align: TextAlign.right),
                  cell(
                      busy[doc] == true
                          ? tr('läuft …')
                          : (cacheAgeText((_cacheInfo[doc]?['updated_at'] ?? 0).toDouble()).isEmpty
                              ? '–'
                              : cacheAgeText((_cacheInfo[doc]?['updated_at'] ?? 0).toDouble())),
                      align: TextAlign.right,
                      color: busy[doc] == true ? p.accentSecondary : null),
                  const SizedBox(width: 10),
                  cell(_cacheRuleText(doc), flex: 4, color: p.muted),
                ]),
              ),
            ),
        ]),
      ),
      const SizedBox(height: 6),
      Text('${_cacheName(_cacheSel)}: ${_cacheDesc(_cacheSel)}',
          key: const ValueKey('cache_desc'), style: TextStyle(color: p.accent, fontSize: 12, height: 1.35)),
      const SizedBox(height: 6),
      Text(tr('{0} Caches • {1}', [_cacheInfo.length, where]),
          key: const ValueKey('cache_summary'), style: TextStyle(color: p.accentSecondary, fontSize: 12)),
      // Advanced (folded): refresh rules, single-cache buttons, page pause, SQLite details
      Theme(
        data: Theme.of(context).copyWith(dividerColor: Colors.transparent),
        child: ExpansionTile(
          key: const ValueKey('cache_advanced'),
          tilePadding: EdgeInsets.zero,
          expandedCrossAxisAlignment: CrossAxisAlignment.start,
          iconColor: p.accent,
          collapsedIconColor: p.muted,
          title: Text(tr('Erweitert: Aktualisierungsregeln, einzelne Caches, Tempo'),
              style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
          children: [
      const SizedBox(height: 8),
      Wrap(
        spacing: 8,
        runSpacing: 6,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          Text(tr('„{0}“ aktualisieren:', [_cacheName(_cacheSel)]),
              style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
          DropdownButton<String>(
            key: const ValueKey('cache_rule_unit'),
            value: rule.unit,
            dropdownColor: p.surface,
            style: TextStyle(color: p.text, fontSize: 12.5),
            items: [for (final u in kCacheUnits) DropdownMenuItem(value: u, child: Text(_cacheUnitLabel(u)))],
            // the pictures have a file and rules of their own, just below
            onChanged: _cacheSel == kCachePictures ? null : (u) {
              if (u == null) return;
              unawaited(_setCacheRule(_cacheSel, u, int.tryParse(_cacheEveryCtrl.text.trim()) ?? rule.every));
            },
          ),
          if (kCacheUnitSeconds.containsKey(rule.unit))
            SizedBox(
              width: 70,
              child: TextField(
                key: const ValueKey('cache_rule_every'),
                controller: _cacheEveryCtrl,
                keyboardType: TextInputType.number,
                style: TextStyle(color: p.text, fontSize: 12.5),
                decoration: InputDecoration(isDense: true, labelText: tr('alle')),
                onSubmitted: (v) => unawaited(_setCacheRule(_cacheSel, rule.unit, int.tryParse(v.trim()) ?? rule.every)),
              ),
            ),
        ],
      ),
      const SizedBox(height: 6),
      Wrap(spacing: 8, runSpacing: 8, children: [
        OutlinedButton.icon(
          key: const ValueKey('cache_refresh_btn'),
          onPressed: () => unawaited(_onCacheRefresh(_cacheSel)),
          icon: const Icon(Icons.refresh_rounded, size: 15),
          label: Text(tr('Aktualisieren'), style: const TextStyle(fontSize: 12)),
        ),
        OutlinedButton.icon(
          key: const ValueKey('cache_delete_btn'),
          onPressed: () => unawaited(_onCacheDelete(_cacheSel)),
          style: OutlinedButton.styleFrom(foregroundColor: p.warning),
          icon: const Icon(Icons.delete_outline_rounded, size: 15),
          label: Text(tr('Löschen'), style: const TextStyle(fontSize: 12)),
        ),
        OutlinedButton.icon(
          key: const ValueKey('cache_export_btn'),
          onPressed: _cacheSel == kCachePictures ? null : () => unawaited(_onCacheExport(_cacheSel)),
          icon: const Icon(Icons.file_download_outlined, size: 15),
          label: Text(tr('Als JSON exportieren'), style: const TextStyle(fontSize: 12)),
        ),
      ]),
      const SizedBox(height: 8),
      Wrap(spacing: 8, runSpacing: 8, children: [
        OutlinedButton(
          onPressed: () => unawaited(_onCacheRefreshAll()),
          child: Text(tr('Alle aktualisieren'), style: const TextStyle(fontSize: 12)),
        ),
        OutlinedButton(
          onPressed: () => unawaited(_onCacheDeleteAll()),
          style: OutlinedButton.styleFrom(foregroundColor: p.danger),
          child: Text(tr('Alle löschen'), style: const TextStyle(fontSize: 12)),
        ),
        OutlinedButton(
          key: const ValueKey('cache_delete_catalog_btn'),
          onPressed: () => unawaited(_onCacheDeleteCatalog()),
          style: OutlinedButton.styleFrom(foregroundColor: p.danger),
          child: Text(tr('Katalog löschen'), style: const TextStyle(fontSize: 12)),
        ),
        OutlinedButton(
          onPressed: _refreshCacheOverview,
          child: Text(tr('Übersicht neu laden'), style: const TextStyle(fontSize: 12)),
        ),
      ]),
      const SizedBox(height: 4),
      Text(
          tr('Ein eigener Takt gilt erst, wenn der Cache fertig ist und gerade nichts läuft. Zum Schutz vor Steam-Sperren gibt es eine Untergrenze: 60 Minuten für Katalog, Profil-Prüfung und Free-Packages-Suche, 15 Minuten für den Rest.'),
          style: small),
      const SizedBox(height: 4),
      Text(tr('Ausnahme: Die Steam-Profil-Prüfung behält ihre Antworten mindestens 7 Tage, egal was die Regel sagt – ein kompletter Durchlauf durch den Katalog dauert etwa zwei Tage.'),
          style: small),
      const SizedBox(height: 10),
      Wrap(
        spacing: 8,
        runSpacing: 6,
        crossAxisAlignment: WrapCrossAlignment.center,
        children: [
          Text(tr('Pause zwischen zwei Store-Seiten der Profil-Prüfung (Sekunden, empfohlen: 2):'),
              style: TextStyle(color: p.text, fontSize: 12.5)),
          SizedBox(
            width: 70,
            child: TextField(
              key: const ValueKey('profile_page_delay'),
              controller: _profileDelayCtrl,
              keyboardType: const TextInputType.numberWithOptions(decimal: true),
              style: TextStyle(color: p.text, fontSize: 12.5),
              decoration: const InputDecoration(isDense: true),
              onSubmitted: (v) => _setProfileScanOptions(delay: double.tryParse(v.trim().replaceAll(',', '.'))),
            ),
          ),
        ],
      ),
      const SizedBox(height: 4),
      Text(tr('Kürzer = schneller, aber Steam antwortet früher mit „zu viele Anfragen“, und dann muss die App sowieso 60 Sekunden warten. Länger = schonender. 2 Sekunden (plus etwa eine halbe Sekunde Ladezeit) ≈ 1.400 Spiele pro Stunde, etwa zwei Tage für den ganzen Katalog.'),
          style: small),
      const SizedBox(height: 4),
      Text(
          tr('Zum Ansehen und Durchsuchen: steam_cache.db mit „DB Browser for SQLite“ (kostenlos) öffnen – {0}. Anleitung im Wiki.', [dbFile]),
          style: small),
          ],
        ),
      ),
    ];
  }

  Widget _cacheSectionTitle(AppPalette p, String text) => Padding(
        padding: const EdgeInsets.only(top: 14, bottom: 6),
        child: Text(text, style: TextStyle(color: p.text, fontSize: 13.5, fontWeight: FontWeight.w800)),
      );

  /// v3.8.9: what a cache is for, when it fills and what a rule does to it.
  String _cacheDesc(String doc) => doc == kCachePackages ? packagesT('cache_desc_$doc') : kKeptDe.containsKey('cache_desc_$doc') ? keptT('cache_desc_$doc') : tr({
        'ach_extras_cache': kExtrasDe['cache_desc_ach_extras_cache']!,
        'store_bundles': kPacksDe['cache_desc_store_bundles']!,
        'changelog_cache': kUpdateDe['cache_desc_changelog_cache']!,
        for (final doc in const ['protondb_cache', 'steam_tags', 'workshop_details']) doc: kFactsDe['cache_desc_$doc']!,
        'steam_catalog':
            'eine Liste aller Apps auf Steam mit Typ, Preis und Anzahl der Achievements. Füllt sich im Hintergrund (②): beim ersten Mal etwa eine halbe Stunde, danach nur neue und geänderte Apps. Free Packages und die Statistik lesen daraus.',
        'profile_features_cache':
            'eine Antwort pro Spiel: Zählt das Steam-Profil seine Achievements mit oder nicht („Steam lernt dieses Spiel noch kennen“). Füllt die Profil-Prüfung (③), eine Store-Seite nach der anderen; Antworten bleiben mindestens 7 Tage.',
        'free_cache':
            'die kostenlosen Pakete, die die Store-Suche gefunden hat, je Typ (Spiele, DLC, Software …). Füllt die Suche im Free-Packages-Reiter; Aktualisieren durchsucht den Store erneut, die Liste bleibt.',
        'appdetails_cache':
            'füllt sich nur BEI BEDARF beim Einlösen von Free Packages, und nur für Apps, die der Steam-Katalog nicht beantworten kann (z. B. das Basisspiel einer Mod). Mit eingeschaltetem Katalog bleibt er deshalb klein – ein paar Dutzend Einträge sind normal, kein Fehler. Eine Aktualisierungsregel markiert die Einträge nur als alt; geladen wird erst, wenn ein Einlösen sie braucht.',
        'prices_cache':
            'aktuelle und niedrigste Preise. Füllt sich bei Bedarf für das Preis-Ziel, und für den ganzen Katalog, wenn „Preise für den ganzen Katalog“ (②) an ist.',
        'beat_times':
            'wie lange man für ein Spiel braucht (IGDB). Füllt sich bei Bedarf für das Durchspiel-Ziel und die Spalte in der Bibliothek. Eigene Zeiten liegen getrennt davon.',
        'store_tags_cache':
            'das Haupt-Tag deiner Spiele im Store, damit sie in Steam-Sammlungen einsortiert werden können. Füllt sich bei Bedarf beim Aufräumen der Sammlungen.',
        'license_kinds_cache':
            'was jede deiner Lizenzen ist (Spiel, Demo, DLC, Software …), für das Lizenz-Aufräumen. Füllt sich bei Bedarf.',
        'ludusavi_manifest':
            'wo Spiele ihre Spielstände ablegen (aus dem Ludusavi-Projekt). Wird einmal geladen; Aktualisieren fragt nur bei GitHub, ob es eine neuere Version gibt.',
      }[doc] ?? '');

  // -- v4.2.6: the folders of the program ------------------------------------------------------------
  FolderSettings _folderSettings() => FolderSettings.of(_dataDir, {
        'cache_dir': _userConfig.cacheDir,
        'spic_folder': _spicOpts['spic_folder'],
        'spic_place': _spicPlace,
        'savegame_dir': _saveDir,
        'shots_backup_dir': _mediaOpts.text('shots_backup_dir'),
        'log_dir': _userConfig.logDir,
        'move_compare': _userConfig.moveCompare,
        'move_originals': _userConfig.moveOriginals,
        'connect_settings': _userConfig.connectSettings,
      });

  Future<void> _saveFolderOption(Map<String, Object> patch) async {
    await ConfigStore.savePatch(patch);
    final st = await ConfigStore.loadReadOnly();
    if (mounted) setState(() => _userConfig = st.config);
  }

  /// Backups and logs lie somewhere else now. The log first and at once: nothing may be written to the old one.
  Future<void> _foldersSwitched(Map<String, String> changes) async {
    final oldLog = DebugLogger.instance.file?.path;
    if (changes['log_dir'] case final dir? when oldLog != null) {
      DebugLogger.instance.moveTo('${dir.isEmpty ? _dataDir : dir}${Platform.pathSeparator}steam_idle.log');
    }
    if (!await ConfigStore.savePatch(changes)) {
      if (oldLog != null) DebugLogger.instance.moveTo(oldLog);
      throw const MoveError('write', 'config.json');
    }
    final st = await ConfigStore.loadReadOnly();
    if (!mounted) return;
    setState(() {
      _userConfig = st.config;
      _saveDir = changes['savegame_dir'] ?? _saveDir;
      if (changes['shots_backup_dir'] case final dir?) _mediaOpts = _mediaOpts.patched({'shots_backup_dir': dir});
    });
  }

  /// What the start of the program has finished moving.
  void _tellFolderMove() {
    final result = FolderMove.finished;
    FolderMove.finished = null;
    if (result == null) return;
    final text = foldResult(result);
    _addLog(text, tag: 'folders');
    _showToast(text);
    if (result.error == null && result.left.isEmpty) return;
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(foldT('fold_title')),
        content: SizedBox(width: 620, child: Text(text)),
        actions: [TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('OK')))],
      ),
    );
  }

  void _explainAchCounts() {
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(tr('Warum zeigt Steam weniger Achievements?')),
        content: SizedBox(
          width: 640,
          child: SingleChildScrollView(child: Text(tr(kAchCountExplainDe))),
        ),
        actions: [TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('OK')))],
      ),
    );
  }

  Future<void> _saveAllSettings() async {
    final targetH = double.tryParse(_targetHoursCtrl.text.replaceAll(',', '.')) ?? 100.0;
    final maxH = double.tryParse(_maxHoursCtrl.text.replaceAll(',', '.')) ?? 12.0;
    final achMax = int.tryParse(_achMaxCtrl.text.trim()) ?? 0;
    final achDelay = double.tryParse(_achDelayCtrl.text.replaceAll(',', '.')) ?? 1.0;
    final testId = int.tryParse(_testAppIdCtrl.text.trim()) ?? 480;
    final autoRef = int.tryParse(_autoRefreshCtrl.text.trim()) ?? 3;
    final freeBatch = int.tryParse(_freeBatchCtrl.text.trim()) ?? 0;
    final freeCool = int.tryParse(_freeCooldownCtrl.text.trim()) ?? 91;
    final freeWinLimit = int.tryParse(_freeWindowLimitCtrl.text.trim()) ?? 30;
    final freeWinMin = int.tryParse(_freeWindowMinCtrl.text.trim()) ?? 90;
    final freeProbeSec = int.tryParse(_freeProbeSecCtrl.text.trim()) ?? 60;
    final freeMaxRej = int.tryParse(_freeMaxRejCtrl.text.trim()) ?? 3;
    final freeDelay = double.tryParse(_freeReqDelayCtrl.text.replaceAll(',', '.')) ?? 1.5;

    final excl = ConfigStore.parseIdListText(_excludedCtrl.text);
    final extra = ConfigStore.parseIdListText(_extraAppIdsCtrl.text);

    _cooldownProbeSeconds = freeProbeSec.clamp(15, 600);
    _maxItemRejections = freeMaxRej.clamp(0, 20);

    final patch = <String, dynamic>{
      'api_key': _apiKeyCtrl.text.trim(),
      'steam_id': _steamIdCtrl.text.trim(),
      'steam_path': _steamPathCtrl.text.trim(),
      'test_appid': testId.clamp(1, 99999999),
      'language': _language,
      'language_fallback': _langFallback,
      'text_direction': _textDirection,
      'number_format': _numberFormat,
      'store_language': _storeLanguage,
      'storage_mode': ConfigStore.loadStorageChoice().$1,
      'include_games': _includeGames,
      'include_free': _includeFree,
      'include_apps': _includeApps,
      'include_extra': _includeExtra,
      'extra_appids': [...extra]..sort(), // v3.6.0: ID sets stored 0 to infinity
      'name_filter': _nameFilterCtrl.text,
      'excluded': [...excl]..sort(),
      'skip_above_hours': targetH < 0 ? 0.0 : targetH,
      'hours_per_game': maxH < 0 ? 0.0 : maxH,
      'max_parallel': _playtimeSlots,
      'watch_for_new_games': _watchForNewGames,
      'pause_when_playing': _pauseWhenPlaying,
      'pause_ignore': (PlayDetect.parseIgnoreList(_pauseIgnoreCtrl.text).toList()..sort()),
      'steam_library': _gameDllDebug ? 'game' : 'steamclient',
      'auto_refresh_minutes': autoRef.clamp(0, 1440),
      'cleanup_steam_leftovers': _cleanupSteamLeftovers,
      'achievements_max_parallel': _achSlots,
      'achievements_max': achMax < 0 ? 0 : achMax,
      'achievements_delay_seconds': achDelay < 0 ? 0.0 : achDelay,
      'achievements_delay_max_seconds': math.max(0.0, double.tryParse(_achDelayMaxCtrl.text.replaceAll(',', '.')) ?? 0.0),
      'achievements_natural': _achNatural,
      'ach_count_library': _achCountLibrary,
      'ach_count_steam': _achCountSteam,
      ...StatsEditor.normalizeOptions(_editorOpts),
      ...UnlockPacing.normalize(_paceOpts),
      ...AchExtras.normalize(_extraOpts),
      ...SlotShare.normalize(_shareOpts),
      ...normalizeLimitWatch(_limitOpts),
      ..._reachOpts,
      kLimitRoomKey: true,
      ..._tripwire.options,
      ...normalizeRank(_rankOpts),
      ...normalizeStopAll(_stopOpts),
      ...normalizeFamily(_familyOpts),
      ...PictureFinder.normalize(_pictureOpts),
      ...normalizeStorePictures(_spicOpts),
      ..._pkgOpts,
      ...AppUpdater.normalize(_updateOpts),
      'sgdb_key': _sgdbKeyCtrl.text.trim(),
      'ladder_key': _ladderKeyCtrl.text.trim(),
      'catalog_cache': _catalogCache,
      'achievements_order': _achOrder,
      'playtime_order': _ptOrder,
      'free_include_games': _freeIncludeGames,
      'free_include_demos': _freeIncludeDemos,
      'free_include_dlc': _freeIncludeDlc,
      'free_include_software': _freeIncludeSoftware,
      'free_include_soundtracks': _freeIncludeSoundtracks,
      'free_include_mods': _freeIncludeMods,
      'free_only_achievements': _freeOnlyAchievements,
      'free_only_trading_cards': _freeOnlyTradingCards,
      'free_skip_owned': _freeSkipOwned,
      'free_owned_from_steam': _freeOwnedFromSteam,
      'free_precheck': _freePrecheck,
      'free_skip_ignored': _freeSkipIgnored,
      'free_only_wishlist': _freeOnlyWishlist,
      'free_only_promos': _freeOnlyPromos,
      ..._ffOpts,
      ..._flOpts,
      'free_watch_hours': _freeWatchHours,
      'free_watch_claim': _freeWatchClaim,
      'wishlist_check_hours': _wishHours,
      'wishlist_min_discount': _wishMinDiscount,
      'wishlist_max_price': _wishMaxPrice,
      'wishlist_country': _wishCountry,
      'savegame_dir': _saveDir,
      'savegame_keep': _saveKeep,
      ..._ludOpts.toConfig(),
      'collections_rules': _collRules,
      'collections_prefix': _collPrefix,
      'collections_auto_rules': _collAutoRules,
      'collections_min_size': _collMinSize,
      ..._cardsPatch(),
      ..._marketOpts,
      ..._inventoryOpts,
      ...normalizeLicence({..._licenceOpts, 'licence_retry_days': _licenceDaysCtrl.text}),
      'refund_guard': _refundGuard,
      'refund_guard_days': _refundGuardDays,
      'refund_guard_hours': _refundGuardHours,
      ..._pricePatch(),
      'free_sort_by': _freeSortBy,
      'free_store_sort_by': _freeStoreSort,
      'free_search_term': _freeStoreTermCtrl.text.trim(),
      'free_batch_size': freeBatch.clamp(0, 50),
      'free_cooldown_minutes': freeCool.clamp(1, 180),
      'free_window_limit': freeWinLimit.clamp(0, 200),
      'free_window_minutes': freeWinMin.clamp(1, 1440),
      'free_cooldown_probe_enabled': _cooldownProbeEnabled,
      'free_cooldown_probe_seconds': _cooldownProbeSeconds,
      'free_max_item_rejections': _maxItemRejections,
      'free_request_delay': freeDelay.clamp(0.2, 30.0),
      'free_save_cookies': _freeSaveCookies,
      'free_sessionid': _freeSaveCookies ? _freeSessionIdCtrl.text.trim() : '',
      'free_steam_login_secure': _freeSaveCookies ? _freeLoginSecureCtrl.text.trim() : '',
      'pipeline_claim': true,
      'pipeline_reload': false,
      'pipeline_achievements': false,
      'pipeline_playtime': false,
      'pipeline_loop': _pipelineLoop,
      'cover_cache_mode': _coverCacheMode,
      'debug_log_level': _debugLevel,
      'debug_show_in_window': _debugShowInWindow,
      'log_rotate_mb': _logLimits().$1,
      'log_keep_files': _logLimits().$2,
      'ui_theme': widget.preset.name,
      'ui_osd_safe': _osdSafeMode,
      'ui_osd_sidebar_pad': _osdSidebarTopPad,
      'ui_osd_main_pad': _osdMainTopPad,
      'ui_ambient_enabled': _ambientEnabled,
    };

    final targetBefore = LiveTarget.ofConfig(_userConfig);
    final live = await _confirmLiveTarget(targetBefore, LiveTarget.ofPatch(patch, _userConfig));
    if (live == false) {
      for (final k in LiveTarget.keys) {
        patch[k] = targetBefore[k];
      }
      _resetTargetControls(_userConfig);
    }
    await ConfigStore.savePatch(patch);
    CoverCache.instance.configure(mode: _coverCacheMode);
    DebugLogger.instance.setLevel(_debugLevel);
    DebugLogger.instance.showDebugInWindow = _debugShowInWindow;
    _showToast(tr('💾 Alle Einstellungen in config.json gespeichert – lade Bibliothek neu …'));
    await _loadRealSteamLibrary();
    if (live == true) {
      final fresh = await ConfigStore.loadReadOnly();
      if (mounted) setState(() => _userConfig = fresh.config);
      await _refreshPriceTargets();
      await _restartChangedRuns();
    }
  }

  /// Puts the settings cards side by side. The cards come in their one-column order
  /// (remote, themes, cache, account, library, playtime, free packages, log, editor); which card
  /// goes into which column is fixed in [kSettingsColumns], so nothing jumps around when a
  /// card opens or closes.
  Widget _settingsMasonry(List<Widget> cards) {
    return LayoutBuilder(builder: (context, constraints) {
      final n = settingsColumnsFor(constraints.maxWidth);
      if (n == 1) {
        return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: cards);
      }
      final plan = kSettingsColumns[n]!;
      final columns = <Widget>[];
      for (var i = 0; i < plan.length; i++) {
        if (i > 0) columns.add(const SizedBox(width: 14));
        columns.add(Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [for (final idx in plan[i]) if (idx < cards.length) cards[idx]],
          ),
        ));
      }
      return Row(crossAxisAlignment: CrossAxisAlignment.start, children: columns);
    });
  }

  Widget _settingsCard(AppPalette p, String title, List<Widget> children) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 14),
      child: Material(
        color: p.card,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius),
          side: BorderSide(color: p.cardBorder),
        ),
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                title,
                style: TextStyle(color: p.text, fontSize: 14.5, fontWeight: FontWeight.w800),
              ),
              const SizedBox(height: 10),
              ...children,
            ],
          ),
        ),
      ),
    );
  }

  /// v3.8.0: one on/off option of the stats & achievement editor, with the recommended value.
  Widget _editorToggle(AppPalette p, String key, String label) {
    final rec = kStatsEditorDefaults[key] == true ? tr('an') : tr('aus');
    return _miniToggleChip(p, tr('{0} (empfohlen: {1})', [label, rec]), _editorOpts[key] == true,
        (v) => setState(() => _editorOpts[key] = v));
  }

  /// v3.8.0: one number option of the editor; bad input keeps the last good value.
  Widget _editorNumber(AppPalette p, String key, String label, {bool decimal = false}) {
    final def = kStatsEditorDefaults[key] as num;
    String show(Object? v) {
      final n = (v as num?) ?? def;
      return decimal ? (n == n.roundToDouble() ? n.toInt().toString() : n.toString()) : n.toInt().toString();
    }

    return SizedBox(
      width: 250,
      child: TextFormField(
        key: ValueKey('editor_$key'),
        initialValue: show(_editorOpts[key]),
        keyboardType: TextInputType.numberWithOptions(decimal: decimal),
        style: TextStyle(color: p.text, fontSize: 12),
        decoration: InputDecoration(isDense: true, labelText: tr('{0} (empfohlen: {1})', [label, show(def)])),
        onChanged: (v) {
          final n = StatsEditor.toNum(v.replaceAll(' ', '').replaceAll(',', '.'));
          if (n == null) return;
          _editorOpts[key] = decimal ? n.toDouble() : n.round();
          _editorOpts = StatsEditor.normalizeOptions(_editorOpts);
        },
      ),
    );
  }

  Widget _editorChoice(AppPalette p, String key, String label, Map<String, String> choices) {
    final rec = choices[kStatsEditorDefaults[key]] ?? '';
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Flexible(child: Text(tr('{0} (empfohlen: {1})', [label, rec]), style: TextStyle(color: p.text, fontSize: 12))),
        const SizedBox(width: 8),
        DropdownButton<String>(
          key: ValueKey('editor_$key'),
          value: choices.containsKey(_editorOpts[key]) ? '${_editorOpts[key]}' : '${kStatsEditorDefaults[key]}',
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12),
          items: [
            for (final e in choices.entries) DropdownMenuItem(value: e.key, child: Text(e.value)),
          ],
          onChanged: (v) => setState(() => _editorOpts[key] = v ?? '${kStatsEditorDefaults[key]}'),
        ),
      ],
    );
  }

  /// v3.8.0, settings card 8: every option of the stats & achievement editor. The base view holds
  /// the everyday switches; "Erweitert" opens the rest. Nothing is forced: the defaults are only
  /// marked as recommended.
  Widget _editorSettingsCard(AppPalette p) {
    final confirmChoices = {
      'always': tr('immer'),
      'warnings': tr('nur bei Warnungen'),
      'never': tr('nie'),
    };
    final filterChoices = {
      'all': tr('Alle'),
      'unlocked': tr('Freigeschaltet'),
      'locked': tr('Gesperrt'),
    };
    return _settingsCard(p, tr('📊 Statistik- & Achievement-Editor'), [
      Text(
        tr('Werte wie bei SAM / SGI: Statistiken eines Spiels lesen, ändern und speichern, Achievements einzeln freischalten oder sperren. Öffnen über Rechtsklick auf ein Spiel. Alle Einstellungen landen in config.json; "empfohlen" ist nur ein Vorschlag.'),
        style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35),
      ),
      const SizedBox(height: 8),
      Text(tr('Statistiken'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
      const SizedBox(height: 6),
      Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
        _editorToggle(p, 'stats_editor_enabled', tr('Statistik-Editor anbieten')),
        _editorToggle(p, 'stats_backup', tr('Vor dem Speichern sichern')),
        _editorChoice(p, 'stats_confirm', tr('Vor dem Speichern nachfragen'), confirmChoices),
      ]),
      const SizedBox(height: 10),
      Text(tr('Achievements'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
      const SizedBox(height: 6),
      Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
        _editorToggle(p, 'achv_confirm', tr('Vor Freischalten/Sperren nachfragen')),
        _editorToggle(p, 'achv_fetch_percent', tr('Globale Prozente laden')),
        _editorChoice(p, 'achv_default_filter', tr('Filter beim Öffnen'), filterChoices),
      ]),
      const SizedBox(height: 6),
      TextButton.icon(
        key: const ValueKey('editor_advanced'),
        onPressed: () => setState(() => _editorAdvanced = !_editorAdvanced),
        icon: Icon(_editorAdvanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(_editorAdvanced ? tr('Erweitert ausblenden') : tr('Erweitert …'),
            style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_editorAdvanced) ...[
        Text(tr('Grenzen & Schutz'), style: TextStyle(color: p.text, fontSize: 12, fontWeight: FontWeight.w700)),
        const SizedBox(height: 6),
        Wrap(spacing: 8, runSpacing: 8, children: [
          _editorToggle(p, 'stats_respect_limits', tr('Min./Max. des Spiels einhalten')),
          _editorToggle(p, 'stats_respect_increment_only', tr('"Darf nur steigen" einhalten')),
          _editorToggle(p, 'stats_respect_max_change', tr('Vor zu großen Sprüngen warnen')),
          _editorToggle(p, 'stats_edit_protected', tr('Geschützte Statistiken trotzdem ändern')),
          _editorToggle(p, 'achv_allow_protected', tr('Geschützte Achievements trotzdem ändern')),
        ]),
        const SizedBox(height: 10),
        Text(tr('Anzeige'), style: TextStyle(color: p.text, fontSize: 12, fontWeight: FontWeight.w700)),
        const SizedBox(height: 6),
        Wrap(spacing: 8, runSpacing: 8, children: [
          _editorToggle(p, 'stats_show_protected', tr('Geschützte Statistiken anzeigen')),
          _editorToggle(p, 'stats_show_avgrate', tr('Durchschnittswerte anzeigen')),
          _editorNumber(p, 'stats_float_decimals', tr('Nachkommastellen')),
        ]),
        const SizedBox(height: 10),
        Text(tr('Warnungen, Sicherungen & Speichern'),
            style: TextStyle(color: p.text, fontSize: 12, fontWeight: FontWeight.w700)),
        const SizedBox(height: 6),
        Wrap(spacing: 8, runSpacing: 8, children: [
          _editorNumber(p, 'stats_warn_percent', tr('Warnen ab Änderung in % (0 = nie)'), decimal: true),
          _editorNumber(p, 'stats_warn_absolute', tr('Warnen ab Änderung um (0 = nie)'), decimal: true),
          _editorNumber(p, 'stats_backup_keep', tr('Sicherungen je Spiel behalten (0 = alle)')),
          _editorNumber(p, 'stats_save_wait_seconds', tr('Sekunden warten, bis Steam gespeichert hat')),
        ]),
        const SizedBox(height: 10),
        Text(tr('Zurücksetzen'), style: TextStyle(color: p.text, fontSize: 12, fontWeight: FontWeight.w700)),
        const SizedBox(height: 6),
        Wrap(spacing: 8, runSpacing: 8, children: [
          _editorToggle(p, 'stats_reset_enabled', tr('Knopf "Alles zurücksetzen" zeigen')),
          _editorToggle(p, 'stats_reset_achievements_too', tr('Beim Zurücksetzen auch Achievements')),
        ]),
      ],
    ]);
  }

  Widget _miniToggleChip(AppPalette p, String label, bool value, ValueChanged<bool> onChanged) {
    return InkWell(
      borderRadius: BorderRadius.circular(12),
      onTap: () => onChanged(!value),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
        decoration: BoxDecoration(
          color: value ? p.accent.withValues(alpha: 0.2) : p.surface,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: value ? p.accent : p.cardBorder),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              value ? Icons.check_box_rounded : Icons.check_box_outline_blank_rounded,
              size: 15,
              color: value ? p.accent : p.muted,
            ),
            const SizedBox(width: 6),
            // Flexible: in a narrow settings column (v3.4.9) a long label wraps instead of overflowing.
            Flexible(
              child: Text(
                label,
                style: TextStyle(
                  color: value ? p.text : p.muted,
                  fontSize: 12,
                  fontWeight: value ? FontWeight.w700 : FontWeight.w500,
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  /// (MB, kept parts) as chosen in the Log tab. MB 0 = never split, parts 0 = keep all.
  (int, int) _logLimits() {
    var mb = (int.tryParse(_logRotateMbCtrl.text.trim()) ?? 10).clamp(0, 10000);
    if (!_logSplitOn) {
      mb = 0;
    } else if (mb <= 0) {
      mb = 1;
    }
    final keep = (int.tryParse(_logKeepCtrl.text.trim()) ?? 3).clamp(0, 999);
    return (mb, keep);
  }

  void _applyLogLimits() {
    final (mb, keep) = _logLimits();
    DebugLogger.instance.setRotation(mb, keep);
    DebugLogger.instance.info('log', 'Log limits changed: split at $mb MB (0 = never), keep $keep old parts (0 = all)');
    _saveUiPref({'log_rotate_mb': mb, 'log_keep_files': keep});
    setState(() {});
  }

  String _logLimitsHint() {
    final (mb, keep) = _logLimits();
    if (mb <= 0) {
      return tr('Der Log wird nie geteilt. Deshalb wird auch nichts automatisch gelöscht, und die Datei wächst immer weiter. Platz schaffst du nur, indem du den gesamten Log mit "Datei leeren" löschst.');
    }
    if (keep == 0) {
      return tr('Bei {0} MB beginnt ein neuer Teil, aber es wird nie ein Teil gelöscht: Der Log wächst immer weiter. Alte Teile musst du selbst löschen oder mit "Datei leeren".', [mb]);
    }
    return tr('Bei {0} MB wird der Log zu steam_idle.log.1 und eine neue Datei beginnt. Höchstens {1} alte Teile bleiben, der älteste wird automatisch gelöscht. So belegt der Log nie mehr als etwa {2} MB.', [mb, keep, mb * (keep + 1)]);
  }

  Widget _buildLogLimitsRow(AppPalette p) {
    final parts = DebugLogger.instance.partFiles();
    final (mb, _) = _logLimits();
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Wrap(
          spacing: 8,
          runSpacing: 8,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            _miniToggleChip(p, tr('Log-Datei teilen bei'), _logSplitOn, (v) {
              _logSplitOn = v;
              _applyLogLimits();
            }),
            SizedBox(
              width: 70,
              child: TextField(
                controller: _logRotateMbCtrl,
                enabled: mb > 0,
                keyboardType: TextInputType.number,
                style: TextStyle(color: p.text, fontSize: 12.5),
                decoration: const InputDecoration(suffixText: 'MB', isDense: true),
                onSubmitted: (_) => _applyLogLimits(),
                onEditingComplete: _applyLogLimits,
                onTapOutside: (_) => _applyLogLimits(),
              ),
            ),
            Text(tr('alte Teile behalten:'), style: TextStyle(color: p.muted, fontSize: 12)),
            SizedBox(
              width: 60,
              child: TextField(
                controller: _logKeepCtrl,
                enabled: mb > 0,
                keyboardType: TextInputType.number,
                style: TextStyle(color: p.text, fontSize: 12.5),
                decoration: const InputDecoration(isDense: true),
                onSubmitted: (_) => _applyLogLimits(),
                onEditingComplete: _applyLogLimits,
                onTapOutside: (_) => _applyLogLimits(),
              ),
            ),
            Text(tr('(0 = alle behalten, der älteste Teil wird zuerst gelöscht)'),
                style: TextStyle(color: p.muted, fontSize: 11.5)),
            if (parts.isNotEmpty)
              Text(
                tr('{0} alte Teile, zusammen {1}', [parts.length, DebugLogger.formatBytes(DebugLogger.instance.totalBytes())]),
                style: TextStyle(color: p.muted, fontSize: 11.5),
              ),
          ],
        ),
        const SizedBox(height: 4),
        Text('💡 ${_logLimitsHint()}', style: TextStyle(color: p.muted, fontSize: 11.5)),
      ],
    );
  }

  // -- statistics dashboard -------------------------------------------------------

  Future<void> _loadStatsCache() async {
    final dir = _priceDataDir;
    Map<int, StorePrice> store = {};
    try {
      store = PriceTarget.loadCache(dir, [for (final g in _games) g.appid]); // v4.1.0: own games only
    } catch (_) {}
    final own = await PriceTarget.loadOwn(dir);
    if (!mounted) return;
    setState(() {
      _statsStore = store;
      _statsOwn = own;
    });
  }

  Future<void> _loadStatsPrices() async {
    final cfg = _userConfig;
    final paid = [for (final g in _games) if (!g.isFree && !g.isFamily) g.appid];
    if (paid.isEmpty) return;
    setState(() => _statsLoading = true);
    try {
      await PriceTarget.refreshPrices(paid, _priceDataDir,
          source: cfg.itadKey.trim().isNotEmpty ? PriceTarget.sourceLowest : PriceTarget.sourceRegular,
          country: cfg.priceCountry,
          itadKey: cfg.itadKey,
          log: (m) => DebugLogger.instance.info('stats', m));
    } catch (e) {
      _addLog(tr('⚠ Preise nicht geladen: {0}', [e]));
    }
    if (!mounted) return;
    setState(() => _statsLoading = false);
    await _loadStatsCache();
  }

  Widget _statTile(AppPalette p, String key, String title, String value, String sub, Color color) {
    return Container(
      key: ValueKey('stat_$key'),
      width: 232,
      padding: const EdgeInsets.fromLTRB(12, 9, 12, 10),
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
        border: Border.all(color: p.cardBorder),
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Container(
            width: 3,
            height: 46,
            decoration: BoxDecoration(color: color, borderRadius: BorderRadius.circular(2)),
          ),
          const SizedBox(width: 10),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(title.toUpperCase(),
                    style: TextStyle(color: p.muted, fontSize: 10, fontWeight: FontWeight.w700, letterSpacing: 0.4)),
                const SizedBox(height: 2),
                Text(value, style: TextStyle(color: p.text, fontSize: 20, fontWeight: FontWeight.w800)),
                const SizedBox(height: 2),
                Text(sub, style: TextStyle(color: color, fontSize: 10.5, fontWeight: FontWeight.w600)),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _statsListCard(AppPalette p, String title, List<Widget> rows, {String empty = '–'}) {
    return Container(
      width: 360,
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
        border: Border.all(color: p.cardBorder),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title, style: TextStyle(color: p.text, fontSize: 13.5, fontWeight: FontWeight.w800)),
          const SizedBox(height: 8),
          if (rows.isEmpty) Text(empty, style: TextStyle(color: p.muted, fontSize: 11.5)) else ...rows,
        ],
      ),
    );
  }

  Widget _statsRow(AppPalette p, String name, List<String> cells) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 2.5),
      child: Row(
        children: [
          Expanded(
            child: Text(name,
                maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(color: p.text, fontSize: 12)),
          ),
          for (final c in cells)
            SizedBox(
              width: 72,
              child: Text(c, textAlign: TextAlign.right, style: TextStyle(color: p.muted, fontSize: 11.5)),
            ),
        ],
      ),
    );
  }

  // -- v3.9.0: savegame tab – the whole library next to the saves on this PC ----------------
  SaveTabOptions _svtOpts = SaveTabOptions();
  List<SaveSet> _svtSaves = [];
  List<SaveBackup> _svtBackups = [];
  bool _svtScanned = false;
  bool _svtBusy = false;
  bool _svtAdv = false;
  int? _svtSel;
  String _svtStatus = '';
  final TextEditingController _svtSearchCtrl = TextEditingController();

  List<SaveTabRow> _svtRows() => SaveBrowser.buildRows(
        [for (final g in _games) (g.appid, g.name)],
        _svtSaves,
        backups: _svtOpts.backups ? _svtBackups : const [],
        query: _svtSearchCtrl.text,
        show: _svtScanned ? _svtOpts.show : 'all',
        extra: _svtOpts.extra,
        sort: _svtOpts.sort,
        names: _gameName,
      );

  Future<void> _svtSaveOptions() async {
    await ConfigStore.savePatch(_svtOpts.toConfig());
  }

  /// Looks for the saves of the whole library (first visit of the tab, or the button).
  Future<void> _svtScan({bool force = false}) async {
    if (_svtBusy || (_svtScanned && !force)) return;
    final steamDir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (!mounted) return;
    if (steamDir == null) {
      setState(() => _svtStatus = tr('Steam-Ordner nicht gefunden – bitte in den Einstellungen angeben.'));
      return;
    }
    setState(() {
      _svtBusy = true;
      _svtStatus = tr('Lese Spielstände …');
    });
    final account = Savegames.accountId(await _wishSteamId());
    var s = <SaveSet>[];
    var b = <SaveBackup>[];
    try {
      s = await Savegames.scan(steamDir.path, account: account, names: _gameName);
      final o = _ludOpts;
      if (o.enabled && o.scope != kLudScopeOff) {
        if (mounted) setState(() => _svtStatus = tr('Suche Spielstand-Orte …'));
        try {
          final found = await _ludFind(steamDir.path, account, o);
          s = Savegames.merge(o.includeCloud ? s : [], found, account: account);
        } catch (e) {
          _addLog(tr('Ludusavi-Datenbank konnte nicht geladen werden: {0}', ['$e']), tag: 'savegames', severity: 'warn');
        }
      }
      b = await Savegames.listBackups(_saveDirPath);
    } catch (e) {
      _addLog(tr('Ludusavi-Datenbank konnte nicht geladen werden: {0}', ['$e']), tag: 'savegames', severity: 'warn');
    }
    if (!mounted) return;
    setState(() {
      _svtSaves = s;
      _svtBackups = b;
      _svtScanned = true;
      _svtBusy = false;
      _svtStatus = '';
    });
  }

  Future<void> _svtAction(String action, SaveTabRow? r) async {
    if (r == null) {
      setState(() => _svtStatus = tr('Erst ein Spiel (oder eine Sicherung) auswählen.'));
      return;
    }
    if (!_svtScanned) {
      await _openSavegames(focusAppid: r.appid, edit: action == 'edit');
      return;
    }
    final s = r.save;
    if (s == null) {
      setState(() => _svtStatus = tr('Für {0} wurden keine Spielstände gefunden – weder in der Steam Cloud noch an den Ludusavi-Speicherorten. Wähle ein anderes Spiel in der Liste oder trage unter „Erweitert“ einen Ordner ein.', [r.name]));
      return;
    }
    switch (action) {
      case 'edit':
        await _openSaveEditor(s);
      case 'places':
        await _showSavePlaces(s);
      case 'folder':
        var dir = s.path;
        if (dir == null) {
          for (final loc in s.locations) {
            final p = loc.path;
            if (Directory(p).existsSync()) {
              dir = p;
              break;
            }
            if (File(p).existsSync()) {
              dir = File(p).parent.path;
              break;
            }
          }
        }
        if (dir == null || !Directory(dir).existsSync()) {
          setState(() => _svtStatus = tr('Für {0} wurde kein Spielstand-Ordner gefunden.', [r.name]));
        } else {
          _openFolder(dir);
        }
      case 'backup':
        setState(() => _svtStatus = tr('Sichere …'));
        final lud = _ludOpts;
        String msg;
        try {
          final b = await Savegames.backup(s, _saveDirPath,
              keep: _saveKeep, maxFiles: lud.maxFiles, maxBytes: lud.maxMb * 1024 * 1024, registry: lud.registry);
          _addLog(tr('Spielstände: Sicherung von {0} ({1}) -> {2}', [s.name, '${s.appid}', b.path]), tag: 'savegames');
          msg = '💾 ${s.name} · ${StorageScan.humanSize(b.size)}';
        } on SaveTooBig catch (e) {
          msg = tr('Nicht gesichert: {0} ({1}) ist größer als die Sicherheitsbremse erlaubt ({2}). Stimmt das, unter „Erweitert“ hochsetzen.',
              [s.name, '${s.appid}', e.detail]);
          _addLog(msg, tag: 'savegames', severity: 'warn');
        } on FileSystemException catch (e) {
          msg = tr('Spielstände: Sicherung von {0} ({1}) fehlgeschlagen: {2}', [s.name, '${s.appid}', e.message]);
          _addLog(msg, tag: 'savegames', severity: 'warn');
        }
        final all = await Savegames.listBackups(_saveDirPath);
        if (!mounted) return;
        setState(() {
          _svtBackups = all;
          _svtStatus = msg;
        });
    }
  }

  Future<void> _svtOpenFile() async {
    final path = await _sedAsk(tr('📄 Beliebige Datei öffnen…'), tr('Datei'), '');
    if (path == null || path.trim().isEmpty) return;
    await _openSaveEditor(null, file: path.trim());
  }

  Widget _buildSavesView(AppPalette p) {
    final rows = _svtRows();
    final sel = rows.where((r) => r.appid == _svtSel).firstOrNull ?? rows.firstOrNull;
    final (n, w, size) = SaveBrowser.summary(rows);
    final status = _svtStatus.isNotEmpty
        ? _svtStatus
        : (_svtScanned
            ? tr('{0} Spiele angezeigt · {1} mit Spielstand ({2})', ['$n', '$w', StorageScan.humanSize(size)])
            : tr('Drücke „Spielstände suchen“ – dann zeigt die Liste, welche Spiele auf diesem PC Spielstände haben.'));
    String when(double s) => s > 0 ? _saveWhen(s) : '';
    final showLabels = {'all': tr('Alle Spiele'), 'with': tr('Nur mit Spielstand'), 'without': tr('Nur ohne Spielstand')};
    final sortLabels = {'name': tr('Name'), 'modified': tr('Letzte Änderung'), 'size': tr('Größe'), 'appid': 'AppID'};
    final dblLabels = {
      'edit': tr('Spielstand bearbeiten'),
      'places': tr('Speicherorte anzeigen'),
      'folder': tr('Ordner öffnen'),
      'backup': tr('jetzt sichern'),
    };
    final srcLabels = {'cloud': tr('Steam Cloud'), 'ludusavi': 'Ludusavi', 'both': tr('Cloud + Ludusavi')};
    Widget drop(String key, String value, Map<String, String> labels, void Function(String) set) => DropdownButton<String>(
          key: ValueKey(key),
          value: value,
          isDense: true,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12.5),
          items: [for (final e in labels.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
          onChanged: (v) {
            if (v == null) return;
            setState(() => set(v));
            unawaited(_svtSaveOptions());
          },
        );
    Widget flag(String key, String label, bool value, void Function(bool) set) => Row(mainAxisSize: MainAxisSize.min, children: [
          Checkbox(
              key: ValueKey(key),
              value: value,
              onChanged: (v) {
                setState(() => set(v == true));
                unawaited(_svtSaveOptions());
              }),
          Text(label, style: TextStyle(color: p.text, fontSize: 12.5)),
        ]);
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
          Text(tr('💾 Spielstände'), style: TextStyle(color: p.text, fontSize: 15, fontWeight: FontWeight.w800)),
          FilledButton.icon(
            key: const ValueKey('svt_scan'),
            onPressed: _svtBusy ? null : () => unawaited(_svtScan(force: true)),
            icon: const Icon(Icons.search_rounded, size: 15),
            label: Text(tr('🔍 Spielstände suchen')),
          ),
          OutlinedButton.icon(
            key: const ValueKey('svt_manage'),
            onPressed: () => unawaited(_openSavegames()),
            icon: const Icon(Icons.save_alt_rounded, size: 15),
            label: Text(tr('Spielstände …')),
          ),
        ]),
        const SizedBox(height: 6),
        Text(tr('Jedes Spiel deiner Bibliothek mit den Spielständen, die auf diesem PC gefunden wurden (Steam-Cloud-Ordner und die Orte aus der Ludusavi-Datenbank). Suche nach Name oder AppID, dann bearbeiten, sichern oder den Ordner öffnen – egal, ob gerade etwas idlet.'), style: TextStyle(color: p.muted, fontSize: 12)),
        const SizedBox(height: 8),
        Wrap(spacing: 12, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
          SizedBox(
            width: 280,
            child: TextField(
              key: const ValueKey('svt_search'),
              controller: _svtSearchCtrl,
              onChanged: (_) => setState(() => _svtSel = null),
              style: TextStyle(color: p.text, fontSize: 13),
              decoration: InputDecoration(
                isDense: true,
                prefixIcon: const Icon(Icons.search_rounded, size: 18),
                hintText: tr('Suchen:'),
              ),
            ),
          ),
          Text(tr('Anzeigen:'), style: TextStyle(color: p.muted, fontSize: 12.5)),
          drop('svt_show', _svtOpts.show, showLabels, (v) => _svtOpts.show = v),
          Text(tr('Sortieren:'), style: TextStyle(color: p.muted, fontSize: 12.5)),
          drop('svt_sort', _svtOpts.sort, sortLabels, (v) => _svtOpts.sort = v),
          TextButton(
            key: const ValueKey('svt_adv'),
            onPressed: () => setState(() => _svtAdv = !_svtAdv),
            child: Text('${tr('Erweitert')} ${_svtAdv ? '▾' : '▸'}'),
          ),
        ]),
        if (_svtAdv)
          Wrap(spacing: 12, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
            flag('svt_autoscan', tr('Beim Öffnen des Reiters automatisch suchen'), _svtOpts.autoscan, (v) => _svtOpts.autoscan = v),
            flag('svt_extra', tr('Auch Spielstände von Spielen auflisten, die nicht in der Bibliothek sind'), _svtOpts.extra, (v) => _svtOpts.extra = v),
            flag('svt_backups', tr('Sicherungen anzeigen (Anzahl und Datum der letzten)'), _svtOpts.backups, (v) => _svtOpts.backups = v),
            Text(tr('Doppelklick:'), style: TextStyle(color: p.muted, fontSize: 12.5)),
            drop('svt_double', _svtOpts.doubleClick, dblLabels, (v) => _svtOpts.doubleClick = v),
          ]),
        const SizedBox(height: 8),
        Expanded(
          child: Container(
            decoration: BoxDecoration(
              color: p.card,
              borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
              border: Border.all(color: p.cardBorder),
            ),
            child: Material(type: MaterialType.transparency, child: ListView.builder(
              key: const ValueKey('svt_list'),
              itemCount: rows.length,
              itemBuilder: (ctx, i) {
                final r = rows[i];
                final picked = sel?.appid == r.appid;
                final info = r.hasSave
                    ? '${srcLabels[r.source] ?? r.source} · ${r.files} ${tr('Dateien')} · ${StorageScan.humanSize(r.size)} · ${tr('Letzte Änderung')}: ${when(r.modified)}'
                    : (_svtScanned ? tr('– keine gefunden –') : '');
                final bk = _svtOpts.backups && r.backups > 0 ? '  ·  💾 ${r.backups} (${when(r.lastBackup)})' : '';
                return ListTile(
                  key: ValueKey('svt_row_${r.appid}'),
                  dense: true,
                  selected: picked,
                  selectedTileColor: p.accent.withValues(alpha: 0.14),
                  title: Text(r.inLibrary ? r.name : '${r.name}  ${tr('(nicht in der Bibliothek)')}',
                      style: TextStyle(
                          color: r.hasSave || !_svtScanned ? p.text : p.muted, fontSize: 13, fontWeight: FontWeight.w600)),
                  subtitle: Text('AppID ${r.appid}${info.isEmpty ? '' : ' · $info'}$bk',
                      style: TextStyle(color: p.muted, fontSize: 11.5)),
                  onTap: () => setState(() => _svtSel = r.appid),
                  onLongPress: () => unawaited(_svtAction(_svtOpts.doubleClick, r)),
                  trailing: IconButton(
                    key: ValueKey('svt_edit_${r.appid}'),
                    tooltip: tr('✏ Spielstand bearbeiten…'),
                    icon: Icon(Icons.edit_note_rounded, size: 20, color: r.hasSave || !_svtScanned ? p.accent : p.muted),
                    onPressed: () => unawaited(_svtAction('edit', r)),
                  ),
                );
              },
            )),
          ),
        ),
        const SizedBox(height: 8),
        Wrap(spacing: 8, runSpacing: 6, children: [
          FilledButton.icon(
            key: const ValueKey('svt_btn_edit'),
            onPressed: () => unawaited(_svtAction('edit', sel)),
            icon: const Icon(Icons.edit_note_rounded, size: 16),
            label: Text(tr('✏ Spielstand bearbeiten…')),
          ),
          OutlinedButton(
              key: const ValueKey('svt_btn_cheats'),
              onPressed: () => unawaited(_openCheats(appid: sel?.appid ?? 0)),
              child: Text(_cheatMenuLabel)),
          OutlinedButton(
              key: const ValueKey('svt_btn_backup'),
              onPressed: () => unawaited(_svtAction('backup', sel)),
              child: Text(tr('💾 Jetzt sichern'))),
          OutlinedButton(
              key: const ValueKey('svt_btn_folder'),
              onPressed: () => unawaited(_svtAction('folder', sel)),
              child: Text(tr('📂 Ordner öffnen'))),
          OutlinedButton(
              key: const ValueKey('svt_btn_places'),
              onPressed: () => unawaited(_svtAction('places', sel)),
              child: Text(tr('Orte anzeigen'))),
          OutlinedButton(
              key: const ValueKey('svt_btn_file'), onPressed: () => unawaited(_svtOpenFile()), child: Text(tr('📄 Beliebige Datei öffnen…'))),
        ]),
        const SizedBox(height: 6),
        Text(status, key: const ValueKey('svt_status'), style: TextStyle(color: p.muted, fontSize: 12)),
      ]),
    );
  }

  // -- v3.9.2: Store search (the whole Steam catalog, offline) ------------------------

  /// Text of the Store search (same texts as the Python app); fills named placeholders.
  String ssT(String key, [Map<String, Object?> args = const {}]) {
    var s = tr(kFactsDe[key] ?? kSsDe[key] ?? key);
    args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
    return s;
  }

  static const Map<String, double> _ssColWidth = {
    'appid': 76, 'kind': 96, 'ach': 64, 'price': 96, 'orig': 84, 'discount': 78, 'ppa': 88,
    'reviews': 84, 'votes': 84, 'released': 92, 'platforms': 104, 'deck': 56, 'beat': 130, 'proton': 138, 'cards': 52,
    'tags': 220, 'dev': 150, 'pub': 150, 'owned': 58,
  };
  static const Set<String> _ssRight = {'appid', 'ach', 'price', 'orig', 'discount', 'ppa', 'reviews', 'votes', 'beat'};
  static const Map<String, String?> _ssColSort = {
    'appid': 'appid', 'name': 'name', 'kind': 'kind', 'ach': 'ach', 'price': 'price', 'orig': 'orig',
    'discount': 'discount', 'ppa': 'ppa', 'reviews': 'reviews', 'votes': 'votes', 'released': 'released',
    'deck': 'deck', 'beat': 'beat', 'proton': 'proton', 'dev': 'dev', 'pub': 'pub', 'owned': 'owned', 'platforms': null, 'cards': null, 'tags': null,
  };

  SsTagNames _ssTagNames() => _ssTags ??= SsTagNames(CacheDir.file(_cacheDataDir, kSsTagsFile));

  String _ssTagLanguage() => _ssOpts.tagLanguage.isNotEmpty ? _ssOpts.tagLanguage : L10n.steamLanguage;

  void _ssSaveLater() {
    _ssOpts.query = _ssQuery.toJson();
    _ssSaveTimer?.cancel();
    _ssSaveTimer = Timer(const Duration(seconds: 3), () => _saveUiPref(_ssOpts.toConfig()));
  }

  CartMark _ssMark(SsHit h) =>
      CartMark(kCartApp, h.appid, h.app.name.isEmpty ? 'App ${h.appid}' : h.app.name, h.app.free ? 0 : h.app.price);

  /// From the game list: which packs hold this game?
  void _ssFindPacks(int appid) {
    _packs.use(BdQuery(text: 'app:$appid', owned: 'any', adult: true, minGames: null));
    setState(() => _ssPacks = true);
  }

  void _ssOnShown() {
    if (!_catalogCache) return;
    _ssRefreshTags();
    if (_ssResult == null) _ssRun();
  }

  Future<void> _ssRefreshTags({bool force = false}) async {
    final tags = _ssTagNames();
    final lang = _ssTagLanguage();
    if (_ssTagsBusy || (!force && !tags.isDue(lang))) return;
    _ssTagsBusy = true;
    try {
      await tags.refresh(lang);
      if (mounted) setState(() {});
    } catch (e) {
      _addLog(ssT('ss_tags_failed', {'error': e}), tag: 'store_search', severity: 'warn');
    } finally {
      _ssTagsBusy = false;
    }
  }

  void _ssTyped() {
    _ssQuery.text = _ssTextCtrl.text;
    if (!_ssOpts.live) return;
    _ssDebounce?.cancel();
    _ssDebounce = Timer(Duration(milliseconds: _ssOpts.delayMs), _ssRun);
  }

  Future<void> _ssRun() async {
    _ssDebounce?.cancel();
    if (!_catalogCache) {
      setState(() {});
      return;
    }
    _ssQuery.text = _ssTextCtrl.text;
    _ssSaveLater();
    final gen = ++_ssGen;
    final query = SsQuery.fromJson(_ssQuery.toJson())..limit = 0;
    setState(() => _ssBusy = true);
    try {
      final cat = await _ensureCatalog();
      if (!mounted || gen != _ssGen) return;
      final owned = {for (final g in _games) if (!g.isFamily) g.appid};
      final facts = await GameFacts.load(_priceDataDir, _factOptions);
      if (!mounted || gen != _ssGen) return;
      final res = await ssSearch(cat, query,
          owned: owned, tags: _ssTagNames(), facts: facts, shouldStop: () => gen != _ssGen);
      if (!mounted || gen != _ssGen) return;
      setState(() {
        _ssResult = res;
        _ssFacts = facts;
        _ssBusy = false;
      });
    } catch (e) {
      if (!mounted || gen != _ssGen) return;
      setState(() => _ssBusy = false);
      _showToast(ssT('ss_failed', {'error': e}));
    }
  }

  FactOptions get _factOptions => FactOptions(
      beat: BeatTimes.normalize(_beatOpts),
      proton: _protonOpts,
      clientId: _igdbIdCtrl.text.trim(),
      secret: _igdbSecretCtrl.text.trim());

  /// v4.3.3: ask IGDB and ProtonDB for the games of this search; a second click stops, what is there stays.
  Future<void> _ssLoadFacts() async {
    if (_ssFactRun != null) {
      setState(() => _ssFactRun!.stop());
      return;
    }
    final res = _ssResult;
    if (res == null) return;
    final options = _factOptions;
    final (beat, proton) = ssToLoad(res, _ssFacts, _ssOpts.factsLimit, options.hasKey);
    if (beat.isEmpty && proton.isEmpty) {
      _showToast(ssT('ss_facts_nothing'));
      return;
    }
    final run = _ssFactRun = FactRun({kFactBeat: beat, kFactProton: proton});
    void moved(int done, int total) {
      if (mounted) setState(() => _ssFactText = ssT('fx_loading', {'done': done, 'total': total}));
    }

    moved(0, proton.length);
    FactRun.active.add(run);
    var errors = <String, String>{};
    try {
      (_, errors) = await GameFacts.fetch(beat, proton, _priceDataDir, options,
          shouldStop: () => run.stopped || !mounted, onProgress: moved);
    } catch (e) {
      errors = {'': '$e'};
    } finally {
      FactRun.active.remove(run);
    }
    if (!mounted) return;
    setState(() {
      _ssFactRun = null;
      _ssFactText = '';
    });
    if (errors.isNotEmpty) {
      const names = {kFactBeat: 'IGDB', kFactProton: 'ProtonDB'};
      _showToast(ssT('ss_facts_failed',
          {'error': [for (final e in errors.entries) '${names[e.key] ?? e.key} (${e.value})'.trim()].join(', ')}));
    } else if (!run.stopped) {
      _showToast(ssT('ss_facts_done', {'n': _fmtNum({...beat, ...proton}.length)}));
    }
    await _ssRun();
  }

  List<SsHit> get _ssShown {
    final hits = _ssResult?.hits ?? const <SsHit>[];
    final lim = _ssOpts.limit;
    return lim > 0 && hits.length > lim ? hits.sublist(0, lim) : hits;
  }

  void _ssSortBy(String key) {
    final res = _ssResult;
    setState(() {
      if (_ssQuery.sort == key) {
        _ssQuery.desc = !_ssQuery.desc;
      } else {
        _ssQuery.sort = key;
        _ssQuery.desc = !const {'name', 'appid', 'kind', 'price', 'orig', 'ppa', 'beat', 'dev', 'pub'}.contains(key);
      }
      if (res != null) {
        _ssResult = SsResult(ssSortHits(List.of(res.hits), _ssQuery.sort, _ssQuery.desc), res.total,
            res.searched, res.seconds, res.warnings, res.missingDetails, res.openFacts);
      }
    });
    _ssSaveLater();
  }

  void _ssApplyQuery(SsQuery q) {
    setState(() {
      _ssQuery = q;
      _ssTextCtrl.text = q.text;
      _ssFormGen++; // the form fields read their start values again
    });
    _ssRun();
  }

  void _ssApplyPreset(String? value) {
    if (value == null || value.isEmpty) return;
    setState(() => _ssPresetSel = value);
    if (value.startsWith('own:')) {
      final name = value.substring(4);
      final p = _ssOpts.presets.where((x) => x['name'] == name).firstOrNull;
      if (p != null) _ssApplyQuery(SsQuery.fromJson(p['query']));
    } else {
      _ssApplyQuery(ssPresetQuery(value, cheapMax: _ssOpts.cheapMax));
    }
  }

  Future<void> _ssSavePreset() async {
    final ctrl = TextEditingController();
    final name = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(ssT('ss_preset_save')),
        content: TextField(
          key: const ValueKey('ss_preset_name'),
          controller: ctrl,
          autofocus: true,
          decoration: InputDecoration(labelText: ssT('ss_preset_name')),
          onSubmitted: (v) => Navigator.pop(ctx, v),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: Text(tr('Abbrechen'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, ctrl.text), child: Text(tr('Speichern'))),
        ],
      ),
    );
    final n = (name ?? '').trim();
    if (n.isEmpty) return;
    final short = n.length > 80 ? n.substring(0, 80) : n;
    _ssQuery.text = _ssTextCtrl.text;
    setState(() {
      _ssOpts.presets = [
        for (final p in _ssOpts.presets)
          if (p['name'] != short) p,
        {'name': short, 'query': _ssQuery.toJson()},
      ];
      _ssPresetSel = 'own:$short';
    });
    _saveUiPref(_ssOpts.toConfig());
    _addLog(ssT('ss_preset_saved', {'name': short}), tag: 'store_search');
  }

  void _ssDeletePreset() {
    final sel = _ssPresetSel;
    if (sel == null || !sel.startsWith('own:')) {
      _showToast(ssT('ss_preset_only_own'));
      return;
    }
    setState(() {
      _ssOpts.presets = [for (final p in _ssOpts.presets) if (p['name'] != sel.substring(4)) p];
      _ssPresetSel = null;
    });
    _saveUiPref(_ssOpts.toConfig());
  }

  Future<void> _ssExport() async {
    final hits = _ssResult?.hits ?? const <SsHit>[];
    if (hits.isEmpty) {
      _showToast(ssT('ss_export_empty'));
      return;
    }
    final now = DateTime.now();
    String two(int v) => '$v'.padLeft(2, '0');
    final stamp = '${now.year}${two(now.month)}${two(now.day)}_${two(now.hour)}${two(now.minute)}${two(now.second)}';
    final path = '$_dataDir${Platform.pathSeparator}store_search_$stamp.csv';
    try {
      await File(path).writeAsString(ssCsv(hits, tags: _ssTagNames(), tagCount: 5));
      _addLog(ssT('ss_exported', {'n': hits.length, 'path': path}), tag: 'store_search');
      _showToast(ssT('ss_exported', {'n': hits.length, 'path': path}));
    } catch (e) {
      _showToast(ssT('ss_failed', {'error': e}));
    }
  }

  void _ssOpenAchievements(SsHit h) {
    final own = _games.where((g) => g.appid == h.appid).firstOrNull;
    unawaited(_openAchievementView(own ??
        PreviewGame(
          appid: h.appid,
          name: h.app.name,
          playtimeMinutes: 0,
          targetMinutes: 0,
          achUnlocked: 0,
          achTotal: h.app.achievements ?? 0,
        )));
  }

  void _ssActivate(SsHit h) {
    switch (_ssOpts.doubleAction) {
      case 'steamdb':
        _openSteamUrl('https://steamdb.info/app/${h.appid}/');
      case 'achievements':
        _ssOpenAchievements(h);
      case 'copy':
        unawaited(_copyToClipboard('${h.appid}', 'AppID'));
      default:
        _openSteamStore(h.appid);
    }
  }

  Future<void> _ssContextMenu(Offset pos, SsHit h) async {
    final choice = await _showCtxMenu(pos, [
      _ctxItem('store', Icons.storefront_rounded, ssT('ss_ctx_store')),
      _ctxItem('steamdb', Icons.dataset_rounded, ssT('ss_ctx_steamdb')),
      _ctxItem('protondb', Icons.dataset_linked_rounded, ssT('ss_ctx_protondb')),
      _ctxItem('steam', Icons.sports_esports_rounded, ssT('ss_ctx_steam')),
      _ctxItem('ach', Icons.emoji_events_rounded, ssT('ss_ctx_achievements'),
          enabled: (h.app.achievements ?? 0) > 0 || h.app.storeAch == true),
      const PopupMenuDivider(),
      _ctxItem('mark', Icons.add_shopping_cart_rounded,
          packT(_packs.marks.has('$kCartApp:${h.appid}') ? 'cart_unmark' : 'cart_mark')),
      _ctxItem('packs', Icons.inventory_2_rounded, packT('bd_ctx_find')),
      const PopupMenuDivider(),
      _ctxItem('id', Icons.tag_rounded, ssT('ss_ctx_copy_id')),
      _ctxItem('name', Icons.title_rounded, ssT('ss_ctx_copy_name')),
      _ctxItem('ids', Icons.copy_all_rounded, ssT('ss_ctx_copy_ids')),
    ]);
    switch (choice) {
      case 'store':
        _openSteamStore(h.appid);
      case 'steamdb':
        _openSteamUrl('https://steamdb.info/app/${h.appid}/');
      case 'protondb':
        _openSteamUrl(ProtonDb.pageUrl(h.appid));
      case 'steam':
        _openSteamUrl('steam://store/${h.appid}');
      case 'ach':
        _ssOpenAchievements(h);
      case 'mark':
        _packs.mark([_ssMark(h)]);
      case 'packs':
        _ssFindPacks(h.appid);
      case 'id':
        await _copyToClipboard('${h.appid}', 'AppID');
      case 'name':
        await _copyToClipboard(h.app.name, 'Name');
      case 'ids':
        final ids = (_ssResult?.hits ?? const <SsHit>[]).map((x) => x.appid).join('\n');
        await Clipboard.setData(ClipboardData(text: ids));
        _showToast(tr('📋 {0} kopiert: {1}', ['AppIDs', '${_ssResult?.hits.length ?? 0}']));
    }
  }

  void _ssShowHelp() {
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(ssT('ss_help_title')),
        content: SizedBox(
          width: 720,
          child: SingleChildScrollView(
            child: SelectableText(ssT('ss_help'), style: const TextStyle(fontFamily: 'monospace', fontSize: 12.5, height: 1.4)),
          ),
        ),
        actions: [TextButton(onPressed: () => Navigator.pop(ctx), child: Text(ssT('ss_close')))],
      ),
    );
  }

  String _ssCell(String col, SsHit h) {
    final a = h.app;
    final comma = L10n.decimalComma;
    switch (col) {
      case 'appid':
        return '${h.appid}';
      case 'name':
        return a.name.isEmpty ? 'App ${h.appid}' : a.name;
      case 'kind':
        const rows = {...kSsKindChoices, 'no_store', 'unknown'};
        return rows.contains(a.kindName) ? ssT('ss_row_kind_${a.kindName}') : a.kindName;
      case 'ach':
        return a.achievements == null ? '' : _fmtNum(a.achievements!);
      case 'price':
        return a.free && a.price < 0 ? ssT('ss_f2p_short') : ssFmtPrice(a.price.toDouble(), comma: comma);
      case 'orig':
        return ssFmtPrice((a.orig >= 0 ? a.orig : a.price).toDouble(), comma: comma);
      case 'discount':
        return a.discount == 0 ? '' : '-${a.discount} %';
      case 'ppa':
        return h.ppa == null ? '' : ssFmtPpa(h.ppa!, comma: comma);
      case 'reviews':
        return a.rvPct < 0 ? '' : '${a.rvPct} %';
      case 'votes':
        return a.rvCount == 0 ? '' : _fmtNum(a.rvCount);
      case 'released':
        return a.comingSoon == true ? ssT('ss_soon_short') : ssFmtDate(a.released);
      case 'platforms':
        return ssPlatformsText(a.platforms);
      case 'deck':
        return const {3: '✔', 2: '◐', 1: '✖'}[a.deck] ?? '';
      case 'beat':
        return ssFmtBeat(h.beat, comma: comma);
      case 'proton':
        return h.proton == null ? '' : ssT('proton_${h.proton!.tier}');
      case 'cards':
        return a.cards ? '🃏' : '';
      case 'tags':
        final t = _ssTagNames();
        return a.tags.take(_ssOpts.tagCount).map(t.tagName).join(', ');
      case 'dev':
        return a.dev;
      case 'pub':
        return a.pub;
      case 'owned':
        return h.owned ? '✔' : '';
    }
    return '';
  }

  /// A small number field with its label in front (like the Python form).
  Widget _ssNumField(AppPalette p, String key, String label, num? value, ValueChanged<String> onChanged,
      {double width = 70}) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        if (label.isNotEmpty) ...[_ssLabel(p, label), const SizedBox(width: 6)],
        SizedBox(
          width: width,
          child: TextFormField(
            key: ValueKey('ss_${key}_$_ssFormGen'),
            initialValue: value == null ? '' : (value is double ? _ssG(value) : '$value'),
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: const InputDecoration(
              isDense: true,
              border: OutlineInputBorder(),
              contentPadding: EdgeInsets.symmetric(horizontal: 8, vertical: 8),
            ),
            onChanged: (v) {
              onChanged(v);
              _ssTyped();
            },
            onFieldSubmitted: (_) => _ssRun(),
          ),
        ),
      ],
    );
  }

  String _ssG(double v) {
    final s = v == v.roundToDouble() ? '${v.toInt()}' : '$v';
    return L10n.decimalComma ? s.replaceAll('.', ',') : s;
  }

  int? _ssInt(String v) => ssNum(v)?.toInt();

  Widget _ssLabel(AppPalette p, String text) =>
      Text(text, style: TextStyle(color: p.muted, fontSize: 12, fontWeight: FontWeight.w600));

  Widget _ssDrop<T>(AppPalette p, String keyName, String label, T value, Map<T, String> items, ValueChanged<T> onChanged) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        _ssLabel(p, label),
        const SizedBox(width: 6),
        DropdownButton<T>(
          key: ValueKey('ss_$keyName'),
          value: value,
          isDense: true,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12.5),
          items: [for (final e in items.entries) DropdownMenuItem<T>(value: e.key, child: Text(e.value))],
          onChanged: (v) {
            if (v == null) return;
            setState(() => onChanged(v));
            _ssRun();
          },
        ),
      ],
    );
  }

  Widget _ssTri(AppPalette p, String key, String label, String value, ValueChanged<String> set) =>
      _ssDrop<String>(p, key, label, value, {for (final k in kSsTri) k: ssT('ss_tri_$k')}, set);

  List<int> _ssIds(String text, Set<int> Function(String) finder) => <int>{
    for (final part in text.split(','))
      if (part.trim().isNotEmpty) ...finder(part.trim()),
  }.toList();

  Widget _ssForm(AppPalette p) {
    final q = _ssQuery;
    final tags = _ssTagNames();
    String names(List<int> ids, String Function(int) name) => ids.map(name).join(', ');
    Widget textRow(String key, String label, String start, ValueChanged<String> set) => Padding(
      padding: const EdgeInsets.only(top: 6),
      child: TextFormField(
        key: ValueKey('ss_${key}_$_ssFormGen'),
        initialValue: start,
        style: TextStyle(color: p.text, fontSize: 12.5),
        decoration: InputDecoration(
          isDense: true,
          labelText: label,
          labelStyle: TextStyle(color: p.muted, fontSize: 12.5),
          border: const OutlineInputBorder(),
        ),
        onChanged: (v) {
          set(v);
          _ssTyped();
        },
        onFieldSubmitted: (_) => _ssRun(),
      ),
    );
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Wrap(
          spacing: 6,
          runSpacing: 6,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            _ssLabel(p, ssT('ss_kinds')),
            for (final k in kSsKindChoices)
              _miniToggleChip(p, ssT('ss_kind_$k'), q.kinds.contains(k), (v) {
                setState(() => v ? q.kinds.add(k) : q.kinds.remove(k));
                _ssRun();
              }),
          ],
        ),
        const SizedBox(height: 8),
        Wrap(
          spacing: 10,
          runSpacing: 8,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            _ssNumField(p, 'ach_min', ssT('ss_ach'), q.achMin, (v) => q.achMin = _ssInt(v)),
            _ssNumField(p, 'ach_max', '–', q.achMax, (v) => q.achMax = _ssInt(v)),
            _ssNumField(p, 'price_min', ssT('ss_price'), q.priceMin, (v) => q.priceMin = ssNum(v)),
            _ssNumField(p, 'price_max', '–', q.priceMax, (v) => q.priceMax = ssNum(v)),
            _ssNumField(p, 'discount_min', ssT('ss_discount_min'), q.discountMin, (v) => q.discountMin = _ssInt(v), width: 54),
            _ssNumField(p, 'ppa_max', ssT('ss_ppa_max'), q.ppaMax, (v) => q.ppaMax = ssNum(v)),
            _ssNumField(p, 'reviews_min', ssT('ss_reviews_min'), q.reviewsMin, (v) => q.reviewsMin = _ssInt(v), width: 54),
            _ssNumField(p, 'votes_min', ssT('ss_votes_min'), q.votesMin, (v) => q.votesMin = _ssInt(v), width: 84),
            _ssNumField(p, 'year_from', ssT('ss_year'), q.yearFrom, (v) => q.yearFrom = _ssInt(v), width: 64),
            _ssNumField(p, 'year_to', '–', q.yearTo, (v) => q.yearTo = _ssInt(v), width: 64),
          ],
        ),
        const SizedBox(height: 8),
        Wrap(
          spacing: 16,
          runSpacing: 6,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            _ssTri(p, 'owned', ssT('ss_owned'), q.owned, (v) => q.owned = v),
            _ssTri(p, 'f2p', ssT('ss_f2p'), q.f2p, (v) => q.f2p = v),
            _ssTri(p, 'free', ssT('ss_free'), q.free, (v) => q.free = v),
            _ssTri(p, 'soon', ssT('ss_soon'), q.soon, (v) => q.soon = v),
            _ssTri(p, 'cards', ssT('ss_cards'), q.cards, (v) => q.cards = v),
            _ssTri(p, 'vr', ssT('ss_vr'), q.vr, (v) => q.vr = v),
          ],
        ),
        const SizedBox(height: 6),
        Wrap(
          spacing: 6,
          runSpacing: 6,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            _ssLabel(p, ssT('ss_platforms')),
            for (final k in const ['windows', 'mac', 'linux'])
              _miniToggleChip(p, ssT('ss_plat_$k'), q.platforms.contains(k), (v) {
                setState(() => v ? q.platforms.add(k) : q.platforms.remove(k));
                _ssRun();
              }),
            const SizedBox(width: 10),
            _ssDrop<String>(p, 'deck', ssT('ss_deck'), q.deck, {for (final k in kSsDeck) k: ssT('ss_deck_$k')},
                (v) => q.deck = v),
            _ssDrop<String>(p, 'proton', ssT('ss_proton'), q.proton, {for (final k in kSsProton) k: ssT('ss_proton_$k')},
                (v) => q.proton = v),
            _ssNumField(p, 'beat_min', ssT('ss_beat'), q.beatMin, (v) => q.beatMin = ssNum(v), width: 54),
            _ssNumField(p, 'beat_max', '–', q.beatMax, (v) => q.beatMax = ssNum(v), width: 54),
          ],
        ),
        textRow('tags_all', ssT('ss_tags_all'), names(q.tagsAll, tags.tagName),
            (v) => q.tagsAll = _ssIds(v, tags.findTags)),
        textRow('tags_none', ssT('ss_tags_none'), names(q.tagsNone, tags.tagName),
            (v) => q.tagsNone = _ssIds(v, tags.findTags)),
        textRow('cats_all', ssT('ss_cats_all'), names(q.catsAll, tags.catName),
            (v) => q.catsAll = _ssIds(v, tags.findCats)),
        Row(
          children: [
            Expanded(child: textRow('dev', ssT('ss_dev'), q.dev, (v) => q.dev = v)),
            const SizedBox(width: 10),
            Expanded(child: textRow('pub', ssT('ss_pub'), q.pub, (v) => q.pub = v)),
          ],
        ),
        Padding(
          padding: const EdgeInsets.only(top: 4),
          child: Text(ssT('ss_tags_hint'), style: TextStyle(color: p.muted, fontSize: 11)),
        ),
        const SizedBox(height: 8),
        Wrap(
          spacing: 14,
          runSpacing: 6,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            _ssDrop<String>(p, 'sort', ssT('ss_sort'), q.sort, {for (final k in kSsSorts) k: ssT('ss_sort_$k')},
                (v) => q.sort = v),
            _miniToggleChip(p, ssT('ss_desc'), q.desc, (v) {
              setState(() => q.desc = v);
              _ssRun();
            }),
            _miniToggleChip(p, ssT('ss_needs_details'), q.needsDetails, (v) {
              setState(() => q.needsDetails = v);
              _ssRun();
            }),
          ],
        ),
      ],
    );
  }

  Widget _ssOptions(AppPalette p) {
    final o = _ssOpts;
    void changed() {
      setState(() {});
      _saveUiPref(o.toConfig());
    }

    Widget num(String key, String label, String start, ValueChanged<String> set, {double width = 70}) => Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        _ssLabel(p, label),
        const SizedBox(width: 6),
        SizedBox(
          width: width,
          child: TextFormField(
            key: ValueKey('ss_opt_$key'),
            initialValue: start,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: const InputDecoration(
              isDense: true,
              border: OutlineInputBorder(),
              contentPadding: EdgeInsets.symmetric(horizontal: 8, vertical: 8),
            ),
            onChanged: (v) {
              set(v);
              changed();
            },
          ),
        ),
      ],
    );
    return Container(
      margin: const EdgeInsets.only(top: 6),
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(p.cardRadius * 0.6),
        border: Border.all(color: p.cardBorder),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Wrap(
            spacing: 12,
            runSpacing: 8,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              num('limit', ssT('ss_opt_limit'), '${o.limit}', (v) => o.limit = (_ssInt(v) ?? 5000).clamp(0, 1000000), width: 84),
              _miniToggleChip(p, ssT('ss_opt_live'), o.live, (v) {
                o.live = v;
                changed();
              }),
              num('delay', ssT('ss_opt_delay'), '${o.delayMs}', (v) => o.delayMs = (_ssInt(v) ?? 400).clamp(0, 5000), width: 64),
              num('tags', ssT('ss_opt_tag_count'), '${o.tagCount}', (v) => o.tagCount = (_ssInt(v) ?? 3).clamp(0, 20), width: 48),
              _miniToggleChip(p, ssT('ss_opt_mark_owned'), o.markOwned, (v) {
                o.markOwned = v;
                changed();
              }),
              num('cheap', ssT('ss_opt_cheap_max'), _ssG(o.cheapMax),
                  (v) => o.cheapMax = (ssNum(v) ?? 1.0).clamp(0.01, 1000.0).toDouble(), width: 64),
              num('lang', ssT('ss_opt_tag_lang'), o.tagLanguage, (v) {
                final l = v.trim().toLowerCase();
                o.tagLanguage = RegExp(r'^[a-z]{0,20}$').hasMatch(l) ? l : '';
              }, width: 110),
              num('facts', ssT('ss_opt_facts_limit'), '${o.factsLimit}',
                  (v) => o.factsLimit = (_ssInt(v) ?? 200).clamp(10, 5000), width: 64),
              for (final (key, label) in const [
                ('proton_cache_days', 'ss_opt_proton_days'),
                ('proton_pause_ms', 'ss_opt_proton_pause'),
              ])
                num(key, ssT(label), '${_protonOpts[key]}', (v) {
                  _protonOpts = ProtonDb.normalize({..._protonOpts, key: _ssInt(v)});
                  _saveUiPref(_protonOpts);
                }, width: 64),
              OutlinedButton(
                onPressed: () => _ssRefreshTags(force: true),
                child: Text(ssT('ss_tags_refresh')),
              ),
              _ssDrop<String>(p, 'double', ssT('ss_opt_double'), o.doubleAction,
                  {for (final k in kSsDoubleActions) k: ssT('ss_dbl_$k')}, (v) {
                o.doubleAction = v;
                _saveUiPref(o.toConfig());
              }),
            ],
          ),
          const SizedBox(height: 8),
          Wrap(
            spacing: 6,
            runSpacing: 6,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              _ssLabel(p, ssT('ss_opt_columns')),
              for (final c in kSsColumns)
                if (c != 'name')
                  _miniToggleChip(p, ssT('ss_col_$c'), o.columns.contains(c), (v) {
                    o.columns = [for (final x in kSsColumns) if (x == 'name' || (x == c ? v : o.columns.contains(x))) x];
                    changed();
                  }),
            ],
          ),
        ],
      ),
    );
  }

  Widget _ssTable(AppPalette p) {
    final cols = [for (final c in _ssOpts.columns) if (kSsColumns.contains(c)) c];
    final hits = _ssShown;
    const nameWidth = 280.0;
    final total = cols.fold<double>(0, (s, c) => s + (c == 'name' ? nameWidth : _ssColWidth[c] ?? 90)) + 16 + CartBox.width;
    Widget cell(String c, Widget child) {
      final w = c == 'name' ? null : _ssColWidth[c] ?? 90;
      final aligned = Align(alignment: _ssRight.contains(c) ? Alignment.centerRight : Alignment.centerLeft, child: child);
      final box = Padding(padding: const EdgeInsets.symmetric(horizontal: 5), child: aligned);
      return w == null ? Expanded(child: box) : SizedBox(width: w, child: box);
    }

    Text text(String c, SsHit h, Color color) => Text(
          _ssCell(c, h),
          maxLines: 1,
          overflow: TextOverflow.ellipsis,
          style: TextStyle(color: color, fontSize: 12.5),
        );

    return LayoutBuilder(builder: (context, box) {
      final width = box.maxWidth > total ? box.maxWidth : total;
      return Scrollbar(
        controller: _ssHScroll,
        child: SingleChildScrollView(
          controller: _ssHScroll,
          scrollDirection: Axis.horizontal,
          child: SizedBox(
            width: width,
            child: Column(
              children: [
                Container(
                  height: 30,
                  decoration: BoxDecoration(border: Border(bottom: BorderSide(color: p.cardBorder))),
                  child: Row(
                    children: [
                      const SizedBox(width: CartBox.width),
                      for (final c in cols)
                        cell(
                          c,
                          InkWell(
                            onTap: _ssColSort[c] == null ? null : () => _ssSortBy(_ssColSort[c]!),
                            child: Text(
                              ssT('ss_col_$c') + (_ssQuery.sort == _ssColSort[c] ? (_ssQuery.desc ? ' ▾' : ' ▴') : ''),
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(color: p.muted, fontSize: 12, fontWeight: FontWeight.w700),
                            ),
                          ),
                        ),
                    ],
                  ),
                ),
                Expanded(
                  child: ListenableBuilder(
                    listenable: _packs,
                    builder: (context, _) => ListView.builder(
                    key: const ValueKey('ss_results'),
                    itemCount: hits.length,
                    itemExtent: 28,
                    itemBuilder: (context, i) {
                      final h = hits[i];
                      final color = _packs.marks.has('$kCartApp:${h.appid}') || (h.owned && _ssOpts.markOwned)
                          ? p.success
                          : (h.app.comingSoon == true
                              ? p.warning
                              : (h.app.kind == kCatKindNoStore ? p.muted : p.text));
                      return ColoredBox(
                        color: i.isOdd ? p.card.withValues(alpha: 0.35) : Colors.transparent,
                        child: Row(
                          children: [
                            // beside the rest: a double click on the row would hold back every click on the box
                            CartBox(palette: p, desk: _packs, index: i, markAt: (n) => _ssMark(hits[n])),
                            Expanded(
                              child: GestureDetector(
                                behavior: HitTestBehavior.opaque,
                                onDoubleTap: () => _ssActivate(h),
                                onSecondaryTapDown: (d) => _ssContextMenu(d.globalPosition, h),
                                onLongPressStart: (d) => _ssContextMenu(d.globalPosition, h),
                                child: Row(
                                  children: [
                                    for (final c in cols)
                                      cell(
                                        c,
                                        c == 'name' && _spicOpts['pic_store_lists'] == true
                                            ? Row(children: [
                                                SteamCoverImage(
                                                  appid: h.appid,
                                                  width: 52,
                                                  height: 24,
                                                  isOwned: h.owned,
                                                  placeholderColor: p.surface,
                                                  iconColor: p.muted,
                                                ),
                                                const SizedBox(width: 8),
                                                Expanded(child: text(c, h, color)),
                                              ])
                                            : text(c, h, color),
                                      ),
                                  ],
                                ),
                              ),
                            ),
                          ],
                        ),
                      );
                    },
                  ),
                  ),
                ),
              ],
            ),
          ),
        ),
      );
    });
  }

  /// The switch "Games | Packs" on top, the cart below both.
  Widget _buildStoreSearchView(AppPalette p) => Padding(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Wrap(spacing: 6, children: [
              for (final packs in const [false, true])
                ChoiceChip(
                  key: ValueKey(packs ? 'store_packs' : 'store_games'),
                  label: Text(packs ? packT('bd_tab_packs') : ssT('ss_kind_game')),
                  selected: _ssPacks == packs,
                  onSelected: (_) => setState(() => _ssPacks = packs),
                ),
            ]),
            const SizedBox(height: 8),
            Expanded(
              child: _ssPacks
                  ? PacksView(
                      palette: p,
                      desk: _packs,
                      openUrl: _openWebUrl,
                      copy: (name) => unawaited(_copyToClipboard(name, 'Name')),
                      live: _ssOpts.live,
                      delayMs: _ssOpts.delayMs,
                    )
                  : _buildGameSearch(p),
            ),
            CartBar(
              palette: p,
              desk: _packs,
              openUrl: _openWebUrl,
              shownMarks: () => _ssPacks
                  ? [for (final h in _packs.visible) CartMark.pack(h.pack)]
                  : [for (final h in _ssShown) if (!h.owned) _ssMark(h)],
            ),
          ],
        ),
      );

  Widget _buildGameSearch(AppPalette p) {
    final res = _ssResult;
    final cat = _catalogCache ? _catalog : null;
    final waiting = cat == null
        ? 0
        : cat.apps.values.where((a) => a.kind != null && a.kind! >= 0 && a.dv < kCatDetailsVersion).length;
    final status = StringBuffer();
    if (_ssBusy) {
      status.write(ssT('ss_searching'));
    } else if (res != null) {
      status.write(ssT('ss_status', {
        'hits': _fmtNum(res.total),
        'apps': _fmtNum(res.searched),
        'sec': res.seconds.toStringAsFixed(2),
      }));
      if (_ssOpts.limit > 0 && res.total > _ssOpts.limit) {
        status.write(' · ${ssT('ss_status_limit', {'n': _fmtNum(_ssOpts.limit)})}');
      }
      if (res.missingDetails > 0) status.write(' · ${ssT('ss_status_missing', {'n': _fmtNum(res.missingDetails)})}');
      if (res.warnings.isNotEmpty) status.write(' · ${ssT('ss_status_unknown', {'words': res.warnings.join(' ')})}');
      if (res.openFacts.isNotEmpty) {
        status.write(' · ${ssT('ss_facts_open', {'n': _fmtNum(res.openCount)})}');
        if (res.openFacts.containsKey(kFactBeat) && !_factOptions.hasKey) status.write(' · ${ssT('ss_facts_no_key')}');
      }
    }
    if (_ssFactText.isNotEmpty) status.write(' · $_ssFactText');
    final presetItems = <String, String>{
      for (final k in kSsPresets.keys) k: ssT('ss_preset_$k'),
      for (final x in _ssOpts.presets) 'own:${x['name']}': '⭐ ${x['name']}',
    };
    return Padding(
      padding: EdgeInsets.zero,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Expanded(
                child: Text(ssT('ss_title'), style: TextStyle(color: p.text, fontSize: 15, fontWeight: FontWeight.w800)),
              ),
              if (!_catalogCache)
                FilledButton(
                  key: const ValueKey('ss_catalog_on'),
                  onPressed: () {
                    setState(() => _catalogCache = true);
                    _saveUiPref({'catalog_cache': true});
                    _byHandAgain('scans');
                    unawaited(_maybeStartCatalog());
                    _ssRun();
                  },
                  child: Text(ssT('ss_catalog_on')),
                ),
              const SizedBox(width: 8),
              OutlinedButton(onPressed: _ssShowHelp, child: Text(ssT('ss_help_btn'))),
              const SizedBox(width: 8),
              OutlinedButton(key: const ValueKey('ss_export'), onPressed: _ssExport, child: Text(ssT('ss_export'))),
            ],
          ),
          const SizedBox(height: 4),
          Text(_catalogCache ? ssT('ss_hint') : ssT('ss_need_catalog'),
              style: TextStyle(color: _catalogCache ? p.accent : p.warning, fontSize: 11.5)),
          if (waiting > 0)
            Text(ssT('ss_upgrading', {'n': _fmtNum(waiting)}), style: TextStyle(color: p.accent, fontSize: 11.5)),
          const SizedBox(height: 8),
          Wrap(
            spacing: 8,
            runSpacing: 6,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              _ssLabel(p, ssT('ss_presets')),
              DropdownButton<String>(
                key: const ValueKey('ss_preset'),
                value: presetItems.containsKey(_ssPresetSel) ? _ssPresetSel : null,
                hint: Text('–', style: TextStyle(color: p.muted)),
                isDense: true,
                dropdownColor: p.surface,
                style: TextStyle(color: p.text, fontSize: 12.5),
                items: [for (final e in presetItems.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
                onChanged: _ssApplyPreset,
              ),
              OutlinedButton(onPressed: _ssSavePreset, child: Text(ssT('ss_preset_save'))),
              TextButton(onPressed: _ssDeletePreset, child: Text(ssT('ss_preset_delete'))),
            ],
          ),
          const SizedBox(height: 6),
          Row(
            children: [
              Expanded(
                child: TextField(
                  key: const ValueKey('ss_line'),
                  controller: _ssTextCtrl,
                  style: TextStyle(color: p.text, fontSize: 13),
                  decoration: InputDecoration(
                    isDense: true,
                    labelText: ssT('ss_line').replaceAll(':', ''),
                    border: const OutlineInputBorder(),
                    prefixIcon: const Icon(Icons.search_rounded, size: 18),
                  ),
                  onChanged: (_) => _ssTyped(),
                  onSubmitted: (_) => _ssRun(),
                ),
              ),
              const SizedBox(width: 8),
              FilledButton(key: const ValueKey('ss_search'), onPressed: _ssRun, child: Text(ssT('ss_search'))),
              const SizedBox(width: 6),
              TextButton(
                onPressed: () {
                  _ssPresetSel = null;
                  _ssApplyQuery(SsQuery());
                },
                child: Text(ssT('ss_reset')),
              ),
            ],
          ),
          Padding(
            padding: const EdgeInsets.only(top: 4, left: 4),
            child: Text(ssT('ss_line_hint'), style: TextStyle(color: p.muted, fontSize: 11)),
          ),
          const SizedBox(height: 4),
          Wrap(
            spacing: 8,
            children: [
              TextButton.icon(
                key: const ValueKey('ss_advanced'),
                onPressed: () => setState(() => _ssAdvanced = !_ssAdvanced),
                icon: Icon(_ssAdvanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, size: 18),
                label: Text(ssT('ss_advanced').replaceFirst('▸ ', '')),
              ),
              TextButton.icon(
                key: const ValueKey('ss_options'),
                onPressed: () => setState(() => _ssOptsOpen = !_ssOptsOpen),
                icon: Icon(_ssOptsOpen ? Icons.expand_less_rounded : Icons.expand_more_rounded, size: 18),
                label: Text(ssT('ss_options')),
              ),
              if (_catalogCache)
                Tooltip(
                  message: ssT('ss_facts_tip', {'n': _ssOpts.factsLimit}),
                  child: TextButton.icon(
                    key: const ValueKey('ss_facts'),
                    onPressed: res == null || (_ssFactRun?.stopped ?? false) ? null : () => unawaited(_ssLoadFacts()),
                    icon: Icon(_ssFactRun == null ? Icons.cloud_download_rounded : Icons.stop_rounded, size: 18),
                    label: Text(_ssFactRun == null ? ssT('ss_facts_btn') : tr(kExtrasDe['xt_stop']!)),
                  ),
                ),
            ],
          ),
          Expanded(
            child: LayoutBuilder(
              builder: (context, room) => Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                if (_ssAdvanced || _ssOptsOpen)
                  ConstrainedBox(
                    constraints: BoxConstraints(
                      // the list keeps at least 140 px, however small the window is
                      maxHeight: math.max(0, math.min(MediaQuery.sizeOf(context).height * 0.45, room.maxHeight - 140)),
                    ),
                    child: SingleChildScrollView(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          if (_ssAdvanced) _ssForm(p),
                          if (_ssOptsOpen) _ssOptions(p),
                        ],
                      ),
                    ),
                  ),
                const SizedBox(height: 6),
                Text(status.toString(), key: const ValueKey('ss_status'), style: TextStyle(color: p.accent, fontSize: 11.5)),
                const SizedBox(height: 4),
                Expanded(
                  child: Container(
                    decoration: BoxDecoration(
                      color: p.card,
                      borderRadius: BorderRadius.circular(p.cardRadius * 0.6),
                      border: Border.all(color: p.cardBorder),
                    ),
                    child: _ssTable(p),
                  ),
                ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }

  // -- v4.0.8: quickest 100 % and achievements over time -------------------------------

  ExtrasHost _extrasHost() => ExtrasHost(
        runner: _extras,
        games: () => [for (final g in _games) ExtrasGame(g.appid, g.name, g.achUnlocked, g.achTotal, isFree: g.isFree)],
        steamId: () => _extrasSid,
        hasKey: () => _apiKeyCtrl.text.trim().isNotEmpty,
        options: () => _extraOpts,
        setOption: (key, value) {
          setState(() => _extraOpts = AchExtras.normalize({..._extraOpts, key: value}));
          _saveUiPref({key: _extraOpts[key]});
        },
        read: () => unawaited(_readExtras()),
        openAchievements: (c) {
          for (final g in _games) {
            if (g.appid == c.appid) unawaited(_openAchievementView(g));
          }
        },
        openUrl: _openWebUrl,
        excluded: () => _userConfig.excluded,
        limited: () => [for (final e in _profileStatuses.entries) if (e.value == kPfLimited) e.key],
        hours: () => BeatTimes.fullHours(_priceDataDir),
      );

  Future<void> _findExtrasSid() async {
    final sid = await _wishSteamId();
    if (mounted && sid != _extrasSid) setState(() => _extrasSid = sid);
  }

  Future<void> _readExtras() async {
    await _findExtrasSid();
    final dir = await SteamLibraryService.findSteamDir(_userConfig.steamPath);
    if (!mounted) return;
    await _extras.start(_extrasHost().games(), _extrasSid, _apiKeyCtrl.text.trim(), dir, _extraOpts);
  }

  Future<void> _openQuickest() async {
    await _findExtrasSid();
    if (!mounted) return;
    await showDialog<void>(
      context: context,
      builder: (_) => QuickestDialog(host: _extrasHost(), palette: AppPalette.of(widget.preset)),
    );
  }

  // -- v4.3.8: rank hunter -------------------------------------------------------------

  /// The hours are live already: a run raises them from its start, never on top of Steam's number.
  Iterable<PreviewGame> get _rankGames =>
      _games.where((g) => rankCounts(isFree: g.isFree, isFamily: g.isFamily, o: _rankOpts));

  double get _rankTotal => _rankGames.fold(0.0, (sum, g) => sum + g.playtimeMinutes) / 60;

  Future<void> _rankTick() async {
    if (!_usingRealSteam || _games.isEmpty) return;
    try {
      final sid = await _wishSteamId(), key = _ladderKeyCtrl.text.trim();
      await _rank.note(sid, _rankTotal, _rankOpts['rank_history_days']! as int);
      if (!_holds('scans') && _rank.isDue((await _rank.load(sid)).$2, sid, _rankOpts, key)) await _askLadder();
    } on Object catch (e) {
      DebugLogger.instance.warn('rank', '$kRankFile: ${e.runtimeType}');
    }
  }

  Future<void> _askLadder() async =>
      _rank.fetch(await _wishSteamId(), _rankOpts['rank_ladder_area']! as String, _ladderKeyCtrl.text.trim());

  Future<RankReport?> _rankReport() async {
    if (_games.isEmpty) return null;
    final sid = await _wishSteamId();
    final (samples, ladder) = await _rank.load(sid);
    final cfg = _runConfig, now = DateTime.now().millisecondsSinceEpoch / 1000, total = _rankTotal;
    final recent = _rankGames.fold(0.0, (sum, g) => sum + g.recentMinutes) / 60;
    final pace = rankPace([...samples, (now, total)], recent, _ptSlotsMax, _rankOpts, now);
    final open = _rankGames.where((g) => g.isOpen).toList();
    final endless = EtaEngine.isEndlessPlaytime(cfg);
    return RankReport.of(
      total,
      pace,
      _rankOpts,
      limit: endless ? null : total + open.fold(0.0, (sum, g) => sum + EtaEngine.runSecondsForGame(g, cfg)) / 3600,
      openHours: [
        if (cfg.skipAboveHours > 0)
          for (final g in _rankGames)
            if (g.isOpen || (g.state == GameRunState.done && g.ptHold.isEmpty)) g.playtimeMinutes / 60,
      ],
      ladder: ladder,
      ownId: sid,
    );
  }

  RankHost _rankHost() => RankHost(
        report: _rankReport,
        running: () => _playtimeRunning ? _rankGames.where((g) => g.state == GameRunState.running).length : 0,
        options: () => _rankOpts,
        hasKey: () => _ladderKeyCtrl.text.trim().isNotEmpty,
        keeper: _rank,
        ask: _askLadder,
        openSettings: () => setState(() => _tab = NavTab.settings),
        openUrl: _openWebUrl,
      );

  Widget _buildStatsView(AppPalette p) {
    final de = L10n.decimalComma;
    final cfg = _userConfig;
    final source = PriceTarget.normalizeSource(cfg.priceSource);
    final st = StatsDashboard.compute(_games, _statsStore, _statsOwn, source);
    // One truth for "total playtime": with the rank hunter on the page, the tile counts the same games.
    final allHours = _rankOpts['rank_card'] == true ? _rankTotal : st.totalHours;
    final cur = st.currency;
    String money(double v) => StatsDashboard.money(v, cur, de);
    String hrs(double v) => StatsDashboard.hoursText(v, de);
    String cnt(int v) => StatsDashboard.count(v, de);
    String pct(num a, num b) => b == 0 ? '–' : '${(a / b * 100).toStringAsFixed(0)} %';
    final sourceLabel = switch (source) {
      PriceTarget.sourceCurrent => tr('aktueller Steam-Preis'),
      PriceTarget.sourceLowest => tr('Steam-Tiefstpreis (IsThereAnyDeal)'),
      PriceTarget.sourceOwn => tr('nur eigene Preise'),
      _ => tr('Steam-Normalpreis'),
    };
    final String status;
    if (_games.isEmpty) {
      status = tr('Lade zuerst deine Bibliothek – dann erscheinen hier alle Zahlen.');
    } else if (_statsStore.isEmpty) {
      status = tr('Noch keine Preise geladen – klick auf „Preise laden“ für Kontowert und Preis pro Stunde (Steam-Store, kostenlos, ohne Schlüssel).');
    } else {
      status = tr('{0} Titel, {1} mit Preis. Kontowert und Preis pro Stunde nutzen: {2} (änderbar unter Spielzeit › Preis pro Stunde). Eigene Preise gewinnen immer.',
          [st.total, st.priced, sourceLabel]);
    }
    final peak = st.buckets.fold<int>(1, (m, b) => b.$2 > m ? b.$2 : m);
    final bucketLabels = {
      'never': tr('nie'),
      'lt1': '< 1 h',
      'h1_5': '1–5 h',
      'h5_20': '5–20 h',
      'h20_100': '20–100 h',
      'h100': '100+ h',
    };
    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 16),
      children: [
        Wrap(
          spacing: 8,
          runSpacing: 8,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            Text(tr('📈 Statistik deiner Bibliothek'),
                style: TextStyle(color: p.text, fontSize: 15, fontWeight: FontWeight.w800)),
            OutlinedButton.icon(
              key: const ValueKey('stats_refresh'),
              onPressed: _loadStatsCache,
              icon: const Icon(Icons.refresh_rounded, size: 15),
              label: Text(tr('Aktualisieren')),
            ),
            OutlinedButton.icon(
              key: const ValueKey('stats_fast'),
              onPressed: _openQuickest,
              icon: const Icon(Icons.emoji_events_outlined, size: 15),
              label: Text(extrasT('xt_fast_btn')),
            ),
            FilledButton.icon(
              key: const ValueKey('stats_load_prices'),
              onPressed: _statsLoading || _games.isEmpty ? null : _loadStatsPrices,
              icon: const Icon(Icons.euro_rounded, size: 15),
              label: Text(_statsLoading ? tr('Lade Preise…') : tr('Preise laden')),
            ),
          ],
        ),
        const SizedBox(height: 6),
        Text(status, style: TextStyle(color: p.accent, fontSize: 11.5)),
        const SizedBox(height: 12),
        if (_rankOpts['rank_card'] == true) ...[
          RankHunterCard(host: _rankHost(), palette: p),
          const SizedBox(height: 12),
        ],
        Wrap(
          spacing: 10,
          runSpacing: 10,
          children: [
            _statTile(p, 'games', tr('Titel'), cnt(st.total),
                tr('{0} Spiele · {1} gratis', [cnt(st.total - st.free), cnt(st.free)]), p.accent),
            _statTile(p, 'played', tr('Gespielt'), cnt(st.played),
                tr('{0} gespielt · {1} nie gestartet', [pct(st.played, st.total), cnt(st.unplayed)]), p.accent),
            _statTile(p, 'hours', tr('Gesamtspielzeit'), hrs(allHours),
                tr('das sind {0} Tage am Stück', [(allHours / 24).toStringAsFixed(0)]), p.accent),
            _statTile(p, 'avg', tr('Ø pro gespieltem Spiel'), hrs(st.avgHours),
                tr('Median {0}', [hrs(st.medianHours)]), p.accent),
            _statTile(p, 'value', tr('Kontowert'), st.priced > 0 ? money(st.valueChosen) : '–',
                tr('normal {0} · jetzt {1}\nTiefstpreis {2}', [
                  money(st.valueRegular),
                  money(st.valueCurrent),
                  st.lowestKnown > 0 ? money(st.valueLowest) : '–',
                ]),
                p.success),
            _statTile(p, 'unplayed_value', tr('Wert nie gespielt'), st.priced > 0 ? money(st.valueUnplayed) : '–',
                tr('der berühmte Pile of Shame'), p.warning),
            _statTile(p, 'per_hour', tr('Preis pro Stunde'), st.perHour == null ? '–' : '${money(st.perHour!)} / h',
                tr('über {0} Spiele mit Preis (gespielte)', [st.priced]), p.success),
            _statTile(p, 'at_goal', tr('Bei 0,00 € pro Stunde'), cnt(st.atGoal),
                tr('Spiele, die schon auf 0,00 €/h runden'), p.success),
            _statTile(p, 'ach', tr('Achievements'),
                st.achTotal > 0 ? '${cnt(st.achUnlocked)} / ${cnt(st.achTotal)}' : '–',
                st.achTotal > 0 ? pct(st.achUnlocked, st.achTotal) : tr('erst Achievement-Zahlen laden'),
                p.accentSecondary),
            _statTile(p, 'perfect', tr('Perfekte Spiele'), cnt(st.achPerfect),
                tr('von {0} Spielen mit Achievements', [st.achGames]), p.accentSecondary),
            _statTile(p, 'started', tr('Angefangen'), cnt(st.achStarted),
                tr('Spiele mit mindestens einem Achievement'), p.accentSecondary),
            _statTile(
                p,
                'ach_avg',
                tr('Ø Fortschritt'),
                st.achGames > 0
                    ? '${st.achAvgPercent.toStringAsFixed(1).replaceAll('.', de ? ',' : '.')} %'
                    : '–',
                tr('über alle Spiele mit Achievements'),
                p.accentSecondary),
          ],
        ),
        const SizedBox(height: 14),
        UnlockHistoryCard(host: _extrasHost(), palette: p),
        const SizedBox(height: 14),
        Wrap(
          spacing: 10,
          runSpacing: 10,
          crossAxisAlignment: WrapCrossAlignment.start,
          children: [
            _statsListCard(p, tr('Verteilung der Spielzeit'), [
              SizedBox(
                height: 170,
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.end,
                  children: [
                    for (final b in st.buckets)
                      Expanded(
                        child: Padding(
                          padding: const EdgeInsets.symmetric(horizontal: 4),
                          child: Column(
                            mainAxisAlignment: MainAxisAlignment.end,
                            children: [
                              Text('${b.$2}', style: TextStyle(color: p.text, fontSize: 11)),
                              const SizedBox(height: 3),
                              Container(
                                height: 120 * b.$2 / peak + 2,
                                decoration: BoxDecoration(
                                  color: b.$1 == 'never' ? p.muted : p.accent,
                                  borderRadius: BorderRadius.circular(4),
                                ),
                              ),
                              const SizedBox(height: 4),
                              Text(bucketLabels[b.$1] ?? b.$1,
                                  maxLines: 1,
                                  overflow: TextOverflow.ellipsis,
                                  style: TextStyle(color: p.muted, fontSize: 10)),
                            ],
                          ),
                        ),
                      ),
                  ],
                ),
              ),
            ]),
            _statsListCard(p, tr('Meistgespielt'), [
              for (final t in st.topPlayed) _statsRow(p, t.$2, [hrs(t.$3)]),
            ]),
            _statsListCard(p, tr('Teuerste Stunden'), [
              for (final v in st.worstValue)
                _statsRow(p, v.name, [money(v.price), hrs(v.hours), money(v.perHour ?? 0)]),
            ], empty: tr('Noch keine Preise geladen.')),
            _statsListCard(p, tr('Fast bei 0,00 €/h'), [
              for (final v in st.closest)
                _statsRow(p, v.name, [money(v.price), hrs(v.hours), money(v.perHour ?? 0)]),
            ], empty: tr('Noch keine Preise geladen.')),
          ],
        ),
      ],
    );
  }

  Widget _buildLogView(AppPalette p) {
    final logPath = DebugLogger.instance.file?.path ?? _userConfig.logFilePath;
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Wrap(
            spacing: 8,
            runSpacing: 8,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    tr('🧾 Live- & Debug-Protokoll ({0} Einträge • Datei: {1})', [_logs.length, _logFileSize]),
                    style: TextStyle(color: p.text, fontSize: 15, fontWeight: FontWeight.w800),
                  ),
                  Text(
                    logPath,
                    style: TextStyle(color: p.muted, fontSize: 11),
                  ),
                ],
              ),
              for (final entry in [
                (DebugLogger.levelOff, tr('Aus')),
                (DebugLogger.levelImportant, tr('Wichtig')),
                (DebugLogger.levelAll, tr('Alles (Debug)')),
              ])
                InkWell(
                  borderRadius: BorderRadius.circular(10),
                  onTap: () async {
                    setState(() => _debugLevel = entry.$1);
                    DebugLogger.instance.setLevel(entry.$1);
                    if (entry.$1 != DebugLogger.levelOff && DebugLogger.instance.file != null) {
                      await DebugLogger.instance.configure(
                        logFilePath: DebugLogger.instance.file!.path,
                        level: entry.$1,
                        appVersion: kAppVersion,
                        settingsSummary: _userConfig.formatSafeSummary(),
                        startSession: false,
                      );
                    }
                    _saveUiPref({'debug_log_level': entry.$1});
                    await _refreshCoverStats();
                  },
                  child: Container(
                    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                    decoration: BoxDecoration(
                      color: _debugLevel == entry.$1 ? p.accent.withValues(alpha: 0.2) : p.card,
                      borderRadius: BorderRadius.circular(10),
                      border: Border.all(
                        color: _debugLevel == entry.$1 ? p.accent : p.cardBorder,
                      ),
                    ),
                    child: Text(
                      entry.$2,
                      style: TextStyle(
                        color: _debugLevel == entry.$1 ? p.accent : p.muted,
                        fontSize: 11.5,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                  ),
                ),
              _miniToggleChip(
                p,
                tr('DEBUG im Fenster'),
                _debugShowInWindow,
                (v) {
                  setState(() {
                    _debugShowInWindow = v;
                    DebugLogger.instance.showDebugInWindow = v;
                    _logs
                      ..clear()
                      ..addAll(DebugLogger.instance.visibleLines);
                  });
                  _saveUiPref({'debug_show_in_window': v});
                },
              ),
              OutlinedButton.icon(
                onPressed: () => _openFolder(_dataDir),
                style: OutlinedButton.styleFrom(
                  foregroundColor: p.accent,
                  side: BorderSide(color: p.cardBorder),
                ),
                icon: const Icon(Icons.folder_open_rounded, size: 15),
                label: Text(tr('Ordner'), style: TextStyle(fontSize: 11.5)),
              ),
              OutlinedButton.icon(
                onPressed: () async {
                  await Clipboard.setData(ClipboardData(text: _logs.reversed.join('\n')));
                  _showToast(tr('📋 Log in die Zwischenablage kopiert!'));
                },
                style: OutlinedButton.styleFrom(
                  foregroundColor: p.accentSecondary,
                  side: BorderSide(color: p.cardBorder),
                ),
                icon: const Icon(Icons.copy_rounded, size: 15),
                label: Text(tr('Kopieren'), style: TextStyle(fontSize: 11.5)),
              ),
              OutlinedButton.icon(
                onPressed: () async {
                  await DebugLogger.instance.clearFile();
                  final sz = await DebugLogger.instance.fileSizeLabel();
                  if (!mounted) return;
                  setState(() {
                    _logs.clear();
                    _logFileSize = sz;
                  });
                },
                style: OutlinedButton.styleFrom(
                  foregroundColor: p.muted,
                  side: BorderSide(color: p.cardBorder),
                ),
                icon: const Icon(Icons.delete_outline_rounded, size: 15),
                label: Text(tr('Datei leeren'), style: TextStyle(fontSize: 11.5)),
              ),
            ],
          ),
          const SizedBox(height: 8),
          _buildLogLimitsRow(p),
          const SizedBox(height: 10),
          Expanded(
            child: Container(
              width: double.infinity,
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: p.card,
                borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
                border: Border.all(color: p.cardBorder),
              ),
              child: _logs.isEmpty
                  ? Center(
                      child: Text(
                        tr('Noch keine Log-Einträge in dieser Sitzung.'),
                        style: TextStyle(color: p.muted, fontSize: 12.5),
                      ),
                    )
                  : ListView.builder(
                      itemCount: _logs.length,
                      itemExtent: 23,
                      itemBuilder: (_, i) {
                        final line = _logs[i];
                        final color = line.contains('[ERROR/')
                            ? p.danger
                            : (line.contains('[WARN/')
                                ? p.warning
                                : (line.contains('[DEBUG/') ? p.muted : p.text));
                        return SelectableText(
                          line,
                          style: TextStyle(
                            color: color,
                            fontFamily: 'Consolas',
                            fontSize: 11.5,
                          ),
                        );
                      },
                    ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildSettingsView(AppPalette p) {
    final shared = SlotShare.isOn(_shareOpts);
    final totalSlots = shared ? _ptSlotsMax : _playtimeSlots + _achSlots;
    final poolColor = shared ? p.accent : _poolColor(p, totalSlots);
    final dataDir = _dataDir;

    // Align keeps the page at the top: the tab switcher centres children that are shorter
    // than the window, which left a gap above the page on tall screens with 3 columns.
    return Align(
      alignment: Alignment.topCenter,
      child: SingleChildScrollView(
      padding: const EdgeInsets.all(18),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Text(
                tr('⚙️ Einstellungen, Themes & Cache'),
                style: TextStyle(color: p.text, fontSize: 18, fontWeight: FontWeight.w800),
              ),
              const Spacer(),
              ElevatedButton.icon(
                onPressed: () => unawaited(_saveAllSettings()),
                style: ElevatedButton.styleFrom(
                  backgroundColor: p.accent,
                  foregroundColor: p.bg,
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 11),
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                ),
                icon: const Icon(Icons.save_rounded, size: 16),
                label: Text(tr('Alle Einstellungen speichern'), style: TextStyle(fontWeight: FontWeight.w800, fontSize: 12.5)),
              ),
            ],
          ),
          const SizedBox(height: 12),

          // v3.4.8: 1, 2 or 3 columns depending on the window width (see settingsColumnsFor).
          _settingsMasonry([
          // Phone remote first: it is what people look for when they come here for it.
          _remoteSettingsCard(p),

          // Card 1: Themes, OSD-Safe & Ambient
          _settingsCard(p, tr('🎨 Themes, OSD-Safe-Zone & Darstellung'), [
            _languagePicker(p),
            const SizedBox(height: 10),
            _updateRow(p),
            UpdateOptionsBox(
              key: ValueKey('update_options_$_accGen'),
              palette: p,
              options: _updateOpts,
              checkUpdates: _checkUpdates,
              onCheckUpdates: (v) {
                setState(() => _checkUpdates = v);
                _saveUiPref({'check_updates': v});
              },
              permission: UpdatePermissionRow(palette: p, onChanged: _askUpdatesAlone),
              onChanged: (next) {
                setState(() => _updateOpts = next);
                // the old name keeps a version before v4.2.0 in step
                _saveUiPref({...next, 'update_auto_download': next['update_mode'] != kUpdateOff});
              },
            ),
            const SizedBox(height: 10),
            _autostartRow(p),
            const SizedBox(height: 10),
            _refundRow(p),
            const SizedBox(height: 10),
            _licenceRow(p),
            const SizedBox(height: 14),
            Row(
              children: AppStylePreset.values.map((preset) {
                final pal = AppPalette.of(preset);
                final selected = preset == widget.preset;
                return Expanded(
                  child: Padding(
                    padding: const EdgeInsets.only(right: 10),
                    child: InkWell(
                      borderRadius: BorderRadius.circular(pal.cardRadius),
                      onTap: () {
                        widget.onPresetChanged(preset);
                        _saveUiPref({'ui_theme': preset.name});
                      },
                      child: AnimatedContainer(
                        duration: const Duration(milliseconds: 220),
                        padding: const EdgeInsets.all(12),
                        decoration: BoxDecoration(
                          gradient: LinearGradient(colors: [pal.bg, pal.bgGradientEnd]),
                          borderRadius: BorderRadius.circular(pal.cardRadius),
                          border: Border.all(
                            color: selected ? pal.accent : pal.cardBorder,
                            width: selected ? 2 : 1,
                          ),
                        ),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Row(
                              children: [
                                Icon(preset.icon, color: pal.accent, size: 19),
                                const Spacer(),
                                if (selected) _tinyTag(pal, tr('✔ Aktiv'), pal.success),
                              ],
                            ),
                            const SizedBox(height: 6),
                            Text(preset.label, style: TextStyle(color: pal.text, fontSize: 14, fontWeight: FontWeight.w800)),
                            Text(tr(preset.subtitle), style: TextStyle(color: pal.muted, fontSize: 11)),
                          ],
                        ),
                      ),
                    ),
                  ),
                );
              }).toList(),
            ),
            const SizedBox(height: 8),
            SwitchListTile(
              contentPadding: EdgeInsets.zero,
              activeThumbColor: p.warning,
              title: Text(
                tr('📊 MSI Afterburner / RTSS OSD-Safe-Zone'),
                style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w600),
              ),
              subtitle: Text(
                tr('Schiebt Sidebar & Hauptbereich unter dein FPS-/Hardware-Overlay.'),
                style: TextStyle(color: p.muted, fontSize: 11.5),
              ),
              value: _osdSafeMode,
              onChanged: (v) {
                setState(() => _osdSafeMode = v);
                _saveUiPref({'ui_osd_safe': v});
              },
            ),
            if (_osdSafeMode) ...[
              Text(tr('Sidebar-Abstand oben: {0} px', [_osdSidebarTopPad.round()]), style: TextStyle(color: p.muted, fontSize: 11.5)),
              Slider(
                value: _osdSidebarTopPad,
                min: 100,
                max: 380,
                divisions: 28,
                activeColor: p.warning,
                onChanged: (v) => setState(() => _osdSidebarTopPad = v),
                onChangeEnd: (v) => _saveUiPref({'ui_osd_sidebar_pad': v}),
              ),
              Text(tr('Hauptbereich-Abstand oben: {0} px', [_osdMainTopPad.round()]), style: TextStyle(color: p.muted, fontSize: 11.5)),
              Slider(
                value: _osdMainTopPad,
                min: 40,
                max: 280,
                divisions: 24,
                activeColor: p.warning,
                onChanged: (v) => setState(() => _osdMainTopPad = v),
                onChangeEnd: (v) => _saveUiPref({'ui_osd_main_pad': v}),
              ),
            ],
            SwitchListTile(
              contentPadding: EdgeInsets.zero,
              activeThumbColor: p.accent,
              title: Text(
                tr('Ambient-Animationen (FPS-Counter aktiv halten, 0 % GPU im Hintergrund)'),
                style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w600),
              ),
              value: _ambientEnabled,
              onChanged: (v) {
                setState(() => _ambientEnabled = v);
                _syncAmbientController();
                _saveUiPref({'ui_ambient_enabled': v});
              },
            ),
          ]),

          // Card 2: Cover Image Cache & Package Cache (in Documents)
          // v3.8.9: ONE place for every cache – folder, storage, covers, Steam catalog,
          // profile check, catalog statistics, the cache table and (folded) the rules
          _settingsCard(p, tr('🗄️ Cache & Steam-Katalog (steam_cache.db)'), [
            Text(
              tr('Alles, was sich die App von Steam merkt, damit sie nicht noch einmal fragen muss – an einem Platz. Stell es dir als Notizblock der App vor: Was hier steht, lässt sich jederzeit neu von Steam laden; Löschen kostet also nie Fortschritt. Deine Einstellungen und dein Fortschritt liegen NICHT hier.'),
              style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35),
            ),
            _cacheSectionTitle(p, tr('① Wo die Caches liegen')),
            Text(
              tr('Speichert Steam-Cover dauerhaft unter {0}\\store_pictures.db und alle übrigen Caches in steam_cache.db.', [CacheDir.of(dataDir)]),
              style: TextStyle(color: p.muted, fontSize: 11.5),
            ),
            const SizedBox(height: 4),
            Text(tr('Aktiv: {0}', [CacheDir.of(dataDir)]),
                key: const ValueKey('cache_dir_active'), style: TextStyle(color: p.accentSecondary, fontSize: 12)),
            const SizedBox(height: 4),
            Text(tr(kCacheDirHintDe), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              crossAxisAlignment: WrapCrossAlignment.center,
              children: [
                Text(tr('Bilder-Cache-Modus:'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
                for (final item in [
                  (CoverCache.modeOff, tr('Aus (nur RAM)')),
                  (CoverCache.modeOwned, tr('Nur eigene Spiele')),
                  (CoverCache.modeAll, tr('Komplett für alle (inkl. Free Packages)')),
                ])
                  InkWell(
                    borderRadius: BorderRadius.circular(10),
                    onTap: () {
                      setState(() => _coverCacheMode = item.$1);
                      CoverCache.instance.configure(mode: item.$1);
                      _saveUiPref({'cover_cache_mode': item.$1});
                      _showToast(tr('🖼️ Bilder-Cache-Modus: {0}', [item.$2]));
                    },
                    child: Container(
                      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                      decoration: BoxDecoration(
                        color: _coverCacheMode == item.$1 ? p.accent.withValues(alpha: 0.2) : p.surface,
                        borderRadius: BorderRadius.circular(10),
                        border: Border.all(
                          color: _coverCacheMode == item.$1 ? p.accent : p.cardBorder,
                        ),
                      ),
                      child: Text(
                        item.$2,
                        style: TextStyle(
                          color: _coverCacheMode == item.$1 ? p.accent : p.muted,
                          fontSize: 11.5,
                          fontWeight: FontWeight.w700,
                        ),
                      ),
                    ),
                  ),
              ],
            ),
            const SizedBox(height: 10),
            PictureSourcesCard(
              key: ValueKey('pictures_card_$_accGen'),
              palette: p,
              options: _pictureOpts,
              sgdbKey: _sgdbKeyCtrl,
              keyRefused: CoverCache.instance.finder.keyRefused,
              fromSteamGridDb: CoverCache.instance.finder.fromSteamGridDb,
              onChanged: _picturesChanged,
              openUrl: _openWebUrl,
            ),
            const SizedBox(height: 12),
            StorePicturesCard(
              key: ValueKey('store_pictures_card_$_accGen'),
              palette: p,
              options: _spicOpts,
              pictures: _storePictures,
              changed: _spicChanged,
              confirm: (title, text, {bool danger = false}) => _confirm(title: title, message: text, danger: danger),
              say: _showToast,
              catalogOn: _catalogForPictures,
              onChanged: _storePicturesChanged,
            ),
            const SizedBox(height: 10),
            Text(
              tr('Aktuell gecacht: {0} Cover-Bilder ({1}) • {2} hängend/fehlgeschlagen • {3} Free Packages', [_storePictures.status.files, describeBytes(_storePictures.status.size), CoverCache.instance.failedCount, _freePackages.length]),
              style: TextStyle(color: p.accentSecondary, fontSize: 12, fontWeight: FontWeight.w600),
            ),
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                ElevatedButton.icon(
                  onPressed: () => unawaited(_refreshStuckCovers(forceAll: false)),
                  style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
                  icon: const Icon(Icons.refresh_rounded, size: 15),
                  label: Text(tr('Bilder-Cache erneuern (hängende Bilder)'), style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700)),
                ),
                OutlinedButton.icon(
                  onPressed: () => unawaited(_refreshStuckCovers(forceAll: true)),
                  style: OutlinedButton.styleFrom(foregroundColor: p.accentSecondary, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.sync_rounded, size: 15),
                  label: Text(tr('Alle Cover neu laden'), style: TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  onPressed: () async {
                    CacheStore.delete(CacheDir.file(dataDir, 'free_cache.json')); // v3.7.4: steam_cache.db
                    setState(() => _freePackages = buildDemoFreePackages());
                    _showToast(tr('🗑 Paket-Cache (Free-Packages-Suche) geleert.'));
                  },
                  style: OutlinedButton.styleFrom(foregroundColor: p.danger, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.delete_forever_rounded, size: 15),
                  label: Text(tr('Paket-Cache leeren'), style: TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  onPressed: () => _openFolder(dataDir),
                  style: OutlinedButton.styleFrom(foregroundColor: p.muted, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.folder_open_rounded, size: 15),
                  label: Text(tr('Datenordner öffnen'), style: TextStyle(fontSize: 12)),
                ),
              ],
            ),
            ..._cacheOverviewWidgets(p),
          ]),

          // Card 3: Steam Account, Storage & Test
          _settingsCard(p, tr('🔑 Steam-Konto, Speicherort & Steamworks-Test'), [
            Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _apiKeyCtrl,
                    onChanged: (_) => setState(() {}),
                    obscureText: true,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Steam Web API Key (optional – lokal geht auch ohne)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: TextField(
                    controller: _steamIdCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('SteamID64 (leer = Auto aus Steam)'), isDense: true),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 6),
            Row(
              children: [
                Expanded(
                  child: Text(
                    tr('Aktiver Modus: {0}', [RunControl.apiModeText(_apiKeyCtrl.text)]),
                    style: TextStyle(color: p.muted, fontSize: 12),
                  ),
                ),
                TextButton.icon(
                  onPressed: () => _openCompareModesDialog(p),
                  icon: Icon(Icons.info_outline_rounded, size: 15, color: p.accent),
                  label: Text(tr('Vorteile & Nachteile'), style: TextStyle(color: p.accent, fontSize: 12)),
                ),
              ],
            ),
            const SizedBox(height: 10),
            Row(
              children: [
                Expanded(
                  flex: 3,
                  child: TextField(
                    controller: _steamPathCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Steam-Ordner (leer = automatisch erkennen)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: TextField(
                    controller: _testAppIdCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: const InputDecoration(labelText: 'Test-AppID', isDense: true),
                  ),
                ),
                const SizedBox(width: 10),
                OutlinedButton.icon(
                  onPressed: () async {
                    final tid = int.tryParse(_testAppIdCtrl.text.trim()) ?? 480;
                    if (_steamDllPath == null || NativeWorkerManager.findWorkerExe() == null) {
                      _showToast(tr('⚠ Steamworks-DLL oder steam_worker.exe nicht gefunden.'));
                      return;
                    }
                    final ok = await _workerMgr.startGame(
                      appid: tid,
                      dllPath: _steamDllPath!,
                      seconds: 10,
                      owner: 'test',
                    );
                    _showToast(ok
                        ? tr('🧪 10-Sekunden-Steamworks-Test gestartet (App {0})!', [tid])
                        : tr('⚠ Test konnte nicht gestartet werden.'));
                  },
                  style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.science_rounded, size: 15),
                  label: Text(tr('Test starten'), style: TextStyle(fontSize: 12)),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Wrap(
              spacing: 8,
              runSpacing: 6,
              crossAxisAlignment: WrapCrossAlignment.center,
              children: [
                _miniToggleChip(p, tr('Debug: steam_api64.dll eines Spiels statt Steams eigener steamclient64.dll'),
                    _gameDllDebug, (v) async {
                  setState(() => _gameDllDebug = v);
                  final dll = await SteamworksFinder.findDll(
                      customSteamPath: _steamPathCtrl.text.trim(), mode: v ? 'game' : 'steamclient');
                  if (!mounted) return;
                  setState(() => _steamDllPath = dll);
                }),
                Text(
                  _steamDllPath == null
                      ? tr('Steam-Bibliothek: nicht gefunden')
                      : tr('Steam-Bibliothek: {0}', [_steamDllPath!]),
                  style: TextStyle(color: p.muted, fontSize: 11.5),
                ),
              ],
            ),
            ..._securityWidgets(p),
          ]),

          // Card 4: Library & Filters
          _settingsCard(p, tr('📚 Bibliothek & Spiel-Filter'), [
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                _miniToggleChip(p, tr('Gekaufte Spiele'), _includeGames, (v) => setState(() => _includeGames = v)),
                _miniToggleChip(p, tr('Gratis-Lizenzen'), _includeFree, (v) => setState(() => _includeFree = v)),
                _miniToggleChip(p, tr('Apps & Tools'), _includeApps, (v) => setState(() => _includeApps = v)),
                _miniToggleChip(p, tr('Manuelle AppIDs'), _includeExtra, (v) => setState(() => _includeExtra = v)),
                _miniToggleChip(p, famT('include_family'), _familyOpts['include_family'] == true,
                    (v) => unawaited(_familyChanged({..._familyOpts, 'include_family': v}))),
              ],
            ),
            const SizedBox(height: 10),
            Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _extraAppIdsCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Zusätzliche manuelle AppIDs (Komma-getrennt)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: TextField(
                    controller: _nameFilterCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Dauerhafter Namensfilter (leer = alle)'), isDense: true),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 10),
            TextField(
              controller: _excludedCtrl,
              style: TextStyle(color: p.text, fontSize: 12.5),
              decoration: InputDecoration(labelText: tr('Ausgeschlossene AppIDs (Anti-Cheat / Multiplayer, z. B. 730, 570, 440)'), isDense: true),
            ),
          ]),

          // Card 5: Playtime, Achievements, 32-Slot Pool & Cleanup
          _settingsCard(p, tr('⏱ Spielzeit, 🏆 Achievements & ⚡ 32-Slot-Pool'), [
            Row(
              children: [
                Icon(Icons.memory_rounded, size: 16, color: poolColor),
                const SizedBox(width: 8),
                Expanded(
                  child: Text(
                    shared
                        ? shareT('share_note', {'total': totalSlots, 'ach': math.min(_achSlots, totalSlots)})
                        : totalSlots > 32
                        ? tr('⛔ Über Steam-Limit ({0}/32)! Bitte auf max. 32 gesamt aufteilen.', [totalSlots])
                        : (totalSlots == 32
                            ? tr('⚠ Steam-Pool voll (32/32): Weitere echte Spiele speichern keine Spielzeit!')
                            : tr('✔ Gemeinsamer Steam-Pool: {0} Spielzeit + {1} Achievements = {2}/32 ({3} frei)', [_playtimeSlots, _achSlots, totalSlots, 32 - totalSlots])),
                    style: TextStyle(color: poolColor, fontSize: 12.5, fontWeight: FontWeight.w700),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 8),
            if (!shared) ...[
              Text(tr('Spielzeit parallel: {0}', [_playtimeSlots]), style: TextStyle(color: p.muted, fontSize: 12)),
              Slider(
                value: _playtimeSlots.toDouble(),
                min: 1,
                max: 32,
                divisions: 31,
                activeColor: p.accent,
                onChanged: (v) => setState(() => _playtimeSlots = v.round()),
                onChangeEnd: (v) => _saveUiPref({'max_parallel': v.round()}),
              ),
            ],
            Text(tr('Achievements parallel: {0}', [_achSlots]), style: TextStyle(color: p.muted, fontSize: 12)),
            Slider(
              value: _achSlots.toDouble(),
              min: 1,
              max: 32,
              divisions: 31,
              activeColor: p.accentSecondary,
              onChanged: (v) => setState(() => _achSlots = v.round()),
              onChangeEnd: (v) => _saveUiPref({'achievements_max_parallel': v.round()}),
            ),
            Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _targetHoursCtrl,
                    onChanged: (_) => setState(() {}),
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Ziel-Spielzeit Std. (0 = aus)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _maxHoursCtrl,
                    onChanged: (_) => setState(() {}),
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Max. Std./Durchgang (0 = aus)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _autoRefreshCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Auto-Refresh Min. (0 = aus)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _achMaxCtrl,
                    onChanged: (_) => setState(() {}),
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Max. Ach./Spiel (0 = alle)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _achDelayCtrl,
                    onChanged: (_) => setState(() {}),
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Ach.-Verzögerung (Sek.)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    key: const ValueKey('ach_delay_max'),
                    controller: _achDelayMaxCtrl,
                    onChanged: (_) => setState(() {}),
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('bis (zufällig, Sek.)'), isDense: true),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Text(
              _ptTargetMode == PriceTarget.modeBeat
                  ? beatT('playtime_mode_beat')
                  : _ptTargetMode == PriceTarget.modePrice
                  ? tr('Jedes Spiel läuft bis zu seinem eigenen Ziel aus dem Preis pro Stunde (siehe unten).')
                  : _ptTargetMode == PriceTarget.modeCombo
                      ? ((double.tryParse(_targetHoursCtrl.text.replaceAll(',', '.')) ?? 0) > 0
                          ? tr('Kombiniert: Spiele mit Preis laufen bis zum Preis pro Stunde (unten), Gratisspiele, Apps und Tools bis {0} h.',
                              [_targetHoursCtrl.text.trim()])
                          : tr('Kombiniert, aber die Ziel-Spielzeit ist 0: Es laufen nur Spiele mit Preis. Trag Stunden für Gratisspiele, Apps und Tools ein.'))
                  : RunControl.playtimeModeText(
                      double.tryParse(_targetHoursCtrl.text.replaceAll(',', '.')) ?? 0,
                      double.tryParse(_maxHoursCtrl.text.replaceAll(',', '.')) ?? 0,
                    ),
              style: TextStyle(color: p.muted, fontSize: 12),
            ),
            const SizedBox(height: 8),
            _priceTargetBox(p),
            const SizedBox(height: 8),
            BeatTimesBox(
              key: ValueKey('beat_box_${_accGen}_$_beatFormGen'),
              palette: p,
              options: _beatOpts,
              onChanged: (o) => setState(() => _beatOpts = o),
              clientId: _igdbIdCtrl,
              clientSecret: _igdbSecretCtrl,
              status: _beatStatus,
              onSave: _savePriceSettings,
              onReload: _usingRealSteam ? () => _savePriceSettings(force: true) : null,
              onImport: _usingRealSteam ? _importOwnTimes : null,
              onGetKey: () => _openWebUrl(BeatTimes.keyPage),
            ),
            const SizedBox(height: 2),
            Text(
              RunControl.pacingPreview(
                _achSlots,
                int.tryParse(_achMaxCtrl.text.trim()) ?? 0,
                double.tryParse(_achDelayCtrl.text.replaceAll(',', '.')) ?? 0,
                delayMaxSeconds: double.tryParse(_achDelayMaxCtrl.text.replaceAll(',', '.')) ?? 0,
                natural: _achNatural,
              ),
              style: TextStyle(color: p.muted, fontSize: 12),
            ),
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                _miniToggleChip(p, tr('Standby / Auf neue Spiele warten'), _watchForNewGames, (v) => setState(() => _watchForNewGames = v)),
                _miniToggleChip(p, tr('Pausieren, während ich selbst spiele'), _pauseWhenPlaying,
                    (v) => setState(() => _pauseWhenPlaying = v)),
                SizedBox(
                  width: 260,
                  child: TextField(
                    key: const ValueKey('pause_ignore'),
                    controller: _pauseIgnoreCtrl,
                    style: TextStyle(color: p.text, fontSize: 12),
                    decoration: InputDecoration(
                        isDense: true, labelText: tr('Zählt nicht als Spielen (AppIDs)')),
                  ),
                ),
                _miniToggleChip(p, tr('Natürlich freischalten (häufigste zuerst)'), _achNatural, (v) => setState(() => _achNatural = v)),
                _miniToggleChip(p, tr('Achievements zählen: ganze Bibliothek'), _achCountLibrary,
                    (v) => setState(() => _achCountLibrary = v)),
                _miniToggleChip(p, tr('Achievements zählen: wie das Steam-Profil'), _achCountSteam, (v) {
                  setState(() => _achCountSteam = v);
                  if (v) {
                    _byHandAgain('scans');
                    unawaited(_startProfileScan());
                  }
                }),
                for (final key in kReachDefaults.keys)
                  if (key == 'ach_table_on' || _reachOpts['ach_table_on'] == true)
                    Tooltip(
                      message: reachT('ach_table_hint'),
                      child: _miniToggleChip(p, reachT(key), _reachOpts[key] == true,
                          (v) => setState(() => _reachOpts = {..._reachOpts, key: v})),
                    ),
                TextButton(
                  onPressed: _explainAchCounts,
                  child: Text(tr('Warum zwei Zahlen?'), style: TextStyle(color: p.accent, fontSize: 12)),
                ),
                _miniToggleChip(p, tr('Steam-Reste automatisch bereinigen'), _cleanupSteamLeftovers, (v) => setState(() => _cleanupSteamLeftovers = v)),
              ],
            ),
            const SizedBox(height: 6),
            LimitWatchBox(
              key: ValueKey('limit_box_$_accGen'),
              palette: p,
              options: _limitOpts,
              pauseWhenPlaying: _pauseWhenPlaying,
              onChanged: (o) {
                setState(() => _limitOpts = o);
                _saveUiPref(o);
              },
            ),
            // v3.8.9: profile check + Steam catalog moved to the card "Cache & Steam catalog"
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                OutlinedButton.icon(
                  onPressed: () async {
                    final res = await SteamCleanupService.cleanLeftovers(customSteamPath: _userConfig.steamPath);
                    _showToast(tr('🧹 Steam-Cleanup: {0} Shader-Ordner + {1} Registry-Reste entfernt.', [res.removedShaderDirs, res.removedRegistryKeys]));
                  },
                  style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.cleaning_services_rounded, size: 15),
                  label: Text(tr('Steam-Reste bereinigen'), style: TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  onPressed: () async {
                    final ok = await _confirm(
                      title: tr('Steam neu starten?'),
                      message: tr('Steam jetzt sauber beenden und neu starten, um die Bibliotheksanzeige zurückzusetzen? (Du bleibst eingeloggt.)'),
                      okLabel: tr('Neu starten'),
                    );
                    if (!ok) return;
                    _showToast(tr('🔄 Starte Steam neu …'));
                    final res = await SteamCleanupService.restartSteam(customSteamPath: _userConfig.steamPath);
                    _showToast(res.ok ? '✔ ${res.message}' : '⚠ ${res.message}');
                  },
                  style: OutlinedButton.styleFrom(foregroundColor: p.warning, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.restart_alt_rounded, size: 15),
                  label: Text(tr('Steam neu starten'), style: TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  key: const ValueKey('storage_open'),
                  onPressed: () => unawaited(_openStorage()),
                  style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.storage_rounded, size: 15),
                  label: Text(tr('Speicher & Installationen …'), style: TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  key: const ValueKey('savegames_open'),
                  onPressed: () => unawaited(_openSavegames()),
                  style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.save_alt_rounded, size: 15),
                  label: Text(tr('Spielstände …'), style: TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  key: const ValueKey('media_open'),
                  onPressed: () => unawaited(_openMedia()),
                  style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.photo_library_outlined, size: 15),
                  label: Text('${medT('med_title')} …', style: const TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  key: const ValueKey('collections_open'),
                  onPressed: () => unawaited(_openCollections()),
                  style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.label_outline_rounded, size: 15),
                  label: Text(tr('Sammlungen aufräumen …'), style: TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  onPressed: () async {
                    final ok = await _confirm(
                      title: tr('Fortschritt zurücksetzen?'),
                      message: tr('Vergessen, welche Spiele schon erledigt sind (Spielzeit und Achievements)?'),
                      okLabel: tr('Zurücksetzen'),
                      danger: true,
                    );
                    if (!ok) return;
                    _doneIds.clear();
                    _achDoneIds.clear();
                    await ConfigStore.saveIdSet('done.json', _doneIds);
                    await ConfigStore.saveIdSet('achievements_done.json', _achDoneIds);
                    setState(() {
                      for (final g in _games) {
                        g.achCheckedProtected = false;
                        if (g.state == GameRunState.done) g.state = GameRunState.queued;
                      }
                    });
                    _showToast(tr('🗑 Erledigt-Listen (done.json & achievements_done.json) zurückgesetzt.'));
                  },
                  style: OutlinedButton.styleFrom(foregroundColor: p.danger, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.restore_rounded, size: 15),
                  label: Text(tr('Erledigt-Listen zurücksetzen'), style: TextStyle(fontSize: 12)),
                ),
              ],
            ),
          ]),

          // Card 6: Free Packages, Session & Auto-Pipeline
          _settingsCard(p, tr('🎁 Free Packages, Web-Session & Cooldown'), [
            Row(
              children: [
                Expanded(
                  child: Text(
                    tr('Die Store-Scan-Filter, Presets und Sortieroptionen findest du jetzt direkt über der Liste im Free-Packages-Tab (inkl. Live-Speicherung).'),
                    style: TextStyle(color: p.muted, fontSize: 12),
                  ),
                ),
                const SizedBox(width: 10),
                OutlinedButton.icon(
                  onPressed: () => setState(() {
                    _tab = NavTab.freePackages;
                    _freeScanPanelExpanded = true;
                  }),
                  style: OutlinedButton.styleFrom(
                    foregroundColor: p.accent,
                    side: BorderSide(color: p.cardBorder),
                  ),
                  icon: const Icon(Icons.tune_rounded, size: 15),
                  label: Text(tr('Scan-Filter öffnen'), style: TextStyle(fontSize: 12)),
                ),
              ],
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _freeBatchCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Batch-Größe (0 = endlos)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _freeCooldownCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Cooldown (Min.)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _freeProbeSecCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Cooldown-Probe (Sek.)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _freeMaxRejCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Auto-Skip nach N× (0=aus)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _freeReqDelayCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Delay (Sek.)'), isDense: true),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 10),
            Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _freeWindowLimitCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('Steam-Limit: max. Aktivierungen (0 = aus)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _freeWindowMinCtrl,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('… pro (Min.)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  flex: 3,
                  child: Text(
                    tr('Die App zählt ihre Aktivierungen selbst mit und pausiert, bevor Steam sperrt (Steams echtes Limit: etwa 30 pro 90 Min.).'),
                    style: TextStyle(color: p.muted, fontSize: 11.5),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                _miniToggleChip(p, tr('Cooldown-Früh-Probe aktiv'), _cooldownProbeEnabled, (v) => setState(() => _cooldownProbeEnabled = v)),
                _miniToggleChip(p, tr('Endlos-Schleife (nach Cooldown nächste Pakete holen)'), _pipelineLoop, (v) => setState(() => _pipelineLoop = v)),
                _miniToggleChip(p, tr('Steam-Anmeldung merken (wie alle Geheimnisse mit AES-256 verschlüsselt)'), _freeSaveCookies, (v) => setState(() => _freeSaveCookies = v)),
              ],
            ),
            const SizedBox(height: 10),
            Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _freeSessionIdCtrl,
                    obscureText: true,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('sessionid Cookie (via Mini-Browser)'), isDense: true),
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: TextField(
                    controller: _freeLoginSecureCtrl,
                    obscureText: true,
                    style: TextStyle(color: p.text, fontSize: 12.5),
                    decoration: InputDecoration(labelText: tr('steamLoginSecure Cookie (via Mini-Browser)'), isDense: true),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                ElevatedButton.icon(
                  onPressed: _loginActive ? null : () => unawaited(_runSteamMiniBrowserLogin()),
                  style: ElevatedButton.styleFrom(backgroundColor: p.success, foregroundColor: p.bg),
                  icon: const Icon(Icons.vpn_key_rounded, size: 15),
                  label: Text(_loginActive ? tr('Mini-Browser läuft…') : tr('Steam Mini-Browser Login'), style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w800)),
                ),
                OutlinedButton.icon(
                  onPressed: _sessionChecking ? null : () => unawaited(_testFreeSession()),
                  style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.verified_user_rounded, size: 15),
                  label: Text(_sessionChecking ? tr('Prüfe …') : tr('Session prüfen'), style: const TextStyle(fontSize: 12)),
                ),
                OutlinedButton.icon(
                  onPressed: () async {
                    final profileDir = '$dataDir${Platform.pathSeparator}steam_login_profile';
                    await SteamMiniBrowserLogin.clearLoginProfile(profileDir);
                    await ConfigStore.savePatch({'free_sessionid': '', 'free_steam_login_secure': ''});
                    _freeSessionIdCtrl.clear();
                    _freeLoginSecureCtrl.clear();
                    _showToast(tr('🗑 Mini-Browser Login-Profil & Session-Cookies gelöscht.'));
                  },
                  style: OutlinedButton.styleFrom(foregroundColor: p.warning, side: BorderSide(color: p.cardBorder)),
                  icon: const Icon(Icons.no_accounts_rounded, size: 15),
                  label: Text(tr('Login-Profil löschen'), style: TextStyle(fontSize: 12)),
                ),
              ],
            ),
          ]),

          // Card 7: the log level and size limits live in the Log tab since v3.0.3.
          _settingsCard(p, tr('🧾 Debug-Log-Datei (steam_idle.log)'), [
            Text(
              tr('Log-Stufe, Teilen ab einer Größe und wie viele alte Teile bleiben stellst du jetzt direkt im Reiter "Live-Log" ein (Größe: {0}).', [_logFileSize]),
              style: TextStyle(color: p.muted, fontSize: 11.5),
            ),
          ]),

          // Card 8 (v3.8.0): stats & achievement editor
          _editorSettingsCard(p),
          // Card 9 (v3.8.1): idle schedules
          _scheduleSettingsCard(p),
          // Card 10 (v3.9.5): playing on another device
          _otherDeviceSettingsCard(p),
          // Card 11 (v3.9.7): unlock pace like a real playthrough
          _settingsCard(p, '🎯 ${paceT('pace_group')}', [
            UnlockPacingCard(
              key: ValueKey('pace_card_$_accGen'),
              palette: p,
              options: _paceOpts,
              onChanged: (o) => setState(() => _paceOpts = o),
              apiKey: () => _apiKeyCtrl.text.trim(),
              maxCount: int.tryParse(_achMaxCtrl.text.trim()) ?? 0,
            ),
          ]),
          // Card 12 (v3.9.9): AI assistants (MCP)
          _settingsCard(p, '🤖 ${tr('KI-Assistenten (MCP)')}', [
            AiPanel(ai: _ai, p: p, confirm: _confirm),
          ]),
          // Card 13 (v4.0.2): switching between Steam accounts
          _settingsCard(p, '👥 ${accT('acc_title')}', [
            AccountsCard(
              palette: p,
              options: _accOpts,
              onOptions: (patch) {
                setState(() => _accOpts = _accOpts.patched(patch));
                _saveUiPref(_accOpts.toConfig());
              },
              load: _accLoad,
              onSwitch: (a, {required listsOnly}) => unawaited(_accSwitch(a, listsOnly: listsOnly)),
              onOpenBackups: () {
                final dir = Directory(ProfileStore(_dataDir).backups)..createSync(recursive: true);
                _openFolder(dir.path);
              },
              busy: _accBusy,
              status: _accStatus,
              generation: _accGen,
            ),
          ]),
          // Card 14 (v4.0.5): Steam events
          _settingsCard(p, '🎪 ${evT('ev_title')}', [
            EventsCard(
              palette: p,
              desk: _events,
              onOptions: (patch) {
                _events.setOptions(_events.options.patched(patch));
                _saveUiPref(_events.options.toConfig());
              },
              confirm: (message) => _confirm(title: evT('ev_title'), message: message),
              openUrl: _openWebUrl,
            ),
          ]),
          // Card 15 (v4.0.8): quickest 100 %, guide search, achievements over time
          _settingsCard(p, '🏁 ${extrasT('xt_section_fast')}', [
            AchExtrasCard(palette: p, options: _extraOpts, onChanged: (o) => setState(() => _extraOpts = o)),
          ]),
          // Card 16 (v4.0.9): shared places
          _settingsCard(p, '⇄ ${shareT('share_title')}', [
            SlotShareCard(
              key: ValueKey('share_card_$_accGen'),
              palette: p,
              options: _shareOpts,
              onChanged: _shareChanged,
              note: (o) => shareNote(o,
                  achSlots: _achSlots,
                  pauseWhenPlaying: _pauseWhenPlaying,
                  pace: _paceOpts,
                  maxCount: int.tryParse(_achMaxCtrl.text.trim()) ?? 0),
            ),
          ]),
          // Card 17 (v4.1.2): Steam family
          _settingsCard(p, '👪 ${famT('fam_title')}', [
            FamilyCard(
              key: ValueKey('family_card_$_accGen'),
              palette: p,
              options: _familyOpts,
              games: _games,
              busy: _liveRefreshBusy,
              onChanged: (o) => unawaited(_familyChanged(o)),
              onRefresh: () => unawaited(_familyChanged(_familyOpts, ask: true)),
            ),
          ]),
          // Card 18 (v4.2.6): every folder of the program
          _settingsCard(p, '📁 ${foldT('fold_title')}', [
            FoldersCard(
              key: ValueKey('folders_card_$_accGen'),
              palette: p,
              settings: _folderSettings,
              tiedUp: () => _tiedUp || _swappingFiles || _closingForUpdate,
              save: _saveFolderOption,
              switchOver: _foldersSwitched,
              hold: _storePictures.hold,
              restart: _restartProgram,
              open: _openFolder,
              say: _showToast,
            ),
          ]),
          // Card 19 (v4.3.1): push messages to the phone
          _settingsCard(p, '📨 ${ppT('pp_title')}', [
            PhonePushCard(
              palette: p,
              push: _phonePush,
              copy: (text) => unawaited(_copyToClipboard(text, 'ntfy')),
              confirm: (message) => _confirm(title: ppT('pp_title'), message: message),
              openUrl: _openWebUrl,
            ),
          ]),
          // Card 20 (v4.3.7): tripwire for the playtime
          _settingsCard(p, '⏱ ${tripT('tw_title')}', [
            TripwireCard(
              key: ValueKey('tripwire_card_$_accGen'),
              palette: p,
              desk: _tripwire,
              onOptions: (o) {
                _tripwire.setOptions(o);
                _saveUiPref(o);
              },
            ),
          ]),
          // Card 21 (v4.3.8): rank hunter
          _settingsCard(p, '🏆 ${rankT('rk_title')}', [
            RankSettingsCard(
              key: ValueKey('rank_card_$_accGen'),
              palette: p,
              options: _rankOpts,
              ladderKey: _ladderKeyCtrl,
              onChanged: (o) {
                setState(() => _rankOpts = o);
                _saveUiPref({...o, 'ladder_key': _ladderKeyCtrl.text.trim()});
              },
              openUrl: _openWebUrl,
            ),
          ]),
          // Card 22 (v4.3.9): good-morning report
          _settingsCard(p, '☕ ${mrT('mr_title')}', [
            MorningCard(
              key: ValueKey('morning_card_$_accGen'),
              palette: p,
              desk: _morning,
              onOptions: (patch) {
                _morning.setOptions(_morning.options.patched(patch));
                _saveUiPref(_morning.options.toConfig());
              },
            ),
          ]),
          // Card 23 (v4.4.0): stop everything
          _settingsCard(p, '⏹ ${stopT('stopall_btn')}', [
            StopAllCard(
              key: ValueKey('stop_card_$_accGen'),
              palette: p,
              options: _stopOpts,
              onChanged: (o) {
                setState(() => _stopOpts = o);
                _saveUiPref(o);
              },
            ),
          ]),
          // Card 24 (v4.4.6): Steam sign-in with the phone
          _settingsCard(p, '🔑 ${plT('pl_title')}', [PhoneLoginCard(palette: p, login: _phoneLogin)]),
          ]),
        ],
      ),
      ),
    );
  }

  /// "Session prüfen": are the Steam Store cookies still logged in?
  Future<void> _testFreeSession() async {
    setState(() => _sessionChecking = true);
    final sid = _freeSessionIdCtrl.text.trim().isNotEmpty ? _freeSessionIdCtrl.text.trim() : _userConfig.freeSessionId;
    final sls = _freeLoginSecureCtrl.text.trim().isNotEmpty
        ? _freeLoginSecureCtrl.text.trim()
        : _userConfig.freeSteamLoginSecure;
    final (ok, info) = await FreePackagesService.verifySession(sessionId: sid, steamLoginSecure: sls);
    if (!mounted) return;
    setState(() => _sessionChecking = false);
    _showToast(ok ? tr('✔ Session gültig – eingeloggt als {0}', [info]) : tr('✖ Session ungültig / abgelaufen: {0}', [trDyn(info)]));
    _addLog(ok ? tr('Session-Test: OK ({0})', [info]) : tr('Session-Test fehlgeschlagen: {0}', [info]), tag: 'login');
  }

  /// "Liste anzeigen": everything still to do, with per-game run time and
  /// the estimated total duration for the current parallel slots.
  void _openQueueListDialog(AppPalette p, {required bool achievements}) {
    final List<PreviewGame> todo;
    final String summary;
    if (achievements) {
      todo = _sortedAchievementGames()
          .where((g) =>
              g.hasOpenAchievements &&
              !g.achCheckedProtected &&
              !RefundGuard.isHeld(g.appid) &&
              g.achHold.isEmpty &&
              g.state != GameRunState.excluded)
          .toList();
      final known = todo.where((g) => g.achTotal > 0).fold<int>(0, (a, g) => a + (g.achTotal - g.achUnlocked));
      final unknown = todo.where((g) => g.achTotal < 0).length;
      summary = tr('{0} Spiele mit offenen Achievements • {1} offene Achievements{2} • {3} parallel', [todo.length, known, unknown > 0 ? tr(' (+ {0} Spiele mit unbekannter Anzahl)', [unknown]) : '', _achSlots]);
    } else {
      todo = RunControl.sortPlaytimeView(
        _games.where((g) => g.isOpen).toList(),
        _runConfig,
        _ptOrder,
        seed: _ptRandomSeed,
      );
      final eta = _eta.estimatePlaytime(_games, _runConfig, _ptSlotsMax);
      final done = _games.where((g) => g.state == GameRunState.done).length;
      final excluded = _games.where((g) => g.state == GameRunState.excluded).length;
      summary = tr('{0} Spiele offen • geschätzte Gesamtdauer: {1} bei {2} parallel • {3} fertig • {4} ausgeschlossen', [todo.length, eta.endless ? tr('∞ (Endlos-Modus)') : RunControl.formatDuration(eta.seconds), _ptSlotsMax, done, excluded]);
    }
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius),
          side: BorderSide(color: p.cardBorder),
        ),
        title: Text(achievements ? tr('Achievements – offene Spiele') : tr('Spiele zum Abarbeiten'),
            style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 640,
          height: 440,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(summary, style: TextStyle(color: p.muted, fontSize: 12.5, height: 1.4)),
              const SizedBox(height: 10),
              Row(
                children: [
                  SizedBox(width: 84, child: Text('AppID', style: _thStyle(p))),
                  Expanded(child: Text(tr('Name'), style: _thStyle(p))),
                  SizedBox(
                    width: 110,
                    child: Text(achievements ? tr('Achievements') : tr('Spielzeit'),
                        textAlign: TextAlign.right, style: _thStyle(p)),
                  ),
                  SizedBox(
                    width: 100,
                    child: Text(achievements ? tr('Offen') : tr('Laufzeit'), textAlign: TextAlign.right, style: _thStyle(p)),
                  ),
                ],
              ),
              Divider(color: p.cardBorder, height: 12),
              Expanded(
                child: todo.isEmpty
                    ? Center(child: Text(tr('Nichts mehr zu tun 🎉'), style: TextStyle(color: p.muted)))
                    : ListView.builder(
                        itemCount: todo.length,
                        itemBuilder: (_, i) {
                          final g = todo[i];
                          final String c3;
                          final String c4;
                          if (achievements) {
                            c3 = g.achTotal > 0 ? '${g.achUnlocked} / ${g.achTotal}' : '?';
                            c4 = g.achTotal > 0 ? '${g.achTotal - g.achUnlocked}' : '?';
                          } else {
                            c3 = '${(g.playtimeMinutes / 60).toStringAsFixed(1)} h';
                            final secs = EtaEngine.runSecondsForGame(g, _runConfig);
                            c4 = EtaEngine.isEndlessPlaytime(_runConfig) ? '∞' : RunControl.formatDuration(secs);
                          }
                          final st = TextStyle(color: p.text, fontSize: 12.5);
                          return Padding(
                            padding: const EdgeInsets.symmetric(vertical: 3),
                            child: Row(
                              children: [
                                SizedBox(width: 84, child: Text('${g.appid}', style: TextStyle(color: p.muted, fontSize: 12))),
                                Expanded(child: Text(g.name, overflow: TextOverflow.ellipsis, style: st)),
                                SizedBox(width: 110, child: Text(c3, textAlign: TextAlign.right, style: st)),
                                SizedBox(width: 100, child: Text(c4, textAlign: TextAlign.right, style: st)),
                              ],
                            ),
                          );
                        },
                      ),
              ),
            ],
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: Text(tr('Schließen'), style: TextStyle(color: p.accent)),
          ),
        ],
      ),
    );
  }

  void _openCompareModesDialog(AppPalette p) {
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius),
          side: BorderSide(color: p.cardBorder),
        ),
        title: Text(tr('Lokal-Modus (ohne Key) vs. Steam Web API-Key'), style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 620,
          child: SingleChildScrollView(
            child: Text(RunControl.compareModesText, style: TextStyle(color: p.text, fontSize: 12.5, height: 1.45)),
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: Text(tr('Schließen'), style: TextStyle(color: p.accent)),
          ),
        ],
      ),
    );
  }

  void _openSubIdImportDialog(AppPalette p) {
    final ctrl = TextEditingController();
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius),
          side: BorderSide(color: p.cardBorder),
        ),
        title: Text(tr('SteamDB SubIDs importieren'), style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 480,
          child: TextField(
            controller: ctrl,
            maxLines: 6,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: InputDecoration(
              hintText: tr('SteamDB Free-Packages Liste oder SubIDs hier einfügen (z. B. 41201, 34912, …)'),
            ),
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: Text(tr('Abbrechen'), style: TextStyle(color: p.muted)),
          ),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
            onPressed: () {
              final ids = FreePackagesService.parseSubIdImport(ctrl.text);
              final existingSubs = _freePackages.map((x) => x.subid).toSet();
              var added = 0;
              setState(() {
                for (final sid in ids) {
                  if (existingSubs.contains(sid)) continue;
                  existingSubs.add(sid);
                  _freePackages.insert(
                    0,
                    PreviewFreePackage(
                      appid: 0,
                      subid: sid,
                      name: 'SteamDB SubID $sid',
                      achievements: 0,
                      isDemo: false,
                      detail: 'SteamDB Import',
                    ),
                  );
                  added++;
                }
              });
              Navigator.of(ctx).pop();
              _showToast(tr('📋 {0} neue SteamDB SubIDs importiert!', [added]));
            },
            child: Text(tr('Importieren'), style: TextStyle(fontWeight: FontWeight.w800)),
          ),
        ],
      ),
    );
  }

  /// Re-enables every package Steam rejected (the "Skipped" tab replaced the
  /// old separate "Skipped packages" window).
  /// 3.3.6: takes back every kind of skip except "already owned" and manual ones – before, only
  /// "rejected" came back, so DLCs waiting for a base game or "no free SubID" looked stuck.
  Future<void> _retryRejectedFreePackages() async {
    const keep = {'owned', 'manual'};
    final rejected = _freePackages
        .where((x) => x.state == FreePkgState.skipped && !keep.contains(FreePackagesService.skipCategory(x.detail)))
        .toList();
    if (rejected.isEmpty) {
      _showToast(tr('Keine übersprungenen Pakete zum erneut Versuchen.'));
      return;
    }
    _freeBaseTried.clear();
    for (final x in rejected) {
      await _unskipFreePackage(x, quiet: true);
      _freeFailCounts.remove(x.key);
    }
    if (mounted) setState(() {});
    _showToast(tr('↻ {0} übersprungene Pakete werden erneut versucht.', [rejected.length]));
  }

  // ---- Column search boxes: one search field under every table heading ----
  // Rules (same as the Python program): text, `!word` hides, `>20` `<5`
  // `5..10` compare the first number, `a | b` = either. See core/column_filter.dart.
  final Map<String, TextEditingController> _colFilterCtrls = {};

  TextEditingController _cfCtrl(String table, String col) =>
      _colFilterCtrls.putIfAbsent('$table.$col', () {
        final c = TextEditingController();
        c.addListener(() {
          if (mounted) setState(() {});
        });
        return c;
      });

  Map<String, String> _cfQueries(String table) => {
        for (final e in _colFilterCtrls.entries)
          if (e.key.startsWith('$table.')) e.key.substring(table.length + 1): e.value.text,
      };

  void _cfClear(String table) {
    for (final e in _colFilterCtrls.entries) {
      if (e.key.startsWith('$table.')) e.value.clear();
    }
  }

  String get _cfHelp => tr('Suche in dieser Spalte: Text • !wort blendet aus • >20, <5, 5..10 vergleicht Zahlen • a | b = eins von beiden • Esc leert');

  Widget _cfField(AppPalette p, String table, String col) {
    final ctrl = _cfCtrl(table, col);
    final active = ctrl.text.trim().isNotEmpty;
    return Padding(
      padding: const EdgeInsets.only(right: 6),
      child: Tooltip(
        message: _cfHelp,
        waitDuration: const Duration(milliseconds: 700),
        child: SizedBox(
          height: 24,
          child: CallbackShortcuts(
            bindings: {const SingleActivator(LogicalKeyboardKey.escape): ctrl.clear},
            child: TextField(
              controller: ctrl,
              style: TextStyle(color: p.text, fontSize: 11.5),
              cursorHeight: 13,
              decoration: InputDecoration(
                isDense: true,
                hintText: tr('🔍 suchen'),
                hintStyle: TextStyle(color: p.muted.withValues(alpha: 0.7), fontSize: 11),
                contentPadding: const EdgeInsets.symmetric(horizontal: 7, vertical: 6),
                filled: true,
                fillColor: active ? p.accent.withValues(alpha: 0.18) : p.bg.withValues(alpha: 0.55),
                enabledBorder: OutlineInputBorder(
                  borderRadius: BorderRadius.circular(5),
                  borderSide: BorderSide(color: active ? p.accent : p.cardBorder),
                ),
                focusedBorder: OutlineInputBorder(
                  borderRadius: BorderRadius.circular(5),
                  borderSide: BorderSide(color: p.accent, width: 1.4),
                ),
                suffixIconConstraints: const BoxConstraints(minWidth: 20, maxHeight: 22),
                suffixIcon: active
                    ? InkWell(
                        onTap: ctrl.clear,
                        child: Icon(Icons.close_rounded, size: 13, color: p.muted),
                      )
                    : null,
              ),
            ),
          ),
        ),
      ),
    );
  }

  /// The row of search fields under a table heading; [cells] mirror the
  /// heading's SizedBox/Expanded layout so each field sits under its column.
  Widget _cfBar(AppPalette p, String table, List<Widget> cells) {
    return Container(
      height: 32,
      padding: const EdgeInsets.symmetric(horizontal: 12),
      decoration: BoxDecoration(
        color: p.surface.withValues(alpha: 0.65),
        border: Border(bottom: BorderSide(color: p.cardBorder)),
      ),
      child: Row(children: cells),
    );
  }

  Widget _cfClearButton(AppPalette p, String table, double width) {
    final any = filtersActive(_cfQueries(table));
    return SizedBox(
      width: width,
      child: Align(
        alignment: Alignment.centerRight,
        child: any
            ? Tooltip(
                message: tr('Alle Spalten-Suchen leeren'),
                child: InkWell(
                  onTap: () => _cfClear(table),
                  child: _tinyTag(p, tr('✕ Filter'), p.accent),
                ),
              )
            : const SizedBox.shrink(),
      ),
    );
  }

  String _ptStatusText(PreviewGame g) => switch (g.state) {
        GameRunState.running => tr('▶ Läuft'),
        GameRunState.done => tr('✔ Fertig'),
        GameRunState.excluded => tr('⊘ Ausgeschl.'),
        GameRunState.queued => g.ptHold.isEmpty ? tr('⏳ Wartet') : Family.holdText(g.ptHold),
      };

  String _ptTimeText(PreviewGame g) =>
      '${(g.playtimeMinutes / 60).toStringAsFixed(1)}h / ${(g.targetMinutes / 60).toStringAsFixed(0)}h';

  String _freeStatusText(PreviewFreePackage pkg) => switch (pkg.state) {
        FreePkgState.claimed => tr('✔ Hinzugefügt'),
        FreePkgState.skipped => tr('↷ Überspr.'),
        FreePkgState.cooldown => tr('⏳ Cooldown'),
        FreePkgState.claiming => tr('▶ Läuft…'),
        FreePkgState.waiting => tr('Bereit'),
      };

  TextStyle _thStyle(AppPalette p) => TextStyle(
        color: p.muted,
        fontSize: 11,
        fontWeight: FontWeight.w700,
      );

  Widget _miniKpi(AppPalette p, String label, String value, String sub, Color color) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 7),
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(10),
        border: Border.all(color: p.cardBorder),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Container(
            width: 3,
            height: 26,
            decoration: BoxDecoration(color: color, borderRadius: BorderRadius.circular(2)),
          ),
          const SizedBox(width: 9),
          Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(label, style: TextStyle(color: p.muted, fontSize: 10.5)),
              Row(
                children: [
                  Text(value, style: TextStyle(color: p.text, fontSize: 14.5, fontWeight: FontWeight.w800)),
                  const SizedBox(width: 6),
                  Text(sub, style: TextStyle(color: color, fontSize: 10.5, fontWeight: FontWeight.w600)),
                ],
              ),
            ],
          ),
        ],
      ),
    );
  }

  Widget _densitySwitcher(AppPalette p) {
    return Container(
      padding: const EdgeInsets.all(2),
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(9),
        border: Border.all(color: p.cardBorder),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          _densBtn(p, ViewDensity.compactTable, Icons.table_rows_rounded, 'Kompakt-Tabelle'),
          _densBtn(p, ViewDensity.mediumCards, Icons.view_module_rounded, 'Mittel-Karten'),
          _densBtn(p, ViewDensity.largeCovers, Icons.grid_view_rounded, tr('Große Cover')),
        ],
      ),
    );
  }

  Widget _densBtn(AppPalette p, ViewDensity d, IconData icon, String tip) {
    final active = _density == d;
    return Tooltip(
      message: tip,
      child: InkWell(
        borderRadius: BorderRadius.circular(7),
        onTap: () => setState(() => _density = d),
        child: Container(
          padding: const EdgeInsets.all(6),
          decoration: BoxDecoration(
            color: active ? p.accent.withValues(alpha: 0.22) : Colors.transparent,
            borderRadius: BorderRadius.circular(7),
          ),
          child: Icon(icon, size: 16, color: active ? p.accent : p.muted),
        ),
      ),
    );
  }

  Widget _statusPill(AppPalette p, StatusFilter f, String label) {
    final active = _statusFilter == f;
    return InkWell(
      borderRadius: BorderRadius.circular(14),
      onTap: () => setState(() => _statusFilter = f),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
        decoration: BoxDecoration(
          color: active ? p.accent.withValues(alpha: 0.2) : p.card,
          borderRadius: BorderRadius.circular(14),
          border: Border.all(color: active ? p.accent : p.cardBorder),
        ),
        child: Text(
          label,
          style: TextStyle(
            color: active ? p.accent : p.muted,
            fontSize: 11.5,
            fontWeight: active ? FontWeight.w700 : FontWeight.w500,
          ),
        ),
      ),
    );
  }

  /// Order of the Playtime table AND of the start queue (default: least time
  /// left to the target first, so the first slots go to the games that finish soonest).
  Widget _ptSortDropdown(AppPalette p) {
    return Tooltip(
      message: tr('Gilt für die Tabelle und die Start-Reihenfolge'),
      child: Container(
        height: 36,
        padding: const EdgeInsets.symmetric(horizontal: 10),
        decoration: BoxDecoration(
          color: p.card,
          borderRadius: BorderRadius.circular(9),
          border: Border.all(color: p.cardBorder),
        ),
        child: DropdownButtonHideUnderline(
          child: DropdownButton<String>(
            value: _ptOrder,
            dropdownColor: p.surface,
            style: TextStyle(color: p.text, fontSize: 12),
            items: [
              DropdownMenuItem(value: 'least_left', child: Text(tr('Wenigste Restzeit zuerst'))),
              DropdownMenuItem(value: 'most_left', child: Text(tr('Meiste Restzeit zuerst'))),
              DropdownMenuItem(value: 'name_asc', child: Text('Name (A–Z)')),
              DropdownMenuItem(value: 'name_desc', child: Text('Name (Z–A)')),
              DropdownMenuItem(value: 'random', child: Text(tr('Zufällig'))),
            ],
            onChanged: (v) {
              if (v != null) {
                setState(() => _ptOrder = v);
                _saveUiPref({'playtime_order': v});
              }
            },
          ),
        ),
      ),
    );
  }

  Widget _sortDropdown(AppPalette p) {
    return Container(
      height: 36,
      padding: const EdgeInsets.symmetric(horizontal: 10),
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(9),
        border: Border.all(color: p.cardBorder),
      ),
      child: DropdownButtonHideUnderline(
        child: DropdownButton<String>(
          value: _achOrder,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12),
          items: [
            DropdownMenuItem(value: 'progress', child: Text(tr('Fortschritt (höchster zuerst)'))),
            DropdownMenuItem(value: 'most_achievements', child: Text(tr('Meiste Trophäen zuerst'))),
            DropdownMenuItem(value: 'least_achievements', child: Text(tr('Wenigste Trophäen zuerst'))),
            DropdownMenuItem(value: 'most_open', child: Text(tr('Meiste offene zuerst'))),
            DropdownMenuItem(value: 'name_asc', child: Text('Name (A–Z)')),
            DropdownMenuItem(value: 'name_desc', child: Text('Name (Z–A)')),
            DropdownMenuItem(value: 'random', child: Text(tr('Zufällig'))),
          ],
          onChanged: (v) {
            if (v != null) {
              setState(() => _achOrder = v);
              _saveUiPref({'achievements_order': v});
              if (_achScrollCtrl.hasClients) _achScrollCtrl.jumpTo(0);
            }
          },
        ),
      ),
    );
  }

  /// Store scan with the active filters. With [wipe] ("Alles neu laden") every
  /// Free Packages cache is deleted first (free_cache.json, appdetails_cache.json)
  /// and the list starts empty, so the counters grow again from zero. The
  /// history (claimed_free.json) stays: added/skipped titles keep their state.
  Future<void> _startFreeStoreScan(String filterSummary, {bool wipe = false}) async {
    final keep = <String, PreviewFreePackage>{};
    if (wipe) {
      final choice = await _askFreeReloadOptions();
      if (choice == null) return;
      // Automatic skips came from the caches (price, base game, no free SubID …):
      // by default they are reset and checked again. Added titles always stay.
      var dropped = 0;
      for (final pkg in List<PreviewFreePackage>.of(_freePackages)) {
        if (pkg.state == FreePkgState.skipped) {
          final cat = FreePackagesService.skipCategory(pkg.detail);
          final reset = cat == 'manual' ? choice['manual_skips']! : (cat != 'owned' && choice['auto_skips']!);
          if (reset) {
            await _unskipFreePackage(pkg, quiet: true);
            _freeFailCounts.remove(pkg.key);
            dropped++;
            continue;
          }
        }
        if (pkg.state == FreePkgState.claimed || pkg.state == FreePkgState.skipped) keep[pkg.key] = pkg;
      }
      _freeBaseTried.clear();
      var removed = 0;
      for (final name in [
        if (choice['search']!) 'free_cache.json',
        if (choice['details']!) 'appdetails_cache.json',
      ]) {
        try {
          if (CacheStore.delete(CacheDir.file(_userConfig.dataDirPath, name))) removed++; // v3.7.4
        } catch (_) {}
      }
      if (choice['details']!) _appDetailsCache = null;
      setState(() => _freePackages = []);
      _addLog(tr('🔄 Neu laden: Free-Packages-Caches gelöscht ({0} Dateien) – der ganze Store wird von null an neu durchsucht. {1} Übersprungene wurden zurückgesetzt und werden neu geprüft; Hinzugefügte bleiben.', ['$removed', '$dropped']), tag: 'free');
    }
    final scanOpts = _currentFreeScanOptions();
    setState(() {
      _scanningFreeStore = true;
      _freeScanPaused = false;
      _freeScanPage = 0;
      _freeScanAddedSession = 0;
      _freeScanStoreTotal = 0;
      _freeScanStatusReason = tr('🔍 Starte Steam-Store-Scan ({0})…', [filterSummary]);
    });
    _showToast(tr('🔍 Steam-Store-Scan mit aktiven Filtern gestartet ({0}) …', [filterSummary]));
    // v3.7.4: what the whole-Steam catalog already knows shows up at once, the store search adds the rest
    final instant = _mergeCatalogFreeCandidates();
    if (instant > 0) {
      setState(() => _freeScanStatusReason = tr('📚 {0} Einträge sofort aus dem Steam-Katalog übernommen – die Store-Suche ergänzt den Rest …', [_fmtNum(instant)]));
    }
    // v3.7.7: one Store scan per kind (shown kinds first), so the cache holds every kind and
    // the filter only picks what is shown – demos switched on later are there at once.
    var added = 0;
    for (final kind in scanOpts.kindScanOrder()) {
      if (_disposed || !_scanningFreeStore) break;
      // v3.8.8: kinds the filter hides (demos) are cached quietly – their numbers (35,000+
      // demos) must not show up in the status line as if they were in the list.
      final shown = scanOpts.includesKind(kind);
      added += await FreePackagesService.scanAllStorePackages(
        dataDir: _userConfig.dataDirPath,
        existingAppIds: _freePackages.map((x) => kind == 'playtests' ? x.playtestOf : x.appid).toSet(),
        options: scanOpts.onlyKind(kind),
        apiKey: _userConfig.apiKey,
        steamId: _userConfig.steamId,
        isCancelled: () => _disposed || !_scanningFreeStore,
        onBatch: (batch, total) {
          if (!mounted) return;
          for (final item in batch) {
            final old = keep[item.key];
            if (old != null) {
              item.state = old.state;
              item.detail = old.detail;
            }
          }
          setState(() => _freePackages.insertAll(0, batch));
          _ffSoon();
          unawaited(_ensureFreeAchEnrichment());
        },
        onProgress: (page, scannedTotal, addedTotal, storeTotal) {
          if (!mounted || !shown) return;
          setState(() {
            _freeScanPage = page;
            _freeScanAddedSession = addedTotal;
            if (storeTotal > 0) _freeScanStoreTotal = storeTotal;
          });
        },
        onStatus: (reason, {isPaused = false, retrySeconds, storeTotal}) {
          if (!mounted) return;
          setState(() {
            _freeScanStatusReason = trDyn(reason);
            _freeScanPaused = isPaused;
            if (shown && storeTotal != null && storeTotal > 0) {
              _freeScanStoreTotal = storeTotal;
            }
          });
        },
      );
    }
    if (!mounted) return;
    setState(() => _scanningFreeStore = false);
    _showToast(tr('🔍 Store-Scan beendet: {0} neue Pakete gecacht!', [added]));
    _mergeCatalogFreeCandidates();
  }

  /// "Neu laden" asks what to wipe first; the choice is remembered (same keys as Python).
  Future<Map<String, bool>?> _askFreeReloadOptions() async {
    final p = AppPalette.of(widget.preset);
    final vals = <String, bool>{
      'search': _freeReloadSearch,
      'details': _freeReloadDetails,
      'auto_skips': _freeReloadAutoSkips,
      'manual_skips': _freeReloadManualSkips,
    };
    final labels = <String, String>{
      'search': tr('Such-Cache (Liste, Gesamtzahl und Achievement-Zahlen)'),
      'details': tr('App-Details-Cache (Preise, Basisspiele)'),
      'auto_skips': tr('Automatisch Übersprungene (kostet Geld, Basisspiel fehlt, kein Gratis-Paket …) – werden neu geprüft'),
      'manual_skips': tr('Von mir selbst Übersprungene (Rechtsklick → überspringen)'),
    };
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (ctx, setD) => AlertDialog(
          backgroundColor: p.surface,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(p.cardRadius),
            side: BorderSide(color: p.cardBorder),
          ),
          title: Text(tr('🔄 Free Packages neu laden'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 480,
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(tr('Den ganzen Steam-Store von null an neu durchsuchen. Was soll vorher gelöscht werden?'),
                    style: TextStyle(color: p.muted, fontSize: 13)),
                const SizedBox(height: 8),
                for (final k in labels.keys)
                  CheckboxListTile(
                    dense: true,
                    contentPadding: EdgeInsets.zero,
                    controlAffinity: ListTileControlAffinity.leading,
                    value: vals[k],
                    onChanged: (v) => setD(() => vals[k] = v ?? false),
                    title: Text(labels[k]!, style: TextStyle(color: p.text, fontSize: 12.5)),
                  ),
                const SizedBox(height: 6),
                Text(tr('Schon hinzugefügte Titel bleiben immer. Deine Auswahl wird fürs nächste Mal gemerkt.'),
                    style: TextStyle(color: p.muted, fontSize: 11.5)),
              ],
            ),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.of(ctx).pop(false),
              child: Text(tr('Abbrechen'), style: TextStyle(color: p.muted)),
            ),
            ElevatedButton(
              style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
              onPressed: () => Navigator.of(ctx).pop(true),
              child: Text(tr('🔄 Neu laden'), style: const TextStyle(fontWeight: FontWeight.w800)),
            ),
          ],
        ),
      ),
    );
    if (ok != true) return null;
    setState(() {
      _freeReloadSearch = vals['search']!;
      _freeReloadDetails = vals['details']!;
      _freeReloadAutoSkips = vals['auto_skips']!;
      _freeReloadManualSkips = vals['manual_skips']!;
    });
    _saveUiPref({
      'free_reload_search': _freeReloadSearch,
      'free_reload_details': _freeReloadDetails,
      'free_reload_auto_skips': _freeReloadAutoSkips,
      'free_reload_manual_skips': _freeReloadManualSkips,
    });
    return vals;
  }

  /// Sends every "Geprüft" title back to "Offen" so the next
  /// Achievements run checks it again against Steam's current list.
  Future<void> _retryProtectedAch() async {
    final ids = [for (final g in _games) if (RunControl.achievementTabOf(g) == 'checked') g.appid];
    if (ids.isEmpty) {
      _showToast(tr('Gerade steht kein Titel unter „Geprüft“.'));
      return;
    }
    final ok = await _confirm(
      title: tr('Erneut versuchen'),
      message: tr('{0} Titel aus „Geprüft“ zurück nach „Offen“ schicken? Der nächste Achievements-Lauf prüft sie noch einmal gegen Steams aktuelle Liste. Achievements, die Steam als geschützt markiert (nur der Server darf sie vergeben), kann trotzdem kein Tool freischalten – ein neuer Versuch hilft nur, wenn das Spiel aktualisiert wurde oder vorher etwas schiefging.', ['${ids.length}']),
      okLabel: tr('Erneut versuchen'),
    );
    if (!ok) return;
    final wanted = ids.toSet();
    _licenceRetry(_games.where((g) => wanted.contains(g.appid)));
    setState(() {
      for (final g in _games) {
        if (wanted.contains(g.appid)) g.achCheckedProtected = false;
      }
      _achDoneIds.removeAll(wanted);
      _achTab = 'open';
    });
    if (_usingRealSteam) await ConfigStore.saveIdSet('achievements_done.json', _achDoneIds);
    _addLog(tr('🔁 {0} Titel stehen wieder unter „Offen“ und werden erneut geprüft.', ['${ids.length}']));
    _showToast(tr('🔁 {0} Titel stehen wieder unter „Offen“ und werden erneut geprüft.', ['${ids.length}']));
  }

  Widget _achTabPill(AppPalette p, String id, String label) {
    final active = _achTab == id;
    return InkWell(
      borderRadius: BorderRadius.circular(14),
      onTap: () {
        setState(() => _achTab = id);
        if (_achScrollCtrl.hasClients) _achScrollCtrl.jumpTo(0);
      },
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
        decoration: BoxDecoration(
          color: active ? p.accentSecondary.withValues(alpha: 0.2) : p.card,
          borderRadius: BorderRadius.circular(14),
          border: Border.all(color: active ? p.accentSecondary : p.cardBorder),
        ),
        child: Text(
          label,
          style: TextStyle(
            color: active ? p.accentSecondary : p.muted,
            fontSize: 11.5,
            fontWeight: active ? FontWeight.w700 : FontWeight.w500,
          ),
        ),
      ),
    );
  }

  Widget _freeStatusPill(AppPalette p, String id, String label) {
    final active = _freeStatusFilter == id;
    return InkWell(
      borderRadius: BorderRadius.circular(14),
      onTap: () => setState(() => _freeStatusFilter = id),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
        decoration: BoxDecoration(
          color: active ? p.accent.withValues(alpha: 0.2) : p.card,
          borderRadius: BorderRadius.circular(14),
          border: Border.all(color: active ? p.accent : p.cardBorder),
        ),
        child: Text(
          label,
          style: TextStyle(
            color: active ? p.accent : p.muted,
            fontSize: 11.5,
            fontWeight: active ? FontWeight.w700 : FontWeight.w500,
          ),
        ),
      ),
    );
  }

  Widget _freeSortDropdown(AppPalette p) {
    return Container(
      height: 34,
      padding: const EdgeInsets.symmetric(horizontal: 10),
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(9),
        border: Border.all(color: p.cardBorder),
      ),
      child: DropdownButtonHideUnderline(
        child: DropdownButton<String>(
          value: _freeSortBy,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 11.5),
          items: [
            DropdownMenuItem(value: 'achievements_desc', child: Text(tr('🏆 Meiste Achievements'))),
            DropdownMenuItem(value: 'achievements_asc', child: Text(tr('🏆 Wenigste Achievements'))),
            DropdownMenuItem(value: 'name_asc', child: Text(tr('🔤 Name (A–Z)'))),
            DropdownMenuItem(value: 'name_desc', child: Text(tr('🔤 Name (Z–A)'))),
            DropdownMenuItem(value: 'appid_desc', child: Text(tr('🆕 Neueste (AppID ↓)'))),
            DropdownMenuItem(value: 'appid_asc', child: Text(tr('🕰 Älteste (AppID ↑)'))),
            DropdownMenuItem(value: 'status', child: Text(tr('⚡ Status (Offen zuerst)'))),
            DropdownMenuItem(value: 'random', child: Text(tr('🎲 Zufällig'))),
          ],
          onChanged: (v) {
            if (v != null) {
              setState(() => _freeSortBy = v);
              _saveUiPref({'free_sort_by': v});
              if (_freeScrollCtrl.hasClients) _freeScrollCtrl.jumpTo(0);
            }
          },
        ),
      ),
    );
  }

  Widget _freePresetButton(AppPalette p, String presetId, String label) {
    final active = _activeFreePresetId() == presetId;
    return InkWell(
      borderRadius: BorderRadius.circular(8),
      onTap: () => _applyFreePreset(presetId),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
        decoration: BoxDecoration(
          color: active ? p.accentSecondary.withValues(alpha: 0.22) : p.surface,
          borderRadius: BorderRadius.circular(8),
          border: Border.all(color: active ? p.accentSecondary : p.cardBorder),
        ),
        child: Text(
          label,
          style: TextStyle(
            color: active ? p.accentSecondary : p.text,
            fontSize: 11,
            fontWeight: active ? FontWeight.w800 : FontWeight.w600,
          ),
        ),
      ),
    );
  }

  // -- Watcher mode for giveaways (#13) -------------------------------------

  void _setFreeWatchHours(String raw) {
    final hours = FreeWatch.normalizeHours(raw);
    if (hours == _freeWatchHours) return;
    setState(() => _freeWatchHours = hours);
    _saveUiPref({'free_watch_hours': hours});
    _addLog(
        hours > 0
            ? tr('Wächter: sucht alle {0} h nach neuen Gratis-Aktionen, solange die App offen ist.', ['$hours'])
            : tr('Wächter ausgeschaltet.'),
        tag: 'free');
  }

  String _freeWatchStatusText() {
    String two(int v) => v.toString().padLeft(2, '0');
    String clock(double secs) {
      final d = DateTime.fromMillisecondsSinceEpoch((secs * 1000).round());
      return '${two(d.hour)}:${two(d.minute)}';
    }

    var text = _freeWatchBusy
        ? tr('frage Steam nach Gratis-Aktionen …')
        : _freeWatchHours <= 0
            ? tr('Wächter ist aus')
            : (_freeWatchState.nextCheckAt(_freeWatchHours) > FreeWatchState.nowSeconds()
                ? tr('nächste Prüfung um {0}', [clock(_freeWatchState.nextCheckAt(_freeWatchHours))])
                : tr('nächste Prüfung um {0}', [tr('gleich')]));
    if (_freeWatchState.lastCheck > 0) {
      final d = DateTime.fromMillisecondsSinceEpoch((_freeWatchState.lastCheck * 1000).round());
      text += '  ·  ${tr('zuletzt {0}', ['${two(d.day)}.${two(d.month)}. ${two(d.hour)}:${two(d.minute)}'])}';
    }
    return text;
  }

  Widget _freeWatchRow(AppPalette p) {
    return Wrap(
      spacing: 6,
      runSpacing: 4,
      crossAxisAlignment: WrapCrossAlignment.center,
      children: [
        Tooltip(
          message: tr('Fragt den Steam Store regelmäßig nach Spielen, die gerade zu 100 % reduziert sind (Gratis zum Behalten), und sammelt neue ein.'),
          child: Text(tr('Wächter:'), style: TextStyle(color: p.text, fontSize: 11.5, fontWeight: FontWeight.w600)),
        ),
        Text(tr('alle'), style: TextStyle(color: p.muted, fontSize: 11.5)),
        SizedBox(
          width: 46,
          height: 30,
          child: TextField(
            key: const ValueKey('free_watch_hours'),
            controller: _freeWatchHoursCtrl,
            keyboardType: TextInputType.number,
            style: TextStyle(color: p.text, fontSize: 11.5),
            decoration: const InputDecoration(isDense: true),
            onSubmitted: _setFreeWatchHours,
            onTapOutside: (_) => _setFreeWatchHours(_freeWatchHoursCtrl.text),
          ),
        ),
        Text(tr('Stunden nach neuen Gratis-Aktionen suchen (0 = aus)'), style: TextStyle(color: p.muted, fontSize: 11.5)),
        _tinyScanChip(p, tr('automatisch einsammeln'), _freeWatchClaim, (v) {
          setState(() => _freeWatchClaim = v);
          _saveUiPref({'free_watch_claim': v});
        }),
        TextButton(
          key: const ValueKey('free_watch_now'),
          onPressed: _freeWatchBusy ? null : () => unawaited(_runFreeWatch(manual: true)),
          child: Text(tr('Jetzt prüfen'), style: const TextStyle(fontSize: 11.5)),
        ),
        Text(_freeWatchStatusText(), style: TextStyle(color: p.muted, fontSize: 11)),
      ],
    );
  }

  void _maybeRunFreeWatch() {
    if (!mounted || _freeWatchBusy || _freeRunning || !_usingRealSteam || _accBusy || _holds('free')) return;
    if (_freeWatchState.isDue(_freeWatchHours)) unawaited(_runFreeWatchWhenQuiet());
  }

  /// The watcher claims on its own: it waits until your game is closed.
  Future<void> _runFreeWatchWhenQuiet() async {
    if (DateTime.now().isBefore(_ffWatchAfter)) return;
    if (_freeWatchClaim && _ffOpts['free_pause_when_playing'] == true) {
      final look = PlayDetector(ignored: _playIgnored);
      if ((await look.foreign(_ownWorkerApps)).isNotEmpty) {
        _ffWatchAfter = DateTime.now().add(const Duration(minutes: 1));
        return;
      }
      if (!mounted || _freeWatchBusy || _freeRunning || _accBusy || _holds('free')) return;
    }
    await _runFreeWatch();
  }

  // -- Steam's list of changes (v4.2.7) --------------------------------------

  /// The last column, with the mark of a live find in front.
  String _freeDetail(PreviewFreePackage pkg) =>
      pkg.live ? '📡 ${flT('fl_source')} · ${trDyn(pkg.detail)}' : trDyn(pkg.detail);

  void _liveChanged() {
    if (mounted && !_disposed) setState(() {});
  }

  /// Apps Steam has just changed, fresh from the Store -> the Steam catalog in the cache.
  void _liveApps(Map<int, Map> items) {
    final cat = _catalog;
    if (cat == null || !_catalogCache || !mounted || _disposed) return;
    final free = cat.takeLive(items, DateTime.now().millisecondsSinceEpoch / 1000.0);
    cat.save(); // only the changed entries
    if (free) _mergeCatalogFreeCandidates();
  }

  void _liveOptions(Map<String, Object> next) {
    final patch = {
      for (final e in next.entries)
        if (e.value != _flOpts[e.key]) e.key: e.value
    };
    if (patch.isEmpty) return;
    setState(() => _flOpts = next);
    _saveUiPref(patch);
    if (patch.containsKey('free_live')) {
      _addLog(next['free_live'] == true ? flT('fl_on', {'n': next['free_live_minutes']}) : flT('fl_off'), tag: 'free');
    }
    _live.optionsChanged();
  }

  /// Finds are part of the list; a scan or a reload starts it anew, so they are put back here.
  Future<void> _liveMerge() async {
    if (!_usingRealSteam || _disposed || !mounted) return;
    final finds = _live.finds();
    final keys = {for (final f in finds) f.key};
    final listed = {for (final x in _freePackages) x.key};
    final missing = [
      for (final f in finds)
        if (!listed.contains(f.key)) f.package()
    ];
    bool over(PreviewFreePackage x) => x.live && x.state == FreePkgState.waiting && !keys.contains(x.key);
    if (missing.isEmpty && !_freePackages.any(over)) return;
    final dir = _userConfig.dataDirPath;
    final claimed = await FreeWatch.loadClaimed(dir);
    if (!mounted || _disposed || _accBusy || dir != _userConfig.dataDirPath) return;
    final fresh = FreeWatch.selectNew(missing,
        claimedAppIds: claimed.apps,
        claimedSubIds: claimed.subs,
        skippedKeys: claimed.skipped,
        ownedAppIds: _ownedAppsForFree);
    final now = {for (final x in _freePackages) x.key}; // the list may have changed meanwhile
    fresh.removeWhere((x) => now.contains(x.key));
    if (fresh.isEmpty && !_freePackages.any(over)) return;
    setState(() => _freePackages = [...fresh, ..._freePackages.where((x) => !over(x))]);
    _applyFreeListFilters();
    if (_ff.options.active) unawaited(_ffLoadMissing());
  }

  /// The listener is back: report what is new, and add it when that is wanted without "Start".
  Future<void> _liveLook(LiveLook look) async {
    await _liveMerge();
    if (!mounted || _disposed || !_usingRealSteam || _accBusy) return;
    final front = {for (final (i, f) in _live.finds().indexed) f.key: i};
    final open = [
      for (final x in _filteredFreePackages(overrideStatusFilter: 'waiting'))
        if (front.containsKey(x.key) && x.state == FreePkgState.waiting) x
    ]..sort((a, b) => front[a.key]!.compareTo(front[b.key]!));
    final fresh = {for (final f in look.fresh) f.key: f};
    final names = [
      for (final x in open)
        if (fresh.containsKey(x.key)) x.name
    ];
    if (names.isNotEmpty) {
      final text = flT('fl_found', {
        'n': names.length,
        'names': names.take(10).join(', ') + (names.length > 10 ? ' …' : ''),
      });
      _addLog(text, tag: 'free');
      final timed = open.any((x) => (fresh[x.key]?.ends ?? 0) > 0);
      final tell = _flOpts['free_live_tell'];
      if (tell == 'all' || tell == 'timed' && timed) _showToast(text);
    }
    if (_flOpts['free_live_claim'] != true || _freeRunning || !_userConfig.hasFreeSession) return;
    final todo = [
      for (final x in open)
        if ((_flTries[x.key] ?? 0) < 3) x
    ];
    if (todo.isEmpty) return;
    final acts = await FreePackagesService.loadActivations(_userConfig.dataDirPath);
    final limit = _userConfig.freeWindowLimit;
    if (limit > 0 && ClaimWindow.count(acts, _userConfig.freeWindowMinutes.toDouble()) >= limit) return;
    if (_ffOpts['free_pause_when_playing'] == true &&
        (await PlayDetector(ignored: _playIgnored).foreign(_ownWorkerApps)).isNotEmpty) {
      return;
    }
    if (!mounted || _freeWatchBusy || _freeRunning || _accBusy || _holds('free')) return;
    await _runFreeWatch(found: todo);
  }

  /// Asks Steam for current giveaways and claims the new ones (same rules as the Python app).
  /// [found]: add these finds of the live listener instead.
  Future<void> _runFreeWatch({bool manual = false, List<PreviewFreePackage>? found}) async {
    if (_freeWatchBusy) return;
    if (_freeRunning && manual) {
      _showToast(tr('Free Packages läuft gerade – der Lauf übernimmt das.'));
      return;
    }
    if (manual) _byHandAgain('free');
    final marks = Map.of(_stopMarks);
    setState(() => _freeWatchBusy = true);
    final dataDir = _userConfig.dataDirPath;
    final claim = (_freeWatchClaim || found != null) && _usingRealSteam && _userConfig.hasFreeSession;
    final results = <String, String>{};
    var items = <PreviewFreePackage>[];
    try {
      items = found ?? await FreeWatch.findGiveaways();
      final claimed = await FreeWatch.loadClaimed(dataDir);
      final fresh = FreeWatch.selectNew(items,
          claimedAppIds: claimed.apps,
          claimedSubIds: claimed.subs,
          skippedKeys: claimed.skipped,
          ownedAppIds: _ownedAppsForFree);
      if (found == null) {
        _addLog(tr('Wächter: Steam listet gerade {0} Gratis-Aktion(en), davon {1} neu für dich.',
            ['${items.length}', '${fresh.length}']), tag: 'free');
      }
      if (fresh.isNotEmpty && !claim) {
        final names = fresh.take(10).map((e) => e.name).join(', ');
        _addLog(
            _freeWatchClaim
                ? tr('Wächter: neue Gratis-Aktionen – nicht eingesammelt, weil du bei Free Packages nicht angemeldet bist: {0}', [names])
                : tr('Wächter: neue Gratis-Aktionen (nicht eingesammelt, automatisches Einsammeln ist aus): {0}', [names]),
            tag: 'free');
        for (final e in fresh) {
          results[FreeWatch.keyOf(e)] = 'found';
        }
      }
      if (claim) {
        for (final pkg in fresh) {
          if (!mounted || _stoppedSince(marks, 'free')) break;
          if (_freeRunning) {
            _addLog(tr('Wächter: der Free-Packages-Lauf wurde gestartet – er übernimmt den Rest.'), tag: 'free');
            break;
          }
          final acts = await FreePackagesService.loadActivations(dataDir);
          if (_userConfig.freeWindowLimit > 0 &&
              ClaimWindow.count(acts, _userConfig.freeWindowMinutes.toDouble()) >= _userConfig.freeWindowLimit) {
            _addLog(tr('Wächter: Steams Aktivierungs-Limit ist erreicht – der Rest folgt bei der nächsten Prüfung.'), tag: 'free');
            break;
          }
          final existing = _freePackages.where((e) => FreeWatch.keyOf(e) == FreeWatch.keyOf(pkg));
          final target = existing.isNotEmpty ? existing.first : pkg;
          if (existing.isEmpty) setState(() => _freePackages.insert(0, pkg));
          if (target.state != FreePkgState.waiting) continue;
          final status = await _claimFreePackage(target, fromAuto: true);
          results[FreeWatch.keyOf(target)] = status;
          if (status == 'ok') {
            _addLog(tr('Wächter: {0} gratis zur Bibliothek hinzugefügt.', [target.name]), tag: 'free');
          } else if (status == 'rate_limited') {
            _addLog(tr('Wächter: Steams Aktivierungs-Limit ist erreicht – der Rest folgt bei der nächsten Prüfung.'), tag: 'free');
            break;
          } else if (status == 'auth_error') {
            break;
          }
          await Future<void>.delayed(const Duration(milliseconds: 1500));
        }
      }
    } catch (e) {
      _addLog(tr('Wächter: Steam nicht erreichbar ({0}) – nächster Versuch bei der nächsten Prüfung.', ['$e']),
          tag: 'free', severity: 'warn');
    } finally {
      if (found == null) {
        _freeWatchState.remember(items, results);
        await _freeWatchState.save(dataDir);
      } else {
        for (final e in results.entries) {
          if (e.value != 'ok' && e.value != 'rate_limited') _flTries[e.key] = (_flTries[e.key] ?? 0) + 1;
        }
      }
      if (mounted) setState(() => _freeWatchBusy = false);
    }
  }

  Widget _tinyScanChip(AppPalette p, String label, bool value, ValueChanged<bool> onChanged) {
    return InkWell(
      borderRadius: BorderRadius.circular(8),
      onTap: () => onChanged(!value),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 3.5),
        decoration: BoxDecoration(
          color: value ? p.accent.withValues(alpha: 0.18) : p.surface,
          borderRadius: BorderRadius.circular(8),
          border: Border.all(color: value ? p.accent : p.cardBorder),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              value ? Icons.check_box_rounded : Icons.check_box_outline_blank_rounded,
              size: 13,
              color: value ? p.accent : p.muted,
            ),
            const SizedBox(width: 4),
            Text(
              label,
              style: TextStyle(
                color: value ? p.text : p.muted,
                fontSize: 11,
                fontWeight: value ? FontWeight.w700 : FontWeight.w500,
              ),
            ),
          ],
        ),
      ),
    );
  }

  /// Instead of "Start" while the running games change hands (v4.1.0).
  Widget _takeoverButton(AppPalette p, String mode) => KeyedSubtree(
        key: ValueKey('takeover_$mode'),
        child: _actionButton(
          p: p,
          label: tr('↻ {0} laufen – wird übernommen', [_takeover[mode] ?? 0]),
          icon: Icons.sync_rounded,
          color: p.success,
          onTap: () => _takeoverBlocks(mode),
        ),
      );

  Widget _actionButton({
    required AppPalette p,
    required String label,
    required IconData icon,
    required Color color,
    required VoidCallback onTap,
  }) {
    return ElevatedButton.icon(
      onPressed: onTap,
      style: ElevatedButton.styleFrom(
        backgroundColor: color,
        foregroundColor: p.bg,
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
      ),
      icon: Icon(icon, size: 16),
      label: Text(label, style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 12.5)),
    );
  }

  Widget _tinyTag(AppPalette p, String text, Color color) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 2.5),
      decoration: BoxDecoration(
        color: color.withValues(alpha: 0.16),
        borderRadius: BorderRadius.circular(10),
        border: Border.all(color: color.withValues(alpha: 0.45)),
      ),
      child: Text(
        text,
        style: TextStyle(color: color, fontSize: 10.5, fontWeight: FontWeight.w700),
      ),
    );
  }

  Widget _buildToast(AppPalette p, String text) {
    return Material(
      color: Colors.transparent,
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
        decoration: BoxDecoration(
          color: p.surface,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: p.accent, width: 1.5),
          boxShadow: [
            BoxShadow(color: Colors.black.withValues(alpha: 0.45), blurRadius: 16),
          ],
        ),
        child: Text(text, style: TextStyle(color: p.text, fontWeight: FontWeight.w700, fontSize: 12.5)),
      ),
    );
  }
}
