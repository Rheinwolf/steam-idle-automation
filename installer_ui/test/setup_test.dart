import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:sia_setup/app.dart';
import 'package:sia_setup/backend.dart';
import 'package:sia_setup/backend_io.dart';
import 'package:sia_setup/strings.dart';

void main() {
  group('reading the PC', () {
    test('registry value from reg query output', () {
      const out =
          '\r\nHKEY_CURRENT_USER\\Software\\...\\{3B6F}_is1\r\n'
          '    DisplayVersion    REG_SZ    3.6.5\r\n'
          '    InstallLocation    REG_SZ    C:\\Users\\A B\\AppData\\Local\\Programs\\X\\\r\n';
      expect(parseRegValue(out, 'DisplayVersion'), '3.6.5');
      expect(parseRegValue(out, 'InstallLocation'), 'C:\\Users\\A B\\AppData\\Local\\Programs\\X\\');
      expect(parseRegValue(out, 'Missing'), isNull);
    });

    test('copied file from an Inno log line', () {
      expect(
        parseDestFile('2026-12-20 22:01:02.123   Dest filename: C:\\P\\App\\data\\app.so'),
        'C:\\P\\App\\data\\app.so',
      );
      expect(parseDestFile('Installation process succeeded.'), isNull);
      // real Inno lines end with CR LF (v3.6.8 showed no files because of the CR)
      expect(parseDestFile('2026-12-20 23:44:00.382   Dest filename: C:\\P\\a.exe\r'), 'C:\\P\\a.exe');
      expect(logEntryKind('2026-12-20 23:44:00.382   -- File entry --\r'), 'file');
      expect(logEntryKind('2026-12-20 23:44:00.393   -- Icon entry --'), 'icon');
      expect(logEntryKind('Installing the file.'), isNull);
      expect(shortPath('C:\\P\\App\\data\\app.so'), 'data\\app.so');
      expect(shortPath('app.exe'), 'app.exe');
    });

    test('versions compare numerically', () {
      expect(compareVersions('3.6.5', '3.6.7'), -1);
      expect(compareVersions('3.6.7', '3.6.7'), 0);
      expect(compareVersions('3.10.0', '3.9.9'), 1);
    });

    test('the AppId is the one of the program\'s Setup', () {
      expect(pythonAppId, '{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}');
    });

    test('the bridge of an AI app is not a running program (v3.9.3)', () {
      expect(WindowsBackend.onlyBridges('> "C:\\P\\SteamIdleAutomation.exe" --mcp\r\n'), isTrue);
      expect(WindowsBackend.onlyBridges('> "C:\\P\\SteamIdleAutomation.exe" --mcp\n> "C:\\P\\SteamIdleAutomation.exe"'), isFalse);
      expect(WindowsBackend.onlyBridges(''), isFalse);
    });

    test('silent command line keeps the install mode and the shortcut choice', () {
      final b = WindowsBackend(const SetupInfo(version: '1.0.0', arch: 'x64', osName: 'W', german: false));
      final user = b.subParams(AppState(kind: AppKind.python), desktopIcon: true);
      expect(user, containsAll(['/VERYSILENT', '/CURRENTUSER', '/MERGETASKS=desktopicon']));
      final admin = b.subParams(
        AppState(kind: AppKind.python, installedVersion: '1', adminInstall: true),
        desktopIcon: false,
      );
      expect(admin, containsAll(['/ALLUSERS', '/MERGETASKS=!desktopicon']));
    });
  });

  test('v4.1.6: running programs and the switch for the old way', () {
    final list = WindowsBackend.parseTasklist(
      '"System","4","Services","0","144 K"\r\n'
      '"SteamIdleAutomation.exe","812","Console","1","90,000 K"\r\n'
      '"SteamIdleAutomation.exe","815","Console","1","9,000 K"\r\n',
    );
    expect(list['steamidleautomation.exe'], [812, 815]);
    final b = WindowsBackend(const SetupInfo(version: '1.0.0', arch: 'x64', osName: 'W', german: false));
    final app = AppState(kind: AppKind.python, installedVersion: '1', running: true, live: true);
    expect(b.subParams(app, desktopIcon: false), isNot(contains('/SIACLOSE')));
    b.keepGames = false;
    expect(b.subParams(app, desktopIcon: false), contains('/SIACLOSE'));
  });

  group('v3.6.9', () {
    test('Inno logs in UTF-8 or UTF-16 are both read', () {
      final line = 'x   Dest filename: C:\\P\\a.dll\r\n';
      final u8 = [0xEF, 0xBB, 0xBF, ...line.codeUnits];
      final u16 = [0xFF, 0xFE, for (final c in line.codeUnits) ...[c & 0xFF, c >> 8]];
      expect(looksUtf16(u8), isFalse);
      expect(looksUtf16(u16), isTrue);
      expect(parseDestFile(decodeLog(u8, utf16: false).trim()), 'C:\\P\\a.dll');
      expect(parseDestFile(decodeLog(u16, utf16: true).trim()), 'C:\\P\\a.dll');
    });

    test('desktop shortcut: kept, removed, created or none', () {
      final s = S(true);
      final there = AppState(kind: AppKind.python, installedVersion: '1.0.0', desktopShortcut: true);
      final missing = AppState(kind: AppKind.python, installedVersion: '1.0.0');
      expect(desktopHint(there, true, s).$1, 'vorhanden – bleibt erhalten');
      expect(desktopHint(there, false, s).$1, 'vorhanden – wird entfernt');
      expect(desktopHint(missing, true, s).$1, 'wird angelegt');
      expect(desktopHint(missing, false, s).$1, 'keine');
    });

    test('all-users programs run in ONE elevated helper (one admin prompt)', () {
      final b = WindowsBackend(const SetupInfo(version: '1.0.0', arch: 'x64', osName: 'W', german: false));
      final script = b.elevatedScript([
        ('C:\\t\\python-setup.exe', ['/VERYSILENT', '/LOG=C:\\t\\p.log'], 'C:\\t\\p.code'),
        ("C:\\t\\it's\\python-setup.exe", ['/VERYSILENT'], 'C:\\t\\f.code'),
      ]);
      expect('Start-Process'.allMatches(script).length, 2);
      expect(script, contains('/LOG="C:\\t\\p.log"'));
      expect(script, contains("'C:\\t\\it''s\\python-setup.exe'"));
      expect(script, isNot(contains('RunAs')));  // the helper itself is already elevated
    });
  });

  testWidgets('language can be switched on the welcome page', (tester) async {
    tester.view.physicalSize = const Size(1040, 680);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(SetupApp(backend: DemoBackend(speed: 50)));
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('Bereit, wenn du es bist.'), findsOneWidget);
    await tester.tap(find.text('English'));
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Ready when you are.'), findsOneWidget);
    await tester.tap(find.text('Let\'s go'));
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('Your program'), findsOneWidget);
    expect(find.text('Shortcut on the desktop'), findsOneWidget);
    await tester.pumpWidget(const SizedBox());
  });

  testWidgets('walks through all pages with a pretend PC', (tester) async {
    tester.view.physicalSize = const Size(1040, 680);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final backend = DemoBackend(speed: 50);
    await tester.pumpWidget(SetupApp(backend: backend));
    await tester.pump(const Duration(seconds: 1));
    expect(find.text('Bereit, wenn du es bist.'), findsOneWidget);
    await tester.tap(find.text('Los geht\'s'));
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('Dein Programm'), findsOneWidget);
    expect(find.text('Update 3.6.5 → 3.6.6'), findsOneWidget);
    await tester.tap(find.text('Weiter'));
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('Das ist der Plan'), findsOneWidget);
    // v4.1.6: the running program is updated without stopping its games, unless switched off
    expect(find.text('Läuft – Spiele laufen weiter'), findsWidgets);
    await tester.tap(find.byKey(const ValueKey('keep-games')));
    await tester.pump(const Duration(seconds: 1));
    expect(backend.keepGames, isFalse);
    expect(find.text('Läuft – wird kurz beendet'), findsWidgets);
    await tester.tap(find.byKey(const ValueKey('keep-games')));
    await tester.pump(const Duration(seconds: 1));
    await tester.tap(find.text('Jetzt aktualisieren'));
    for (var i = 0; i < 40; i++) {
      await tester.pump(const Duration(milliseconds: 200));
    }
    expect(find.text('Alles erledigt!'), findsOneWidget);
    expect(find.text('Läuft wieder'), findsOneWidget);
    expect(find.text('Starten'), findsNothing);
    expect(find.text('Viel Spaß beim Idlen. Das Programm läuft schon wieder.'), findsOneWidget);
    // let the endless animations stop with the widget tree
    await tester.pumpWidget(const SizedBox());
  });

  testWidgets('without handing over, the last page offers to start the program', (tester) async {
    tester.view.physicalSize = const Size(1040, 680);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final backend = DemoBackend(speed: 50)..keepGames = false;
    await tester.pumpWidget(SetupApp(backend: backend, startPage: 4));
    for (var i = 0; i < 60; i++) {
      await tester.pump(const Duration(milliseconds: 200));
    }
    expect(find.text('Alles erledigt!'), findsOneWidget);
    expect(find.text('Starten'), findsOneWidget);
    await tester.pumpWidget(const SizedBox());
  });
}
