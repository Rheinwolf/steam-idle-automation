import 'dart:io' show pid;

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:sia_setup/app.dart';
import 'package:sia_setup/backend.dart';
import 'package:sia_setup/backend_io.dart';
import 'package:sia_setup/languages.dart';
import 'package:sia_setup/strings.dart';
import 'package:sia_setup/texts.dart';
import 'package:sia_setup/ui/widgets.dart';

/// Remembers the code the window ends with.
class _QuitBackend extends DemoBackend {
  _QuitBackend({super.fails}) : super(speed: 50);
  final codes = <int>[];
  @override
  Future<void> quit(int code) async => codes.add(code);
}

/// v4.1.9: a PC without the program.
class _NewPcBackend extends DemoBackend {
  _NewPcBackend({super.info}) : super(speed: 50);
  @override
  Future<List<AppState>> detect() async => [AppState(kind: AppKind.python, setupBytes: 1, expectedFiles: 60)];
}

void main() {
  group('reading the PC', () {
    test('registry value from reg query output', () {
      const out =
          '\r\nHKEY_CURRENT_USER\\Software\\...\\{3B6F}_is1\r\n'
          '    DisplayVersion    REG_SZ    1.2.2\r\n'
          '    InstallLocation    REG_SZ    C:\\Users\\A B\\AppData\\Local\\Programs\\X\\\r\n';
      expect(parseRegValue(out, 'DisplayVersion'), '1.2.2');
      expect(parseRegValue(out, 'InstallLocation'), 'C:\\Users\\A B\\AppData\\Local\\Programs\\X\\');
      expect(parseRegValue(out, 'Missing'), isNull);
    });

    test('copied file from an Inno log line', () {
      expect(
        parseDestFile('2026-12-20 22:01:02.123   Dest filename: C:\\P\\App\\data\\app.so'),
        'C:\\P\\App\\data\\app.so',
      );
      expect(parseDestFile('Installation process succeeded.'), isNull);
      // real Inno lines end with CR LF (v1.2.5 showed no files because of the CR)
      expect(parseDestFile('2026-12-20 23:44:00.382   Dest filename: C:\\P\\a.exe\r'), 'C:\\P\\a.exe');
      expect(logEntryKind('2026-12-20 23:44:00.382   -- File entry --\r'), 'file');
      expect(logEntryKind('2026-12-20 23:44:00.393   -- Icon entry --'), 'icon');
      expect(logEntryKind('Installing the file.'), isNull);
      expect(shortPath('C:\\P\\App\\data\\app.so'), 'data\\app.so');
      expect(shortPath('app.exe'), 'app.exe');
    });

    test('versions compare numerically', () {
      expect(compareVersions('1.2.2', '1.2.4'), -1);
      expect(compareVersions('1.2.4', '1.2.4'), 0);
      expect(compareVersions('3.10.0', '1.5.6'), 1);
    });

    test('the AppId is the one of the program\'s Setup', () {
      expect(pythonAppId, '{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}');
    });

    test('the bridge of an AI app is not a running program (v1.5.0)', () {
      expect(WindowsBackend.onlyBridges('> "C:\\P\\SteamIdleAutomation.exe" --mcp\r\n'), isTrue);
      expect(WindowsBackend.onlyBridges('> "C:\\P\\SteamIdleAutomation.exe" --mcp\n> "C:\\P\\SteamIdleAutomation.exe"'), isFalse);
      expect(WindowsBackend.onlyBridges(''), isFalse);
    });

    test('silent command line keeps the install mode and the shortcut choice', () {
      final b = WindowsBackend(const SetupInfo(version: '0.3.8', arch: 'x64', osName: 'W'));
      final user = b.subParams(AppState(kind: AppKind.python), desktopIcon: true);
      expect(user, containsAll(['/VERYSILENT', '/CURRENTUSER', '/MERGETASKS=desktopicon']));
      final admin = b.subParams(
        AppState(kind: AppKind.python, installedVersion: '1', adminInstall: true),
        desktopIcon: false,
      );
      expect(admin, containsAll(['/ALLUSERS', '/MERGETASKS=!desktopicon']));
    });
  });

  test('v1.7.3: running programs and the switch for the old way', () {
    final list = WindowsBackend.parseTasklist(
      '"System","4","Services","0","144 K"\r\n'
      '"SteamIdleAutomation.exe","812","Console","1","90,000 K"\r\n'
      '"SteamIdleAutomation.exe","815","Console","1","9,000 K"\r\n',
    );
    expect(list['steamidleautomation.exe'], [812, 815]);
    final b = WindowsBackend(const SetupInfo(version: '0.3.8', arch: 'x64', osName: 'W'));
    final app = AppState(kind: AppKind.python, installedVersion: '1', running: true, live: true);
    expect(b.subParams(app, desktopIcon: false), isNot(contains('/SIACLOSE')));
    b.keepGames = false;
    expect(b.subParams(app, desktopIcon: false), contains('/SIACLOSE'));
  });

  test('v3.6.0: the chosen languages reach the program Setup', () {
    expect(parseLanguages(' DE,xx,pt-br'), {'en', 'de', 'pt-BR'});
    expect(parseLanguages(''), {'en'});
    final b = WindowsBackend(
      const SetupInfo(version: '0.3.8', arch: 'x64', osName: 'W', languages: 'de,'),
    );
    expect(b.subParams(AppState(kind: AppKind.python), desktopIcon: false), contains('/SIALANGS=en,de'));
  });

  group('v1.2.6', () {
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
      final s = S('de');
      final there = AppState(kind: AppKind.python, installedVersion: '0.3.8', desktopShortcut: true);
      final missing = AppState(kind: AppKind.python, installedVersion: '0.3.8');
      expect(desktopHint(there, true, s).$1, 'vorhanden – bleibt erhalten');
      expect(desktopHint(there, false, s).$1, 'vorhanden – wird entfernt');
      expect(desktopHint(missing, true, s).$1, 'wird angelegt');
      expect(desktopHint(missing, false, s).$1, 'keine');
    });

    test('all-users programs run in ONE elevated helper (one admin prompt)', () {
      final b = WindowsBackend(const SetupInfo(version: '0.3.8', arch: 'x64', osName: 'W'));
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
    await tester.tap(find.byKey(const ValueKey('lang-button')));
    await tester.pump(); // the menu starts to open
    await tester.pump(const Duration(seconds: 1));
    await tester.ensureVisible(find.byKey(const ValueKey('lang-en'))); // the list starts at the own language
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('lang-en')));
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Ready when you are.'), findsOneWidget);
    await tester.tap(find.text('Let\'s go'));
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('Your program'), findsOneWidget);
    expect(find.text('Shortcut on the desktop'), findsOneWidget);
    await tester.pumpWidget(const SizedBox());
  });

  group('v3.6.3: every language of the program', () {
    test('has all texts, with the same placeholders', () {
      final slots = RegExp(r'\{\w+\}');
      Set<String?> of(String text) => {for (final m in slots.allMatches(text)) m[0]};
      expect(setupTexts.keys, [for (final (code, _, _) in setupLanguages) code]);
      for (final MapEntry(key: code, value: texts) in setupTexts.entries) {
        expect(texts.keys.toSet(), setupTexts['en']!.keys.toSet(), reason: code);
        for (final MapEntry(:key, :value) in texts.entries) {
          expect(of(value), of(setupTexts['en']![key]!), reason: '$code $key');
        }
      }
    });

    test('is found by the name the system uses', () {
      const names = {
        'de_AT.UTF-8': 'de', 'pt_BR': 'pt-BR', 'zh-Hant-HK': 'zh-TW', 'zh_CN.UTF-8': 'zh-CN', 'ur-PK': 'ur', 'bn_BD': 'bn',
        'id_ID': 'id', 'zh-TW': 'zh-TW', 'C': 'en', '': 'en', 'xx_YY': 'en',
      };
      names.forEach((name, code) => expect(knownLanguage(name), code, reason: name));
    });

    test('capitals and the room between letters follow the script', () {
      expect(S('tr').upper('Sistem'), 'SİSTEM');
      expect(S('de').upper('Sistem'), 'SISTEM');
      expect(letterRoom('System', 2), 2);
      expect(letterRoom('نظام', 2), 0);
      expect(letterRoom('सिस्टम', 2), 0);
    });

    for (final (code, _, _) in setupLanguages) {
      testWidgets('$code: every page fits into the window', (tester) async {
        tester.view.physicalSize = const Size(1040, 680);
        tester.view.devicePixelRatio = 1;
        addTearDown(tester.view.reset);
        final backend = DemoBackend(
          speed: 50,
          info: SetupInfo(version: '1.2.3', arch: 'arm64', osName: 'Windows 11 Pro', language: code),
        );
        final s = S(code);
        await tester.pumpWidget(SetupApp(backend: backend));
        await tester.pump(const Duration(seconds: 2));
        expect(find.text(s.welcomeHeadline), findsOneWidget);
        expect(Directionality.of(tester.element(find.text(s.welcomeHeadline))), code == 'ar' || code == 'ur' ? TextDirection.rtl : TextDirection.ltr);
        await tester.tap(find.byIcon(Icons.close_rounded).first);
        await tester.pump(const Duration(seconds: 1));
        expect(Directionality.of(tester.element(find.text(s.confirmCancel))), code == 'ar' || code == 'ur' ? TextDirection.rtl : TextDirection.ltr);
        await tester.tap(find.text(s.no));
        await tester.pump(const Duration(seconds: 1));
        for (final (button, headline) in [(s.letsGo, s.chooseHeadline), (s.next, s.summaryHeadline)]) {
          await tester.tap(find.text(button));
          await tester.pump(const Duration(seconds: 2));
          expect(find.text(headline), findsWidgets); // also a step, in some languages
        }
        await tester.tap(find.text(s.updateNow));
        for (var i = 0; i < 40; i++) {
          await tester.pump(const Duration(milliseconds: 200));
        }
        expect(find.text(s.doneHeadline), findsOneWidget);
        await tester.pumpWidget(const SizedBox());
      });
    }
  });

  for (final (code, _, _) in setupLanguages) {
    testWidgets('v4.1.9: $code: a new installation says what Steam thinks of the program', (tester) async {
      tester.view.physicalSize = const Size(1040, 680);
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      final s = S(code);
      await tester.pumpWidget(
        SetupApp(
          backend: _NewPcBackend(
            info: SetupInfo(version: '1.2.3', arch: 'x64', osName: 'Windows 11 Pro', language: code),
          ),
        ),
      );
      await tester.pump(const Duration(seconds: 2));
      await tester.tap(find.text(s.letsGo));
      await tester.pump(const Duration(seconds: 1));
      for (final text in [s.riskTitle, s.riskText, s.riskNotValve]) {
        expect(find.text(text), findsOneWidget);
      }
      await tester.tapAt(const Offset(5, 400)); // beside it: not read, still on the first page
      await tester.pump(const Duration(seconds: 1));
      expect(find.text(s.riskText), findsNothing);
      expect(find.text(s.welcomeHeadline), findsOneWidget);
      await tester.tap(find.text(s.letsGo));
      await tester.pump(const Duration(seconds: 1));
      await tester.tap(find.text(s.riskOk));
      await tester.pump(const Duration(seconds: 2));
      expect(find.text(s.chooseHeadline), findsWidgets);
      await tester.pumpWidget(const SizedBox());
    });
  }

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
    expect(find.text('Update 1.2.2 → 1.2.3'), findsOneWidget);
    // v3.6.0: the language of the PC is chosen, English cannot be left out
    expect(backend.languages, {'en', 'de'});
    for (final code in ['en', 'fr', 'de']) {
      await tester.ensureVisible(find.byKey(ValueKey('install-$code'))); // the list scrolls, it grows with every language
      await tester.pump(const Duration(milliseconds: 300));
      await tester.tap(find.byKey(ValueKey('install-$code')));
      await tester.pump(const Duration(milliseconds: 300));
    }
    expect(backend.languages, {'en', 'fr'});
    await tester.tap(find.text('Weiter'));
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('Das ist der Plan'), findsOneWidget);
    expect(find.text('English, Français'), findsOneWidget);
    // v1.7.3: the running program is updated without stopping its games, unless switched off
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

  test('v2.7.1: why the program Setup stopped, from its log', () {
    expect(stopReason('2026-12-25 20:00:12.870   PrepareToInstall failed: X konnte nicht beendet werden.\r'),
        'X konnte nicht beendet werden.');
    expect(stopReason('2026-12-25 20:00:12.870   Deinitializing Setup.'), isNull);
    expect(hasEnded(pid), isFalse);
  });

  for (final reason in ['Steam Idle Automation konnte nicht beendet werden.', '']) {
    testWidgets('v2.7.1: a failure looks like one (reason: "$reason")', (tester) async {
      tester.view.physicalSize = const Size(1400, 680);
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      await tester.pumpWidget(SetupApp(backend: DemoBackend(speed: 50, fails: reason), startPage: 4));
      for (var i = 0; i < 40; i++) {
        await tester.pump(const Duration(milliseconds: 200));
      }
      expect(find.text('Nicht alles hat geklappt'), findsOneWidget);
      expect(find.text('Fertig'), findsNothing);
      expect(find.text('Schließen'), findsOneWidget);
      expect(find.byIcon(Icons.check_rounded), findsNWidgets(3)); // the three steps before
      expect(find.byIcon(Icons.close_rounded), findsWidgets);
      expect(tester.widget<DrawnCheck>(find.byType(DrawnCheck)).cross, isTrue);
      expect(find.textContaining('Es wurde nichts verändert.'), reason.isEmpty ? findsNothing : findsOneWidget);
      expect(find.textContaining('einfach noch einmal starten'), reason.isEmpty ? findsOneWidget : findsNothing);
      await tester.pumpWidget(const SizedBox());
    });
  }

  for (final (fails, button, code) in [(null, 'Fertig', 0), ('', 'Schließen', 3)]) {
    testWidgets('v3.6.8: "$button" on the last page ends with $code', (tester) async {
      tester.view.physicalSize = const Size(1400, 680);
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      final backend = _QuitBackend(fails: fails);
      await tester.pumpWidget(SetupApp(backend: backend, startPage: 4));
      for (var i = 0; i < 60; i++) {
        await tester.pump(const Duration(milliseconds: 200));
      }
      await tester.tap(find.widgetWithText(GlowButton, button));
      await tester.pump(const Duration(milliseconds: 500));
      expect(backend.codes, [code]);
      await tester.pumpWidget(const SizedBox());
    });
  }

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
