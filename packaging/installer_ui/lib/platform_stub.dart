// Web / preview: no PC to look at, so the demo backend is used.

import 'backend.dart';
import 'strings.dart';

Future<SetupBackend> createBackend(List<String> args) async {
  return DemoBackend(
    info: SetupInfo(version: '1.2.4', arch: 'arm64', osName: 'Windows 11 Pro', language: knownLanguage(Uri.base.queryParameters['lang'] ?? 'de')),
    fails: Uri.base.queryParameters['fails'], // ?page=4&fails=reason
  );
}

Future<void> initWindow() async {}

Future<void> reportReady(List<String> args) async {}
