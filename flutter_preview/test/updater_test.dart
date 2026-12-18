import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/updater.dart';
import 'package:steam_idle_preview/main.dart' show kAppVersion;

import 'dart:io';

const _body = '''Both editions in one release.

## 🐍 Python/Tkinter

- Python change

## 🎯 Flutter/Dart

### Added
- **Flutter** change one
- Flutter change two
''';

final _release = <String, dynamic>{
  'tag_name': 'v2.9.1',
  'html_url': 'https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.9.1',
  'body': _body,
  'assets': [
    {'name': 'SteamIdleAutomation-v2.9.1-Python-Tkinter-Setup.exe', 'browser_download_url': 'https://x/py-setup'},
    {'name': 'SteamIdleAutomation-v2.9.1-Flutter-Dart-Portable.zip', 'browser_download_url': 'https://x/fd-port'},
    {'name': 'SteamIdleAutomation-v2.9.1-Flutter-Dart-Setup.exe', 'browser_download_url': 'https://x/fd-setup'},
  ],
};

void main() {
  test('version compare', () {
    expect(AppUpdater.parseVersion('v2.10.3'), [2, 10, 3]);
    expect(AppUpdater.parseVersion('2.8'), [2, 8, 0]);
    expect(AppUpdater.isNewer('v2.10.0', '2.9.9'), isTrue);
    expect(AppUpdater.isNewer('v2.8.0', '2.8.0'), isFalse);
    expect(AppUpdater.isNewer('v2.7.9', '2.8.0'), isFalse);
  });

  test('only the Flutter/Dart notes and files are used', () {
    final info = AppUpdater.parseRelease(_release);
    expect(info.version, '2.9.1');
    expect(info.notes, contains('Flutter change two'));
    expect(info.notes, isNot(contains('Python change')));
    expect(info.assetFor('Setup'), ('SteamIdleAutomation-v2.9.1-Flutter-Dart-Setup.exe', 'https://x/fd-setup'));
    expect(info.assetFor('Portable')!.$2, 'https://x/fd-port');
    expect(AppUpdater.plainText(info.notes), 'Added\n• Flutter change one\n• Flutter change two');
  });

  test('notes without edition sections fall back to the whole text', () {
    expect(AppUpdater.editionNotes('just text'), 'just text');
  });

  test('installed copy = Inno uninstaller next to the exe', () {
    final dir = Directory.systemTemp.createTempSync('upd');
    expect(AppUpdater.isInstalledCopy(dir.path), isFalse);
    File('${dir.path}${Platform.pathSeparator}unins000.exe').writeAsStringSync('');
    expect(AppUpdater.isInstalledCopy(dir.path), isTrue);
    dir.deleteSync(recursive: true);
  });

  test('pubspec version matches kAppVersion (window title on Windows)', () {
    final pubspec = File('pubspec.yaml').readAsStringSync();
    final m = RegExp(r'^version:\s*([0-9.]+)', multiLine: true).firstMatch(pubspec);
    expect(m?.group(1), kAppVersion);
  });
}
