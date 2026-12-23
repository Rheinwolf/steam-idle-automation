import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/desktop_shell.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/stop_all.dart';
import 'package:steam_idle_preview/core/stop_all_texts.dart';
import 'package:steam_idle_preview/main.dart';
import 'package:steam_idle_preview/stop_all_view.dart';
import 'package:steam_idle_preview/theme.dart';

void main() {
  // The same file is checked by tests/test_stop_all.py.
  final shared = jsonDecode(File('../tests/fixtures/shared/stop_all.json').readAsStringSync()) as Map<String, dynamic>;

  setUp(() {
    L10n.debugLocaleOverride = 'de_DE';
    L10n.setLanguage('');
  });

  test('options match the Python app', () {
    expect(kStopDefaults, shared['defaults']);
    expect(const AppConfig().stopOptions, kStopDefaults);
    for (final c in shared['normalize'] as List) {
      expect(normalizeStopAll((c['in'] as Map).cast()), {...kStopDefaults, ...(c['out'] as Map)}, reason: '${c['in']}');
    }
  });

  test('every text exists in all languages', () {
    for (final MapEntry(key: lang, value: table) in L10n.tables.entries) {
      for (final text in kStopDe.values) {
        expect(table[text], isNotNull, reason: '$lang: $text');
        for (final mark in RegExp(r'\{\w+\}').allMatches(text)) {
          expect(table[text], contains(mark[0]), reason: '$lang: $text');
        }
      }
    }
  });

  test('automatic starts rest as chosen, also in the next version', () {
    final hold = StopHold();
    Map<String, Object> opts(Map<String, dynamic> o) => normalizeStopAll(o);
    hold.begin(['free', 'playtime'], opts({}), 100);
    expect((hold.blocks('free'), hold.blocks('cards'), hold.over(1e9)), (true, false, false));
    final next = StopHold();
    expect(next.restore(jsonDecode(jsonEncode(hold.note(100))), 5), isTrue);
    expect(next.parts, {'free', 'playtime'});
    expect(next.until, double.infinity);
    expect((hold.byHand('cards'), hold.active), (false, true));
    expect((hold.byHand('free'), hold.active, hold.note(0)), (true, false, null));

    hold.begin(['free'], opts({'stop_all_hold': 'minutes', 'stop_all_hold_minutes': 2}), 100);
    expect((hold.over(219), hold.over(220), hold.over(221)), (false, true, false));
    hold.begin(['free'], opts({'stop_all_hold': 'none'}), 100);
    expect(hold.active, isFalse);
    for (final bad in [null, 3, {}, {'parts': 'x', 'seconds': 1}, {'parts': ['free'], 'seconds': 'x'}]) {
      expect(StopHold().restore(bad, 0), isFalse);
    }
  });

  test('a server mode of this data folder is ended, others are left alone', () async {
    HttpOverrides.global = null; // the widget tests of this file replace the network
    final folder = Directory.systemTemp.createTempSync('stop_key_');
    final data = Directory.systemTemp.createTempSync('stop_data_');
    final server = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    final note = File('${folder.path}/control_abc.json');
    final calls = <String>[];
    server.listen((r) async {
      calls.add('${r.method} ${r.uri.path} ${r.headers.value('authorization')}');
      if (r.uri.path == '/quit') note.deleteSync();
      r.response.write('{"ok": true}');
      await r.response.close();
    });
    void write(String kind, String dir) => note.writeAsStringSync(
        jsonEncode({'port': server.port, 'token': 't0', 'kind': kind, 'data_dir': dir, 'pid': 1}));
    write('window', data.path);
    expect(ServerMode.find(data.path, folder: folder.path), isNull);
    write('server', folder.path);
    expect(ServerMode.find(data.path, folder: folder.path), isNull);
    write('server', data.path);
    await ServerMode.find(data.path, folder: folder.path)!.end(const Duration(seconds: 5));
    expect(calls, ['POST /quit Bearer t0']);
    await server.close(force: true);
    folder.deleteSync(recursive: true);
    data.deleteSync(recursive: true);
  });

  Future<DesktopShellHost> open(WidgetTester tester) async {
    tester.view.physicalSize = const Size(1440, 1000);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.resetPhysicalSize);
    addTearDown(tester.view.resetDevicePixelRatio);
    await tester.pumpWidget(const SteamIdlePreviewApp(autoLoadRealLibrary: false));
    await tester.pump(const Duration(milliseconds: 100));
    return tester.state(find.byWidgetPredicate((w) => w is PreviewShell))
        as DesktopShellHost;
  }

  bool running(DesktopShellHost host, String mode) => (host.remoteStatus()[mode] as Map)['running'] == true;

  testWidgets('one click stops all modes, the window stays, automatic starts rest until a start by hand', (tester) async {
    final host = await open(tester);
    for (final mode in ['playtime', 'achievements', 'free']) {
      await host.remoteAction('${mode}_start', {'confirm': true});
      expect(running(host, mode), isTrue, reason: mode);
    }
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('stop_all_stop')));
    await tester.pump(const Duration(milliseconds: 100));
    await tester.pump(const Duration(seconds: 2));
    for (final mode in ['playtime', 'achievements', 'free']) {
      expect(running(host, mode), isFalse, reason: mode);
    }
    expect(find.textContaining('Automatische Starts ruhen, bis du selbst'), findsOneWidget);
    expect(host.shuttingDown, isFalse);

    await host.remoteAction('playtime_start', const {});
    await tester.pump(const Duration(seconds: 2));
    expect(running(host, 'playtime'), isTrue);
    expect(find.byKey(const ValueKey('stop_all_bar')), findsNothing);

    await tester.tap(find.byKey(const ValueKey('stop_all_stop')));
    await tester.pump(const Duration(seconds: 2));
    await tester.tap(find.byKey(const ValueKey('stop_all_resume')));
    await tester.pump(const Duration(seconds: 1));
    expect(find.byKey(const ValueKey('stop_all_bar')), findsNothing);
    expect(running(host, 'playtime'), isFalse);
  });

  testWidgets('both buttons stay in sight in a low window', (tester) async {
    await open(tester);
    tester.view.physicalSize = const Size(1440, 560);
    await tester.pump(const Duration(milliseconds: 400));
    expect(tester.takeException(), isNull);
    for (final key in ['stop_all_stop', 'stop_all_quit']) {
      expect(tester.getRect(find.byKey(ValueKey(key))).bottom, lessThan(560), reason: key);
    }
  });

  testWidgets('stop and quit shows what is left and asks nothing more', (tester) async {
    final host = await open(tester);
    await host.remoteAction('playtime_start', const {});
    await tester.runAsync(() async {
      await tester.tap(find.byKey(const ValueKey('stop_all_quit')));
      await tester.pump();
      await Future<void>.delayed(const Duration(milliseconds: 300));
    });
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.byKey(const ValueKey('stop_quit_dialog')), findsOneWidget);
    expect(find.text('Sofort beenden'), findsOneWidget);
    expect((host.shuttingDown, running(host, 'playtime')), (true, false));
    expect(await host.confirmQuit(), isTrue);
  });

  testWidgets('settings: only what is ticked, minutes only where they count', (tester) async {
    var o = normalizeStopAll(const {});
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: StatefulBuilder(
            builder: (_, set) => StopAllCard(
                palette: AppPalette.of(AppStylePreset.values.first), options: o, onChanged: (v) => set(() => o = v)),
          ),
        ),
      ),
    ));
    expect(find.byKey(const ValueKey('stop_all_hold_minutes')), findsNothing);
    expect(find.byKey(const ValueKey('stop_part_cards')), findsNothing);
    await tester.tap(find.byKey(const ValueKey('stop_all_advanced')));
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('stop_part_cards')));
    await tester.pump();
    expect(o['stop_all_parts'], [for (final x in kStopParts) if (x != 'cards') x]);
    await tester.tap(find.byKey(const ValueKey('stop_part_cards')));
    await tester.pump();
    expect(o['stop_all_parts'], kStopParts);
    await tester.tap(find.byKey(const ValueKey('stop_all_hold manual')));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Ruhen eine feste Zeit lang').last);
    await tester.pumpAndSettle();
    await tester.enterText(find.byKey(const ValueKey('stop_all_hold_minutes')), '90');
    expect((o['stop_all_hold'], o['stop_all_hold_minutes']), ('minutes', 90));
  });
}
