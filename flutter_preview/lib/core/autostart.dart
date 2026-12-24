import 'dart:convert';
import 'dart:ffi';
import 'dart:io';
import 'safe_store.dart';

/// Start with the PC and carry on idling after a restart (checklist L).
///
/// Same idea as the Python edition (`src/steam_idle/autostart.py`), with its own
/// entry name so both editions can autostart side by side:
/// * a sign-in entry: Windows `HKCU\…\Run` (via `reg.exe`, no admin rights),
///   Linux `~/.config/autostart/*.desktop`;
/// * `resume.json` in the data folder ({"modes": ["playtime", "achievements"]}),
///   written when a mode starts and cleared by the Stop button – shared with the Python app;
/// * started with `--autostart`, the app waits for Steam (+ grace time) and resumes.
class Autostart {
  static const flag = '--autostart';
  static const modes = ['playtime', 'achievements'];
  static const entryName = 'SteamIdleAutomation-Flutter';
  static const desktopFile = 'steam-idle-automation-flutter.desktop';
  static const plistLabel = 'io.github.rheinwolf.steamidle.flutter'; // macOS
  static const runKey = r'HKCU\Software\Microsoft\Windows\CurrentVersion\Run';
  static const defaultDelay = 60;
  static const maxWait = Duration(minutes: 15);

  /// Arguments the app was started with (set from `main(args)`).
  static List<String> launchArgs = const [];

  static bool get startedByAutostart => launchArgs.contains(flag);

  /// The program to start: the one-file portable launcher if we run inside it,
  /// otherwise this executable.
  static List<String> command({Map<String, String>? env, String? executable}) {
    final e = env ?? Platform.environment;
    final portable = (e['SIA_PORTABLE_EXE'] ?? '').trim();
    final appimage = (e['APPIMAGE'] ?? '').trim();
    final exe = portable.isNotEmpty ? portable : (appimage.isNotEmpty ? appimage : (executable ?? Platform.resolvedExecutable));
    return [exe, flag];
  }

  /// Windows command line (quotes like CommandLineToArgvW expects for simple paths).
  static String windowsCommandLine(List<String> args) =>
      args.map((a) => a.isEmpty || a.contains(RegExp(r'[\s"]')) ? '"${a.replaceAll('"', r'\"')}"' : a).join(' ');

  static String desktopEntry(List<String> args) {
    String q(String a) {
      if (a.isNotEmpty && !RegExp(r'''[\s"'\\><~|&;$*?#()`]''').hasMatch(a)) return a;
      final inner = a.replaceAll(r'\', r'\\').replaceAll('"', r'\"').replaceAll('`', r'\`').replaceAll(r'$', r'\$');
      return '"$inner"';
    }

    return '[Desktop Entry]\n'
        'Type=Application\n'
        'Name=Steam Idle Automation (Flutter/Dart)\n'
        'Exec=${args.map(q).join(' ')}\n'
        'X-GNOME-Autostart-enabled=true\n'
        'Hidden=false\n'
        'NoDisplay=false\n'
        'Terminal=false\n';
  }

  /// macOS LaunchAgent (same layout as the Python edition, own label).
  static String launchAgent(List<String> args, {String label = plistLabel}) {
    String esc(String s) => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
    final items = args.map((a) => '        <string>${esc(a)}</string>').join('\n');
    return '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
        '<plist version="1.0">\n<dict>\n'
        '    <key>Label</key>\n    <string>${esc(label)}</string>\n'
        '    <key>ProgramArguments</key>\n    <array>\n$items\n    </array>\n'
        '    <key>RunAtLoad</key>\n    <true/>\n'
        '</dict>\n</plist>\n';
  }

  static File _plistPath([Map<String, String>? env]) =>
      File('${(env ?? Platform.environment)['HOME'] ?? ''}/Library/LaunchAgents/$plistLabel.plist');

  static File _desktopPath([Map<String, String>? env]) {
    final e = env ?? Platform.environment;
    final base = (e['XDG_CONFIG_HOME'] ?? '').isNotEmpty ? e['XDG_CONFIG_HOME']! : '${e['HOME'] ?? ''}/.config';
    return File('$base/autostart/$desktopFile');
  }

  static Future<bool> isEnabled({Map<String, String>? env}) async {
    try {
      if (Platform.isWindows) {
        final r = await Process.run('reg', ['query', runKey, '/v', entryName]);
        return r.exitCode == 0;
      }
      if (Platform.isLinux) return _desktopPath(env).existsSync();
      if (Platform.isMacOS) return _plistPath(env).existsSync();
    } catch (_) {}
    return false;
  }

  /// Creates or removes the sign-in entry. Returns an error text, or null when it worked.
  static Future<String?> setEnabled(bool on, {List<String>? args, Map<String, String>? env}) async {
    final a = args ?? command();
    try {
      if (Platform.isWindows) {
        final r = on
            ? await Process.run('reg', ['add', runKey, '/v', entryName, '/t', 'REG_SZ', '/d', windowsCommandLine(a), '/f'])
            : await Process.run('reg', ['delete', runKey, '/v', entryName, '/f']);
        if (r.exitCode != 0 && on) return '${r.stderr}'.trim();
        return null;
      }
      if (Platform.isLinux || Platform.isMacOS) {
        final mac = Platform.isMacOS;
        final f = mac ? _plistPath(env) : _desktopPath(env);
        if (on) {
          await f.parent.create(recursive: true);
          await f.writeAsString(mac ? launchAgent(a) : desktopEntry(a));
        } else if (f.existsSync()) {
          await f.delete();
        }
        return null;
      }
      return 'not supported on this system';
    } catch (e) {
      return '$e';
    }
  }

  // -- the note on the door -------------------------------------------------
  static File _resumeFile(String dataDir) => File('$dataDir${Platform.pathSeparator}resume.json');

  static Future<List<String>> resumeModes(String dataDir) async {
    try {
      final data = jsonDecode(await _resumeFile(dataDir).readAsString());
      final list = data is Map ? data['modes'] : null;
      if (list is! List) return [];
      return [for (final m in modes) if (list.contains(m)) m];
    } catch (_) {
      return [];
    }
  }

  static Future<void> _write(String dataDir, List<String> list) async {
    try {
      final f = _resumeFile(dataDir);
      final data = {'modes': [for (final m in modes) if (list.contains(m)) m]};
      // Same readable sorted layout as every other file, shared with Python (v3.6.0).
      await SafeStore.atomicWriteJson(f.path, data, keepBackup: false);
    } catch (_) {
      // Resume after restart just does not happen; logged by SafeStore.
    }
  }

  static Future<void> markRunning(String dataDir, String mode) async {
    if (!modes.contains(mode)) return;
    final now = await resumeModes(dataDir);
    if (!now.contains(mode)) await _write(dataDir, [...now, mode]);
  }

  static Future<void> markStopped(String dataDir, String mode) async {
    final now = await resumeModes(dataDir);
    if (now.contains(mode)) await _write(dataDir, [for (final m in now) if (m != mode) m]);
  }

  /// "wait", "go" or "give_up" – same rule as the Python edition.
  static String resumeReady(DateTime now, DateTime started, DateTime? steamSeen, int delaySeconds) {
    if (steamSeen != null && now.difference(steamSeen).inSeconds >= (delaySeconds < 0 ? 0 : delaySeconds)) return 'go';
    if (steamSeen == null && now.difference(started) >= maxWait) return 'give_up';
    return 'wait';
  }

  /// Windows: minimize this app's own window.
  static bool minimizeWindow() {
    final window = ownWindow();
    if (window == 0) return false;
    DynamicLibrary.open('user32.dll')
        .lookupFunction<Int32 Function(IntPtr, Int32), int Function(int, int)>('ShowWindow')(window, 6); // SW_MINIMIZE
    return true;
  }

  /// Windows: handle of this app's own window (the runner's window class, our process only), or 0.
  static int ownWindow() {
    if (!Platform.isWindows) return 0;
    try {
      final user32 = DynamicLibrary.open('user32.dll');
      final kernel32 = DynamicLibrary.open('kernel32.dll');
      final findEx = user32.lookupFunction<IntPtr Function(IntPtr, IntPtr, Pointer<Uint16>, Pointer<Uint16>),
          int Function(int, int, Pointer<Uint16>, Pointer<Uint16>)>('FindWindowExW');
      final threadPid = user32.lookupFunction<Uint32 Function(IntPtr, Pointer<Uint32>),
          int Function(int, Pointer<Uint32>)>('GetWindowThreadProcessId');
      final heap = kernel32.lookupFunction<IntPtr Function(), int Function()>('GetProcessHeap')();
      final alloc = kernel32.lookupFunction<Pointer<Void> Function(IntPtr, Uint32, IntPtr),
          Pointer<Void> Function(int, int, int)>('HeapAlloc');
      final free = kernel32.lookupFunction<Int32 Function(IntPtr, Uint32, Pointer<Void>),
          int Function(int, int, Pointer<Void>)>('HeapFree');
      final myPid = kernel32.lookupFunction<Uint32 Function(), int Function()>('GetCurrentProcessId')();
      const cls = 'FLUTTER_RUNNER_WIN32_WINDOW';
      final name = alloc(heap, 0x08, (cls.length + 1) * 2).cast<Uint16>();
      final pid = alloc(heap, 0x08, 4).cast<Uint32>();
      try {
        for (var i = 0; i < cls.length; i++) {
          name[i] = cls.codeUnitAt(i);
        }
        var hwnd = 0;
        while ((hwnd = findEx(0, hwnd, name, nullptr)) != 0) {
          threadPid(hwnd, pid);
          if (pid.value == myPid) return hwnd;
        }
      } finally {
        free(heap, 0, name.cast());
        free(heap, 0, pid.cast());
      }
    } catch (_) {}
    return 0;
  }
}
