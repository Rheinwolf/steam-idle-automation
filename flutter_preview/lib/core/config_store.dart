import 'dart:async';
import 'card_farming.dart';
import 'inventory.dart' show kInventoryDefaults;
import 'inventory.dart' as inv show inventoryOptions;
import 'market.dart';
import 'dart:convert';
import 'dart:io';

import 'collection_rules.dart';
import 'mcp_core.dart' show cleanBlockedTools, kAiLimits;
import 'collections_tidy.dart';
import 'credential_store.dart';
import 'debug_log.dart';
import 'free_filter.dart';
import 'free_live.dart';
import 'beat_times.dart';
import 'phone_login.dart' show phoneLoginOptions;
import 'phone_push.dart' show pushOptions;
import 'remote_relay.dart' show relayOptions;
import 'remote_server.dart' show RemoteServer;
import 'price_target.dart';
import 'protondb.dart';
import 'safe_store.dart';
import 'master_key.dart';
import 'media_library.dart' show MediaOptions;
import 'account_switch.dart';
import 'event_helper.dart';
import 'licence.dart' show kLicenceDefaults, normalizeLicence;
import 'family.dart' show kFamilyDefaults, normalizeFamily;
import 'morning_report.dart';
import 'other_device.dart';
import 'playlists.dart';
import 'schedule.dart';
import 'secret_box.dart';
import 'stats_editor.dart';
import 'ach_extras.dart';
import 'picture_finder.dart';
import 'store_pictures.dart' show kStorePictureDefaults, normalizeStorePictures;
import 'limit_watch.dart';
import 'ach_reach.dart';
import 'rank_hunter.dart';
import 'slot_share.dart';
import 'stop_all.dart';
import 'tripwire.dart';
import 'updater.dart';
import 'unlock_pacing.dart';
import 'cache_dir.dart';
import 'cache_manager.dart';
import 'cache_store.dart';
import 'setup_live.dart';

/// Shared settings & progress store 100 % compatible with v1.x's
/// `Documents/Steam Idle Automation/config.json` (+ all new Flutter/Dart v2.2 settings).
class AppConfig {
  const AppConfig({
    // Steam & Account
    this.apiKey = '',
    this.steamId = '',
    this.steamPath = '',
    this.testAppId = 480,
    this.language = '',
    this.languageFallback = 'en',
    this.textDirection = 'auto',
    this.numberFormat = 'auto',
    this.storeLanguage = 'auto',
    this.checkUpdates = true,
    this.setupLiveUpdate = true,
    this.setupLiveWaitMinutes = SetupLive.waitMinutes,
    this.autostartResume = true,
    this.autostartMinimized = true,
    this.autostartDelay = 60,
    this.closeAction = 'ask',
    this.minimizeToTray = false,
    this.trayAlways = true,
    this.rememberWindow = true,
    // Phone remote
    this.remoteEnabled = false,
    this.remotePort = 8765,
    this.remoteAddress = '',
    this.remoteToken = '',
    this.remoteTls = true,
    this.remoteCertRenew = 'start',
    this.remoteCertEvery = 30,
    this.remoteCertUnit = 'days',
    this.remotePairSecret = '',
    // AI assistants (MCP)
    this.aiEnabled = false,
    this.aiControl = false,
    this.aiPort = 8766,
    this.aiKey = '',
    this.aiBlockedTools = const [],
    this.aiMaxPage = 200,
    this.aiLockTries = 10,
    this.aiLockSeconds = 60,
    this.aiPluginLink = false,
    // Library & Filters
    this.includeGames = true,
    this.includeFree = true,
    this.includeApps = true,
    this.includeExtra = true,
    this.extraAppIds = const [],
    this.nameFilter = '',
    this.excluded = const {},
    // Playtime
    this.playlists = const PlaylistState(),
    this.hoursPerGame = 12.0,
    this.skipAboveHours = 100.0,
    this.maxParallel = 30,
    this.watchForNewGames = true,
    this.autoRefreshMinutes = 3,
    this.cleanupSteamLeftovers = true,
    // Achievements
    this.achievementsMaxParallel = 1,
    this.achievementsMax = 0,
    this.achievementsDelaySeconds = 1.0,
    this.achievementsDelayMaxSeconds = 0.0,
    this.achievementsNatural = false,
    this.achievementsOrder = 'progress',
    this.achCountLibrary = true,
    this.achCountSteam = true,
    this.editorOptions = kStatsEditorDefaults,
    this.paceOptions = kPaceDefaults,
    this.beatOptions = kBeatDefaults,
    this.protonOptions = kProtonDefaults,
    this.extrasOptions = kExtrasDefaults,
    this.shareOptions = kShareDefaults,
    this.limitOptions = kLimitDefaults,
    this.reachOptions = kReachDefaults,
    this.tripwire = kTripDefaults,
    this.stopOptions = kStopDefaults,
    this.familyOptions = kFamilyDefaults,
    this.licenceOptions = kLicenceDefaults,
    this.pictureOptions = kPictureDefaults,
    this.storePictureOptions = kStorePictureDefaults,
    this.storePicturePlace = '',
    this.updateOptions = kUpdateDefaults,
    this.sgdbKey = '',
    this.rankOptions = kRankDefaults,
    this.ladderKey = '',
    this.catalogCache = false,
    this.cacheDir = '',
    this.cacheStorage = 'file',
    this.cacheRefresh = const {},
    this.catalogPrices = false,
    this.profileScanScope = 'catalog',
    this.profilePageDelay = 2.0,
    this.playtimeOrder = 'least_left',
    // Free Packages Discovery & Pipeline
    this.freeIncludeGames = true,
    this.freeIncludeDemos = false,
    this.freeIncludeDlc = true,
    this.freeIncludeSoftware = true,
    this.freeIncludeSoundtracks = false,
    this.freeIncludeMods = false,
    this.freeOnlyAchievements = true,
    this.freeOnlyTradingCards = false,
    this.freeSkipOwned = true,
    this.freeOwnedFromSteam = true,
    this.freePrecheck = true,
    this.freeSkipIgnored = true,
    this.freeReloadSearch = true,
    this.freeReloadDetails = true,
    this.freeReloadAutoSkips = true,
    this.freeReloadManualSkips = false,
    this.freeOnlyWishlist = false,
    this.freeOnlyPromos = false,
    this.freeWatchHours = 0,
    this.freeWatchClaim = true,
    this.cardsParallel = 4,
    this.cardsCheckMinutes = 20,
    this.cardsOrder = 'fewest_drops',
    this.cardsWarmupHours = 0,
    this.cardsWarmupParallel = 20,
    this.marketOptions = kMarketDefaults,
    this.inventoryOptions = kInventoryDefaults,
    this.pauseWhenPlaying = true,
    this.pauseIgnore = const {},
    this.scheduleEnabled = false,
    this.scheduleRules = const [],
    this.scheduleModes = const {},
    this.scheduleLog = true,
    this.scheduleApplyParallel = true,
    this.otherDevice = const OdOptions(),
    this.accounts,
    this.events,
    this.morning,
    this.push = const {},
    this.relay = const {},
    this.phoneLogin = const {},
    this.media,
    this.steamLibrary = 'steamclient',
    this.savegameDir = '',
    this.savegameKeep = 10,
    this.savegameLudusavi = const {},
    this.saveEditor = const {},
    this.saveTab = const {},
    this.cheats = const {},
    this.storeSearch = const {},
    this.packs = const {},
    this.packages = const {},
    this.freeFilter = const {},
    this.freeLive = kLiveDefaults,
    this.collectionsRules = const ['tag', 'playtime'],
    this.collectionsPrefix = 'SIA · ',
    this.collectionsAutoRules = const [],
    this.collectionsMinSize = 2,
    this.wishlistCheckHours = 0,
    this.wishlistMinDiscount = 50,
    this.wishlistMaxPrice = 0.0,
    this.wishlistCountry = '',
    this.refundGuard = true,
    this.targetMode = 'hours',
    this.priceSource = 'regular',
    this.priceGoal = 0.0,
    this.priceMaxHours = 0.0,
    this.priceCountry = 'DE',
    this.itadKey = '',
    this.igdbClientId = '',
    this.igdbClientSecret = '',
    this.refundGuardDays = 14,
    this.refundGuardHours = 2.0,
    this.freeSortBy = 'achievements_desc',
    this.freeSearchTerm = '',
    this.freeStoreSortBy = '',
    this.freeBatchSize = 0,
    this.freeCooldownMinutes = 91,
    this.freeWindowLimit = 30,
    this.freeWindowMinutes = 90,
    this.freeCooldownProbeEnabled = true,
    this.freeCooldownProbeSeconds = 60,
    this.freeMaxItemRejections = 3,
    this.freeRequestDelay = 1.5,
    this.freeSaveCookies = false,
    this.freeSessionId = '',
    this.freeSteamLoginSecure = '',
    this.pipelineClaim = true,
    this.pipelineReload = false,
    this.pipelineAchievements = false,
    this.pipelinePlaytime = false,
    this.pipelineLoop = true,
    // Cover Cache & Debug Log
    this.coverCacheMode = 'owned', // 'off' | 'owned' | 'all'
    this.debugLogLevel = 'important', // 'off' | 'important' | 'all'
    this.debugShowInWindow = false,
    this.logRotateMb = 10,
    this.logKeepFiles = 3,
    this.logDir = '', // v4.2.6: '' = data folder
    this.moveCompare = 'content',
    this.connectSettings = 'old',
    this.moveOriginals = 'delete',
    // Flutter UI & Gaming Extras
    this.uiTheme = 'steamNeon',
    this.uiOsdSafe = false,
    this.uiOsdSidebarPad = 240.0,
    this.uiOsdMainPad = 140.0,
    this.uiAmbientEnabled = true,
    // Storage
    this.storageMode = 'documents', // 'documents' | 'appdata' | 'local' | 'custom'
    this.dataDirPath = '',
  });

  final String apiKey;
  final String steamId;
  final String steamPath;
  final int testAppId;
  final String language;
  /// v3.8.6: language for texts not translated yet ('en' recommended, or 'de').
  final String languageFallback;
  /// v3.8.6: 'auto' (right-to-left for Arabic, recommended), 'ltr' or 'rtl'.
  final String textDirection;
  /// v3.8.6: 'auto' (like the language, recommended), 'comma' (1.234,5) or 'point' (1,234.5).
  final String numberFormat;
  /// v3.8.6: Steam store data (genre names …): 'auto' = app language (recommended) or 'english'.
  final String storeLanguage;

  /// Look for a newer release of this edition on start (`check_updates`, shared with the Python app).
  final bool checkUpdates;


  /// v4.1.6: a Setup may replace the files while the games run on (`setup_live_update`), and how
  /// long the program waits for it at most (`setup_live_wait_minutes`); both shared with Python.
  final bool setupLiveUpdate;
  final int setupLiveWaitMinutes;

  /// L: after an autostart carry on with the modes that ran (`autostart_resume`, shared with Python).
  final bool autostartResume;

  /// L: an autostart opens the window minimized (`autostart_minimized`).
  final bool autostartMinimized;

  /// L: seconds to wait after Steam is seen before resuming (`autostart_delay`, 0–900).
  final int autostartDelay;

  /// v3.5.5: what the window's X does: 'ask' | 'tray' | 'quit' (`close_action`, shared with Python).
  final String closeAction;

  /// v3.5.5: the minimize button also hides next to the clock (`minimize_to_tray`).
  final bool minimizeToTray;

  /// v4.3.0: the icon next to the clock is there as long as the program runs (`tray_always`).
  final bool trayAlways;

  /// v3.5.5: reopen on the same monitor, spot, size, maximized/fullscreen (`remember_window`).
  final bool rememberWindow;

  /// Phone remote (`remote_enabled`, `remote_port`, `remote_token`, shared with the Python app).
  final bool remoteEnabled;
  final int remotePort;

  /// `remote_address`: the address in the QR code, '' = the first one (home network).
  final String remoteAddress;
  final String remoteToken;

  /// Encryption of the phone remote (`remote_tls`, `remote_cert_renew` never/start/interval,
  /// `remote_cert_every` + `remote_cert_unit` days/weeks, `remote_pair_secret`), shared with Python.
  final bool remoteTls;
  final String remoteCertRenew;
  final int remoteCertEvery;
  final String remoteCertUnit;
  final String remotePairSecret;

  /// AI assistants (`ai_enabled`, `ai_control`, `ai_port`, `ai_key`, `ai_blocked_tools`, `ai_max_page`,
  /// `ai_lock_tries`, `ai_lock_seconds`, `ai_plugin_link`), shared with the Python app (v3.9.9).
  final bool aiEnabled;
  final bool aiControl;
  final int aiPort;
  final String aiKey;
  final List<String> aiBlockedTools;
  final int aiMaxPage;
  final int aiLockTries;
  final int aiLockSeconds;
  final bool aiPluginLink;

  final bool includeGames;
  final bool includeFree;
  final bool includeApps;
  final bool includeExtra;
  final List<int> extraAppIds;
  final String nameFilter;
  final Set<int> excluded;

  /// v4.5.1: playlists and "paid games only" (see playlists.dart; same keys as Python).
  final PlaylistState playlists;

  final double hoursPerGame;
  final double skipAboveHours;
  final int maxParallel;
  final bool watchForNewGames;
  final int autoRefreshMinutes;
  final bool cleanupSteamLeftovers;

  final int achievementsMaxParallel;
  final int achievementsMax;
  final double achievementsDelaySeconds;

  /// > achievementsDelaySeconds = every pause is random between the two (natural unlocking, #12).
  final double achievementsDelayMaxSeconds;

  /// Most common achievements first (worldwide unlock rate), like a real player (#12).
  final bool achievementsNatural;
  final String achievementsOrder;

  /// v3.5.2: show the app's own achievement count (every game in the library).
  final bool achCountLibrary;

  /// v3.8.0 stats & achievement editor (B): every option under its config.json name
  /// (stats_* / achv_*), normalized; defaults = recommended values.
  final Map<String, Object> editorOptions;

  /// v3.9.7: unlock pace (`ach_pace_*` keys, see unlock_pacing.dart).
  final Map<String, Object> paceOptions;

  /// v4.0.7: playthrough time as target and column (`beat_*`).
  final Map<String, Object> beatOptions;

  /// v4.3.3: ProtonDB ratings (`proton_*`, see protondb.dart).
  final Map<String, int> protonOptions;

  /// v4.0.8: quickest 100 %, guide search, chart (`ach_fast_*` … keys, see ach_extras.dart).
  final Map<String, Object> extrasOptions;
  /// v4.0.9: shared places (`slot_share*` keys, see slot_share.dart).
  final Map<String, Object> shareOptions;

  /// v4.4.2: your own game while Steam's places are full (`limit_watch*` keys, see limit_watch.dart).
  final Map<String, Object> limitOptions;

  /// v4.6.4: table of possible achievements (`ach_table_*` keys, see ach_reach.dart).
  final Map<String, Object> reachOptions;
  /// v4.4.0: "Stop everything" (`stop_all_*`, `stop_quit_*`, see stop_all.dart).
  final Map<String, Object> stopOptions;

  /// v4.3.7: the tripwire for the playtime (see tripwire.dart; same keys as Python).
  final Map<String, Object> tripwire;

  /// v4.1.2: Steam family (`family_*` keys and `include_family`, see family.dart).
  final Map<String, Object> familyOptions;

  /// v4.1.8: games without a licence (licence.dart).
  final Map<String, Object> licenceOptions;

  /// v4.1.1: where missing game pictures come from (`pic_*` keys, see picture_finder.dart).
  final Map<String, Object> pictureOptions;

  /// v4.1.7: pictures of the whole Steam store (`spic_*` keys, see store_pictures.dart).
  final Map<String, Object> storePictureOptions;
  final String storePicturePlace; // `spic_place`: where their file lies now

  /// v4.1.4: updates and their change log (`update_*` keys, see updater.dart).
  final Map<String, Object> updateOptions;
  final String sgdbKey;

  /// v4.3.8: rank hunter (`rank_*` keys, see rank_hunter.dart) and the own Steam Ladder key.
  final Map<String, Object> rankOptions;
  final String ladderKey;

  /// v3.5.2: show the count as the Steam profile does it ("learning about this game" left out).
  final bool achCountSteam;

  /// v3.6.2: cache answers for EVERY app on Steam (steam_catalog.json), not only the library.
  final bool catalogCache;

  /// v3.6.2: own folder for all caches ('' = `<data folder>\cache`), shared with the Python app.
  final String cacheDir;

  /// v3.7.4: 'file' = steam_cache.db · 'memory' = RAM only, gone at exit (`cache_storage`).
  final String cacheStorage;

  /// v3.7.4: refresh rule per cache, `{cache: {"unit": never|minutes|hours|days, "every": N}}`.
  final Map<String, dynamic> cacheRefresh;

  /// v3.7.4: keep prices (current + lowest ever) for the whole catalog (`catalog_prices`).
  final bool catalogPrices;

  /// v3.8.9: Steam-profile check: `library` only, or library first and then the `catalog`.
  final String profileScanScope;

  /// v3.8.9: seconds between two store pages of the profile check (1–60, default 2).
  final double profilePageDelay;

  /// Playtime queue + table order: least_left | most_left | name_asc | name_desc | random.
  final String playtimeOrder;

  final bool freeIncludeGames;
  final bool freeIncludeDemos;
  final bool freeIncludeDlc;
  final bool freeIncludeSoftware;
  final bool freeIncludeSoundtracks;
  final bool freeIncludeMods;
  final bool freeOnlyAchievements;
  final bool freeOnlyTradingCards;
  final bool freeSkipOwned;

  /// Ask Steam (/dynamicstore/userdata) what the account owns.
  final bool freeOwnedFromSteam;

  /// Skip packages Steam would refuse (base game missing, no store page) before claiming.
  final bool freePrecheck;

  /// Leave out apps on the Steam ignore list.
  final bool freeSkipIgnored;

  /// "Neu laden" dialog (3.3.7), last choice: wipe the search cache (free_cache.json),
  /// the App-details cache, automatic skips, own manual skips.
  final bool freeReloadSearch;
  final bool freeReloadDetails;
  final bool freeReloadAutoSkips;
  final bool freeReloadManualSkips;

  /// Only claim apps on the Steam wishlist.
  final bool freeOnlyWishlist;
  final bool freeOnlyPromos;

  /// Watcher mode (#13): check for new giveaways every N hours (0 = off).
  final int freeWatchHours;

  /// Watcher mode claims new giveaways itself (else only reports them).
  final bool freeWatchClaim;

  /// Card farming (#15): games idled at the same time / badges page check interval.
  final int cardsParallel;
  final int cardsCheckMinutes;
  final String cardsOrder; // v4.0.4
  final double cardsWarmupHours;
  final int cardsWarmupParallel;
  final Map<String, Object> marketOptions;
  final Map<String, Object> inventoryOptions; // v4.3.6

  /// #16: stop idling while you play a game yourself; extra AppIDs that do not count.
  final bool pauseWhenPlaying;
  final Set<int> pauseIgnore;

  /// v3.8.1: idle schedules – when each function may run (see schedule.dart; same keys as Python).
  final bool scheduleEnabled;
  final List<ScheduleRule> scheduleRules;
  final Map<String, ScheduleModeOption> scheduleModes;
  final bool scheduleLog;
  final bool scheduleApplyParallel;

  /// v3.9.5: pause while playing on another device (see other_device.dart; same keys as Python).
  final OdOptions otherDevice;

  /// v4.0.2: switching between Steam accounts (see account_switch.dart; same keys as Python).
  final AccOptions? accounts;

  /// v4.0.5: Steam events (see event_helper.dart; same keys as Python).
  final EvOptions? events;

  /// v4.3.9: good-morning report (see morning_report.dart; same keys as Python).
  final MrOptions? morning;

  /// v4.3.1: push messages to the phone (see phone_push.dart; same keys as Python).
  final Map<String, dynamic> push;

  /// v4.5.9: the phone remote on the road (see remote_relay.dart; same keys as Python).
  final Map<String, dynamic> relay;

  /// v4.4.6: Steam sign-in with the phone (see phone_login.dart; same keys as Python).
  final Map<String, Object> phoneLogin;

  /// v4.0.6: screenshots and Workshop (see media_library.dart; same keys as Python).
  final MediaOptions? media;

  /// #17: `steamclient` (default) = Steam's own steamclient64.dll; `game` = debug option: a game's
  /// steam_api64.dll, else Steam's own. The old default `auto` is read as `steamclient`.
  final String steamLibrary;

  /// E: wishlist deal alarm – check every N hours (0 = off), report from this discount (%) or price.
  final int wishlistCheckHours;
  /// A: savegame backups folder ('' = <data folder>/savegames) and manual backups kept per game (0 = all).
  final String savegameDir;
  final int savegameKeep;

  /// v3.8.2: the `savegame_ludusavi*` keys as stored (read through `LudOptions.fromConfig`).
  final Map<String, dynamic> savegameLudusavi;

  /// v3.8.4: the `save_editor_*` keys as stored (read through `SedOptions.fromConfig`).
  final Map<String, dynamic> saveEditor;
  final Map<String, dynamic> saveTab; // v3.9.0: savegame tab options (savetab_*)
  final Map<String, dynamic> cheats; // v4.0.0: plain-text values and cheats (cheats_*)

  /// v3.9.2: the `store_search_*` keys as stored (read through `SsOptions.fromConfig`).
  final Map<String, dynamic> storeSearch;

  /// v4.5.4: the `bundles_*` and `cart_*` keys as stored (read through `packOptions`).
  final Map<String, dynamic> packs;

  /// v4.6.2: every `pkgs_*` option of the package catalog (steam_packages.dart checks them).
  final Map<String, dynamic> packages;
  /// v3.9.4: fine filter, playtests and pause of Free Packages (see free_filter.dart).
  final Map<String, dynamic> freeFilter;
  /// v4.2.7: new free packages from Steam's list of changes (see free_live.dart).
  final Map<String, Object> freeLive;

  /// D: rules and name prefix for the optional app-made Steam collections.
  final List<String> collectionsRules;
  final String collectionsPrefix;
  final List<CollRule> collectionsAutoRules; // v3.9.6: own rules (core/collection_rules.dart)
  final int collectionsMinSize; // v3.9.6: built-in rules leave out smaller collections
  final int wishlistMinDiscount;
  final double wishlistMaxPrice;
  final String wishlistCountry;
  final bool refundGuard;

  /// Price-per-hour target (`price_target.py`): mode hours|price, price source,
  /// goal per hour, upper limit in hours (0 = none), store country, own ITAD key.
  final String targetMode;
  final String priceSource;
  final double priceGoal;
  final double priceMaxHours;
  final String priceCountry;
  final String itadKey;
  final String igdbClientId;
  final String igdbClientSecret;
  final int refundGuardDays;
  final double refundGuardHours;
  final String freeSortBy;
  /// Store search term sent as `term` (same key as the Python app).
  final String freeSearchTerm;
  /// Store scan order: '' (relevance), 'Released_DESC' or 'Reviews_DESC'.
  final String freeStoreSortBy;
  final int freeBatchSize;
  final int freeCooldownMinutes;
  /// Own activation counter: at most [freeWindowLimit] claims per [freeWindowMinutes]
  /// (0 = off). New installs: 30 / 90 (Steam's real limit); an existing config.json
  /// without these keys keeps the old 50 / 60 – same rule as the Python app.
  final int freeWindowLimit;
  final int freeWindowMinutes;
  final bool freeCooldownProbeEnabled;
  final int freeCooldownProbeSeconds;
  final int freeMaxItemRejections;
  final double freeRequestDelay;
  final bool freeSaveCookies;
  final String freeSessionId;
  final String freeSteamLoginSecure;
  final bool pipelineClaim;
  final bool pipelineReload;
  final bool pipelineAchievements;
  final bool pipelinePlaytime;
  final bool pipelineLoop;

  final String coverCacheMode;
  final String debugLogLevel;
  final bool debugShowInWindow;

  /// Split the log file at this size in MB (0 = never split).
  final int logRotateMb;

  /// Old log parts kept after a split (0 = keep all of them).
  final int logKeepFiles;
  final String logDir, moveCompare, moveOriginals, connectSettings;

  /// steam_idle.log, in the data folder or in the folder chosen for it.
  String get logFilePath =>
      '${CacheDir.check(logDir, dataDirPath) ?? dataDirPath}${Platform.pathSeparator}steam_idle.log';

  final String uiTheme;
  final bool uiOsdSafe;
  final double uiOsdSidebarPad;
  final double uiOsdMainPad;
  final bool uiAmbientEnabled;

  final String storageMode;
  final String dataDirPath;

  bool get hasWebApi => apiKey.trim().length == 32 && steamId.trim().isNotEmpty;
  bool get hasFreeSession =>
      freeSessionId.trim().isNotEmpty && freeSteamLoginSecure.trim().isNotEmpty;

  double get targetMinutes {
    if (skipAboveHours > 0) return skipAboveHours * 60.0;
    if (hoursPerGame > 0) return hoursPerGame * 60.0;
    return 720.0;
  }

  /// Safe non-secret summary string for the continuous debug log session header.
  String formatSafeSummary() =>
      'api_key=${apiKey.isNotEmpty ? "set(len=${apiKey.length})" : "none"} '
      'steam_id=${steamId.isNotEmpty ? steamId : "auto"} '
      'pool=${maxParallel}idle+${achievementsMaxParallel}ach '
      'hours_per_game=$hoursPerGame skip_above=$skipAboveHours '
      'ach_max=$achievementsMax ach_delay=${achievementsDelaySeconds}s ach_order=$achievementsOrder '
      'standby=$watchForNewGames auto_refresh=${autoRefreshMinutes}m cleanup=$cleanupSteamLeftovers '
      'cover_cache=$coverCacheMode free_session=${hasFreeSession ? "set" : "none"} '
      'probe=$freeCooldownProbeEnabled/${freeCooldownProbeSeconds}s max_rej=$freeMaxItemRejections '
      'theme=$uiTheme osd_safe=$uiOsdSafe';
}

class LoadedUserState {
  const LoadedUserState({
    required this.config,
    required this.doneAppIds,
    required this.achDoneAppIds,
  });

  final AppConfig config;
  final Set<int> doneAppIds;
  final Set<int> achDoneAppIds;
}

class ConfigStore {
  static String defaultDocumentsDir() {
    final home = Platform.environment['USERPROFILE'] ?? Platform.environment['HOME'] ?? '';
    if (home.isEmpty) return '';
    return '$home${Platform.pathSeparator}Documents${Platform.pathSeparator}Steam Idle Automation';
  }

  static String appDataDir() {
    final appData = Platform.environment['APPDATA'] ?? '';
    if (appData.isNotEmpty) {
      return '$appData${Platform.pathSeparator}Steam Idle Automation';
    }
    return defaultDocumentsDir();
  }

  /// The folder the program really lives in. The one-file Portable exe unpacks
  /// the app to a temporary folder and passes its own folder in
  /// SIA_PORTABLE_DIR, so data "next to the program" is not lost on exit.
  static String programDir() {
    final fromLauncher = (Platform.environment['SIA_PORTABLE_DIR'] ?? '').trim();
    if (fromLauncher.isNotEmpty) return fromLauncher;
    return File(Platform.resolvedExecutable).parent.path;
  }

  static String portableDir() {
    final exeDir = programDir();
    return '$exeDir${Platform.pathSeparator}data_config';
  }

  static String resolveDirForMode(String mode, {String customDir = ''}) {
    switch (mode) {
      case 'appdata':
        return appDataDir();
      case 'local':
        return portableDir();
      case 'custom':
        if (customDir.trim().isNotEmpty) return customDir.trim();
        return defaultDocumentsDir();
      default:
        return defaultDocumentsDir();
    }
  }

  /// Files that belong to the data folder and move with it.
  static const List<String> dataFiles = [
    'config.json',
    'done.json',
    'achievements_done.json',
    'claimed_free.json',
    'free_cache.json',
    'eta_stats.json',
    'rank_hunter.json',
  ];

  /// Test hook: pretend the pointer file lives here.
  static String? pointerFileOverride;

  /// Same per-user pointer file as the Python app (`location.json`), so both
  /// apps agree on where the data folder is.
  static String locationPointerFile() {
    if (pointerFileOverride != null) return pointerFileOverride!;
    final sep = Platform.pathSeparator;
    final env = Platform.environment;
    final home = env['USERPROFILE'] ?? env['HOME'] ?? '';
    if (Platform.isWindows) {
      final base = env['LOCALAPPDATA'] ?? env['APPDATA'] ?? '$home${sep}AppData${sep}Local';
      return '$base${sep}Steam Idle Automation${sep}location.json';
    }
    if (Platform.isMacOS) {
      return '$home/Library/Application Support/Steam Idle Automation/location.json';
    }
    final xdg = (env['XDG_CONFIG_HOME'] ?? '').trim();
    final base = xdg.isNotEmpty ? xdg : '$home/.config';
    return '$base/steam-idle-automation/location.json';
  }

  /// Returns `(mode, customDir)`; default `documents`.
  static (String, String) loadStorageChoice() {
    try {
      final f = File(locationPointerFile());
      if (f.existsSync()) {
        final raw = jsonDecode(f.readAsStringSync());
        if (raw is Map) {
          final mode = (raw['mode'] ?? 'documents').toString();
          final custom = (raw['custom_dir'] ?? '').toString().trim();
          if (const ['documents', 'appdata', 'local', 'custom'].contains(mode)) return (mode, custom);
        }
      }
    } catch (_) {}
    return ('documents', '');
  }

  static Future<void> saveStorageChoice(String mode, String customDir) async {
    await SafeStore.atomicWriteJson(
      locationPointerFile(),
      {'mode': mode, 'custom_dir': customDir.trim()},
      keepBackup: false,
    );
  }

  /// The data folder the user chose (pointer file), Documents by default.
  static String activeDataDir() {
    final (mode, custom) = loadStorageChoice();
    return resolveDirForMode(mode, customDir: custom);
  }

  /// Copies the data files into [targetDir] without deleting the originals.
  /// Existing files in the target are kept unless [overwrite] is true.
  static Future<List<String>> migrateDataFiles(
    String targetDir,
    String sourceDir, {
    bool overwrite = false,
  }) async {
    final copied = <String>[];
    if (targetDir.trim().isEmpty || sourceDir.trim().isEmpty) return copied;
    final sep = Platform.pathSeparator;
    final target = Directory(targetDir);
    final source = Directory(sourceDir);
    if (!await source.exists()) return copied;
    if (target.absolute.path == source.absolute.path) return copied;
    await target.create(recursive: true);
    final runs = [
      for (final e in source.listSync())
        if (e is File && RegExp(r'play_history_\d{4}\.json$').hasMatch(e.path)) e.uri.pathSegments.last,
    ];
    for (final name in [...dataFiles, ...runs]) {
      final src = File('$sourceDir$sep$name');
      final dst = File('$targetDir$sep$name');
      if (!await src.exists()) continue;
      if (!overwrite && await dst.exists()) continue;
      try {
        await src.copy(dst.path);
        copied.add(name);
      } catch (_) {}
    }
    // v4.0.2: the lists of the other Steam accounts (not the Mini-Browser logins, like above)
    try {
      final accounts = Directory('$sourceDir${sep}accounts');
      if (accounts.existsSync()) {
        final files = [
          for (final e in accounts.listSync())
            if (e is File) e else if (e is Directory) ...e.listSync().whereType<File>(),
        ];
        for (final f in files.where((f) => f.path.endsWith('.json'))) {
          final dst = File('$targetDir$sep${f.path.substring(source.path.length + 1)}');
          if (!overwrite && dst.existsSync()) continue;
          dst.parent.createSync(recursive: true);
          f.copySync(dst.path);
        }
      }
    } catch (_) {}
    return copied;
  }

  /// Last problem of a save (shown by the UI); `null` after a successful save.
  static String? lastSaveError;

  /// Called after a save failed (the UI shows a message). Never called on success.
  static void Function(String file, Object error)? onSaveError;

  static void _reportSaveError(String file, Object error) {
    lastSaveError = '$file: ${error.runtimeType}';
    DebugLogger.instance.error('config', 'Saving $file failed: $error');
    try {
      onSaveError?.call(file, error);
    } catch (_) {
      // The UI callback must never turn a logged save error into a crash.
    }
  }

  /// [asBaseline]: the caller fills the settings form from this result, so the values
  /// become the base of the three-way merge on the next [savePatch] (see SafeStore).
  static Future<LoadedUserState> loadReadOnly({String? overrideDir, bool asBaseline = false}) async {
    final dirPath = (overrideDir != null && overrideDir.isNotEmpty)
        ? overrideDir
        : activeDataDir();
    final cfgFile = File('$dirPath${Platform.pathSeparator}config.json');
    final doneFile = File('$dirPath${Platform.pathSeparator}done.json');
    final achDoneFile = File('$dirPath${Platform.pathSeparator}achievements_done.json');

    var config = AppConfig(dataDirPath: dirPath);
    if (dirPath.isNotEmpty) {
      try {
        // Damaged/empty config.json -> kept as config.json.corrupt, last good .bak used.
        final raw = await SafeStore.readJson(cfgFile.path, expect: (v) => v is Map);
        if (raw is Map<String, dynamic>) {
          if (asBaseline) SafeStore.remember(cfgFile.path, raw);
          // v3.7.9: secrets (and the remembered Steam login) are sealed as sia1: (AES-256-GCM,
          // master key in the system vault); open them for the settings form, seal plain
          // text and old dpapi1: values once.
          final needsSeal = SecretBox.hasPlain(raw);
          final unreadable = SecretBox.openMap(raw);
          if (unreadable.isNotEmpty) {
            final why = MasterKey.lastError;
            DebugLogger.instance.warn('config',
                'Encrypted settings could not be opened (other PC or account? import a transfer package): ${unreadable.join(', ')}${why.isEmpty ? '' : ' – $why'}');
          }
          // Up to v3.7.8 Windows kept the Steam login cookies in the Credential Manager:
          // move them into config.json (sealed), only with "remember" on, then drop the entry.
          final (credSid, credSec) = CredentialStore.loadCookies();
          final hasCred = credSid.isNotEmpty || credSec.isNotEmpty;
          final fileHasCookies = '${raw['free_sessionid'] ?? ''}'.isNotEmpty || '${raw['free_steam_login_secure'] ?? ''}'.isNotEmpty;
          if (hasCred && raw['free_save_cookies'] == true && !fileHasCookies) {
            raw['free_sessionid'] = credSid;
            raw['free_steam_login_secure'] = credSec;
          }
          if (needsSeal && asBaseline) {
            // Awaited (not fire-and-forget): a write still running would hold the file open,
            // and on Windows the next read or write of config.json then fails.
            try {
              await savePatch(const {}, customDir: dirPath);
            } catch (e) {
              DebugLogger.instance.warn('config', 'Could not encrypt settings in config.json: ${e.runtimeType}');
            }
          }
          if (hasCred && asBaseline) {
            var moved = raw['free_save_cookies'] != true || fileHasCookies;
            if (!moved && SecretBox.available) {
              moved = await savePatch({'free_sessionid': credSid, 'free_steam_login_secure': credSec}, customDir: dirPath);
            }
            if (moved) CredentialStore.saveCookies('', '');
          }
          final excl = _parseIntList(raw['excluded']).toSet();
          final extra = _parseIntList(raw['extra_appids']);
          final ccMode = _normalizeCoverCacheMode(raw['cover_cache_mode']);
          config = AppConfig(
            apiKey: (raw['api_key'] ?? '').toString().trim(),
            steamId: (raw['steam_id'] ?? '').toString().trim(),
            steamPath: (raw['steam_path'] ?? '').toString().trim(),
            testAppId: _toInt(raw['test_appid'], 480).clamp(1, 99999999),
            language: (raw['language'] ?? '').toString().trim(),
            languageFallback: _choice(raw['language_fallback'], const ['en', 'de'], 'en'),
            textDirection: _choice(raw['text_direction'], const ['auto', 'ltr', 'rtl'], 'auto'),
            numberFormat: _choice(raw['number_format'], const ['auto', 'comma', 'point'], 'auto'),
            storeLanguage: _choice(raw['store_language'], const ['auto', 'english'], 'auto'),
            checkUpdates: raw['check_updates'] != false,
            setupLiveUpdate: raw['setup_live_update'] != false,
            setupLiveWaitMinutes: SetupLive.clampWait(raw['setup_live_wait_minutes']),
            autostartResume: raw['autostart_resume'] != false,
            autostartMinimized: raw['autostart_minimized'] != false,
            autostartDelay: _toInt(raw['autostart_delay'], 60).clamp(0, 900),
            closeAction: const ['ask', 'tray', 'quit'].contains(raw['close_action']) ? raw['close_action'] as String : 'ask',
            minimizeToTray: raw['minimize_to_tray'] == true,
            trayAlways: raw['tray_always'] != false,
            rememberWindow: raw['remember_window'] != false,
            remoteEnabled: raw['remote_enabled'] == true,
            remotePort: _toInt(raw['remote_port'], 8765).clamp(1024, 65535),
            remoteAddress: RemoteServer.plainIp(raw['remote_address']),
            remoteToken: (raw['remote_token'] ?? '').toString().trim(),
            remoteTls: raw['remote_tls'] != false,
            remoteCertRenew: const ['never', 'start', 'interval'].contains(raw['remote_cert_renew'])
                ? raw['remote_cert_renew'] as String
                : 'start',
            remoteCertEvery: _toInt(raw['remote_cert_every'], 30).clamp(1, 999),
            remoteCertUnit: raw['remote_cert_unit'] == 'weeks' ? 'weeks' : 'days',
            remotePairSecret: (raw['remote_pair_secret'] ?? '').toString().trim(),
            aiEnabled: raw['ai_enabled'] == true,
            aiControl: raw['ai_control'] == true,
            aiPort: _toInt(raw['ai_port'], 8766).clamp(1024, 65535),
            aiKey: (raw['ai_key'] ?? '').toString().trim(),
            aiBlockedTools: cleanBlockedTools(raw['ai_blocked_tools']),
            aiMaxPage: _aiLimit(raw, 'ai_max_page'),
            aiLockTries: _aiLimit(raw, 'ai_lock_tries'),
            aiLockSeconds: _aiLimit(raw, 'ai_lock_seconds'),
            aiPluginLink: raw['ai_plugin_link'] == true,
            includeGames: raw['include_games'] != false,
            includeFree: raw['include_free'] != false,
            includeApps: raw['include_apps'] != false,
            includeExtra: raw['include_extra'] != false,
            extraAppIds: extra,
            nameFilter: (raw['name_filter'] ?? '').toString(),
            excluded: excl,
            playlists: PlaylistState.from(raw),
            hoursPerGame: _toDouble(raw['hours_per_game'], 12.0).clamp(0.0, 10000.0),
            skipAboveHours: _toDouble(raw['skip_above_hours'], 100.0).clamp(0.0, 100000.0),
            maxParallel: _toInt(raw['max_parallel'], 30).clamp(1, 32),
            watchForNewGames: raw['watch_for_new_games'] != false,
            autoRefreshMinutes: _toInt(raw['auto_refresh_minutes'], 3).clamp(0, 1440),
            cleanupSteamLeftovers: raw['cleanup_steam_leftovers'] != false,
            achievementsMaxParallel: _toInt(raw['achievements_max_parallel'], 1).clamp(1, 32),
            achievementsMax: _toInt(raw['achievements_max'], 0).clamp(0, 10000),
            achievementsDelaySeconds:
                _toDouble(raw['achievements_delay_seconds'], 1.0).clamp(0.0, 600.0),
            achievementsDelayMaxSeconds:
                _toDouble(raw['achievements_delay_max_seconds'], 0.0).clamp(0.0, 86400.0),
            achievementsNatural: raw['achievements_natural'] == true,
            achievementsOrder: (raw['achievements_order'] ?? 'progress').toString(),
            achCountLibrary: raw['ach_count_library'] != false,
            achCountSteam: raw['ach_count_steam'] != false,
            editorOptions: StatsEditor.normalizeOptions(raw),
            paceOptions: UnlockPacing.normalize(raw),
            beatOptions: BeatTimes.normalize(raw),
            protonOptions: ProtonDb.normalize(raw),
            extrasOptions: AchExtras.normalize(raw),
            shareOptions: SlotShare.normalize(raw),
            limitOptions: limitWatchFrom(raw),
            reachOptions: normalizeReach(raw),
            tripwire: normalizeTripwire(raw),
            stopOptions: normalizeStopAll(raw),
            familyOptions: normalizeFamily(raw),
            licenceOptions: normalizeLicence(raw),
            pictureOptions: PictureFinder.normalize(raw),
            storePictureOptions: normalizeStorePictures(raw),
            storePicturePlace: '${raw['spic_place'] ?? ''}'.trim(),
            updateOptions: AppUpdater.normalize(raw),
            sgdbKey: '${raw['sgdb_key'] ?? ''}'.trim(),
            rankOptions: normalizeRank(raw),
            ladderKey: '${raw['ladder_key'] ?? ''}'.trim(),
            catalogCache: raw['catalog_cache'] == true,
            cacheDir: (raw['cache_dir'] ?? '').toString().trim(),
            cacheStorage: normalizeCacheStorage(raw['cache_storage']),
            cacheRefresh: normalizeCacheRules(raw['cache_refresh']),
            catalogPrices: raw['catalog_prices'] == true,
            profileScanScope: normalizeProfileScope(raw['profile_scan_scope']),
            profilePageDelay: normalizeProfilePageDelay(raw['profile_page_delay']),
            playtimeOrder: (raw['playtime_order'] ?? 'least_left').toString(),
            freeIncludeGames: raw['free_include_games'] != false,
            freeIncludeDemos: raw['free_include_demos'] == true,
            freeIncludeDlc: raw['free_include_dlc'] != false,
            freeIncludeSoftware: raw['free_include_software'] != false,
            freeIncludeSoundtracks: raw['free_include_soundtracks'] == true,
            freeIncludeMods: raw['free_include_mods'] == true,
            freeOnlyAchievements: raw['free_only_achievements'] != false,
            freeOnlyTradingCards: raw['free_only_trading_cards'] == true,
            freeSkipOwned: raw['free_skip_owned'] != false,
            freeOwnedFromSteam: raw['free_owned_from_steam'] != false,
            freePrecheck: raw['free_precheck'] != false,
            freeSkipIgnored: raw['free_skip_ignored'] != false,
            freeReloadSearch: raw['free_reload_search'] != false,
            freeReloadDetails: raw['free_reload_details'] != false,
            freeReloadAutoSkips: raw['free_reload_auto_skips'] != false,
            freeReloadManualSkips: raw['free_reload_manual_skips'] == true,
            freeOnlyWishlist: raw['free_only_wishlist'] == true,
            freeOnlyPromos: raw['free_only_promos'] == true,
            freeWatchHours: _toInt(raw['free_watch_hours'], 0).clamp(0, 168),
            freeWatchClaim: raw['free_watch_claim'] != false,
            cardsParallel: _toInt(raw['cards_parallel'], 4).clamp(1, 32),
            cardsCheckMinutes: _toInt(raw['cards_check_minutes'], 20).clamp(5, 120),
            cardsOrder: CardFarming.normalizeOrder(raw['cards_order']),
            cardsWarmupHours: _toDouble(raw['cards_warmup_hours'], 0).clamp(0, CardFarming.warmupMaxHours).toDouble(),
            cardsWarmupParallel: _toInt(raw['cards_warmup_parallel'], 20).clamp(1, 32),
            marketOptions: marketOptions(raw),
            inventoryOptions: inv.inventoryOptions(raw),
            pauseWhenPlaying: raw['pause_when_playing'] != false,
            pauseIgnore: _parseIntList(raw['pause_ignore']).toSet(),
            scheduleEnabled: raw['schedule_enabled'] == true,
            scheduleRules: scheduleRulesFromJson(raw['schedule_rules']),
            scheduleModes: scheduleModeOptionsFromJson(raw['schedule_modes']),
            scheduleLog: raw['schedule_log'] != false,
            scheduleApplyParallel: raw['schedule_apply_parallel'] != false,
            otherDevice: OdOptions.fromConfig(raw),
            accounts: AccOptions.fromConfig(raw),
            events: EvOptions.fromConfig(raw),
            morning: MrOptions.fromConfig(raw),
            push: pushOptions(raw),
            relay: relayOptions(raw),
            phoneLogin: phoneLoginOptions(raw),
            media: MediaOptions.fromConfig(raw),
            steamLibrary: raw['steam_library'] == 'game' ? 'game' : 'steamclient',
            savegameDir: '${raw['savegame_dir'] ?? ''}'.trim(),
            savegameKeep: _toInt(raw['savegame_keep'], 10).clamp(0, 999),
            savegameLudusavi: {
              for (final MapEntry(:key, :value) in raw.entries)
                if (key.startsWith('savegame_ludusavi')) key: value
            },
            saveEditor: {
              for (final MapEntry(:key, :value) in raw.entries)
                if (key.startsWith('save_editor_')) key: value
            },
            saveTab: {
              for (final MapEntry(:key, :value) in raw.entries)
                if (key.startsWith('savetab_')) key: value
            },
            cheats: {
              for (final MapEntry(:key, :value) in raw.entries)
                if (key.startsWith('cheats_')) key: value
            },
            packages: {
              for (final MapEntry(:key, :value) in raw.entries)
                if (key.startsWith('pkgs_')) key: value
            },
            packs: {
              for (final MapEntry(:key, :value) in raw.entries)
                if (key.startsWith('bundles_') || key.startsWith('cart_')) key: value
            },
            storeSearch: {
              for (final MapEntry(:key, :value) in raw.entries)
                if (key.startsWith('store_search_')) key: value
            },
            freeFilter: ffNormalize(raw),
            freeLive: liveNormalize(raw),
            collectionsRules: raw.containsKey('collections_rules')
                ? CollectionsTidy.normalizeRules(raw['collections_rules'])
                : const ['tag', 'playtime'],
            collectionsPrefix: CollectionsTidy.normalizePrefix(raw['collections_prefix'] ?? CollectionsTidy.defaultPrefix),
            collectionsAutoRules: normalizeAutoRules(raw['collections_auto_rules']),
            collectionsMinSize: collWhole(raw['collections_min_size'], 1, 9999, 2),
            wishlistCheckHours: _toInt(raw['wishlist_check_hours'], 0).clamp(0, 168),
            wishlistMinDiscount: _toInt(raw['wishlist_min_discount'], 50).clamp(0, 100),
            wishlistMaxPrice: _toDouble(raw['wishlist_max_price'], 0.0).clamp(0.0, 100000.0),
            wishlistCountry: RegExp(r'^[A-Z]{2}$').hasMatch('${raw['wishlist_country'] ?? ''}'.trim().toUpperCase())
                ? '${raw['wishlist_country']}'.trim().toUpperCase()
                : '',
            refundGuard: raw['refund_guard'] != false,
            targetMode: PriceTarget.normalizeMode(raw['target_mode']),
            priceSource: PriceTarget.normalizeSource(raw['price_source']),
            priceGoal: _toDouble(raw['price_goal'], 0.0).clamp(0.0, 100.0),
            priceMaxHours: _toDouble(raw['price_max_hours'], 0.0).clamp(0.0, 1000000.0),
            priceCountry: RegExp(r'^[A-Z]{2}$').hasMatch('${raw['price_country'] ?? ''}'.trim().toUpperCase())
                ? '${raw['price_country']}'.trim().toUpperCase()
                : 'DE',
            itadKey: '${raw['itad_key'] ?? ''}'.trim(),
            igdbClientId: '${raw['igdb_client_id'] ?? ''}'.trim(),
            igdbClientSecret: '${raw['igdb_client_secret'] ?? ''}'.trim(),
            refundGuardDays: _toInt(raw['refund_guard_days'], 14).clamp(1, 60),
            refundGuardHours: _toDouble(raw['refund_guard_hours'], 2.0).clamp(0.5, 24.0),
            freeSortBy: (raw['free_sort_by'] ?? 'achievements_desc').toString(),
            freeSearchTerm: (raw['free_search_term'] ?? '').toString(),
            freeStoreSortBy: (raw['free_store_sort_by'] ?? '').toString(),
            freeBatchSize: _toInt(raw['free_batch_size'], 0).clamp(0, 50),
            freeCooldownMinutes: _toInt(raw['free_cooldown_minutes'], 61).clamp(1, 180),
            freeWindowLimit: _toInt(raw['free_window_limit'], 50).clamp(0, 200),
            freeWindowMinutes: _toInt(raw['free_window_minutes'], 60).clamp(1, 1440),
            freeCooldownProbeEnabled: raw['free_cooldown_probe_enabled'] != false,
            freeCooldownProbeSeconds: _toInt(raw['free_cooldown_probe_seconds'], 60).clamp(15, 600),
            freeMaxItemRejections: _toInt(raw['free_max_item_rejections'], 3).clamp(0, 20),
            freeRequestDelay: _toDouble(raw['free_request_delay'], 1.5).clamp(0.2, 30.0),
            freeSaveCookies: raw['free_save_cookies'] == true,
            freeSessionId: (raw['free_sessionid'] ?? '').toString().trim(),
            freeSteamLoginSecure: (raw['free_steam_login_secure'] ?? '').toString().trim(),
            // Since 3.4.8 Free Packages only claims: old pipeline steps are always claim=on, rest=off.
            pipelineClaim: true,
            pipelineReload: false,
            pipelineAchievements: false,
            pipelinePlaytime: false,
            pipelineLoop: raw['pipeline_loop'] != false,
            coverCacheMode: ccMode,
            debugLogLevel: (raw['debug_log_level'] ?? 'important').toString(),
            debugShowInWindow: raw['debug_show_in_window'] == true,
            logRotateMb: _toInt(raw['log_rotate_mb'], 10).clamp(0, 10000),
            logKeepFiles: _toInt(raw['log_keep_files'], 3).clamp(0, 999),
            logDir: '${raw['log_dir'] ?? ''}'.trim(),
            moveCompare: _choice(raw['move_compare'], const ['content', 'size'], 'content'),
            connectSettings: _choice(raw['connect_settings'], const ['old', 'new'], 'old'),
            moveOriginals: _choice(raw['move_originals'], const ['delete', 'keep'], 'delete'),
            uiTheme: (raw['ui_theme'] ?? 'steamNeon').toString(),
            uiOsdSafe: raw['ui_osd_safe'] == true,
            uiOsdSidebarPad: _toDouble(raw['ui_osd_sidebar_pad'], 240.0).clamp(100.0, 380.0),
            uiOsdMainPad: _toDouble(raw['ui_osd_main_pad'], 140.0).clamp(40.0, 280.0),
            uiAmbientEnabled: raw['ui_ambient_enabled'] != false,
            storageMode: (raw['storage_mode'] ?? 'documents').toString(),
            dataDirPath: dirPath,
          );
        }
      } catch (e) {
        DebugLogger.instance.error('config', 'config.json could not be applied: ${e.runtimeType}: $e');
      }
    }

    if (overrideDir == null || overrideDir.isEmpty) applyCacheDir(config);
    final doneIds = await _readIdSet(doneFile, asBaseline: asBaseline);
    final achDoneIds = await _readIdSet(achDoneFile, asBaseline: asBaseline);
    return LoadedUserState(
      config: config,
      doneAppIds: doneIds,
      achDoneAppIds: achDoneIds,
    );
  }

  static String _cacheApplied = '';

  /// v3.6.2: point every cache at its own folder; old caches in the data folder move there
  /// once (per folder pair and program run). Returns the moved names (empty when nothing moved).
  static List<String> applyCacheDir(AppConfig config, {bool force = false}) {
    if (config.dataDirPath.isEmpty) return const [];
    final key = '${config.dataDirPath}|${config.cacheDir}';
    final previous = CacheDir.of(config.dataDirPath);
    CacheDir.setDataDir(config.dataDirPath);
    CacheDir.custom = config.cacheDir;
    if (_cacheApplied.isEmpty) {
      // v3.7.4: all caches in steam_cache.db – or only in RAM ("nothing on the disk")
      CacheStore.setMemoryOnly(config.cacheStorage == kCacheStorageMemory);
    }
    if (_cacheApplied == key && !force) return const [];
    _cacheApplied = key;
    final target = CacheDir.of(config.dataDirPath);
    return CacheDir.moveFiles(target, [config.dataDirPath, CacheDir.defaultFor(config.dataDirPath), previous]);
  }

  static String _normalizeCoverCacheMode(dynamic raw) {
    final s = (raw ?? 'owned').toString().trim().toLowerCase();
    if (s == 'off' || s == 'owned' || s == 'all') return s;
    return 'owned';
  }

  /// v3.7.9: the opened secrets of `config.json` (for the transfer package; also keys
  /// only the Python app uses, like the AI key). Second value: keys that could not be opened.
  static (Map<String, String>, List<String>) readSecretsSync(String dirPath) {
    final out = <String, String>{};
    try {
      final raw = jsonDecode(File('$dirPath${Platform.pathSeparator}config.json').readAsStringSync());
      if (raw is! Map<String, dynamic>) return (out, const []);
      final failed = SecretBox.openMap(raw);
      for (final k in SecretBox.keys) {
        final v = '${raw[k] ?? ''}'.trim();
        if (v.isNotEmpty) out[k] = v;
      }
      return (out, failed);
    } catch (_) {
      return (out, const []);
    }
  }

  /// Merge-safe update of `config.json` (lock + re-read + three-way merge + atomic
  /// write, shared with the Python app). Preserves every key this app does not know.
  /// Returns `false` (and reports via [onSaveError]) when the file could not be written;
  /// the previous file stays intact then.
  static Future<bool> savePatch(Map<String, dynamic> patch, {String? customDir}) async {
    final dirPath = (customDir != null && customDir.isNotEmpty)
        ? customDir
        : activeDataDir();
    if (dirPath.isEmpty) return false;
    final cfgPath = '$dirPath${Platform.pathSeparator}config.json';
    try {
      final safePatch = Map<String, dynamic>.from(patch);
      // v3.7.9: secrets as sia1:… (stable text per value, so unchanged ones merge as unchanged);
      // the transform also seals plain text / dpapi1: an older app left on disk.
      SecretBox.sealMap(safePatch);
      await SafeStore.saveJsonMerged(cfgPath, safePatch, transform: SecretBox.sealMap);
      lastSaveError = null;
      return true;
    } catch (e) {
      _reportSaveError('config.json', e);
      return false;
    }
  }

  /// Saves a done list, merged with additions/removals the Python app made meanwhile.
  static Future<bool> saveIdSet(String filename, Set<int> ids, {String? customDir}) async {
    final dirPath =
        (customDir != null && customDir.isNotEmpty) ? customDir : activeDataDir();
    if (dirPath.isEmpty) return false;
    try {
      final merged = await SafeStore.saveIdSetMerged('$dirPath${Platform.pathSeparator}$filename', ids);
      // Adopt games the other app finished (or reset) meanwhile.
      if (merged.length != ids.length || !merged.every(ids.contains)) {
        ids
          ..clear()
          ..addAll(merged);
      }
      return true;
    } catch (e) {
      _reportSaveError(filename, e);
      return false;
    }
  }

  static List<int> parseIdListText(String raw) {
    final out = <int>[];
    final seen = <int>{};
    for (final tok in raw.split(RegExp(r'[\s,;]+'))) {
      final id = int.tryParse(tok.trim());
      if (id != null && id > 0 && seen.add(id)) out.add(id);
    }
    return out;
  }

  static List<int> _parseIntList(dynamic raw) {
    final out = <int>[];
    if (raw is List) {
      for (final v in raw) {
        final id = int.tryParse(v.toString());
        if (id != null && id > 0 && !out.contains(id)) out.add(id);
      }
    }
    return out;
  }

  static Future<Set<int>> _readIdSet(File file, {bool asBaseline = false}) async {
    final out = <int>{};
    final raw = await SafeStore.readJson(file.path, fallback: const [], expect: (v) => v is List);
    if (raw is List) {
      for (final v in raw) {
        final id = int.tryParse(v.toString());
        if (id != null) out.add(id);
      }
    }
    if (asBaseline) SafeStore.remember(file.path, out.toList()..sort());
    return out;
  }

  static double _toDouble(dynamic v, double fallback) {
    if (v is num) return v.toDouble();
    return double.tryParse(v?.toString() ?? '') ?? fallback;
  }

  /// A stored text option, or [fallback] when it is missing or unknown.
  static String _choice(Object? v, List<String> allowed, String fallback) {
    final t = (v ?? '').toString().trim();
    return allowed.contains(t) ? t : fallback;
  }

  static int _aiLimit(Map raw, String key) {
    final (low, high, best) = kAiLimits[key]!;
    return _toInt(raw[key], best).clamp(low, high);
  }

  static int _toInt(dynamic v, int fallback) {
    if (v is int) return v;
    if (v is num) return v.round();
    return int.tryParse(v?.toString() ?? '') ?? fallback;
  }
}
