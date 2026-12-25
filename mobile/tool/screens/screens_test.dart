// Renders screenshots of the app against the fake PC (mobile/tool/fake_pc.py).
//   python mobile/tool/fake_pc.py --port 18765 &
//   cd mobile && FLUTTER_ROOT=<folder of Flutter> SIA_FAKE_PC=127.0.0.1:18765 flutter test tool/screens/screens_test.dart
// PNGs land in mobile/tool/screens/out/.
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter/rendering.dart';
import 'package:flutter/services.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/api/change_log.dart';
import 'package:steam_idle_remote/api/log_terminal.dart';
import 'package:steam_idle_remote/api/pairing.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/main.dart';
import 'package:steam_idle_remote/ui/change_log_page.dart';
import 'package:steam_idle_remote/ui/ping_page.dart';

Future<void> _font(String family, List<String> files) async {
  final loader = FontLoader(family);
  for (final f in files) {
    loader.addFont(File('${Platform.environment['FLUTTER_ROOT']}/bin/cache/artifacts/material_fonts/$f').readAsBytes().then((b) => ByteData.view(b.buffer)));
  }
  await loader.load();
}

void main() {
  final addr = Platform.environment['SIA_FAKE_PC'];
  final lang = Platform.environment['SIA_LANG'] ?? 'de';

  testWidgets('screens', (tester) async {
    HttpOverrides.global = null; // real network to the fake PC
    FlutterSecureStorage.setMockInitialValues({});
    await tester.runAsync(() async {
      await _font('Roboto', ['Roboto-Regular.ttf', 'Roboto-Medium.ttf', 'Roboto-Bold.ttf']);
      await _font('MaterialIcons', ['MaterialIcons-Regular.otf']);
      final mono = File('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'); // for the terminal, else it shows boxes
      if (mono.existsSync()) await (FontLoader('monospace')..addFont(mono.readAsBytes().then((b) => ByteData.view(b.buffer)))).load();
    });
    L10n.init(Locale(lang));
    tester.view.physicalSize = const Size(412 * 2.5, 892 * 2.5);
    tester.view.devicePixelRatio = 2.5;
    final state = AppState();
    final key = GlobalKey();
    await tester.pumpWidget(RepaintBoundary(key: key, child: RemoteApp(state: state)));
    await tester.runAsync(state.init);
    await tester.pumpAndSettle();

    Future<void> shot(String name, {bool wait = true}) async {
      if (wait) {
        await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 1200)));
        await tester.pump(const Duration(milliseconds: 500));
      }
      await tester.runAsync(() async {
        final boundary = key.currentContext!.findRenderObject()! as RenderRepaintBoundary;
        final img = await boundary.toImage(pixelRatio: 2.5);
        final png = await img.toByteData(format: ui.ImageByteFormat.png);
        Directory('tool/screens/out').createSync(recursive: true);
        File('tool/screens/out/$lang-$name.png').writeAsBytesSync(png!.buffer.asUint8List());
      });
    }

    await shot('1-pcs-empty');
    await tester.tap(find.byType(FloatingActionButton));
    await tester.pumpAndSettle();
    await shot('2-pair');
    await tester.runAsync(() => state.pair(Pairing.parse('http://$addr/?t=TESTTEST')));
    Navigator.of(tester.element(find.byType(Scaffold).first)).popUntil((r) => r.isFirst);
    await tester.pumpAndSettle();
    await tester.runAsync(state.refresh);
    await tester.pump();
    await shot('3-overview');
    await tester.tap(find.byIcon(Icons.list));
    await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 800)));
    await tester.pump();
    await shot('4-lists');
    await tester.tap(find.byIcon(Icons.settings_outlined).last);
    await tester.pump();
    await shot('5-settings');

    // v4.8.6: the log as a terminal, on its way and when it is there
    await tester.tap(find.byIcon(Icons.terminal));
    for (var i = 0; i < 40 && (state.terminal.percent ?? 0) < 45; i++) {
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 30)));
      await tester.pump(const Duration(milliseconds: 34));
    }
    await shot('9-log-loading', wait: false);
    for (var i = 0; i < 200 && state.terminal.phase != TermPhase.live; i++) {
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 10)));
      await tester.pump(const Duration(milliseconds: 34));
    }
    await shot('9-log');

    // v4.6.8: a few presses of the ping button, then the change log as it lies in this folder
    final nav = Navigator.of(tester.element(find.byType(Scaffold).first));
    for (var i = 0; i < 6; i++) {
      await tester.runAsync(state.measure);
    }
    nav.push(MaterialPageRoute<void>(builder: (_) => PingPage(s: state))).ignore();
    await tester.pumpAndSettle();
    await shot('6-ping');
    // v4.7.2: the history from the PC, further down on the same page
    await tester.runAsync(state.loadPings);
    await tester.drag(find.byType(ListView).last, const Offset(0, -420));
    await tester.pumpAndSettle();
    await shot('8-ping-history');
    LogLoader.create = () => LogLoader(
        file: File('tool/screens/out/changelog.json'),
        fetch: (url, _) async {
          final file = File('../${url.split('/main/').last}');
          return file.existsSync() ? (code: 200, tag: '', body: file.readAsStringSync()) : (code: 404, tag: '', body: '');
        });
    nav.push(MaterialPageRoute<void>(builder: (_) => ChangeLogPage(s: state))).ignore();
    for (var i = 0; i < 10; i++) {
      await tester.pump(const Duration(milliseconds: 100));
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 200)));
    }
    await shot('7-changelog');
    await tester.pumpWidget(const SizedBox()); // stops the timers of the app
    await tester.pump(const Duration(minutes: 1));
  }, skip: addr == null);
}
