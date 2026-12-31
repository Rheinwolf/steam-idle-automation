// What the Setup window needs from the PC, behind one interface:
// the real Windows side (backend_io.dart), the real Linux side
// (backend_linux.dart, v1.6.0) and a demo for previews and tests.

import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/foundation.dart' show ValueNotifier;

import 'languages.dart';

/// "de, FR,xx" → {en, de, fr}: only languages this Setup carries, English always (v3.6.0).
Set<String> parseLanguages(String text) {
  final wish = text.toLowerCase().split(',').map((c) => c.trim()).toSet();
  return {
    for (final (code, _, _) in setupLanguages)
      if (code == 'en' || wish.contains(code.toLowerCase())) code,
  };
}

/// The programs this Setup can carry. Since v2.3.2 there is one; its name is also in
/// setup.sh's status lines and in the names of the log files.
enum AppKind { python }

enum Phase { waiting, prepare, close, handover, copy, register, done, failed }

/// Facts the Setup shell (Inno) hands over on the command line.
class SetupInfo {
  const SetupInfo({
    required this.version,
    required this.arch,
    required this.osName,
    this.language = 'en',
    this.payload = '',
    this.selfTest = false,
    this.autopilot = false,
    this.languages = '',
  });

  final String version;

  /// `x64` or `arm64` – the build this PC gets.
  final String arch;
  final String osName;

  /// Language of the window at the start, one of `languages.dart`.
  final String language;
  final String payload;
  final bool selfTest;

  /// CI only (Linux): the window walks through its pages by itself, installs and ends.
  final bool autopilot;

  /// v3.6.0: the languages ticked at the start, separated by commas. The Windows Setup finds them
  /// out (packaging/language_page.isi), on Linux setup.sh tells them with its status.
  final String languages;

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
    this.languages,
  });

  final AppKind kind;
  final String? installedVersion;
  final String? location;
  final bool adminInstall;
  final String? installedArch;
  final bool running;

  /// v1.7.3: running, and it can be updated without stopping its games.
  final bool live;
  final bool desktopShortcut;
  final int setupBytes;
  final int expectedFiles;

  /// v3.6.0: the languages ticked at the start, when the look at the PC found them.
  final Set<String>? languages;

  /// False when this Setup does not carry the program (it is then hidden).
  final bool available;

  /// Folder a new installation goes to, when it is known before (Linux).
  final String? target;

  bool get installed => installedVersion != null;
  String get exeName => 'SteamIdleAutomation.exe';
}

/// -1 / 0 / 1 like compareTo, for "1.2.2" style versions.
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
  const InstallEvent(this.phase, {this.progress, this.file, this.files = 0, this.logPath, this.exitCode, this.reason});

  final Phase phase;

  /// 0..1 while copying when the number of files is known, else null.
  final double? progress;
  final String? file;
  final int files;
  final String? logPath;
  final int? exitCode;

  /// v2.7.1: failed before anything was changed, in the words of the program's Setup.
  final String? reason;
}

abstract class SetupBackend {
  SetupInfo get info;

  /// v3.6.3: what the window speaks; the welcome page switches it.
  late final ValueNotifier<String> windowLanguage = ValueNotifier(info.language);

  /// Looks at the PC: installed versions, folders, running programs.
  Future<List<AppState>> detect();

  /// v1.7.3: update a running program without stopping its games, where it can do that.
  bool keepGames = true;

  /// v3.6.0: the languages to install.
  late Set<String> languages = parseLanguages(info.languages);

  /// Installs or updates one program (runs its own Setup silently).
  Stream<InstallEvent> install(AppState app, {required bool desktopIcon});

  /// Called once before the programs are installed one after the other.
  /// The Windows side starts ONE elevated helper for every all-users program,
  /// so Windows asks for admin rights only once (v1.2.6; before, each program
  /// Setup raised its own UAC prompt).
  Future<void> beginInstall(List<AppState> apps, Map<AppKind, bool> desktopIcons) async {}

  Future<void> launch(AppState app);

  /// Ends the Setup window. 0 = finished, 3 = the installation failed, 10 = cancelled.
  Future<void> quit(int code);

  Future<void> minimize() async {}
  Future<void> startDrag() async {}

  /// Set by the window: what to do when the system asks it to close (Alt+F4).
  Future<void> Function()? onCloseRequest;
}

/// Pretend PC for previews (web build) and widget tests.
class DemoBackend extends SetupBackend {
  DemoBackend({SetupInfo? info, this.speed = 1.0, this.fails})
    : info = info ?? const SetupInfo(version: '1.2.3', arch: 'arm64', osName: 'Windows 11 Pro', language: 'de');

  @override
  final SetupInfo info;
  final double speed;

  /// The installation stops with this reason ('' = without one).
  final String? fails;

  static const _files = [
    'SteamIdleAutomation.exe',
    '_internal\\python312.dll',
    '_internal\\base_library.zip',
    '_internal\\PySide6\\Qt6Core.dll',
    '_internal\\PySide6\\Qt6Widgets.dll',
    '_internal\\steam_idle\\i18n.pyc',
    '_internal\\cryptography\\hazmat\\bindings\\_rust.pyd',
    '_internal\\PySide6\\plugins\\platforms\\qwindows.dll',
    'steam_worker_x64.exe',
    'installed.flag',
  ];
  @override
  Future<List<AppState>> detect() async {
    await Future<void>.delayed(Duration(milliseconds: (900 / speed).round()));
    return [
      AppState(
        kind: AppKind.python,
        installedVersion: '1.2.2',
        location: r'C:\Users\Name\AppData\Local\Programs\Steam Idle Automation',
        installedArch: 'x64',
        running: true,
        live: true,
        desktopShortcut: true,
        setupBytes: 23 * 1024 * 1024,
        expectedFiles: 60,
        languages: parseLanguages('de'),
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
    if (fails != null) {
      yield InstallEvent(Phase.failed, logPath: r'C:\Temp\setup.log', exitCode: 8, reason: fails!.isEmpty ? null : fails);
      return;
    }
    final names = _files;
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
