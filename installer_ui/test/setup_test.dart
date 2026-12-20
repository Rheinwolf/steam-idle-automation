import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:sia_setup/app.dart';
import 'package:sia_setup/backend.dart';
import 'package:sia_setup/backend_io.dart';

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
      expect(shortPath('C:\\P\\App\\data\\app.so'), 'data\\app.so');
      expect(shortPath('app.exe'), 'app.exe');
    });

    test('versions compare numerically', () {
      expect(compareVersions('3.6.5', '3.6.7'), -1);
      expect(compareVersions('3.6.7', '3.6.7'), 0);
      expect(compareVersions('3.10.0', '3.9.9'), 1);
    });

    test('the AppIds are the ones of the program Setups', () {
      expect(pythonAppId, '{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}');
      expect(flutterAppId, '{7E84A2F3-4C19-4C87-A923-9E2E5F3D7A01}');
    });

    test('silent command line keeps the install mode and the shortcut choice', () {
      final b = WindowsBackend(const SetupInfo(version: '1.0.0', arch: 'x64', osName: 'W', german: false));
      final user = b.subParams(AppState(kind: AppKind.python), desktopIcon: true);
      expect(user, containsAll(['/VERYSILENT', '/CURRENTUSER', '/MERGETASKS=desktopicon']));
      final admin = b.subParams(
        AppState(kind: AppKind.flutter, installedVersion: '1', adminInstall: true),
        desktopIcon: false,
      );
      expect(admin, containsAll(['/ALLUSERS', '/MERGETASKS=!desktopicon']));
    });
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
    expect(find.text('Welche Programme?'), findsOneWidget);
    expect(find.text('Update 3.6.5 → 3.6.6'), findsNWidgets(2));
    await tester.tap(find.text('Weiter'));
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('Das ist der Plan'), findsOneWidget);
    await tester.tap(find.text('Jetzt aktualisieren'));
    for (var i = 0; i < 40; i++) {
      await tester.pump(const Duration(milliseconds: 200));
    }
    expect(find.text('Alles erledigt!'), findsOneWidget);
    // let the endless animations stop with the widget tree
    await tester.pumpWidget(const SizedBox());
  });
}
