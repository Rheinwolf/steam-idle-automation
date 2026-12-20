import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/desktop_shell.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/window_memory.dart';

final primary = MonitorBox(0, 0, 1920, 1080, work: [0, 0, 1920, 1040], primary: true, name: 'D1');
final left = MonitorBox(-2560, -200, 2560, 1440, name: 'D2');

const status = {
  'playtime': {'running': true, 'standby': false, 'done': 40, 'total': 100, 'progress': 0.4, 'active': 12, 'slots': 30, 'eta': '3 h'},
  'achievements': {'running': true, 'standby': true, 'unlocked': 250, 'total': 1000, 'active': 0, 'slots': 5, 'eta': '–'},
  'free': {'running': false, 'claimed': 3, 'total': 12, 'waiting': 9},
};

void main() {
  test('same spot on the second monitor is kept', () {
    const saved = WindowState(x: -2000, y: 100, w: 1200, h: 800, state: 'zoomed', monitor: 'D2', monitorRect: [-2560, -200, 2560, 1440]);
    final (r, m, how) = restoreRect(saved, [primary, left]);
    expect(r, [-2000, 100, 1200, 800]);
    expect(m.name, 'D2');
    expect(how, 'same');
  });

  test('missing monitor falls back to the main monitor', () {
    const saved = WindowState(x: -2000, y: 100, w: 1200, h: 800, monitor: 'D2', monitorRect: [-2560, -200, 2560, 1440]);
    final (r, m, how) = restoreRect(saved, [primary]);
    expect(how, 'fallback');
    expect(m.name, 'D1');
    expect(r[0] >= 0 && r[0] + r[2] <= 1920 && r[1] >= 0 && r[1] + r[3] <= 1040, isTrue);
  });

  test('rearranged monitor keeps the relative spot', () {
    final moved = MonitorBox(1920, 0, 2560, 1440, name: 'D2');
    const saved = WindowState(x: -2000, y: 100, w: 1200, h: 800, monitor: 'D2', monitorRect: [-2560, -200, 2560, 1440]);
    final (r, _, how) = restoreRect(saved, [primary, moved]);
    expect(how, 'moved');
    expect(r.sublist(0, 2), [1920 + 560, 300]);
  });

  test('json round trip and bad data', () {
    const st = WindowState(x: -1900, y: 40, w: 1200, h: 800, state: 'fullscreen', monitor: 'D2', monitorRect: [-2560, 0, 2560, 1440]);
    expect(WindowState.fromJson(st.toJson()), st);
    expect(WindowState.fromJson({'x': 'a'}), isNull);
    expect(WindowState.fromJson({'x': 1, 'y': 2, 'w': 900, 'h': 700, 'state': 'weird'})!.state, 'normal');
    expect(WindowState.fromJson({'x': 1, 'y': 2, 'w': 10, 'h': 10}), isNull);
  });

  test('tray overview lines and tooltip', () {
    L10n.setLanguage('en');
    final modes = trayModes(status);
    expect(modes.map((m) => m['state']).toList(), ['running', 'standby', 'off']);
    final lines = DesktopShell.overviewLines(status);
    expect(lines[0], contains('40 %'));
    expect(lines[0], contains('40 / 100'));
    expect(lines[0], contains('about 3 h left'));
    expect(lines[1], isNot(contains('left')));
    expect(lines[2], contains('off'));
    final tip = DesktopShell.tooltip(status);
    expect(tip.length <= 127, isTrue);
    expect(tip, contains('standby'));
    expect(DesktopShell.tooltip(const {}), contains('nothing running'));
    L10n.setLanguage('de');
    expect(DesktopShell.overviewLines(status)[0], contains('läuft'));
  });

  test('desktop shell stays off in widget tests', () {
    expect(DesktopShell.supported, isFalse);
  });
}
