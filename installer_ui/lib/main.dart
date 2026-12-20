// Steam Idle Automation – the animated Setup window (Windows).
//
// Started by the Setup shell (packaging/installer_windows.iss) with
//   --payload <folder> --version 3.6.7 --arch x64|arm64 [--lang de|en]
//   [--py-files N] [--fl-files N] [--selftest]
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
}
