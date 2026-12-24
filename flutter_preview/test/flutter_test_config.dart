import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'package:steam_idle_preview/core/master_key.dart';

/// v3.7.9: the master key of the sia1: secrets never touches the real user folders
/// during tests. Every test file gets a temp folder with a plain key file (so tests
/// that swap the Windows DPAPI for a fake one still open it).
Future<void> testExecutable(FutureOr<void> Function() testMain) async {
  final dir = Directory.systemTemp.createTempSync('sia_key_');
  final r = Random.secure();
  final key = List.generate(MasterKey.keyBytes, (_) => r.nextInt(256));
  File('${dir.path}${Platform.pathSeparator}${MasterKey.fileName}').writeAsStringSync(jsonEncode({
    'format': MasterKey.format,
    'version': 1,
    'vault': 'file',
    'kid': MasterKey.kidOf(key),
    'key': base64.encode(key),
  }));
  MasterKey.setKeyDir(dir.path);
  await testMain();
}
