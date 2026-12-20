// The real Windows side of the Setup window.
//
// The Setup shell (packaging/installer_windows.iss) unpacks this window plus
// the two program Setups for this PC's architecture into one temp folder and
// starts the window with `--payload <folder>`. The window then runs the
// program Setups silently, one after the other, exactly like the old combo
// Setup did – each program keeps its own folder, uninstaller and update check.

import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'backend.dart';

const _uninstallRoot = r'Software\Microsoft\Windows\CurrentVersion\Uninstall\';

// Must match packaging/installer.iss and packaging/installer_flutter.iss
// (tests/test_windows_setup.py checks this).
const pythonAppId = '{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}';
const flutterAppId = '{7E84A2F3-4C19-4C87-A923-9E2E5F3D7A01}';

String setupFileOf(AppKind kind) => kind == AppKind.python ? 'python-setup.exe' : 'flutter-setup.exe';

String appIdOf(AppKind kind) => kind == AppKind.python ? pythonAppId : flutterAppId;

String shortcutNameOf(AppKind kind) =>
    kind == AppKind.python ? 'Steam Idle Automation (Python-Tkinter).lnk' : 'Steam Idle Automation (Flutter-Dart).lnk';

/// `reg query` output → value of [name] (REG_SZ), or null.
String? parseRegValue(String output, String name) {
  for (final line in const LineSplitter().convert(output)) {
    final m = RegExp(r'^\s+(\S.*?)\s+REG_(?:EXPAND_)?SZ\s+(.*)$').firstMatch(line);
    if (m != null && m.group(1)!.toLowerCase() == name.toLowerCase()) return m.group(2)!.trim();
  }
  return null;
}

/// Inno log line → the file it just copied, or null.
String? parseDestFile(String line) {
  final m = RegExp(r'Dest filename:\s*(.+)$').firstMatch(line);
  return m?.group(1)?.trim();
}

/// The last two parts of a path ("data\app.so"), for the live file list.
String shortPath(String path) {
  final parts = path.split(RegExp(r'[\\/]')).where((p) => p.isNotEmpty).toList();
  if (parts.length <= 2) return parts.join('\\');
  return '${parts[parts.length - 2]}\\${parts.last}';
}

/// Machine type of a Windows .exe (PE header): `x64`, `arm64` or null.
String? peArch(String exePath) {
  try {
    final raf = File(exePath).openSync();
    try {
      raf.setPositionSync(0x3C);
      final off = raf.readSync(4);
      final pe = off[0] | off[1] << 8 | off[2] << 16 | off[3] << 24;
      raf.setPositionSync(pe + 4);
      final m = raf.readSync(2);
      final machine = m[0] | m[1] << 8;
      if (machine == 0x8664) return 'x64';
      if (machine == 0xAA64) return 'arm64';
      return null;
    } finally {
      raf.closeSync();
    }
  } catch (_) {
    return null;
  }
}

class WindowsBackend extends SetupBackend {
  WindowsBackend(this.info, {this.pyFiles = 0, this.flFiles = 0});

  @override
  final SetupInfo info;
  final int pyFiles;
  final int flFiles;

  Future<String> _reg(String key, String value, List<String> extra) async {
    try {
      final r = await Process.run('reg', ['query', key, '/v', value, ...extra]);
      return r.exitCode == 0 ? r.stdout.toString() : '';
    } catch (_) {
      return '';
    }
  }

  /// (location, version, admin) of an installed program, or null.
  Future<(String, String, bool)?> _findInstall(AppKind kind) async {
    final sub = '$_uninstallRoot${appIdOf(kind)}_is1';
    final tries = <(String, List<String>, bool)>[
      ('HKCU\\$sub', const [], false),
      ('HKLM\\$sub', const ['/reg:64'], true),
      ('HKLM\\$sub', const ['/reg:32'], true),
    ];
    for (final (key, extra, admin) in tries) {
      final loc = parseRegValue(await _reg(key, 'InstallLocation', extra), 'InstallLocation');
      if (loc == null) continue;
      final ver = parseRegValue(await _reg(key, 'DisplayVersion', extra), 'DisplayVersion') ?? '?';
      return (loc, ver, admin);
    }
    return null;
  }

  Future<Set<String>> _runningExes() async {
    try {
      final r = await Process.run('tasklist', ['/FO', 'CSV', '/NH']);
      return {
        for (final line in const LineSplitter().convert(r.stdout.toString()))
          if (line.startsWith('"')) line.substring(1, line.indexOf('"', 1)).toLowerCase(),
      };
    } catch (_) {
      return {};
    }
  }

  bool _shortcutOnDesktop(AppKind kind) {
    final env = Platform.environment;
    final dirs = [
      if (env['USERPROFILE'] != null) '${env['USERPROFILE']}\\Desktop',
      if (env['OneDrive'] != null) '${env['OneDrive']}\\Desktop',
      if (env['PUBLIC'] != null) '${env['PUBLIC']}\\Desktop',
    ];
    return dirs.any((d) => File('$d\\${shortcutNameOf(kind)}').existsSync());
  }

  @override
  Future<List<AppState>> detect() async {
    final running = await _runningExes();
    final out = <AppState>[];
    for (final kind in AppKind.values) {
      final setup = File('${info.payload}\\${setupFileOf(kind)}');
      final found = await _findInstall(kind);
      final exeName = kind == AppKind.python ? 'SteamIdleAutomation.exe' : 'steam_idle_preview.exe';
      out.add(
        AppState(
          kind: kind,
          installedVersion: found?.$2,
          location: found?.$1,
          adminInstall: found?.$3 ?? false,
          installedArch: found == null ? null : peArch('${found.$1}\\$exeName'),
          running: running.contains(exeName.toLowerCase()),
          desktopShortcut: _shortcutOnDesktop(kind),
          setupBytes: setup.existsSync() ? setup.lengthSync() : 0,
          expectedFiles: kind == AppKind.python ? pyFiles : flFiles,
          available: setup.existsSync(),
        ),
      );
    }
    return out;
  }

  String _logPath(AppKind kind) => '${Directory.systemTemp.path}\\SteamIdleAutomation-Setup-${kind.name}.log';

  /// Command line for a program Setup: silent, and in the same mode (all users
  /// / current user) as an existing installation, so an update never creates
  /// a second copy. A new installation goes to the current user.
  List<String> subParams(AppState app, {required bool desktopIcon}) => [
    '/VERYSILENT',
    '/SUPPRESSMSGBOXES',
    '/NORESTART',
    '/SP-',
    '/CLOSEAPPLICATIONS',
    '/NORESTARTAPPLICATIONS',
    app.adminInstall ? '/ALLUSERS' : '/CURRENTUSER',
    desktopIcon ? '/MERGETASKS=desktopicon' : '/MERGETASKS=!desktopicon',
    '/LOG=${_logPath(app.kind)}',
  ];

  @override
  Stream<InstallEvent> install(AppState app, {required bool desktopIcon}) {
    final ctl = StreamController<InstallEvent>();
    () async {
      final log = File(_logPath(app.kind));
      try {
        if (log.existsSync()) log.deleteSync();
      } catch (_) {}
      ctl.add(InstallEvent(Phase.prepare, logPath: log.path));
      final exe = '${info.payload}\\${setupFileOf(app.kind)}';
      final params = subParams(app, desktopIcon: desktopIcon);
      late Future<int> done;
      if (app.adminInstall) {
        // An all-users installation needs admin rights: let Windows ask (UAC).
        String q(String s) => "'${s.replaceAll("'", "''")}'";
        final argList = params.map((p) => p.startsWith('/LOG=') ? '/LOG="${p.substring(5)}"' : p).join(' ');
        done = Process.run('powershell', [
          '-NoProfile',
          '-ExecutionPolicy',
          'Bypass',
          '-Command',
          '\$p = Start-Process -FilePath ${q(exe)} -ArgumentList ${q(argList)} -Verb RunAs -Wait -PassThru; exit \$p.ExitCode',
        ]).then((r) => r.exitCode);
      } else {
        done = Process.start(exe, params).then((p) => p.exitCode);
      }
      var exit = -1;
      var finished = false;
      unawaited(
        done.then(
          (c) {
            exit = c;
            finished = true;
          },
          onError: (Object _) {
            finished = true;
          },
        ),
      );
      var offset = 0;
      var files = 0;
      var phase = Phase.prepare;
      var carry = '';
      if (app.running) {
        phase = Phase.close;
        ctl.add(InstallEvent(phase, logPath: log.path));
      }
      while (true) {
        final wasFinished = finished;
        try {
          if (log.existsSync()) {
            final len = log.lengthSync();
            if (len > offset) {
              final raf = log.openSync();
              raf.setPositionSync(offset);
              final bytes = raf.readSync(len - offset);
              raf.closeSync();
              offset = len;
              final text = carry + utf8.decode(bytes, allowMalformed: true);
              final lines = text.split('\n');
              carry = lines.removeLast();
              String? last;
              for (final line in lines) {
                final f = parseDestFile(line);
                if (f != null) {
                  files++;
                  last = f;
                  phase = Phase.copy;
                } else if (phase == Phase.copy &&
                    (line.contains('Creating shortcut') || line.contains('Saving uninstall information'))) {
                  phase = Phase.register;
                }
              }
              final total = app.expectedFiles;
              ctl.add(
                InstallEvent(
                  phase,
                  progress: total > 0 ? (files / total).clamp(0.0, 1.0) : null,
                  file: last == null ? null : shortPath(last),
                  files: files,
                  logPath: log.path,
                ),
              );
            }
          }
        } catch (_) {
          // the log is still being written; try again in a moment
        }
        if (wasFinished) break;
        await Future<void>.delayed(const Duration(milliseconds: 120));
      }
      ctl.add(
        InstallEvent(
          exit == 0 ? Phase.done : Phase.failed,
          progress: exit == 0 ? 1 : null,
          files: files,
          logPath: log.path,
          exitCode: exit,
        ),
      );
      await ctl.close();
    }();
    return ctl.stream;
  }

  @override
  Future<void> launch(AppState app) async {
    final found = await _findInstall(app.kind);
    if (found == null) return;
    final exe = '${found.$1}\\${app.exeName}';
    if (!File(exe).existsSync()) return;
    await Process.start(exe, const [], workingDirectory: found.$1, mode: ProcessStartMode.detached);
  }

  @override
  Future<void> quit(int code) async {
    exit(code);
  }
}
