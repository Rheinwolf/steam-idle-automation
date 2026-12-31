// The real Windows side of the Setup window.
//
// The Setup shell (packaging/installer_windows.iss) unpacks this window plus
// the program's own Setup for this PC's architecture into one temp folder and
// starts the window with `--payload <folder>`. The window then runs that Setup
// silently and shows what it does.

import 'dart:async';
import 'dart:convert';
import 'dart:ffi';
import 'dart:io';

import 'backend.dart';

const _uninstallRoot = r'Software\Microsoft\Windows\CurrentVersion\Uninstall\';

// Must match packaging/installer.iss
// (tests/test_windows_setup.py checks this).
const pythonAppId = '{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}';
const setupFile = 'python-setup.exe';
/// The desktop shortcut: today's name and the one until v2.6.9.
const shortcutNames = ['Steam Idle Automation.lnk', 'Steam Idle Automation (Python-Tkinter).lnk'];

/// `reg query` output → value of [name] (REG_SZ), or null.
String? parseRegValue(String output, String name) {
  for (final line in const LineSplitter().convert(output)) {
    final m = RegExp(r'^\s+(\S.*?)\s+REG_(?:EXPAND_)?SZ\s+(.*)$').firstMatch(line);
    if (m != null && m.group(1)!.toLowerCase() == name.toLowerCase()) return m.group(2)!.trim();
  }
  return null;
}

/// Inno log line → the file it just copied, or null. Inno ends its lines
/// with CR LF; the CR is cut off first (v1.2.5 missed every line because of it).
String? parseDestFile(String line) {
  final m = RegExp(r'Dest filename:\s*(.+)$').firstMatch(line.trimRight());
  final f = m?.group(1)?.trim();
  return f == null || f.isEmpty ? null : f;
}

/// `file` / `icon` for Inno's "-- File entry --" / "-- Icon entry --" lines,
/// so that shortcuts (they also have a "Dest filename") are not counted as files.
String? logEntryKind(String line) {
  if (line.contains('-- File entry --')) return 'file';
  if (line.contains('-- Icon entry --')) return 'icon';
  if (RegExp(r'-- \w+ entry --').hasMatch(line)) return 'other';
  return null;
}

/// True when a log starts like UTF-16 LE text (BOM or "x\0x\0").
bool looksUtf16(List<int> head) {
  if (head.length >= 2 && head[0] == 0xFF && head[1] == 0xFE) return true;
  return head.length >= 4 && head[1] == 0 && head[3] == 0 && head[0] != 0;
}

/// Log bytes → text, UTF-8 (Inno's normal log) or UTF-16 LE, BOM dropped.
String decodeLog(List<int> bytes, {required bool utf16}) {
  if (!utf16) {
    final t = utf8.decode(bytes, allowMalformed: true);
    return t.startsWith('\uFEFF') ? t.substring(1) : t;
  }
  final units = <int>[for (var i = 0; i + 1 < bytes.length; i += 2) bytes[i] | bytes[i + 1] << 8];
  final t = String.fromCharCodes(units);
  return t.startsWith('\uFEFF') ? t.substring(1) : t;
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

/// v1.7.3: does this window offer to be updated while its games run on? It then
/// holds the named mutex of `setup_live.py`.
bool showsLiveSign(int pid) {
  if (!Platform.isWindows) return false;
  try {
    final k32 = DynamicLibrary.open('kernel32.dll');
    final heap = k32.lookupFunction<Pointer<Void> Function(), Pointer<Void> Function()>('GetProcessHeap')();
    final alloc = k32
        .lookupFunction<Pointer<Uint16> Function(Pointer<Void>, Uint32, IntPtr), Pointer<Uint16> Function(Pointer<Void>, int, int)>(
          'HeapAlloc',
        );
    final open = k32
        .lookupFunction<Pointer<Void> Function(Uint32, Int32, Pointer<Uint16>), Pointer<Void> Function(int, int, Pointer<Uint16>)>(
          'OpenMutexW',
        );
    final close = k32.lookupFunction<Int32 Function(Pointer<Void>), int Function(Pointer<Void>)>('CloseHandle');
    final units = '${r'Global\SiaLive-'}$pid'.codeUnits;
    final name = alloc(heap, 0x08, (units.length + 1) * 2); // zeroed; a few bytes, once per window
    name.asTypedList(units.length).setAll(0, units);
    final handle = open(0x00100000 /* SYNCHRONIZE */, 0, name);
    if (handle == nullptr) return false;
    close(handle);
    return true;
  } catch (_) {
    return false;
  }
}

/// v2.7.1: has this process ended although Windows still lists it? (`SiaEnded` in
/// packaging/close_running.isi.) In doubt: no.
bool hasEnded(int pid) {
  if (!Platform.isWindows) return false;
  try {
    final k32 = DynamicLibrary.open('kernel32.dll');
    final heap = k32.lookupFunction<Pointer<Void> Function(), Pointer<Void> Function()>('GetProcessHeap')();
    final alloc = k32
        .lookupFunction<Pointer<Uint32> Function(Pointer<Void>, Uint32, IntPtr), Pointer<Uint32> Function(Pointer<Void>, int, int)>(
          'HeapAlloc',
        );
    final open = k32
        .lookupFunction<Pointer<Void> Function(Uint32, Int32, Uint32), Pointer<Void> Function(int, int, int)>('OpenProcess');
    final exitCode = k32
        .lookupFunction<Int32 Function(Pointer<Void>, Pointer<Uint32>), int Function(Pointer<Void>, Pointer<Uint32>)>(
          'GetExitCodeProcess',
        );
    final close = k32.lookupFunction<Int32 Function(Pointer<Void>), int Function(Pointer<Void>)>('CloseHandle');
    final handle = open(0x1000 /* PROCESS_QUERY_LIMITED_INFORMATION */, 0, pid);
    if (handle == nullptr) return false;
    final code = alloc(heap, 0x08, 4); // a few bytes, once per process
    final ended = exitCode(handle, code) != 0 && code.value != 259; // STILL_ACTIVE
    close(handle);
    return ended;
  } catch (_) {
    return false;
  }
}

/// v2.7.1: why the program's Setup stopped before it changed anything, from its log, or null.
String? stopReason(String line) => RegExp(r'PrepareToInstall failed: (.+)$').firstMatch(line.trimRight())?.group(1)?.trim();

class WindowsBackend extends SetupBackend {
  WindowsBackend(this.info, {this.pyFiles = 0});

  @override
  final SetupInfo info;
  final int pyFiles;

  Future<String> _reg(String key, String value, List<String> extra) async {
    try {
      final r = await Process.run('reg', ['query', key, '/v', value, ...extra]);
      return r.exitCode == 0 ? r.stdout.toString() : '';
    } catch (_) {
      return '';
    }
  }

  /// (location, version, admin) of an installed program, or null.
  Future<(String, String, bool)?> _findInstall() async {
    final sub = '$_uninstallRoot${pythonAppId}_is1';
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

  /// `tasklist /FO CSV /NH` → program name in lower case → its process ids.
  static Map<String, List<int>> parseTasklist(String output) {
    final out = <String, List<int>>{};
    for (final line in const LineSplitter().convert(output)) {
      final m = RegExp(r'^"([^"]+)","(\d+)"').firstMatch(line);
      if (m != null) out.putIfAbsent(m.group(1)!.toLowerCase(), () => []).add(int.parse(m.group(2)!));
    }
    return out;
  }

  Future<Map<String, List<int>>> _runningExes() async {
    try {
      final r = await Process.run('tasklist', ['/FO', 'CSV', '/NH']);
      return parseTasklist(r.stdout.toString());
    } catch (_) {
      return {};
    }
  }

  /// v1.5.0: "running" means a window (or a game worker), not the bridge an AI
  /// app keeps open (`SteamIdleAutomation.exe --mcp`): the Setup leaves that one alone.
  static bool onlyBridges(String commandLines) {
    final lines = const LineSplitter().convert(commandLines).where((l) => l.trim().isNotEmpty);
    return lines.isNotEmpty && lines.every((l) => l.contains(' --mcp'));
  }

  Future<bool> _onlyBridgesRun(List<int> pids) async {
    try {
      final r = await Process.run('powershell', [
        '-NoProfile',
        '-NonInteractive',
        '-Command',
        "Get-CimInstance Win32_Process -Filter \"${pids.map((p) => 'ProcessId=$p').join(' OR ')}\" | ForEach-Object { \"> \$(\$_.CommandLine)\" }",
      ]).timeout(const Duration(seconds: 10));
      return onlyBridges(r.stdout.toString());
    } catch (_) {
      return false;
    }
  }

  bool _shortcutOnDesktop() {
    final env = Platform.environment;
    final dirs = [
      if (env['USERPROFILE'] != null) '${env['USERPROFILE']}\\Desktop',
      if (env['OneDrive'] != null) '${env['OneDrive']}\\Desktop',
      if (env['PUBLIC'] != null) '${env['PUBLIC']}\\Desktop',
    ];
    return dirs.any((d) => shortcutNames.any((n) => File('$d\\$n').existsSync()));
  }

  @override
  Future<List<AppState>> detect() async {
    final running = await _runningExes();
    final setup = File('${info.payload}\\$setupFile');
    final found = await _findInstall();
    const exeName = 'SteamIdleAutomation.exe';
    final pids = (running[exeName.toLowerCase()] ?? const <int>[]).where((p) => !hasEnded(p)).toList();
    return [
      AppState(
        kind: AppKind.python,
        installedVersion: found?.$2,
        location: found?.$1,
        adminInstall: found?.$3 ?? false,
        installedArch: found == null ? null : peArch('${found.$1}\\$exeName'),
        live: pids.where(showsLiveSign).length == 1,
        running: pids.isNotEmpty && !await _onlyBridgesRun(pids),
        desktopShortcut: _shortcutOnDesktop(),
        setupBytes: setup.existsSync() ? setup.lengthSync() : 0,
        expectedFiles: pyFiles,
        available: setup.existsSync(),
      ),
    ];
  }

  String logPathOf(AppKind kind) => _logPath(kind);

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
    if (!keepGames) '/SIACLOSE',
    '/SIALANGS=${languages.join(',')}',
    '/LOG=${_logPath(app.kind)}',
  ];

  String _codePath(AppKind kind) => '${Directory.systemTemp.path}\\SteamIdleAutomation-Setup-${kind.name}.code';

  /// Programs whose Setup runs in the one elevated helper (see [beginInstall]).
  final Set<AppKind> _elevated = {};

  /// PowerShell script for the elevated helper: runs every all-users program
  /// Setup in turn and writes each exit code into its .code file. Pure, for tests.
  String elevatedScript(List<(String exe, List<String> params, String codeFile)> jobs) {
    String q(String v) => "'${v.replaceAll("'", "''")}'";
    final b = StringBuffer('\$ErrorActionPreference = "Continue"\n');
    for (final (exe, params, code) in jobs) {
      final args = params.map((p) => p.startsWith('/LOG=') ? '/LOG="${p.substring(5)}"' : p).join(' ');
      b.writeln('try { \$p = Start-Process -FilePath ${q(exe)} -ArgumentList ${q(args)} -Wait -PassThru; '
          'Set-Content -LiteralPath ${q(code)} -Value \$p.ExitCode } '
          'catch { Set-Content -LiteralPath ${q(code)} -Value 1 }');
    }
    return b.toString();
  }

  @override
  Future<void> beginInstall(List<AppState> apps, Map<AppKind, bool> desktopIcons) async {
    _elevated.clear();
    final admin = apps.where((a) => a.adminInstall).toList();
    if (admin.isEmpty) return;
    final jobs = <(String, List<String>, String)>[];
    for (final a in admin) {
      final code = File(_codePath(a.kind));
      final log = File(_logPath(a.kind));
      for (final f in [code, log]) {
        try {
          if (f.existsSync()) f.deleteSync();
        } catch (_) {}
      }
      jobs.add(('${info.payload}\\$setupFile', subParams(a, desktopIcon: desktopIcons[a.kind] ?? false), code.path));
      _elevated.add(a.kind);
    }
    final script = File('${Directory.systemTemp.path}\\SteamIdleAutomation-Setup-elevated.ps1');
    script.writeAsStringSync(elevatedScript(jobs));
    String q(String v) => "'${v.replaceAll("'", "''")}'";
    final codes = jobs.map((j) => q(j.$3)).join(',');
    // One UAC prompt. Refused or failed: every .code file gets 1223 (cancelled).
    unawaited(
      Process.run('powershell', [
        '-NoProfile',
        '-ExecutionPolicy',
        'Bypass',
        '-Command',
        'try { Start-Process -FilePath powershell -Verb RunAs -WindowStyle Hidden -ArgumentList '
            "${q('-NoProfile -ExecutionPolicy Bypass -File "${script.path}"')} -ErrorAction Stop } "
            'catch { foreach (\$c in @($codes)) { Set-Content -LiteralPath \$c -Value 1223 } }',
      ]),
    );
  }

  @override
  Stream<InstallEvent> install(AppState app, {required bool desktopIcon}) {
    final ctl = StreamController<InstallEvent>();
    () async {
      final log = File(_logPath(app.kind));
      // (the elevated helper may already be writing this log: cleared in beginInstall)
      if (!_elevated.contains(app.kind)) {
        try {
          if (log.existsSync()) log.deleteSync();
        } catch (_) {}
      }
      ctl.add(InstallEvent(Phase.prepare, logPath: log.path));
      final exe = '${info.payload}\\$setupFile';
      final params = subParams(app, desktopIcon: desktopIcon);
      late Future<int> done;
      if (_elevated.contains(app.kind)) {
        // started by the one elevated helper; its exit code arrives in a file
        final code = File(_codePath(app.kind));
        done = () async {
          while (true) {
            try {
              if (code.existsSync()) {
                final t = code.readAsStringSync().trim();
                if (t.isNotEmpty) return int.tryParse(t) ?? 1;
              }
            } catch (_) {}
            await Future<void>.delayed(const Duration(milliseconds: 200));
          }
        }();
      } else if (app.adminInstall) {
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
      var utf16 = false;
      var entry = '';
      String? reason;
      if (app.running && !(app.live && keepGames)) {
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
              var bytes = raf.readSync(len - offset);
              raf.closeSync();
              if (offset == 0) utf16 = looksUtf16(bytes);
              // UTF-16 comes in pairs of bytes: keep an odd last byte for the next round
              if (utf16 && bytes.length.isOdd) bytes = bytes.sublist(0, bytes.length - 1);
              offset += bytes.length;
              final text = carry + decodeLog(bytes, utf16: utf16);
              final lines = text.split('\n');
              carry = lines.removeLast();
              String? last;
              for (final raw in lines) {
                reason ??= stopReason(raw);
                // v1.7.3: written by packaging/close_running.isi
                if (raw.contains('SIA-LIVE: ready')) {
                  phase = Phase.handover;
                  ctl.add(InstallEvent(phase, logPath: log.path));
                }
                final kind = logEntryKind(raw);
                if (kind != null) {
                  entry = kind;
                  continue;
                }
                final f = parseDestFile(raw);
                if (f != null && entry == 'file') {
                  files++;
                  last = f;
                  phase = Phase.copy;
                } else if (phase == Phase.copy && (entry == 'icon' || raw.contains('Saving uninstall information'))) {
                  // a small program is copied faster than one poll: show its files first
                  final total = app.expectedFiles;
                  ctl.add(
                    InstallEvent(
                      Phase.copy,
                      progress: total > 0 ? (files / total).clamp(0.0, 1.0) : null,
                      file: last == null ? null : shortPath(last),
                      files: files,
                      logPath: log.path,
                    ),
                  );
                  last = null;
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
          reason: reason,
        ),
      );
      await ctl.close();
    }();
    return ctl.stream;
  }

  @override
  Future<void> launch(AppState app) async {
    final found = await _findInstall();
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
