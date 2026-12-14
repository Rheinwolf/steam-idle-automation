import 'dart:async';
import 'dart:io';
import 'dart:math' as math;

import 'package:flutter/material.dart';

import 'core/cleanup.dart';
import 'core/config_store.dart';
import 'core/cover_cache.dart';
import 'core/free_packages.dart';
import 'core/scheduler.dart';
import 'core/steam_library.dart';
import 'core/steam_login.dart';
import 'core/steamworks_finder.dart';
import 'models.dart';
import 'theme.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  // Keep decoded image memory bounded when rapidly scrolling 500+ games / 60,000+ Free Packages
  PaintingBinding.instance.imageCache.maximumSize = 250;
  PaintingBinding.instance.imageCache.maximumSizeBytes = 64 << 20;
  runApp(const SteamIdlePreviewApp());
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
      title: 'Steam Idle Automation v2.0 — Flutter',
      theme: palette.toThemeData(),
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
}

class _PreviewShellState extends State<PreviewShell>
    with SingleTickerProviderStateMixin, WidgetsBindingObserver {
  NavTab _tab = NavTab.playtime;
  ViewDensity _density = ViewDensity.compactTable;
  StatusFilter _statusFilter = StatusFilter.all;

  late List<PreviewGame> _games;
  late List<PreviewFreePackage> _freePackages;

  bool _usingRealSteam = false;
  bool _loadingSteam = false;
  bool _loadingAchStats = false;
  int _achLoadedCount = 0;
  int _achTotalToLoad = 0;
  bool _scanningFreeStore = false;
  bool _loginActive = false;
  bool _disposed = false;
  final Map<int, int> _freeFailCounts = {};
  String _librarySourceLabel = 'Demo-Bibliothek';
  final List<String> _logs = [];
  final TextEditingController _apiKeyCtrl = TextEditingController();
  final TextEditingController _steamIdCtrl = TextEditingController();
  final TextEditingController _targetHoursCtrl = TextEditingController();
  final TextEditingController _maxHoursCtrl = TextEditingController();

  bool _playtimeRunning = false;
  bool _achRunning = false;
  bool _freeRunning = false;
  bool _ambientEnabled = true;
  bool _windowFocused = true;
  bool _osdSafeMode = false;
  double _osdSidebarTopPad = 240;
  double _osdMainTopPad = 140;

  int _playtimeSlots = 30;
  int _achSlots = 1;
  int? _selectedAppId;

  String _search = '';
  String _achOrder = 'most';
  String _freeFilter = 'no_demos_ach';

  late final AnimationController _ambientCtrl;
  final ScrollController _playtimeScrollCtrl = ScrollController();
  final ScrollController _achScrollCtrl = ScrollController();
  final ScrollController _freeScrollCtrl = ScrollController();
  final SteamSlotPool _slotPool = SteamSlotPool(maxSlots: 32);
  late final NativeWorkerManager _workerMgr;
  AppConfig _userConfig = const AppConfig();
  String? _steamDllPath;
  Timer? _simTimer;
  int _tickCount = 0;
  int _freeClaimedSession = 0;
  String? _toastText;
  Timer? _toastTimer;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    _games = buildDemoGames();
    _freePackages = buildDemoFreePackages();
    _workerMgr = NativeWorkerManager(
      pool: _slotPool,
      onStatus: _onNativeWorkerStatus,
    );

    // Subtle continuous ambient pulse so the dashboard feels alive and
    // GPU overlays (e.g. RTSS/MSI Afterburner) never appear frozen.
    // Automatically pauses when unfocused/minimized or disabled in Settings.
    _ambientCtrl = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 2600),
    )..repeat(reverse: true);

    _simTimer = Timer.periodic(const Duration(milliseconds: 1200), (_) => _onSimTick());

    if (widget.autoLoadRealLibrary) {
      unawaited(_loadRealSteamLibrary(silentIfEmpty: true));
    }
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
    WidgetsBinding.instance.removeObserver(this);
    unawaited(_workerMgr.stopAll());
    _ambientCtrl.dispose();
    _playtimeScrollCtrl.dispose();
    _achScrollCtrl.dispose();
    _freeScrollCtrl.dispose();
    _apiKeyCtrl.dispose();
    _steamIdCtrl.dispose();
    _targetHoursCtrl.dispose();
    _maxHoursCtrl.dispose();
    _simTimer?.cancel();
    _toastTimer?.cancel();
    super.dispose();
  }

  void _saveUiPref(Map<String, dynamic> patch) {
    if (_usingRealSteam) {
      unawaited(ConfigStore.savePatch(patch));
    }
  }

  void _addLog(String msg) {
    final now = DateTime.now();
    final ts =
        '${now.hour.toString().padLeft(2, '0')}:${now.minute.toString().padLeft(2, '0')}:${now.second.toString().padLeft(2, '0')}';
    _logs.insert(0, '[$ts] $msg');
    if (_logs.length > 500) {
      _logs.removeLast();
    }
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

  void _openSteamStore(int appid) {
    final url = 'https://store.steampowered.com/app/$appid/';
    if (Platform.isWindows) {
      unawaited(Process.run('cmd', ['/c', 'start', '', url]));
    } else if (Platform.isMacOS) {
      unawaited(Process.run('open', [url]));
    } else {
      unawaited(Process.run('xdg-open', [url]));
    }
    _showToast('🌐 Öffne Steam Store für App $appid …');
  }

  Future<void> _loadRealSteamLibrary({bool silentIfEmpty = false}) async {
    setState(() => _loadingSteam = true);
    try {
      final userState = await ConfigStore.loadReadOnly();
      final res = await SteamLibraryService.loadRealLibrary(userState);
      final dll = await SteamworksFinder.findDll(customSteamPath: userState.config.steamPath);
      final ownedIds = res.games.map((g) => g.appid).toSet();
      final freeRes = await FreePackagesService.loadCachedPackages(
        userState.config.dataDirPath,
        ownedIds,
      );
      if (!mounted) return;
      _userConfig = userState.config;
      _steamDllPath = dll;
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
          _games = res.games;
          if (freeRes.packages.isNotEmpty) {
            _freePackages = freeRes.packages;
          }
          _usingRealSteam = true;
          _librarySourceLabel = res.sourceLabel;
          _playtimeSlots = userState.config.maxParallel;
          _achSlots = userState.config.achievementsMaxParallel;
          _osdSafeMode = userState.config.uiOsdSafe;
          _osdSidebarTopPad = userState.config.uiOsdSidebarPad;
          _osdMainTopPad = userState.config.uiOsdMainPad;
          _ambientEnabled = userState.config.uiAmbientEnabled;
          _apiKeyCtrl.text = userState.config.apiKey;
          _steamIdCtrl.text = userState.config.steamId;
          _targetHoursCtrl.text = userState.config.skipAboveHours.toStringAsFixed(1);
          _maxHoursCtrl.text = userState.config.hoursPerGame.toStringAsFixed(1);
          _loadingSteam = false;
        });
        _syncAmbientController();
        _showToast(
          freeRes.packages.isNotEmpty
              ? '📂 ${res.sourceLabel} + ${freeRes.packages.length} Free Packages geladen!'
              : '📂 ${res.sourceLabel} geladen!',
        );
        // Load real per-game achievement counts in background (no more 1/1 placeholders!)
        if (userState.config.hasWebApi) {
          final withStats = res.games.where((g) => g.achTotal < 0).map((g) => g.appid).toList();
          if (withStats.isNotEmpty) {
            setState(() {
              _loadingAchStats = true;
              _achLoadedCount = 0;
              _achTotalToLoad = withStats.length;
            });
            unawaited(
              SteamLibraryService.fetchAchievementProgress(
                cfg: userState.config,
                appIds: withStats,
                isCancelled: () => _disposed || !_usingRealSteam,
                onBatch: (batch) {
                  if (!mounted) return;
                  setState(() {
                    for (final g in _games) {
                      final p = batch[g.appid];
                      if (p != null) {
                        g.achUnlocked = p.$1;
                        g.achTotal = p.$2;
                      }
                    }
                    _achLoadedCount += batch.length;
                  });
                },
              ).whenComplete(() {
                if (mounted) {
                  setState(() => _loadingAchStats = false);
                  _addLog('🏆 Echte Achievement-Zahlen für $_achLoadedCount Spiele geladen.');
                }
              }),
            );
          }
        }
      } else {
        setState(() => _loadingSteam = false);
        if (!silentIfEmpty) {
          _showToast('ℹ️ Keine lokale Steam-Bibliothek gefunden – Demo aktiv.');
        }
      }
    } catch (_) {
      if (mounted) setState(() => _loadingSteam = false);
    }
  }

  Future<void> _toggleSteamLibrary() async {
    if (_usingRealSteam) {
      setState(() {
        _usingRealSteam = false;
        _librarySourceLabel = 'Demo-Bibliothek';
        _games = buildDemoGames();
      });
      _showToast('🎮 Zurück zu Demo-Spielen gewechselt.');
      return;
    }
    await _loadRealSteamLibrary();
  }

  void _onNativeWorkerStatus(int appid, String status, String detail) {
    if (!mounted) return;
    setState(() {
      for (final g in _games) {
        if (g.appid != appid) continue;
        if (status == 'running') {
          g.state = GameRunState.running;
        } else if (status == 'finished' || status == 'error') {
          if (g.state == GameRunState.running) {
            g.state = GameRunState.queued;
          }
        }
      }
      if (!_workerMgr.hasRunning && _usingRealSteam) {
        _playtimeRunning = false;
      }
    });
    if (status == 'error') {
      _showToast('⚠ Steamworks App $appid: $detail');
    }
  }

  bool get _canRunNativeSteamworks =>
      _usingRealSteam && _steamDllPath != null && NativeWorkerManager.findWorkerExe() != null;

  Future<void> _toggleSingleGameIdle(PreviewGame g) async {
    final isRunning = g.state == GameRunState.running;
    if (_canRunNativeSteamworks) {
      if (isRunning) {
        await _workerMgr.stopGame(g.appid);
        setState(() => g.state = GameRunState.queued);
        _showToast('⏹ ${g.name} gestoppt.');
      } else {
        final ok = await _workerMgr.startGame(
          appid: g.appid,
          dllPath: _steamDllPath!,
          seconds: math.max(60, (g.targetMinutes - g.playtimeMinutes) * 60),
        );
        if (ok) {
          setState(() {
            g.state = GameRunState.running;
            _playtimeRunning = true;
          });
          _showToast('▶ Steamworks live gestartet: ${g.name} (App ${g.appid})');
        } else {
          _showToast('⚠ Konnte ${g.name} nicht starten (32-Slot-Pool voll?).');
        }
      }
      return;
    }
    setState(() {
      g.state = isRunning ? GameRunState.queued : GameRunState.running;
      if (g.state == GameRunState.running) _playtimeRunning = true;
    });
  }

  Future<void> _togglePlaytimeBatch() async {
    if (_playtimeRunning) {
      await _workerMgr.stopAll();
      setState(() {
        _playtimeRunning = false;
        for (final g in _games) {
          if (g.state == GameRunState.running) g.state = GameRunState.queued;
        }
      });
      _showToast('⏹ Alle laufenden Spiele gestoppt.');
      return;
    }
    if (_canRunNativeSteamworks) {
      final todo = _games.where((g) => g.state == GameRunState.queued).take(_playtimeSlots).toList();
      var started = 0;
      for (final g in todo) {
        final ok = await _workerMgr.startGame(
          appid: g.appid,
          dllPath: _steamDllPath!,
          seconds: math.max(60, (g.targetMinutes - g.playtimeMinutes) * 60),
        );
        if (ok) {
          g.state = GameRunState.running;
          started++;
        }
      }
      setState(() => _playtimeRunning = started > 0);
      _showToast('▶ $started echte Steam-Spiele via Dart-FFI gestartet!');
      return;
    }
    setState(() => _playtimeRunning = true);
  }

  Future<void> _runSteamMiniBrowserLogin() async {
    if (_loginActive) return;
    setState(() => _loginActive = true);
    final profileDir =
        '${ConfigStore.defaultDocumentsDir()}${Platform.pathSeparator}steam_login_profile';
    _showToast('🔑 Öffne Steam Mini-Browser – bitte dort einloggen …');
    final res = await SteamMiniBrowserLogin.runLogin(
      profileDir: profileDir,
      isCancelled: () => _disposed,
      onStatus: (m) => _addLog('Login: $m'),
    );
    if (!mounted) return;
    setState(() => _loginActive = false);
    if (res.ok) {
      await ConfigStore.savePatch({
        'free_sessionid': res.sessionId,
        'free_steam_login_secure': res.steamLoginSecure,
      });
      final fresh = await ConfigStore.loadReadOnly();
      if (mounted) {
        setState(() => _userConfig = fresh.config);
      }
      _showToast('✔ Steam-Web-Session gespeichert! Free Packages einsatzbereit.');
    } else {
      _showToast('⚠ ${res.message}');
    }
  }

  Future<void> _toggleAchBatch() async {
    if (_achRunning) {
      setState(() => _achRunning = false);
      await _workerMgr.stopAll();
      _showToast('⏹ Achievements-Durchlauf gestoppt.');
      return;
    }
    setState(() => _achRunning = true);
    if (!_canRunNativeSteamworks) {
      _showToast('🏆 Achievements-Demo gestartet.');
      return;
    }
    _showToast('🏆 Echter Dart-FFI Achievements-Durchlauf gestartet!');
    unawaited(_runRealAchLoop());
  }

  Future<void> _runRealAchLoop() async {
    final queue = _sortedAchievementGames()
        .where((g) => g.hasOpenAchievements && g.state != GameRunState.excluded)
        .toList();
    for (final g in queue) {
      if (!_achRunning || _disposed) break;
      await _unlockSingleGameAch(g);
      // Wait for slot to free up before starting next game
      while (_achRunning && !_disposed && _slotPool.isRunning(g.appid)) {
        await Future<void>.delayed(const Duration(milliseconds: 500));
      }
    }
    if (mounted && _achRunning) {
      setState(() => _achRunning = false);
      _showToast('✔ Alle offenen Achievements abgearbeitet!');
    }
  }

  Future<void> _toggleFreeAutoClaim() async {
    if (_freeRunning) {
      setState(() => _freeRunning = false);
      _showToast('⏹ Free Packages Pipeline gestoppt.');
      return;
    }
    setState(() => _freeRunning = true);
    if (!_usingRealSteam || !_userConfig.hasFreeSession) {
      _showToast('🎁 Free Packages Demo gestartet (für Echtbetrieb bitte Steam-Login nutzen).');
      return;
    }
    _showToast('🚀 Echte Free Packages Auto-Claim-Pipeline gestartet!');
    unawaited(_runRealFreeLoop());
  }

  Future<void> _runRealFreeLoop() async {
    while (_freeRunning && !_disposed) {
      final next = _filteredFreePackages()
          .where((x) => x.state == FreePkgState.waiting)
          .toList();
      if (next.isEmpty) {
        if (mounted) {
          setState(() => _freeRunning = false);
          _showToast('🎁 Alle verfügbaren Free Packages abgearbeitet!');
        }
        break;
      }
      final pkg = next.first;
      await _claimFreePackage(pkg, fromAuto: true);
      if (!_freeRunning || _disposed) break;
      if (pkg.state == FreePkgState.cooldown) {
        final fails = (_freeFailCounts[pkg.appid] ?? 0) + 1;
        _freeFailCounts[pkg.appid] = fails;
        if (fails >= _userConfig.freeMaxItemRejections) {
          pkg.state = FreePkgState.skipped;
          pkg.detail = '${_userConfig.freeMaxItemRejections}× abgelehnt (Auto-Skip)';
          await FreePackagesService.recordHistory(
            dataDir: _userConfig.dataDirPath,
            pkg: pkg,
            claimed: false,
            reason: pkg.detail,
            category: 'rejected',
          );
          if (mounted) setState(() {});
          continue;
        }
        _showToast('⏳ Cooldown erkannt – prüfe automatisch in ${_userConfig.freeCooldownProbeSeconds} s …');
        await Future<void>.delayed(Duration(seconds: _userConfig.freeCooldownProbeSeconds));
        pkg.state = FreePkgState.waiting;
      } else {
        await Future<void>.delayed(const Duration(milliseconds: 1200));
      }
    }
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
    _showToast('↷ ${pkg.name} manuell übersprungen.');
  }

  void _onSimTick() {
    if (!_playtimeRunning && !_achRunning && !_freeRunning) return;
    _tickCount++;
    setState(() {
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
            _showToast('🏆 ${target.name}: ${target.achUnlocked}/${target.achTotal} freigeschaltet!');
          }
        }
      }

      if (_freeRunning && (!_usingRealSteam || !_userConfig.hasFreeSession) && _tickCount % 2 == 0) {
        final next = _filteredFreePackages().where((p) => p.state == FreePkgState.waiting).toList();
        if (next.isNotEmpty) {
          _claimFreePackage(next.first, fromAuto: true);
        } else {
          _freeRunning = false;
          _showToast('🎁 Alle sichtbaren Free Packages verarbeitet!');
        }
      }
    });
  }

  Future<void> _unlockSingleGameAch(PreviewGame g) async {
    if (_canRunNativeSteamworks) {
      final ok = await _workerMgr.startGame(
        appid: g.appid,
        dllPath: _steamDllPath!,
        seconds: 60,
        owner: 'achievements',
        achievementsOnly: true,
        achievementsMax: _userConfig.achievementsMax,
        achievementsDelay: _userConfig.achievementsDelaySeconds,
        onAchProgress: (aid, u, t) {
          if (!mounted) return;
          setState(() {
            for (final item in _games) {
              if (item.appid == aid) {
                item.achUnlocked = u;
              }
            }
          });
          _showToast('🏆 ${g.name}: $u / $t Achievements');
        },
      );
      if (ok) {
        _showToast('🏆 Dart-FFI Achievements gestartet für ${g.name} …');
      } else {
        _showToast('⚠ Slot für ${g.name} bereits belegt.');
      }
      return;
    }
    setState(() {
      g.achUnlocked = math.min(g.achTotal > 0 ? g.achTotal : 10, g.achUnlocked + 3);
    });
    _showToast('🏆 ${g.name}: +3 Achievements (Demo)!');
  }

  Future<void> _claimFreePackage(PreviewFreePackage pkg, {bool fromAuto = false}) async {
    if (_usingRealSteam && _userConfig.hasFreeSession && pkg.state == FreePkgState.waiting) {
      setState(() {
        pkg.state = FreePkgState.claiming;
        pkg.detail = 'Sende AddFreeLicense …';
      });
      final outcome = await FreePackagesService.claimPackage(pkg, _userConfig);
      if (!mounted) return;
      if (outcome.status == 'ok') {
        unawaited(FreePackagesService.recordHistory(
          dataDir: _userConfig.dataDirPath,
          pkg: pkg,
          claimed: true,
        ));
        setState(() {
          pkg.state = FreePkgState.claimed;
          pkg.detail = '${outcome.detail} • ⚡ Echtzeit-Sync';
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
        _showToast('⚡ Echtzeit-Sync: ${pkg.name} hinzugefügt & an Spielzeit/Achievements gesendet!');
      } else if (outcome.status == 'owned') {
        setState(() {
          pkg.state = FreePkgState.claimed;
          pkg.detail = outcome.detail;
        });
        _showToast('✔ ${pkg.name}: ${outcome.detail}');
      } else if (outcome.status == 'rate_limited') {
        setState(() {
          pkg.state = FreePkgState.cooldown;
          pkg.detail = outcome.detail;
        });
        _showToast('⏳ Cooldown / Limit: ${outcome.detail}');
      } else {
        setState(() {
          pkg.state = FreePkgState.skipped;
          pkg.detail = outcome.detail;
        });
        _showToast('⚠ ${pkg.name}: ${outcome.detail}');
      }
      return;
    }

    setState(() {
      pkg.state = FreePkgState.claimed;
      pkg.detail = 'SubID ${pkg.subid} hinzugefügt • ⚡ Echtzeit-Sync';
      _freeClaimedSession++;
      if (!_games.any((g) => g.appid == pkg.appid)) {
        _games.insert(
          0,
          PreviewGame(
            appid: pkg.appid,
            name: pkg.name,
            playtimeMinutes: 0,
            targetMinutes: 720,
            achUnlocked: 0,
            achTotal: pkg.achievements,
            state: _playtimeRunning ? GameRunState.running : GameRunState.queued,
            isFree: true,
            justAddedRealtime: true,
          ),
        );
      }
    });
    _showToast(
      fromAuto
          ? '⚡ Echtzeit-Sync: ${pkg.name} direkt an Spielzeit & Achievements gesendet!'
          : '➕ ${pkg.name} hinzugefügt & live synchronisiert!',
    );
  }

  List<PreviewGame> _filteredGames() {
    final q = _search.trim().toLowerCase();
    return _games.where((g) {
      if (q.isNotEmpty && !g.name.toLowerCase().contains(q) && !g.appid.toString().contains(q)) {
        return false;
      }
      return switch (_statusFilter) {
        StatusFilter.all => true,
        StatusFilter.running => g.state == GameRunState.running,
        StatusFilter.open => g.state == GameRunState.queued || g.state == GameRunState.running,
        StatusFilter.done => g.state == GameRunState.done,
      };
    }).toList();
  }

  List<PreviewGame> _sortedAchievementGames() {
    final list = List<PreviewGame>.from(_filteredGames());
    switch (_achOrder) {
      case 'most':
        list.sort((a, b) => b.achTotal.compareTo(a.achTotal));
      case 'least':
        list.sort((a, b) => a.achTotal.compareTo(b.achTotal));
      case 'name':
        list.sort((a, b) => a.name.toLowerCase().compareTo(b.name.toLowerCase()));
      case 'random':
        list.sort((a, b) => ((a.appid * 37) % 997).compareTo((b.appid * 37) % 997));
    }
    return list;
  }

  List<PreviewFreePackage> _filteredFreePackages() {
    final q = _search.trim().toLowerCase();
    return _freePackages.where((p) {
      if (q.isNotEmpty && !p.name.toLowerCase().contains(q) && !p.appid.toString().contains(q)) {
        return false;
      }
      if (_freeFilter == 'no_demos' && p.isDemo) return false;
      if (_freeFilter == 'no_demos_ach' && (p.isDemo || p.achievements <= 0)) return false;
      return true;
    }).toList();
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
                _buildSidebar(p),
                Expanded(
                  child: Column(
                    children: [
                      _buildTopBar(p),
                      Expanded(
                        child: AnimatedSwitcher(
                          duration: const Duration(milliseconds: 180),
                          child: KeyedSubtree(
                            key: ValueKey(_tab.name),
                            child: switch (_tab) {
                              NavTab.playtime => _buildPlaytimeView(p),
                              NavTab.achievements => _buildAchievementsView(p),
                              NavTab.freePackages => _buildFreePackagesView(p),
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

  Widget _buildSidebar(AppPalette p) {
    final totalSlots = _playtimeSlots + _achSlots;
    final poolColor = totalSlots > 32
        ? p.danger
        : (totalSlots == 32 ? p.warning : p.success);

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
                        Text(
                          'v2.0 Flutter',
                          style: TextStyle(color: p.accent, fontSize: 11, fontWeight: FontWeight.w600),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 18),
          _navItem(p, NavTab.playtime, Icons.timer_rounded, 'Spielzeit', _games.length, _playtimeRunning),
          _navItem(
            p,
            NavTab.achievements,
            Icons.emoji_events_rounded,
            'Achievements',
            _games.where((g) => g.hasOpenAchievements).length,
            _achRunning,
          ),
          _navItem(
            p,
            NavTab.freePackages,
            Icons.card_giftcard_rounded,
            'Free Packages',
            _freePackages.where((x) => x.state == FreePkgState.waiting).length,
            _freeRunning,
          ),
          const SizedBox(height: 6),
          Divider(color: p.cardBorder),
          const SizedBox(height: 6),
          _navItem(p, NavTab.logs, Icons.terminal_rounded, 'Live-Log', _logs.length, false),
          _navItem(p, NavTab.settings, Icons.palette_rounded, 'Themes & Settings', null, false),
          const Spacer(),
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
                  '$_playtimeSlots Idle + $_achSlots Ach',
                  style: TextStyle(color: p.muted, fontSize: 10.5),
                ),
              ],
            ),
          ),
          const SizedBox(height: 8),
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
                    ? 'Lade Bibliothek…'
                    : (_usingRealSteam ? 'Demo-Daten' : 'Echte Bibliothek'),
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
          onTap: () => setState(() => _tab = tab),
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
                hintText: 'Suchen (Name oder AppID)…',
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
                      _librarySourceLabel,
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
            message: 'MSI Afterburner / OSD-Safe-Zone (schiebt UI unter das Overlay)',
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
    final games = _filteredGames();
    final running = _games.where((g) => g.state == GameRunState.running).length;
    final open = _games.where((g) => g.state == GameRunState.queued || g.state == GameRunState.running).length;
    final done = _games.where((g) => g.state == GameRunState.done).length;
    final avgProgress = _games.isEmpty
        ? 0.0
        : _games.map((g) => g.playtimeProgress).reduce((a, b) => a + b) / _games.length;

    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // Slim action + KPI bar (~54px) so the table gets ~82% of the screen!
          Row(
            children: [
              _miniKpi(p, 'Fortschritt', '${(avgProgress * 100).round()} %', '$done/${_games.length}', p.accent),
              const SizedBox(width: 8),
              _miniKpi(p, 'Laufend', '$running', _playtimeRunning ? 'Live' : 'Bereit', p.success),
              const SizedBox(width: 8),
              _miniKpi(p, 'Offen', '$open', 'Queue', p.warning),
              const SizedBox(width: 8),
              _miniKpi(p, 'ETA', _playtimeRunning ? '~4h 18m' : '~6h 10m', 'Adaptiv', p.accentSecondary),
              const Spacer(),
              // Density toggle: Compact Table | Medium Cards | Large Covers
              _densitySwitcher(p),
              const SizedBox(width: 10),
              _actionButton(
                p: p,
                label: _playtimeRunning ? 'Stoppen' : 'Starten',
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
              _statusPill(p, StatusFilter.all, 'Alle (${_games.length})'),
              const SizedBox(width: 6),
              _statusPill(p, StatusFilter.running, 'Laufend ($running)'),
              const SizedBox(width: 6),
              _statusPill(p, StatusFilter.open, 'Offen ($open)'),
              const SizedBox(width: 6),
              _statusPill(p, StatusFilter.done, 'Fertig ($done)'),
              const Spacer(),
              Text(
                'Doppelklick öffnet Steam Store • ${games.length} angezeigt',
                style: TextStyle(color: p.muted, fontSize: 11),
              ),
            ],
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
                Expanded(flex: 4, child: Text('Spiel', style: _thStyle(p))),
                Expanded(flex: 3, child: Text('Spielzeit / Ziel', style: _thStyle(p))),
                SizedBox(width: 108, child: Text('Achievements', style: _thStyle(p))),
                SizedBox(width: 108, child: Text('Status', style: _thStyle(p))),
                SizedBox(width: 84, child: Align(alignment: Alignment.centerRight, child: Text('Aktion', style: _thStyle(p)))),
              ],
            ),
          ),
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
                    GameRunState.running => '▶ Läuft',
                    GameRunState.done => '✔ Fertig',
                    GameRunState.excluded => '⊘ Ausgeschl.',
                    GameRunState.queued => '⏳ Wartet',
                  };

                  return GestureDetector(
                    onTap: () => setState(() => _selectedAppId = g.appid),
                    onDoubleTap: () => _openSteamStore(g.appid),
                    child: Container(
                      color: rowBg,
                      padding: const EdgeInsets.symmetric(horizontal: 12),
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
                                      fontWeight: isRunning ? FontWeight.w700 : FontWeight.w500,
                                    ),
                                  ),
                                ),
                                if (g.justAddedRealtime) ...[
                                  const SizedBox(width: 6),
                                  _tinyTag(p, '⚡ Live', p.accentSecondary),
                                ],
                              ],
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
                              child: _tinyTag(p, statusText, statusColor),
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
                                          isRunning ? 'Pause' : '▶ Idlen',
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
                    _tinyTag(p, isRunning ? '▶ Läuft' : '⏳ Wartet', isRunning ? p.success : p.muted),
                    const Spacer(),
                    InkWell(
                      onTap: () => unawaited(_toggleSingleGameIdle(g)),
                      child: Text(
                        isRunning ? 'Pause' : '▶ Idlen',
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
    final games = _sortedAchievementGames();
    final knownTotal = _games.where((g) => g.achTotal > 0).fold<int>(0, (s, g) => s + g.achTotal);
    final unlocked = _games.where((g) => g.achTotal > 0).fold<int>(0, (s, g) => s + g.achUnlocked);

    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
      child: Column(
        children: [
          Row(
            children: [
              _miniKpi(
                p,
                'Freigeschaltet',
                '$unlocked / $knownTotal',
                _loadingAchStats ? 'Lade $_achLoadedCount/$_achTotalToLoad…' : 'Echte Steam-Daten',
                p.accentSecondary,
              ),
              const SizedBox(width: 8),
              _miniKpi(
                p,
                p.playfulBadges ? 'Hunter-Level' : 'Offene Spiele',
                p.playfulBadges
                    ? 'LVL ${(unlocked ~/ 25) + 1}'
                    : '${_games.where((g) => g.hasOpenAchievements).length}',
                p.playfulBadges ? '${unlocked * 10} XP ✨' : 'Mit Stats',
                p.warning,
              ),
              const SizedBox(width: 8),
              _miniKpi(p, 'Parallel', '$_achSlots', '1 / Sek.', p.accent),
              const Spacer(),
              _sortDropdown(p),
              const SizedBox(width: 10),
              _actionButton(
                p: p,
                label: _achRunning ? 'Stoppen' : 'Starten',
                icon: _achRunning ? Icons.stop_rounded : Icons.emoji_events_rounded,
                color: _achRunning ? p.danger : p.accentSecondary,
                onTap: () => unawaited(_toggleAchBatch()),
              ),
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
                        Expanded(flex: 4, child: Text('Spiel', style: _thStyle(p))),
                        Expanded(flex: 3, child: Text('Trophäen-Fortschritt', style: _thStyle(p))),
                        SizedBox(width: 100, child: Text('Stand', style: _thStyle(p))),
                        SizedBox(width: 84, child: Align(alignment: Alignment.centerRight, child: Text('Aktion', style: _thStyle(p)))),
                      ],
                    ),
                  ),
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
                          return GestureDetector(
                            onDoubleTap: () => _openSteamStore(g.appid),
                            child: Container(
                              color: i.isEven ? Colors.transparent : p.bg.withValues(alpha: 0.22),
                              padding: const EdgeInsets.symmetric(horizontal: 12),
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
                                      style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w500),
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
                                    width: 84,
                                    child: Align(
                                      alignment: Alignment.centerRight,
                                      child: full || g.achTotal == 0
                                          ? _tinyTag(p, full ? '✔ 100 %' : '—', full ? p.success : p.muted)
                                          : InkWell(
                                              onTap: () => unawaited(_unlockSingleGameAch(g)),
                                              child: _tinyTag(
                                                p,
                                                _canRunNativeSteamworks ? '🏆 Unlock' : '+3 testen',
                                                p.accentSecondary,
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
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildFreePackagesView(AppPalette p) {
    final pkgs = _filteredFreePackages();
    final skippedCount = _freePackages.where((x) => x.state == FreePkgState.skipped).length;

    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
      child: Column(
        children: [
          Row(
            children: [
              _miniKpi(p, 'Hinzugefügt', '$_freeClaimedSession', '⚡ Echtzeit', p.success),
              const SizedBox(width: 8),
              InkWell(
                borderRadius: BorderRadius.circular(10),
                onTap: () => _openSkippedDialog(p),
                child: _miniKpi(p, 'Übersprungen', '$skippedCount', 'Details →', p.warning),
              ),
              const SizedBox(width: 8),
              _miniKpi(p, 'Limit', '50 / Std.', 'Auto-Probe', p.accent),
              const Spacer(),
              _filterChip(p, 'all', 'Alle'),
              const SizedBox(width: 6),
              _filterChip(p, 'no_demos', 'Ohne Demos'),
              const SizedBox(width: 6),
              _filterChip(p, 'no_demos_ach', 'Ohne Demos + Ach.'),
              const SizedBox(width: 8),
              OutlinedButton.icon(
                onPressed: _scanningFreeStore
                    ? null
                    : () async {
                        setState(() => _scanningFreeStore = true);
                        _showToast('🔍 Scanne kostenlose Steam-Store-Pakete …');
                        final existing = _freePackages.map((x) => x.appid).toSet();
                        final added = await FreePackagesService.scanStoreQuick(
                          existingAppIds: existing,
                          isCancelled: () => _disposed,
                          onBatch: (batch) {
                            if (!mounted) return;
                            setState(() => _freePackages.insertAll(0, batch));
                          },
                        );
                        if (!mounted) return;
                        setState(() => _scanningFreeStore = false);
                        _showToast('🔍 Store-Scan fertig: $added neue Pakete gefunden!');
                      },
                style: OutlinedButton.styleFrom(
                  foregroundColor: p.accent,
                  side: BorderSide(color: p.cardBorder),
                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                ),
                icon: const Icon(Icons.radar_rounded, size: 15),
                label: Text(
                  _scanningFreeStore ? 'Scanne…' : 'Store-Scan',
                  style: const TextStyle(fontSize: 11.5, fontWeight: FontWeight.w700),
                ),
              ),
              const SizedBox(width: 8),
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
              const SizedBox(width: 8),
              _actionButton(
                p: p,
                label: _freeRunning ? 'Stoppen' : 'Auto-Claim',
                icon: _freeRunning ? Icons.stop_rounded : Icons.rocket_launch_rounded,
                color: _freeRunning ? p.danger : p.success,
                onTap: () => unawaited(_toggleFreeAutoClaim()),
              ),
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
                        Expanded(flex: 4, child: Text('Paket / Spiel', style: _thStyle(p))),
                        SizedBox(width: 92, child: Text('Trophäen', style: _thStyle(p))),
                        Expanded(flex: 3, child: Text('Detail', style: _thStyle(p))),
                        SizedBox(width: 100, child: Text('Status', style: _thStyle(p))),
                        SizedBox(width: 112, child: Align(alignment: Alignment.centerRight, child: Text('Aktion', style: _thStyle(p)))),
                      ],
                    ),
                  ),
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
                          final stColor = switch (pkg.state) {
                            FreePkgState.claimed => p.success,
                            FreePkgState.skipped => p.warning,
                            FreePkgState.cooldown => p.danger,
                            FreePkgState.claiming => p.warning,
                            FreePkgState.waiting => p.accent,
                          };
                          final stText = switch (pkg.state) {
                            FreePkgState.claimed => '✔ Hinzugefügt',
                            FreePkgState.skipped => '↷ Überspr.',
                            FreePkgState.cooldown => '⏳ Cooldown',
                            FreePkgState.claiming => '▶ Läuft…',
                            FreePkgState.waiting => 'Bereit',
                          };
                          return GestureDetector(
                            onDoubleTap: () => _openSteamStore(pkg.appid),
                            child: Container(
                              color: i.isEven ? Colors.transparent : p.bg.withValues(alpha: 0.22),
                              padding: const EdgeInsets.symmetric(horizontal: 12),
                              child: Row(
                                children: [
                                  SizedBox(width: 34, child: Text('${i + 1}', style: TextStyle(color: p.muted, fontSize: 11.5))),
                                  SteamCoverImage(
                                    appid: pkg.appid,
                                    width: 52,
                                    height: 24,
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
                                      style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w500),
                                    ),
                                  ),
                                  SizedBox(
                                    width: 92,
                                    child: Text(
                                      pkg.achievements > 0 ? '🏆 ${pkg.achievements}' : '—',
                                      style: TextStyle(color: p.accentSecondary, fontSize: 11.5, fontWeight: FontWeight.w600),
                                    ),
                                  ),
                                  Expanded(
                                    flex: 3,
                                    child: Text(
                                      pkg.detail,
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
                                    width: 112,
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
                                                  message: 'Manuell überspringen',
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

  Widget _buildLogView(AppPalette p) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Text(
                '🧾 Live-Protokoll (${_logs.length} Einträge)',
                style: TextStyle(color: p.text, fontSize: 16, fontWeight: FontWeight.w800),
              ),
              const Spacer(),
              OutlinedButton.icon(
                onPressed: () => setState(() => _logs.clear()),
                style: OutlinedButton.styleFrom(
                  foregroundColor: p.muted,
                  side: BorderSide(color: p.cardBorder),
                ),
                icon: const Icon(Icons.delete_outline_rounded, size: 15),
                label: const Text('Leeren', style: TextStyle(fontSize: 12)),
              ),
            ],
          ),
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
                        'Noch keine Log-Einträge in dieser Sitzung.',
                        style: TextStyle(color: p.muted, fontSize: 12.5),
                      ),
                    )
                  : ListView.builder(
                      itemCount: _logs.length,
                      itemExtent: 24,
                      itemBuilder: (_, i) => SelectableText(
                        _logs[i],
                        style: TextStyle(
                          color: p.text,
                          fontFamily: 'Consolas',
                          fontSize: 12,
                        ),
                      ),
                    ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildSettingsView(AppPalette p) {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(20),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            '🎨 Themes & Darstellung',
            style: TextStyle(color: p.text, fontSize: 18, fontWeight: FontWeight.w800),
          ),
          const SizedBox(height: 12),
          Row(
            children: AppStylePreset.values.map((preset) {
              final pal = AppPalette.of(preset);
              final selected = preset == widget.preset;
              return Expanded(
                child: Padding(
                  padding: const EdgeInsets.only(right: 12),
                  child: InkWell(
                    borderRadius: BorderRadius.circular(pal.cardRadius),
                    onTap: () {
                      widget.onPresetChanged(preset);
                      _saveUiPref({'ui_theme': preset.name});
                    },
                    child: AnimatedContainer(
                      duration: const Duration(milliseconds: 220),
                      padding: const EdgeInsets.all(14),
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
                              Icon(preset.icon, color: pal.accent, size: 20),
                              const Spacer(),
                              if (selected) _tinyTag(pal, '✔ Aktiv', pal.success),
                            ],
                          ),
                          const SizedBox(height: 8),
                          Text(
                            preset.label,
                            style: TextStyle(color: pal.text, fontSize: 15, fontWeight: FontWeight.w800),
                          ),
                          Text(preset.subtitle, style: TextStyle(color: pal.muted, fontSize: 11.5)),
                        ],
                      ),
                    ),
                  ),
                ),
              );
            }).toList(),
          ),
          const SizedBox(height: 16),
          Container(
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              color: p.card,
              borderRadius: BorderRadius.circular(p.cardRadius),
              border: Border.all(color: p.cardBorder),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                SwitchListTile(
                  contentPadding: EdgeInsets.zero,
                  activeThumbColor: p.warning,
                  title: Text(
                    '📊 MSI Afterburner / RTSS OSD-Safe-Zone',
                    style: TextStyle(color: p.text, fontSize: 13.5, fontWeight: FontWeight.w600),
                  ),
                  subtitle: Text(
                    'Lässt oben links Platz für FPS-/Hardware-Overlays, damit keine Buttons oder Texte verdeckt werden.',
                    style: TextStyle(color: p.muted, fontSize: 11.5),
                  ),
                  value: _osdSafeMode,
                  onChanged: (v) {
                    setState(() => _osdSafeMode = v);
                    _saveUiPref({'ui_osd_safe': v});
                  },
                ),
                if (_osdSafeMode) ...[
                  Text(
                    'Sidebar-Abstand oben: ${_osdSidebarTopPad.round()} px',
                    style: TextStyle(color: p.muted, fontSize: 12),
                  ),
                  Slider(
                    value: _osdSidebarTopPad,
                    min: 100,
                    max: 380,
                    divisions: 28,
                    activeColor: p.warning,
                    onChanged: (v) => setState(() => _osdSidebarTopPad = v),
                    onChangeEnd: (v) => _saveUiPref({'ui_osd_sidebar_pad': v}),
                  ),
                  Text(
                    'Hauptbereich-Abstand oben: ${_osdMainTopPad.round()} px',
                    style: TextStyle(color: p.muted, fontSize: 12),
                  ),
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
                Divider(color: p.cardBorder),
                SwitchListTile(
                  contentPadding: EdgeInsets.zero,
                  activeThumbColor: p.accent,
                  title: Text(
                    'Ambient-Animationen (hält FPS-Counter aktiv, pausiert im Hintergrund)',
                    style: TextStyle(color: p.text, fontSize: 13.5, fontWeight: FontWeight.w600),
                  ),
                  subtitle: Text(
                    'Subtiles Pulsieren im Vordergrund; bei minimiertem Fenster automatisch 0 % GPU-Last.',
                    style: TextStyle(color: p.muted, fontSize: 11.5),
                  ),
                  value: _ambientEnabled,
                  onChanged: (v) {
                    setState(() => _ambientEnabled = v);
                    _syncAmbientController();
                    _saveUiPref({'ui_ambient_enabled': v});
                  },
                ),
                Divider(color: p.cardBorder),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Icon(
                      _canRunNativeSteamworks ? Icons.verified_rounded : Icons.info_outline_rounded,
                      size: 16,
                      color: _canRunNativeSteamworks ? p.success : p.muted,
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        _canRunNativeSteamworks
                            ? 'Native Dart-FFI Engine bereit (steam_worker.exe + steam_api64.dll)'
                            : 'Steamworks-DLL: ${_steamDllPath != null ? "gefunden" : "Demo-Modus"}',
                        style: TextStyle(
                          color: _canRunNativeSteamworks ? p.success : p.muted,
                          fontSize: 12,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                    ),
                    OutlinedButton.icon(
                      onPressed: () async {
                        final res = await SteamCleanupService.cleanEmptyShaderCaches(
                          customSteamPath: _userConfig.steamPath,
                        );
                        _showToast('🧹 Steam-Cleanup: ${res.removedShaderDirs} leere Shader-Ordner entfernt.');
                      },
                      style: OutlinedButton.styleFrom(
                        foregroundColor: p.accent,
                        side: BorderSide(color: p.cardBorder),
                      ),
                      icon: const Icon(Icons.cleaning_services_rounded, size: 15),
                      label: const Text('Steam-Reste bereinigen', style: TextStyle(fontSize: 12)),
                    ),
                  ],
                ),
                const SizedBox(height: 8),
                Text('Spielzeit parallel: $_playtimeSlots', style: TextStyle(color: p.muted, fontSize: 12.5)),
                Slider(
                  value: _playtimeSlots.toDouble(),
                  min: 1,
                  max: 32,
                  divisions: 31,
                  activeColor: p.accent,
                  onChanged: (v) => setState(() => _playtimeSlots = v.round()),
                  onChangeEnd: (v) => _saveUiPref({'max_parallel': v.round()}),
                ),
                Text('Achievements parallel: $_achSlots', style: TextStyle(color: p.muted, fontSize: 12.5)),
                Slider(
                  value: _achSlots.toDouble(),
                  min: 1,
                  max: 10,
                  divisions: 9,
                  activeColor: p.accentSecondary,
                  onChanged: (v) => setState(() => _achSlots = v.round()),
                  onChangeEnd: (v) =>
                      _saveUiPref({'achievements_max_parallel': v.round()}),
                ),
                Divider(color: p.cardBorder),
                const SizedBox(height: 8),
                Text(
                  '🔑 Steam-Konto & Spielzeit-Ziele (Documents/Steam Idle Automation/config.json)',
                  style: TextStyle(color: p.text, fontSize: 13.5, fontWeight: FontWeight.w700),
                ),
                const SizedBox(height: 10),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: _apiKeyCtrl,
                        obscureText: true,
                        style: TextStyle(color: p.text, fontSize: 12.5),
                        decoration: const InputDecoration(
                          labelText: 'Steam Web API Key (optional)',
                          isDense: true,
                        ),
                      ),
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: TextField(
                        controller: _steamIdCtrl,
                        style: TextStyle(color: p.text, fontSize: 12.5),
                        decoration: const InputDecoration(
                          labelText: 'SteamID64',
                          isDense: true,
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 10),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: _targetHoursCtrl,
                        style: TextStyle(color: p.text, fontSize: 12.5),
                        decoration: const InputDecoration(
                          labelText: 'Ziel-Spielzeit in Std. (0 = aus)',
                          isDense: true,
                        ),
                      ),
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: TextField(
                        controller: _maxHoursCtrl,
                        style: TextStyle(color: p.text, fontSize: 12.5),
                        decoration: const InputDecoration(
                          labelText: 'Max. Std. pro Durchgang (0 = aus)',
                          isDense: true,
                        ),
                      ),
                    ),
                    const SizedBox(width: 10),
                    ElevatedButton.icon(
                      onPressed: () async {
                        final targetH = double.tryParse(_targetHoursCtrl.text.replaceAll(',', '.')) ?? 0.0;
                        final maxH = double.tryParse(_maxHoursCtrl.text.replaceAll(',', '.')) ?? 12.0;
                        await ConfigStore.savePatch({
                          'api_key': _apiKeyCtrl.text.trim(),
                          'steam_id': _steamIdCtrl.text.trim(),
                          'skip_above_hours': targetH < 0 ? 0.0 : targetH,
                          'hours_per_game': maxH < 0 ? 0.0 : maxH,
                        });
                        _showToast('💾 Einstellungen in config.json gespeichert – lade Bibliothek neu …');
                        await _loadRealSteamLibrary();
                      },
                      style: ElevatedButton.styleFrom(
                        backgroundColor: p.accent,
                        foregroundColor: p.bg,
                        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
                      ),
                      icon: const Icon(Icons.save_rounded, size: 16),
                      label: const Text('Speichern', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 12.5)),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  void _openSkippedDialog(AppPalette p) {
    final skipped = _freePackages.where((x) => x.state == FreePkgState.skipped).toList();
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius),
          side: BorderSide(color: p.cardBorder),
        ),
        title: Text('Übersprungene Pakete (${skipped.length})', style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 440,
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: skipped
                .map(
                  (s) => ListTile(
                    dense: true,
                    leading: Icon(Icons.block_rounded, color: p.warning, size: 18),
                    title: Text(s.name, style: TextStyle(color: p.text, fontWeight: FontWeight.w600, fontSize: 13)),
                    subtitle: Text(s.detail, style: TextStyle(color: p.muted, fontSize: 11.5)),
                  ),
                )
                .toList(),
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: Text('Schließen', style: TextStyle(color: p.accent)),
          ),
        ],
      ),
    );
  }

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
          _densBtn(p, ViewDensity.largeCovers, Icons.grid_view_rounded, 'Große Cover'),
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
          items: const [
            DropdownMenuItem(value: 'most', child: Text('Meiste Trophäen zuerst')),
            DropdownMenuItem(value: 'least', child: Text('Wenigste zuerst')),
            DropdownMenuItem(value: 'name', child: Text('Name (A–Z)')),
            DropdownMenuItem(value: 'random', child: Text('Zufällig')),
          ],
          onChanged: (v) {
            if (v != null) setState(() => _achOrder = v);
          },
        ),
      ),
    );
  }

  Widget _filterChip(AppPalette p, String id, String label) {
    final active = _freeFilter == id;
    return InkWell(
      borderRadius: BorderRadius.circular(14),
      onTap: () => setState(() => _freeFilter = id),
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
