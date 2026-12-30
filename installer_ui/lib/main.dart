// Steam Idle Automation – the animated Setup window (Windows and Linux).
//
// Started by the Setup shell (packaging/installer_windows.iss) with
//   --payload <folder> --version 1.2.4 --arch x64|arm64 [--lang de]
//   [--py-files N] [--selftest]
// The language is the one of the system unless --lang names one of languages.dart.
// On Linux packaging/linux_setup.py's setup.sh starts it (v1.6.0) with
//   --payload <folder> --version 1.6.0 --arch x64|arm64 --ready <file> [--autopilot]
// `--demo` shows a pretend PC (also what the web preview does).

import 'package:material_ui/material_ui.dart';

import 'app.dart';
import 'platform_stub.dart' if (dart.library.io) 'platform_io.dart';

Future<void> main(List<String> args) async {
  WidgetsFlutterBinding.ensureInitialized();
  final backend = await createBackend(args);
  await initWindow();
  // previews only (web build): ?page=0..4
  final start = int.tryParse(Uri.base.queryParameters['page'] ?? '') ?? 0;
  runApp(SetupApp(backend: backend, startPage: start));
  await reportReady(args);
}
