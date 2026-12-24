import 'package:flutter_test/flutter_test.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/ui/push_section.dart';

/// Push messages through ntfy (v4.3.1): what the phone app shows for its PC.
class _State extends AppState {
  final List<String> asked = [], said = [];
  bool encrypted = true;

  _State() {
    messages.stream.listen(said.add);
  }

  @override
  Future<void> loadPush() async {
    await null; // like the real one: the answer never comes at once
    push ??= const PushInfo(state: 'off');
    notifyListeners();
  }

  @override
  Future<void> pushAction(String name) async {
    asked.add(name);
    push = PushInfo.fromJson({
      'enabled': name != 'push_off',
      'server': 'https://ntfy.sh',
      'topic': encrypted ? 'sia-abcd' : '',
      'subscribe': encrypted ? 'ntfy://ntfy.sh/sia-abcd' : '',
      'state': 'ready',
    });
    notifyListeners();
  }
}

void main() {
  Future<List<String>> show(WidgetTester tester, _State s, {required bool ios}) async {
    L10n.init(const Locale('en'));
    final opened = <String>[];
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: ListenableBuilder(
              listenable: s, builder: (_, _) => PushSection(s: s, isIos: ios, open: (u) async => opened.add(u))),
        ),
      ),
    ));
    await tester.pump();
    return opened;
  }

  Finder at(String key) => find.byKey(ValueKey(key));

  testWidgets('Android: three steps, the channel opens in ntfy', (tester) async {
    final s = _State(), opened = await show(tester, s, ios: false);
    expect(at('push_test'), findsNothing); // nothing but the switch while it is off
    await tester.tap(at('push_enabled'));
    await tester.pump();
    expect(find.text('sia-abcd'), findsOneWidget);
    await tester.tap(at('push_get'));
    await tester.tap(at('push_open'));
    expect(opened, [startsWith('https://play.google.com/'), 'ntfy://ntfy.sh/sia-abcd']);
    await tester.tap(at('push_test'));
    await tester.pump(const Duration(seconds: 4));
    expect(s.asked, ['push_on', 'push_test']);
  });

  testWidgets('iPhone: App Store and copying, iOS has no link into ntfy', (tester) async {
    final copied = <String>[];
    tester.binding.defaultBinaryMessenger.setMockMethodCallHandler(SystemChannels.platform, (call) async {
      if (call.method == 'Clipboard.setData') copied.add((call.arguments as Map)['text'] as String);
      return null;
    });
    final s = _State(), opened = await show(tester, s, ios: true);
    await tester.tap(at('push_enabled'));
    await tester.pump();
    expect(at('push_open'), findsNothing);
    await tester.tap(at('push_get'));
    expect(opened.single, startsWith('https://apps.apple.com/'));
    await tester.tap(at('push_copy'));
    await tester.pump(const Duration(seconds: 4));
    expect(copied, ['sia-abcd']);
    expect(s.said, ['push_copied']);
  });

  testWidgets('without encryption the channel stays on the PC', (tester) async {
    final s = _State()..encrypted = false;
    await show(tester, s, ios: false);
    await tester.tap(at('push_enabled'));
    await tester.pump();
    expect(find.text(t('push_plain')), findsOneWidget);
    expect(at('push_copy'), findsNothing);
    expect(at('push_open'), findsNothing);
    await tester.pump(const Duration(seconds: 4));
  });

  test('only a PC that announces it', () {
    expect(const Ping().canPush, isFalse);
    expect(Ping.fromJson(const {'capabilities': ['push']}).canPush, isTrue);
  });
}
