import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/updater.dart';
import 'package:steam_idle_preview/main.dart' show kAppVersion;

import 'dart:io';
import 'package:steam_idle_preview/core/cache_store.dart';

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
    expect(info.assetFor('Setup', arm64: false), ('SteamIdleAutomation-v2.9.1-Flutter-Dart-Setup.exe', 'https://x/fd-setup'));
    expect(info.assetFor('Portable', arm64: false)!.$2, 'https://x/fd-port');
    expect(AppUpdater.plainText(info.notes), 'Added\n• Flutter change one\n• Flutter change two');
  });

  test('the Windows ARM64 build picks ARM64 files only', () {
    final info = AppUpdater.parseRelease({
      ..._release,
      'assets': [
        {'name': 'SteamIdleAutomation-v2.9.1-Flutter-Dart-windows-arm64-Setup.exe', 'browser_download_url': 'https://x/arm-setup'},
        ...(_release['assets'] as List),
      ],
    });
    expect(info.assetFor('Setup', arm64: true)!.$2, 'https://x/arm-setup');
    expect(info.assetFor('Setup', arm64: false)!.$2, 'https://x/fd-setup');
    expect(info.assetFor('Portable', arm64: true), isNull);
  });

  test('one Windows Setup for both programs and both architectures (v3.6.7)', () {
    final info = AppUpdater.parseRelease({
      'tag_name': 'v3.6.7',
      'html_url': '',
      'body': '',
      'assets': [
        {'name': 'SteamIdleAutomation-v3.6.7-Windows-Setup.exe', 'browser_download_url': 'https://x/win'},
        {'name': 'SteamIdleAutomation-v3.6.7-All-Files.zip', 'browser_download_url': 'https://x/all'},
        {'name': 'SteamIdleAutomation-v3.6.7-Flutter-Dart-windows-x64-Update.zip', 'browser_download_url': 'https://x/upd'},
      ],
    });
    for (final arm in [false, true]) {
      expect(info.assetFor('Setup', arm64: arm), ('SteamIdleAutomation-v3.6.7-Windows-Setup.exe', 'https://x/win'));
    }
    expect(info.assetFor('Portable', arm64: false), isNull);
  });

  test('the update window shows the shared changes, then the own ones (v3.9.3)', () {
    final notes = AppUpdater.parseRelease({
      'tag_name': 'v3.9.3',
      'body': "## ✨ What's new in both programs\n\n### Fixed\n- Shared change\n\n## 🐍 Python/Tkinter\n\n- Python change\n\n"
          '## 🎯 Flutter/Dart\n\n**Single files**: in the ZIP\n\n- Own change\n',
    }).notes;
    expect(notes.indexOf('Shared change'), lessThan(notes.indexOf('Own change')));
    expect(notes, contains('Shared change'));
    expect(notes, isNot(contains('Python change')));
    expect(notes, isNot(contains('Single files')));
    expect(AppUpdater.releaseNotes(_body), AppUpdater.editionNotes(_body));
    expect(AppUpdater.releaseNotes('just text'), 'just text');
  });

  test('notes without edition sections fall back to the whole text', () {
    expect(AppUpdater.editionNotes('just text'), 'just text');
  });

  test('installed copy = Inno uninstaller next to the exe', () {
    final dir = Directory.systemTemp.createTempSync('upd');
    expect(AppUpdater.isInstalledCopy(dir.path), isFalse);
    File('${dir.path}${Platform.pathSeparator}unins000.exe').writeAsStringSync('');
    expect(AppUpdater.isInstalledCopy(dir.path), isTrue);
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    dir.deleteSync(recursive: true);
  });


  test('only GitHub HTTPS downloads with safe names are allowed', () async {
    expect(AppUpdater.isTrustedUrl('https://github.com/Rheinwolf/x/releases/download/v1/a.exe'), isTrue);
    expect(AppUpdater.isTrustedUrl('https://objects.githubusercontent.com/a'), isTrue);
    for (final u in ['http://github.com/a.exe', 'https://evil.example/a.exe', 'https://github.com.evil.example/a', 'file:///C:/a.exe']) {
      expect(AppUpdater.isTrustedUrl(u), isFalse, reason: u);
      await expectLater(AppUpdater.download(u, 'a.exe'), throwsA(isA<UpdateVerifyError>()), reason: u);
    }
    expect(AppUpdater.safeFileName('dir/SIA-v1.2.3-Setup.exe'), 'SIA-v1.2.3-Setup.exe');
    expect(AppUpdater.safeFileName(r'..\..\Startup\x.exe'), 'x.exe');
    for (final n in ['..', 'dir/..', '', '.hidden', 'a..exe', 'x y.exe']) {
      expect(() => AppUpdater.safeFileName(n), throwsA(isA<UpdateVerifyError>()), reason: n);
    }
  });

  test('SHA-256 checksums from GitHub are read per file', () {
    final h = 'ab' * 32;
    final data = Map<String, dynamic>.from(_release);
    data['assets'] = [
      {'name': 'SIA-Flutter-Dart-Setup.exe', 'browser_download_url': 'https://x/a', 'digest': 'sha256:$h'},
      {'name': 'SIA-Flutter-Dart-Portable.zip', 'browser_download_url': 'https://x/b', 'digest': 'md5:abc'},
    ];
    final info = AppUpdater.parseRelease(data);
    expect(info.digests, {'SIA-Flutter-Dart-Setup.exe': h});
  });

  test('pubspec version matches kAppVersion (window title on Windows)', () {
    final pubspec = File('pubspec.yaml').readAsStringSync();
    final m = RegExp(r'^version:\s*([0-9.]+)', multiLine: true).firstMatch(pubspec);
    expect(m?.group(1), kAppVersion);
  });
}
