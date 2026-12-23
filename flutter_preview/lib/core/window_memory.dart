/// v3.5.5: remember where the main window was (monitor, spot, size, maximized/fullscreen)
/// and the texts of the notification-area icon. Same rules as the Python app's
/// `window_memory.py` / `tray_panel.py`, so both editions behave alike.
///
/// Pure logic only: the plugins (window_manager, screen_retriever, tray_manager) are
/// called from `desktop_shell.dart`.
library;

import 'dart:math' as math;

const List<String> kCloseActions = ['ask', 'tray', 'quit'];
const List<String> kWindowStates = ['normal', 'zoomed', 'fullscreen'];
const int kMinVisibleW = 120;
const int kTitleBarH = 32;

/// One screen; [work] excludes the taskbar.
class MonitorBox {
  MonitorBox(this.x, this.y, this.w, this.h, {List<int>? work, this.primary = false, this.name = '', this.scale = 1})
      : work = (work != null && work.length == 4 && work[2] > 0 && work[3] > 0) ? work : [x, y, w, h];

  final int x, y, w, h;
  final List<int> work;
  final bool primary;
  final String name;
  /// Windows display scaling (1.5 = 150 %); the numbers above are real pixels there.
  final double scale;
}

class WindowState {
  const WindowState({
    required this.x,
    required this.y,
    required this.w,
    required this.h,
    this.state = 'normal',
    this.monitor = '',
    this.monitorRect = const [],
    this.pixels = false,
  });

  final int x, y, w, h;
  final String state;
  final String monitor;
  final List<int> monitorRect;
  /// v4.1.0: true = real pixels (Windows). Before, every number was divided by the scaling of
  /// the monitor the window was on, and multiplied by that of ANOTHER one at the next start.
  final bool pixels;

  /// A file from before v4.1.0 as real pixels: undo the scaling of its monitor.
  WindowState toPixels(List<MonitorBox> monitors) {
    if (pixels) return this;
    final s = (monitors.where((m) => m.name == monitor).firstOrNull ??
            monitors.where((m) => m.primary).firstOrNull)?.scale ?? 1;
    int px(int v) => (v * s).round();
    return WindowState(
        x: px(x), y: px(y), w: px(w), h: px(h), state: state, monitor: monitor,
        monitorRect: [for (final v in monitorRect) px(v)], pixels: true);
  }

  bool get valid => w >= 200 && h >= 150 && kWindowStates.contains(state);

  Map<String, dynamic> toJson() => {
        'x': x,
        'y': y,
        'w': w,
        'h': h,
        'state': state,
        'monitor': monitor,
        'monitor_rect': monitorRect,
        if (pixels) 'unit': 'px',
      };

  static WindowState? fromJson(Object? raw) {
    if (raw is! Map) return null;
    int? n(Object? v) => v is num ? v.round() : (v is String ? int.tryParse(v) : null);
    final x = n(raw['x']), y = n(raw['y']), w = n(raw['w']), h = n(raw['h']);
    if (x == null || y == null || w == null || h == null) return null;
    final rect = raw['monitor_rect'];
    final st = WindowState(
      x: x,
      y: y,
      w: w,
      h: h,
      state: kWindowStates.contains(raw['state']) ? raw['state'] as String : 'normal',
      monitor: (raw['monitor'] ?? '').toString(),
      monitorRect: rect is List ? [for (final v in rect.take(4)) n(v) ?? 0] : const [],
      pixels: raw['unit'] == 'px',
    );
    return st.valid ? st : null;
  }

  @override
  bool operator ==(Object other) =>
      other is WindowState &&
      other.x == x &&
      other.y == y &&
      other.w == w &&
      other.h == h &&
      other.state == state &&
      other.monitor == monitor &&
      other.pixels == pixels &&
      other.monitorRect.join(',') == monitorRect.join(',');

  @override
  int get hashCode => Object.hash(x, y, w, h, state, monitor);
}

(int, int) _overlap(List<int> a, List<int> b) {
  final int ow = math.min<int>(a[0] + a[2], b[0] + b[2]) - math.max<int>(a[0], b[0]);
  final int oh = math.min<int>(a[1] + a[3], b[1] + b[3]) - math.max<int>(a[1], b[1]);
  return (ow < 0 ? 0 : ow, oh < 0 ? 0 : oh);
}

/// The monitor that holds most of the rectangle (null: on none at all).
MonitorBox? monitorOf(int x, int y, int w, int h, List<MonitorBox> monitors) {
  MonitorBox? best;
  var bestArea = 0;
  for (final m in monitors) {
    final (ow, oh) = _overlap([x, y, w, h], [m.x, m.y, m.w, m.h]);
    if (ow * oh > bestArea) {
      best = m;
      bestArea = ow * oh;
    }
  }
  return best;
}

MonitorBox primaryOf(List<MonitorBox> monitors) =>
    monitors.firstWhere((m) => m.primary, orElse: () => monitors.first);

bool _titleVisible(int x, int y, int w, List<MonitorBox> monitors) {
  for (final m in monitors) {
    final (ow, oh) = _overlap([x, y, w, kTitleBarH], m.work);
    if (ow >= math.min(kMinVisibleW, w) && oh >= 28 - 12) return true;
  }
  return false;
}

List<int> _fitInto(int x, int y, int w, int h, List<int> area, int minW, int minH) {
  final aw = area[2], ah = area[3];
  w = math.max(math.min(w, aw), math.min(minW, aw));
  h = math.max(math.min(h, ah), math.min(minH, ah));
  x = math.min(math.max(x, area[0]), area[0] + aw - w);
  y = math.min(math.max(y, area[1]), area[1] + ah - h);
  return [x, y, w, h];
}

/// v4.1.0: the normal rectangle to remember for a maximized or fullscreen window. It may
/// have been moved to another monitor while maximized (Win+Shift+arrow, dragged to the top
/// edge there): the rectangle then goes along, or the window would open on the old one.
List<int> followMonitor(List<int> normal, List<int> now, List<MonitorBox> monitors) {
  final from = monitorOf(normal[0], normal[1], normal[2], normal[3], monitors);
  final to = monitorOf(now[0], now[1], now[2], now[3], monitors);
  if (to == null || identical(from, to)) return normal;
  final ox = from == null ? 40 : normal[0] - from.x, oy = from == null ? 40 : normal[1] - from.y;
  return _fitInto(to.x + ox, to.y + oy, normal[2], normal[3], to.work, 0, 0);
}

/// v4.2.9: the state to remember. Windows calls a minimized window neither maximized nor
/// normal, so what counts is how it stood when it was [shown] last.
String stateToRemember(String now, {required bool minimized, required String shown}) =>
    minimized && now == 'normal' ? shown : now;

/// Where to put the window now: (rect, monitor, how) with how = same | moved | fallback.
(List<int>, MonitorBox, String) restoreRect(WindowState saved, List<MonitorBox> monitors,
    {int minW = 640, int minH = 480}) {
  if (monitors.isEmpty) {
    monitors = [MonitorBox(0, 0, math.max(saved.w, 1024), math.max(saved.h, 768), primary: true)];
  }
  int min(int v, MonitorBox m) => (v * m.scale).round();
  final named = saved.monitor.isEmpty ? null : monitors.where((m) => m.name == saved.monitor).firstOrNull;
  if (_titleVisible(saved.x, saved.y, saved.w, monitors)) {
    final target = monitorOf(saved.x, saved.y, saved.w, saved.h, monitors) ?? named ?? primaryOf(monitors);
    return (_fitInto(saved.x, saved.y, saved.w, saved.h, target.work, min(minW, target), min(minH, target)), target, 'same');
  }
  if (named != null && saved.monitorRect.length == 4) {
    final ox = saved.x - saved.monitorRect[0], oy = saved.y - saved.monitorRect[1];
    return (_fitInto(named.x + ox, named.y + oy, saved.w, saved.h, named.work, min(minW, named), min(minH, named)), named, 'moved');
  }
  final target = primaryOf(monitors);
  final a = target.work;
  final w = math.max(math.min(saved.w, a[2]), math.min(min(minW, target), a[2]));
  final h = math.max(math.min(saved.h, a[3]), math.min(min(minH, target), a[3]));
  return ([a[0] + (a[2] - w) ~/ 2, a[1] + (a[3] - h) ~/ 3, w, h], target, 'fallback');
}

/// 'running' | 'standby' | 'off' for one mode block of `remoteStatus()`.
String modeState(Map? block) {
  if (block == null || block['running'] != true) return 'off';
  return block['standby'] == true ? 'standby' : 'running';
}

/// The three mode cards as plain data: key, state, fraction 0..1, numbers.
List<Map<String, dynamic>> trayModes(Map<String, dynamic> status) {
  final pt = (status['playtime'] as Map?) ?? const {};
  final ach = (status['achievements'] as Map?) ?? const {};
  final free = (status['free'] as Map?) ?? const {};
  int i(Object? v) => v is num ? v.round() : 0;
  final aTotal = i(ach['total']), fTotal = i(free['total']);
  return [
    {
      'key': 'playtime',
      'state': modeState(pt),
      'fraction': (pt['progress'] is num) ? (pt['progress'] as num).toDouble().clamp(0.0, 1.0) : 0.0,
      'done': i(pt['done']),
      'total': i(pt['total']),
      'active': i(pt['active']),
      'slots': i(pt['slots']),
      'eta': (pt['running'] == true) ? (pt['eta'] ?? '').toString() : '',
    },
    {
      'key': 'achievements',
      'state': modeState(ach),
      'fraction': aTotal > 0 ? i(ach['unlocked']) / aTotal : 0.0,
      'done': i(ach['unlocked']),
      'total': aTotal,
      'active': i(ach['active']),
      'slots': i(ach['slots']),
      'eta': (ach['running'] == true) ? (ach['eta'] ?? '').toString() : '',
    },
    {
      'key': 'free',
      'state': free['running'] == true ? 'running' : 'off',
      'fraction': fTotal > 0 ? i(free['claimed']) / fTotal : 0.0,
      'done': i(free['claimed']),
      'total': fTotal,
      'waiting': i(free['waiting']),
    },
  ];
}

/// v4.1.0: the few things [placeWindow] needs from the real window (a fake one in tests).
/// Rectangles are [x, y, w, h] in the unit of the monitors (Windows: real pixels).
abstract class WindowPort {
  Future<List<int>> bounds();
  Future<void> setBounds(List<int> rect);
  Future<bool> isMaximized();
  Future<void> maximize();
  Future<void> unmaximize();
  /// Gives Windows a moment (moving to a monitor with other scaling resizes the window).
  Future<void> settle();
}

/// Puts the window on [target] at [rect] and only then maximizes it there, and checks the
/// result: Windows resizes a window that changes to a monitor with other scaling, and the
/// first picture of the app shows the window "normal" again. Returns true when it fits.
Future<bool> placeWindow(WindowPort port, List<int> rect, MonitorBox target, List<MonitorBox> monitors,
    {bool maximized = false}) async {
  bool near(List<int> a, List<int> b) {
    for (var i = 0; i < 4; i++) {
      if ((a[i] - b[i]).abs() > 2) return false;
    }
    return true;
  }

  for (var round = 0; round < 3; round++) {
    if (await port.isMaximized()) {
      await port.unmaximize();
      await port.settle();
    }
    for (var i = 0; i < 3; i++) {
      await port.setBounds(rect);
      await port.settle();
      if (near(await port.bounds(), rect)) break;
    }
    if (maximized) {
      await port.maximize();
      await port.settle();
    }
    final b = await port.bounds();
    final on = monitorOf(b[0], b[1], b[2], b[3], monitors);
    if (on != null && on.name == target.name && await port.isMaximized() == maximized) return true;
  }
  return false;
}
