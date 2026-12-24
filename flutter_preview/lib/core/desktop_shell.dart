/// v3.5.5: window memory + close action + notification-area icon for the desktop app.
///
/// * Window memory: restores monitor, position, size and maximized/fullscreen from
///   `window_flutter.json` in the data folder; falls back to the main monitor when the
///   saved one is gone.
/// * Close action: the X either asks, hides the window next to the clock, or quits.
/// * Tray: an icon next to the clock. A click opens a menu with a small overview
///   (status of Playtime / Achievements / Free Packages) plus Open, Start/Stop, Quit.
library;

import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:screen_retriever/screen_retriever.dart';
import 'package:tray_manager/tray_manager.dart';
import 'package:window_manager/window_manager.dart';

import 'debug_log.dart';
import 'l10n.dart';
import 'safe_store.dart';
import 'window_memory.dart';
import '../stop_all_view.dart' show stopT;

/// What the main window has to provide.
abstract class DesktopShellHost {
  Map<String, dynamic> remoteStatus();
  Future<Map<String, dynamic>> remoteAction(String action, Map<String, dynamic> body);
  String get closeAction;
  bool get minimizeToTray;
  bool get trayAlways;
  bool get rememberWindow;
  String get dataDir;
  /// Shows the "keep running or quit?" dialog. Returns 'tray', 'quit' or null (cancel).
  Future<String?> askCloseAction();
  /// The usual "games are still running – quit?" question; true = go ahead.
  Future<bool> confirmQuit();
  /// Stops workers etc. before the process ends.
  Future<void> beforeQuit();
  void showToast(String text);
  /// One line about an update, '' = nothing new; the tray menu shows it (v4.2.0).
  String get trayNews;
  /// Achievements are never started blindly from the tray: ask like the button does.
  Future<void> startAchievementsAsked();
  /// "Stop everything" / "Stop everything and quit" (v4.4.0).
  Future<void> stopEverything();
  Future<void> stopEverythingAndQuit();
  /// Everything is shutting down already: the window goes without another question.
  bool get shuttingDown;
}

/// The real window. window_manager multiplies by the scaling of the monitor the window is on
/// right now; undone here, so every number is a real pixel on Windows.
class _RealWindow implements WindowPort {
  static double get ratio => Platform.isWindows ? windowManager.getDevicePixelRatio() : 1;

  static List<int> _list(Rect b, double r) =>
      [(b.left * r).round(), (b.top * r).round(), (b.width * r).round(), (b.height * r).round()];

  @override
  Future<List<int>> bounds() async {
    final r = ratio; // the same one window_manager sends along
    return _list(await windowManager.getBounds(), r);
  }

  @override
  Future<void> setBounds(List<int> v) {
    final r = ratio;
    // + 0.01: window_manager cuts the decimals off
    double d(int px) => (px + (px < 0 ? -0.01 : 0.01)) / r;
    return windowManager.setBounds(Rect.fromLTWH(d(v[0]), d(v[1]), d(v[2]), d(v[3])));
  }

  @override
  Future<bool> isMaximized() => windowManager.isMaximized();
  @override
  Future<void> maximize() => windowManager.maximize();
  @override
  Future<void> unmaximize() => windowManager.unmaximize();
  @override
  Future<void> settle() => Future<void>.delayed(const Duration(milliseconds: 120));
}

class DesktopShell with WindowListener, TrayListener {
  DesktopShell(this.host);

  final DesktopShellHost host;
  bool _ready = false;
  bool _trayShown = false;
  bool inTray = false;
  bool _fullscreen = false;
  bool _quitting = false;
  List<int>? _normal; // [x, y, w, h] of the window when neither maximized nor fullscreen
  String _shown = 'normal'; // normal | zoomed: how it stood when it was last not minimized
  List<int>? _shownAt; // and where, to find its monitor
  bool _restoring = false;
  final WindowPort _window = _RealWindow();
  Timer? _timer;
  String _lastTip = '';
  final Stopwatch _sinceRefresh = Stopwatch()..start();
  final Completer<void> _started = Completer<void>();

  /// Real desktop run (not a widget test, not a phone).
  static bool get supported {
    if (kIsWeb) return false;
    if (!(Platform.isWindows || Platform.isLinux || Platform.isMacOS)) return false;
    return !Platform.environment.containsKey('FLUTTER_TEST');
  }

  static bool get traySupported => supported && Platform.isWindows;

  String get _file => '$dataDir${Platform.pathSeparator}window_flutter.json';
  String get dataDir => host.dataDir;

  Future<void> init() async {
    if (!supported) return;
    try {
      await windowManager.ensureInitialized();
      windowManager.addListener(this);
      await windowManager.setPreventClose(true);
      HardwareKeyboard.instance.addHandler(_onKey);
      _ready = true;
      if (host.rememberWindow) await _restore();
      await syncTray();
    } catch (e) {
      DebugLogger.instance.warn('window', 'desktop shell not available: $e');
    } finally {
      _started.complete();
    }
  }

  void dispose() {
    _timer?.cancel();
    if (_ready) {
      windowManager.removeListener(this);
      HardwareKeyboard.instance.removeHandler(_onKey);
    }
    if (_trayShown) {
      trayManager.removeListener(this);
      unawaited(trayManager.destroy());
    }
  }

  // -- window memory ----------------------------------------------------------
  /// v4.5.6: the start window of a folder move comes up where the program was, not on the main monitor.
  /// [saved] is read before the move: the file goes along with the data folder.
  static Future<void> placeAtStart(WindowState? saved) async {
    if (!supported || saved == null) return;
    try {
      await windowManager.ensureInitialized();
      final monitors = await _monitors();
      final own = Platform.isWindows ? saved.toPixels(monitors) : saved;
      final (r, mon, _) = restoreRect(own, monitors, minW: 900, minH: 600);
      await placeWindow(_RealWindow(), r, mon, monitors, maximized: own.state == 'zoomed');
    } catch (e) {
      DebugLogger.instance.warn('window', 'could not place the start window: $e');
    }
  }

  static WindowState? savedIn(String dataDir) {
    try {
      return WindowState.fromJson(
          jsonDecode(File('$dataDir${Platform.pathSeparator}window_flutter.json').readAsStringSync()));
    } catch (_) {
      return null; // never saved
    }
  }

  static Future<List<MonitorBox>> _monitors() async {
    final displays = await screenRetriever.getAllDisplays();
    final primary = await screenRetriever.getPrimaryDisplay();
    return [
      for (final d in displays)
        _box(d, primary: Platform.isWindows ? d.name == primary.name : d.id == primary.id)
    ];
  }

  static MonitorBox _box(Display d, {required bool primary}) {
    final s = Platform.isWindows ? (d.scaleFactor ?? 1).toDouble() : 1.0;
    int px(double v) => (v * s).round();
    return MonitorBox(
      px(d.visiblePosition?.dx ?? 0),
      px(d.visiblePosition?.dy ?? 0),
      px((d.visibleSize ?? d.size).width),
      px((d.visibleSize ?? d.size).height),
      primary: primary,
      name: (d.name ?? d.id).toString(),
      scale: s,
    );
  }

  Future<void> _restore() async {
    try {
      final file = WindowState.fromJson(await SafeStore.readJson(_file));
      if (file == null) return;
      final monitors = await _monitors();
      final saved = Platform.isWindows ? file.toPixels(monitors) : file;
      final (r, mon, how) = restoreRect(saved, monitors, minW: 900, minH: 600);
      _restoring = true;
      final ok = await placeWindow(_window, r, mon, monitors, maximized: saved.state == 'zoomed');
      _normal = r;
      _shown = saved.state == 'zoomed' ? 'zoomed' : 'normal';
      DebugLogger.instance.info(
          'window', 'restored ${saved.state} at ${r.join(',')} on ${mon.name} ($how${ok ? '' : ', not where it should be'})');
      if (saved.state == 'fullscreen') await _setFullscreen(true);
    } catch (e) {
      DebugLogger.instance.warn('window', 'could not restore the window position: $e');
    } finally {
      _restoring = false;
    }
  }

  Future<String> _stateName() async {
    if (_fullscreen || await windowManager.isFullScreen()) return 'fullscreen';
    if (await windowManager.isMaximized()) return 'zoomed';
    return stateToRemember('normal', minimized: await windowManager.isMinimized(), shown: _shown);
  }

  Future<void> _trackNormal() async {
    if (!_ready || inTray || _restoring) return;
    try {
      final state = await _stateName();
      final b = await _window.bounds();
      if (await windowManager.isMinimized()) return; // asked last: it may just be on its way there
      _shownAt = b;
      if (state != 'fullscreen') _shown = state;
      if (state != 'normal') return;
      if (b[2] >= 200 && b[3] >= 150) _normal = b;
    } catch (_) {}
  }

  Future<void> saveWindow() async {
    if (!_ready || !host.rememberWindow || inTray) return;
    try {
      final monitors = await _monitors();
      final state = await _stateName();
      var now = await _window.bounds();
      if (await windowManager.isMinimized()) now = _shownAt ?? _normal ?? now; // parked far outside every monitor
      final b = state == 'normal' ? (_normal ?? now) : followMonitor(_normal ?? now, now, monitors);
      final m = monitorOf(b[0], b[1], b[2], b[3], monitors);
      final st = WindowState(
        x: b[0],
        y: b[1],
        w: b[2],
        h: b[3],
        state: state,
        pixels: Platform.isWindows,
        monitor: m?.name ?? '',
        monitorRect: m == null ? const [] : [m.x, m.y, m.w, m.h],
      );
      if (st.valid) await SafeStore.atomicWriteJson(_file, st.toJson());
    } catch (e) {
      DebugLogger.instance.warn('window', 'could not save the window position: $e');
    }
  }

  Future<void> _setFullscreen(bool on) async {
    await windowManager.setFullScreen(on);
    _fullscreen = on;
  }

  bool _onKey(KeyEvent e) {
    if (e is KeyDownEvent && e.logicalKey == LogicalKeyboardKey.f11) {
      unawaited(_setFullscreen(!_fullscreen));
      return true;
    }
    return false;
  }

  @override
  void onWindowMoved() => unawaited(_trackNormal());
  @override
  void onWindowResized() => unawaited(_trackNormal());
  @override
  void onWindowMaximize() => unawaited(_trackNormal());
  @override
  void onWindowUnmaximize() => unawaited(_trackNormal());
  @override
  void onWindowFocus() => unawaited(_trackNormal());
  @override
  void onWindowLeaveFullScreen() => _fullscreen = false;
  @override
  void onWindowEnterFullScreen() => _fullscreen = true;

  @override
  void onWindowMinimize() {
    if (host.minimizeToTray && traySupported && !inTray) unawaited(hideToTray());
  }

  // -- close ------------------------------------------------------------------
  @override
  void onWindowClose() => unawaited(handleClose());

  Future<void> handleClose() async {
    if (_quitting || host.shuttingDown) return;
    var action = host.closeAction;
    if (action == 'ask' && traySupported) {
      final picked = await host.askCloseAction();
      if (picked == null) return;
      action = picked;
    }
    if (action == 'tray') {
      if (await hideToTray()) return;
      await windowManager.minimize();
      return;
    }
    await quit();
  }

  Future<void> quit() async {
    if (_quitting) return;
    if (inTray && !host.shuttingDown) await showWindow();
    if (!await host.confirmQuit()) return;
    _quitting = true;
    await saveWindow();
    await host.beforeQuit();
    _timer?.cancel();
    if (_trayShown) await trayManager.destroy();
    await windowManager.setPreventClose(false);
    await windowManager.destroy();
  }

  /// The window and the icon next to the clock go away, the program itself stays (v4.1.6: it waits
  /// for a Setup). [quit] would end the whole program with its window.
  Future<void> vanish() async {
    _timer?.cancel();
    try {
      await saveWindow();
      if (_trayShown) await trayManager.destroy();
      _trayShown = false;
      await windowManager.hide();
    } catch (e) {
      DebugLogger.instance.warn('tray', 'the window could not be hidden: $e');
    }
  }

  // -- tray -------------------------------------------------------------------
  bool get _trayWanted =>
      traySupported && (host.trayAlways || host.closeAction == 'tray' || host.minimizeToTray || inTray);

  Future<void> syncTray() async {
    if (!_ready) return;
    try {
      if (_trayWanted && !_trayShown) {
        await trayManager.setIcon('assets/tray_icon.ico');
        trayManager.addListener(this);
        _trayShown = true;
        await _refreshTray();
        _timer = Timer.periodic(const Duration(seconds: 3), (_) {
          // while the window itself shows everything, every 15 seconds is enough; a click refreshes anyway
          if (inTray || _sinceRefresh.elapsed.inSeconds >= 15) unawaited(_refreshTray());
        });
        DebugLogger.instance.info('tray', 'notification-area icon shown');
      } else if (!_trayWanted && _trayShown) {
        _timer?.cancel();
        trayManager.removeListener(this);
        await trayManager.destroy();
        _trayShown = false;
        _lastTip = '';
      }
    } catch (e) {
      _trayShown = false;
      DebugLogger.instance.warn('tray', 'notification-area icon not available: $e');
    }
  }

  static String stateWord(String state) => switch (state) {
        'running' => tr('läuft'),
        'standby' => tr('Standby'),
        _ => tr('aus'),
      };

  static String modeTitle(String key) => switch (key) {
        'playtime' => tr('⏱ Spielzeit'),
        'achievements' => tr('🏆 Achievements'),
        _ => tr('🎁 Free Packages'),
      };

  /// One menu line per mode, e.g. "⏱ Playtime: running – 45 % · 40 / 100".
  static List<String> overviewLines(Map<String, dynamic> status) => [
        for (final m in trayModes(status))
          '${modeTitle(m['key'] as String)}: ${stateWord(m['state'] as String)}'
              '${m['state'] == 'off' ? '' : ' – ${((m['fraction'] as double) * 100).round()} %'}'
              ' · ${m['done']} / ${m['total']}'
              '${(m['eta'] ?? '').toString().isNotEmpty && m['eta'] != '–' ? ' · ${tr('noch ca. {0}', [m['eta']])}' : ''}'
      ];

  static String tooltip(Map<String, dynamic> status) {
    final parts = [
      for (final m in trayModes(status))
        if (m['state'] != 'off')
          '${modeTitle(m['key'] as String)} ${m['state'] == 'standby' ? stateWord('standby') : '${((m['fraction'] as double) * 100).round()} %'}'
    ];
    final text = 'Steam Idle Automation – ${parts.isEmpty ? tr('nichts läuft') : parts.join(' · ')}';
    return text.length > 127 ? '${text.substring(0, 126)}…' : text;
  }

  Future<void> _refreshTray() async {
    if (!_trayShown) return;
    _sinceRefresh.reset();
    Map<String, dynamic> status;
    try {
      status = host.remoteStatus();
    } catch (_) {
      return;
    }
    final pt = status['playtime'] as Map? ?? const {};
    final ach = status['achievements'] as Map? ?? const {};
    final menu = Menu(items: [
      MenuItem(label: tr('🎮 Steam Idle Automation – Übersicht'), disabled: true),
      if (host.trayNews.isNotEmpty) MenuItem(key: 'open', label: host.trayNews),
      MenuItem.separator(),
      for (final line in overviewLines(status)) MenuItem(label: line, disabled: true),
      MenuItem.separator(),
      MenuItem(key: 'open', label: tr('Fenster öffnen')),
      MenuItem.separator(),
      MenuItem(
          key: pt['running'] == true ? 'playtime_stop' : 'playtime_start',
          label: pt['running'] == true ? tr('Spielzeit stoppen') : tr('Spielzeit starten')),
      MenuItem(
          key: ach['running'] == true ? 'achievements_stop' : 'achievements_start',
          label: ach['running'] == true ? tr('Achievements stoppen') : tr('Achievements starten …')),
      MenuItem.separator(),
      MenuItem(key: 'stop_all', label: stopT('stopall_btn')),
      MenuItem(key: 'stop_all_quit', label: stopT('stopall_quit_btn')),
    ]);
    await trayManager.setContextMenu(menu);
    final tip = tooltip(status);
    if (tip != _lastTip) {
      _lastTip = tip;
      await trayManager.setToolTip(tip);
    }
  }

  @override
  void onTrayIconMouseDown() => unawaited(_popUp());
  @override
  void onTrayIconRightMouseDown() => unawaited(_popUp());

  Future<void> _popUp() async {
    await _refreshTray();
    await trayManager.popUpContextMenu();
  }

  @override
  void onTrayMenuItemClick(MenuItem menuItem) => unawaited(_onMenu(menuItem.key ?? ''));

  Future<void> _onMenu(String key) async {
    switch (key) {
      case 'open':
        await showWindow();
      case 'stop_all':
        await host.stopEverything();
      case 'stop_all_quit':
        await host.stopEverythingAndQuit();
      case 'achievements_start':
        await showWindow();
        await host.startAchievementsAsked();
      case '':
        break;
      default:
        final res = await host.remoteAction(key, const {});
        final msg = (res['message'] ?? '').toString();
        if (msg.isNotEmpty) host.showToast(msg);
    }
    await _refreshTray();
  }

  Future<bool> hideToTray() async {
    if (!traySupported || !_ready) return false;
    await saveWindow();
    inTray = true;
    await syncTray();
    if (!_trayShown) {
      inTray = false;
      return false;
    }
    await windowManager.hide();
    DebugLogger.instance.info('tray', 'window hidden into the notification area');
    return true;
  }

  Future<void> showWindow() async {
    inTray = false;
    if (!_ready) return;
    await windowManager.show();
    if (await windowManager.isMinimized()) await windowManager.restore();
    await windowManager.focus();
    await syncTray();
  }

  /// tray | minimized | behind | front: how the window stands, for the version after an update (v4.2.0).
  Future<String> stands({required bool front}) async {
    if (inTray) return 'tray';
    if (_ready && await windowManager.isMinimized()) return 'minimized';
    return front ? 'front' : 'behind';
  }

  /// The other half of [stands].
  Future<void> comeBack(String state) async {
    await _started.future;
    if (!_ready) return;
    switch (state) {
      case 'tray':
        if (!await hideToTray()) await windowManager.minimize();
      case 'minimized':
        await windowManager.minimize();
      case 'behind':
        if (await windowManager.isFocused()) await windowManager.blur();
    }
  }

  /// Autostart "minimized": next to the clock when the tray is in use, else the taskbar.
  Future<void> minimizeOrTray() async {
    if ((host.closeAction == 'tray' || host.minimizeToTray) && await hideToTray()) return;
    if (_ready) await windowManager.minimize();
  }
}
