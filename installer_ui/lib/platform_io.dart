// Desktop: the real Windows backend (or the demo with --demo / off Windows).

import 'dart:convert';
import 'dart:io';

import 'package:material_ui/material_ui.dart';
import 'package:window_manager/window_manager.dart';

import 'backend.dart';
import 'backend_io.dart';

/// `--name value` or `--name=value` from the command line.
String? argValue(List<String> args, String name) {
  for (var i = 0; i < args.length; i++) {
    final a = args[i];
    if (a == '--$name' && i + 1 < args.length) return args[i + 1];
    if (a.startsWith('--$name=')) return a.substring(name.length + 3);
  }
  return null;
}

/// "Windows 11 Pro" style name (Windows 11 still calls itself 10 in places).
String windowsName() {
  final v = Platform.operatingSystemVersion; // "Windows 10 Pro" 10.0 (Build 22631)
  final build = int.tryParse(RegExp(r'Build (\d+)').firstMatch(v)?.group(1) ?? '') ?? 0;
  var name = RegExp(r'"([^"]+)"').firstMatch(v)?.group(1) ?? 'Windows';
  if (build >= 22000) name = name.replaceFirst('Windows 10', 'Windows 11');
  return name;
}

class _WindowedBackend extends WindowsBackend {
  _WindowedBackend(super.info, {super.pyFiles, super.flFiles});

  @override
  Future<void> minimize() => windowManager.minimize();

  @override
  Future<void> startDrag() => windowManager.startDragging();
}

Future<SetupBackend> createBackend(List<String> args) async {
  final lang = argValue(args, 'lang') ?? (Platform.localeName.toLowerCase().startsWith('de') ? 'de' : 'en');
  final info = SetupInfo(
    version: argValue(args, 'version') ?? '0.0.0',
    arch: argValue(args, 'arch') == 'arm64' ? 'arm64' : 'x64',
    osName: Platform.isWindows ? windowsName() : Platform.operatingSystem,
    german: lang == 'de',
    payload: argValue(args, 'payload') ?? '',
    selfTest: args.contains('--selftest'),
  );
  if (args.contains('--demo') || !Platform.isWindows) return DemoBackend(info: info);
  final py = int.tryParse(argValue(args, 'py-files') ?? '') ?? 0;
  final fl = int.tryParse(argValue(args, 'fl-files') ?? '') ?? 0;
  final backend = _WindowedBackend(info, pyFiles: py, flFiles: fl);
  if (info.selfTest) {
    // CI check of the Setup shell: the window could be unpacked and started,
    // and it can read the PC. Writes what it found and ends with code 0.
    final found = await backend.detect();
    File('${info.payload}\\selftest.json').writeAsStringSync(
      jsonEncode({
        'version': info.version,
        'arch': info.arch,
        'os': info.osName,
        'apps': [
          for (final a in found)
            {
              'kind': a.kind.name,
              'available': a.available,
              'installed': a.installedVersion,
              'location': a.location,
              'setupBytes': a.setupBytes,
            },
        ],
      }),
    );
    exit(0);
  }
  return backend;
}

Future<void> initWindow() async {
  if (!Platform.isWindows) return;
  WidgetsFlutterBinding.ensureInitialized();
  await windowManager.ensureInitialized();
  const options = WindowOptions(
    size: Size(1040, 680),
    minimumSize: Size(960, 640),
    center: true,
    title: 'Steam Idle Automation Setup',
    titleBarStyle: TitleBarStyle.hidden,
    backgroundColor: Color(0xFF0B111B),
  );
  await windowManager.waitUntilReadyToShow(options, () async {
    await windowManager.show();
    await windowManager.focus();
  });
}
