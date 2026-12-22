// What the Setup window needs from the PC, behind one interface:
// the real Windows side (backend_io.dart), the real Linux side
// (backend_linux.dart, v4.0.3) and a demo for previews and tests.

import 'dart:async';
import 'dart:math' as math;

enum AppKind { python, flutter }

enum Phase { waiting, prepare, close, handover, copy, register, done, failed }

/// Facts the Setup shell (Inno) hands over on the command line.
class SetupInfo {
  const SetupInfo({
    required this.version,
    required this.arch,
    required this.osName,
    required this.german,
    this.payload = '',
    this.selfTest = false,
    this.autopilot = false,
  });

  final String version;

  /// `x64` or `arm64` – the build this PC gets.
  final String arch;
  final String osName;
  final bool german;
  final String payload;
  final bool selfTest;

  /// CI only (Linux): the window walks through its pages by itself, installs and ends.
  final bool autopilot;

  String get archLabel => arch == 'arm64' ? 'ARM64' : 'x64';
}

/// One program as it is now on this PC, and what the Setup would do with it.
class AppState {
  AppState({
    required this.kind,
    this.installedVersion,
    this.location,
    this.adminInstall = false,
    this.installedArch,
    this.running = false,
    this.live = false,
    this.desktopShortcut = false,
    this.setupBytes = 0,
    this.expectedFiles = 0,
    this.available = true,
    this.target,
  });

  final AppKind kind;
  final String? installedVersion;
  final String? location;
  final bool adminInstall;
  final String? installedArch;
  final bool running;

  /// v4.1.6: running, and it can be updated without stopping its games.
  final bool live;
  final bool desktopShortcut;
  final int setupBytes;
  final int expectedFiles;

  /// False when this Setup does not carry the program (it is then hidden).
  final bool available;

  /// Folder a new installation goes to, when it is known before (Linux).
  final String? target;

  bool get installed => installedVersion != null;
  String get exeName => kind == AppKind.python ? 'SteamIdleAutomation.exe' : 'steam_idle_preview.exe';
}

/// -1 / 0 / 1 like compareTo, for "3.6.5" style versions.
int compareVersions(String a, String b) {
  List<int> parts(String v) => RegExp(r'\d+').allMatches(v).map((m) => int.parse(m.group(0)!)).toList();
  final x = parts(a), y = parts(b);
  for (var i = 0; i < math.max(x.length, y.length); i++) {
    final p = i < x.length ? x[i] : 0, q = i < y.length ? y[i] : 0;
    if (p != q) return p < q ? -1 : 1;
  }
  return 0;
}

/// A step of one program's installation, streamed to the Installing page.
class InstallEvent {
  const InstallEvent(this.phase, {this.progress, this.file, this.files = 0, this.logPath, this.exitCode});

  final Phase phase;

  /// 0..1 while copying when the number of files is known, else null.
  final double? progress;
  final String? file;
  final int files;
  final String? logPath;
  final int? exitCode;
}

abstract class SetupBackend {
  SetupInfo get info;

  /// Looks at the PC: installed versions, folders, running programs.
  Future<List<AppState>> detect();

  /// v4.1.6: update a running program without stopping its games, where it can do that.
  bool keepGames = true;

  /// Installs or updates one program (runs its own Setup silently).
  Stream<InstallEvent> install(AppState app, {required bool desktopIcon});

  /// Called once before the programs are installed one after the other.
  /// The Windows side starts ONE elevated helper for every all-users program,
  /// so Windows asks for admin rights only once (v3.6.9; before, each program
  /// Setup raised its own UAC prompt).
  Future<void> beginInstall(List<AppState> apps, Map<AppKind, bool> desktopIcons) async {}

  Future<void> launch(AppState app);

  /// Ends the Setup window. 0 = finished, 10 = cancelled.
  Future<void> quit(int code);

  Future<void> minimize() async {}
  Future<void> startDrag() async {}

  /// Set by the window: what to do when the system asks it to close (Alt+F4).
  Future<void> Function()? onCloseRequest;
}

/// Pretend PC for previews (web build) and widget tests.
class DemoBackend extends SetupBackend {
  DemoBackend({SetupInfo? info, this.speed = 1.0})
    : info = info ?? const SetupInfo(version: '3.6.6', arch: 'arm64', osName: 'Windows 11 Pro', german: true);

  @override
  final SetupInfo info;
  final double speed;

  static const _pyFiles = [
    'SteamIdleAutomation.exe',
    '_internal\\python312.dll',
    '_internal\\base_library.zip',
    '_internal\\tcl86t.dll',
    '_internal\\tk86t.dll',
    '_internal\\steam_idle\\i18n.pyc',
    '_internal\\cryptography\\hazmat\\bindings\\_rust.pyd',
    '_internal\\tcl\\init.tcl',
    'steam_worker_x64.exe',
    'installed.flag',
  ];
  static const _flFiles = [
    'steam_idle_preview.exe',
    'flutter_windows.dll',
    'data\\app.so',
    'data\\icudtl.dat',
    'data\\flutter_assets\\AssetManifest.bin',
    'data\\flutter_assets\\fonts\\MaterialIcons-Regular.otf',
    'steam_worker.exe',
    'window_manager_plugin.dll',
  ];

  @override
  Future<List<AppState>> detect() async {
    await Future<void>.delayed(Duration(milliseconds: (900 / speed).round()));
    return [
      AppState(
        kind: AppKind.python,
        installedVersion: '3.6.5',
        location: r'C:\Users\Name\AppData\Local\Programs\Steam Idle Automation (Python-Tkinter)',
        installedArch: 'x64',
        running: true,
        live: true,
        desktopShortcut: true,
        setupBytes: 23 * 1024 * 1024,
        expectedFiles: 60,
      ),
      AppState(
        kind: AppKind.flutter,
        installedVersion: '3.6.5',
        location: r'C:\Users\Name\AppData\Local\Programs\Steam Idle Automation',
        installedArch: 'arm64',
        setupBytes: 13 * 1024 * 1024,
        expectedFiles: 40,
      ),
    ];
  }

  @override
  Stream<InstallEvent> install(AppState app, {required bool desktopIcon}) async* {
    Duration d(int ms) => Duration(milliseconds: (ms / speed).round());
    yield const InstallEvent(Phase.prepare);
    await Future<void>.delayed(d(700));
    if (app.running) {
      yield InstallEvent(app.live && keepGames ? Phase.handover : Phase.close);
      await Future<void>.delayed(d(900));
    }
    final names = app.kind == AppKind.python ? _pyFiles : _flFiles;
    final total = app.expectedFiles;
    for (var i = 1; i <= total; i++) {
      await Future<void>.delayed(d(70));
      yield InstallEvent(Phase.copy, progress: i / total, file: names[i % names.length], files: i);
    }
    yield InstallEvent(Phase.register, progress: 1, files: total);
    await Future<void>.delayed(d(800));
    yield InstallEvent(Phase.done, progress: 1, files: total, exitCode: 0);
  }

  @override
  Future<void> launch(AppState app) async {}

  @override
  Future<void> quit(int code) async {}
}
