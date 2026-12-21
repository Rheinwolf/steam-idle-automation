import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/autostart.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

void main() {
  test('command prefers the portable launcher, then AppImage, then this exe', () {
    expect(Autostart.command(env: {'SIA_PORTABLE_EXE': r'C:\SIA\Portable.exe'}, executable: r'C:\Temp\x\app.exe'),
        [r'C:\SIA\Portable.exe', '--autostart']);
    expect(Autostart.command(env: {'APPIMAGE': '/home/t/SIA.AppImage'}, executable: '/tmp/x'),
        ['/home/t/SIA.AppImage', '--autostart']);
    expect(Autostart.command(env: const {}, executable: r'C:\Program Files\SIA\app.exe'),
        [r'C:\Program Files\SIA\app.exe', '--autostart']);
  });

  test('windows command line quotes paths with spaces', () {
    expect(Autostart.windowsCommandLine([r'C:\Program Files\SIA\app.exe', '--autostart']),
        r'"C:\Program Files\SIA\app.exe" --autostart');
    expect(Autostart.windowsCommandLine([r'C:\SIA\app.exe', '--autostart']), r'C:\SIA\app.exe --autostart');
  });

  test('desktop entry quotes and escapes like the Python edition', () {
    final t = Autostart.desktopEntry(['/home/t/My Apps/SIA', '--autostart']);
    expect(t, contains('Exec="/home/t/My Apps/SIA" --autostart'));
    expect(Autostart.desktopEntry([r'a$b c']), contains(r'"a\$b c"'));
  });

  test('flag detection', () {
    Autostart.launchArgs = ['--autostart'];
    expect(Autostart.startedByAutostart, isTrue);
    Autostart.launchArgs = const [];
    expect(Autostart.startedByAutostart, isFalse);
  });

  test('resume.json marks, shared format with Python', () async {
    final dir = await Directory.systemTemp.createTemp('sia_resume');
    try {
      expect(await Autostart.resumeModes(dir.path), isEmpty);
      await Autostart.markRunning(dir.path, 'achievements');
      await Autostart.markRunning(dir.path, 'playtime');
      await Autostart.markRunning(dir.path, 'free');
      expect(await Autostart.resumeModes(dir.path), ['playtime', 'achievements']);
      expect(File('${dir.path}/resume.json').readAsStringSync(), '{\n  "modes": ["playtime", "achievements"]\n}\n');
      await Autostart.markStopped(dir.path, 'playtime');
      expect(await Autostart.resumeModes(dir.path), ['achievements']);
      File('${dir.path}/resume.json').writeAsStringSync('{nope');
      expect(await Autostart.resumeModes(dir.path), isEmpty);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await dir.delete(recursive: true);
    }
  });

  test('resume waits for Steam plus grace time, gives up after 15 minutes', () {
    final t0 = DateTime(2026, 12, 19, 8);
    expect(Autostart.resumeReady(t0.add(const Duration(seconds: 10)), t0, null, 60), 'wait');
    expect(Autostart.resumeReady(t0.add(const Duration(seconds: 50)), t0, t0, 60), 'wait');
    expect(Autostart.resumeReady(t0.add(const Duration(seconds: 60)), t0, t0, 60), 'go');
    expect(Autostart.resumeReady(t0.add(const Duration(minutes: 15)), t0, null, 60), 'give_up');
  });

  test('linux entry on and off', () async {
    if (!Platform.isLinux) return;
    final dir = await Directory.systemTemp.createTemp('sia_xdg');
    final env = {'XDG_CONFIG_HOME': dir.path};
    try {
      expect(await Autostart.isEnabled(env: env), isFalse);
      expect(await Autostart.setEnabled(true, args: ['/x/sia', '--autostart'], env: env), isNull);
      expect(await Autostart.isEnabled(env: env), isTrue);
      expect(await Autostart.setEnabled(false, env: env), isNull);
      expect(await Autostart.isEnabled(env: env), isFalse);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await dir.delete(recursive: true);
    }
  });
}
