// The real Linux side of the Setup window (v1.6.0).
//
// `…-Linux-Setup.run` unpacks this window next to setup.sh and the program
// package for this PC's processor. All real work stays in setup.sh
// (packaging/linux_setup.py), so the window and the text menu do the same:
//   setup.sh --status                      one line for the program (see parseStatusLine)
//   setup.sh --engine python --desktop --languages en,de
//                                          installs it, prints "@phase …"
//                                          lines and every copied file

import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'backend.dart';

/// "Ubuntu 24.04.3 LTS" from /etc/os-release, else "Linux".
String linuxName([String? osRelease]) {
  try {
    final text = osRelease ?? File('/etc/os-release').readAsStringSync();
    final m = RegExp(r'^PRETTY_NAME=(.*)$', multiLine: true).firstMatch(text);
    final name = m?.group(1)?.replaceAll(RegExp('^["\']|["\']\$'), '').trim() ?? '';
    return name.isEmpty ? 'Linux' : name;
  } catch (_) {
    return 'Linux';
  }
}

/// `kind|version|folder|running|desktop|bytes|files|live|languages` from `setup.sh --status`.
/// The version is empty when the program is not installed, `?` when unknown.
AppState? parseStatusLine(String line) {
  final p = line.trim().split('|');
  if (p.length != 9) return null;
  final kind = AppKind.values.where((k) => k.name == p[0]).firstOrNull;
  if (kind == null) return null;
  final installed = p[1].isNotEmpty;
  return AppState(
    kind: kind,
    installedVersion: installed ? p[1] : null,
    location: installed ? p[2] : null,
    target: p[2],
    running: p[3] == '1',
    desktopShortcut: p[4] == '1',
    setupBytes: int.tryParse(p[5]) ?? 0,
    expectedFiles: int.tryParse(p[6]) ?? 0,
    live: p[7] == '1',
    languages: parseLanguages(p[8]),
  );
}

/// `cp -v` line → the file it just wrote, or null.
String? parseCopiedFile(String line) => RegExp(r"-> '(.+)'$").firstMatch(line.trimRight())?.group(1);

/// The last two parts of a path ("data/icudtl.dat"), for the live file list.
String shortLinuxPath(String path) {
  final parts = path.split('/').where((p) => p.isNotEmpty).toList();
  return parts.length <= 2 ? parts.join('/') : '${parts[parts.length - 2]}/${parts.last}';
}

class LinuxBackend extends SetupBackend {
  LinuxBackend(this.info);

  @override
  final SetupInfo info;

  String get _script => '${info.payload}/setup.sh';

  @override
  Future<List<AppState>> detect() async {
    final r = await Process.run('bash', [_script, '--status']);
    return const LineSplitter().convert(r.stdout.toString()).map(parseStatusLine).nonNulls.toList();
  }

  /// Log of one program's installation, in the user's own cache folder.
  File logFileOf(AppKind kind) {
    final env = Platform.environment;
    final xdg = env['XDG_CACHE_HOME'] ?? '';
    final cache = xdg.isNotEmpty ? xdg : '${env['HOME']}/.cache';
    return File('$cache/steam-idle-automation-setup/${kind.name}.log');
  }

  List<String> engineArgs(AppState app, {required bool desktopIcon}) => [
    _script,
    '--engine',
    app.kind.name,
    desktopIcon ? '--desktop' : '--no-desktop',
    if (!keepGames) '--close',
    '--languages',
    languages.join(','),
  ];

  @override
  Stream<InstallEvent> install(AppState app, {required bool desktopIcon}) {
    final ctl = StreamController<InstallEvent>();
    () async {
      final log = logFileOf(app.kind);
      IOSink? sink;
      var exit = -1;
      var files = 0;
      var phase = Phase.prepare;
      String? last;
      InstallEvent now() => InstallEvent(
        phase,
        progress: app.expectedFiles > 0 ? (files / app.expectedFiles).clamp(0.0, 1.0) : null,
        file: last == null ? null : shortLinuxPath(last!),
        files: files,
        logPath: log.path,
      );
      ctl.add(now());
      // thousands of files in a blink: show them in steps, not one by one
      final tick = Timer.periodic(const Duration(milliseconds: 80), (_) {
        if (last == null) return;
        ctl.add(now());
        last = null;
      });
      try {
        try {
          log.parent.createSync(recursive: true);
          sink = log.openWrite();
        } catch (_) {
          // no log is no reason not to install
        }
        void onLine(String line) {
          sink?.writeln(line);
          if (line.startsWith('@phase ')) {
            if (last != null) ctl.add(now());
            last = null;
            phase = Phase.values.where((p) => p.name == line.substring(7).trim()).firstOrNull ?? phase;
            ctl.add(now());
            return;
          }
          final f = parseCopiedFile(line);
          if (f != null && !FileSystemEntity.isDirectorySync(f)) {
            files++;
            last = f;
          }
        }

        final p = await Process.start('bash', engineArgs(app, desktopIcon: desktopIcon));
        const text = Utf8Decoder(allowMalformed: true);
        await Future.wait([
          p.stdout.transform(text).transform(const LineSplitter()).forEach(onLine),
          p.stderr.transform(text).transform(const LineSplitter()).forEach(onLine),
        ]);
        exit = await p.exitCode;
      } catch (e) {
        sink?.writeln('$e');
      }
      tick.cancel();
      try {
        await sink?.close();
      } catch (_) {}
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
    final dir = app.location ?? app.target;
    if (dir == null) return;
    final exe = '$dir/SteamIdleAutomation';
    if (!File(exe).existsSync()) return;
    // not from the Setup's own folder: that one is deleted when the window closes
    await Process.start(exe, const [], workingDirectory: Platform.environment['HOME'], mode: ProcessStartMode.detached);
  }

  @override
  Future<void> quit(int code) async {
    exit(code);
  }
}
