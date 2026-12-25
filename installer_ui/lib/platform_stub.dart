// Web / preview: no PC to look at, so the demo backend is used.

import 'backend.dart';

Future<SetupBackend> createBackend(List<String> args) async {
  final de = Uri.base.queryParameters['lang'] != 'en';
  return DemoBackend(
    info: SetupInfo(version: '3.6.7', arch: 'arm64', osName: 'Windows 11 Pro', german: de),
    fails: Uri.base.queryParameters['fails'], // ?page=4&fails=reason
  );
}

Future<void> initWindow() async {}

Future<void> reportReady(List<String> args) async {}
