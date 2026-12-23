import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/ui/steam_login_section.dart';

/// Steam sign-in handed to the phone (v4.4.6): what the app shows for its PC.
const link = 'https://s.team/q/1/42';

class _State extends AppState {
  _State(String login, {String fp = 'ab'}) {
    pcs = [Pc(id: 'a', host: 'h', port: 1, token: 't', name: 'Desk', fp: fp)];
    openId = 'a';
    status = Status.fromJson({'free': {'login': login}});
    messages.stream.listen(said.add);
  }
  final List<String> asked = [], said = [];
  LoginInfo answer = const LoginInfo(state: 'starting');

  @override
  Future<LoginInfo?> steamLogin() async => answer;
  @override
  Future<bool> steamLoginAction(String name) async {
    asked.add(name);
    if (name.endsWith('cancel')) answer = const LoginInfo();
    return true;
  }

  @override
  Future<void> refresh() async {}
}

void main() {
  final opened = <String>[];
  var installed = true;
  Future<void> show(WidgetTester tester, _State s) async {
    L10n.init(const Locale('en'));
    opened.clear();
    installed = true;
    await tester.pumpWidget(MaterialApp(
        home: Scaffold(body: SteamLoginSection(s: s, open: (u) async {
      opened.add(u);
      return installed;
    }))));
    await tester.pump();
  }

  Finder at(String key) => find.byKey(ValueKey(key));

  testWidgets('one tap opens the Steam app as soon as the link is there', (tester) async {
    final s = _State('needed');
    await show(tester, s);
    expect(find.text(t('login_needed', ['Desk'])), findsOneWidget);
    await tester.tap(at('login_start'));
    await tester.pump();
    expect(s.asked, ['steam_login_start']);
    expect(opened, isEmpty);
    expect(find.text(t('login_starting')), findsOneWidget);
    s.answer = LoginInfo.fromJson(const {'state': 'code', 'url': link, 'device': 'My PC'});
    await tester.pump(const Duration(seconds: 2));
    await tester.pump(const Duration(seconds: 2));
    expect(opened, [link]); // by itself only once
    expect(find.text(t('login_check', ['My PC'])), findsOneWidget);
    s.answer = LoginInfo.fromJson(const {'state': 'code', 'url': 'https://s.team/q/1/43'});
    await tester.pump(const Duration(seconds: 2));
    await tester.pump();
    installed = false;
    await tester.tap(at('login_open'));
    await tester.pump();
    expect(opened.last, 'https://s.team/q/1/43');
    expect(s.said, ['login_noapp']);
    s.answer = const LoginInfo(state: 'done');
    await tester.pump(const Duration(seconds: 2));
    await tester.pump();
    expect(find.text(t('login_done', ['Desk'])), findsOneWidget);
  });

  testWidgets('cancel and a refusal', (tester) async {
    final s = _State('none');
    await show(tester, s);
    await tester.tap(at('login_start'));
    await tester.pump();
    await tester.tap(at('login_cancel'));
    await tester.pump();
    await tester.pump();
    expect(s.asked.last, 'steam_login_cancel');
    s.answer = const LoginInfo(state: 'failed', text: 'Refused.');
    await tester.tap(at('login_start'));
    await tester.pump();
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('Refused.'), findsOneWidget);
    expect(opened, isEmpty);
  });

  testWidgets('quiet when signed in, nothing for older PCs, a hint without encryption', (tester) async {
    await show(tester, _State('ok'));
    expect(find.text(t('login_renew')), findsOneWidget);
    for (final login in ['', 'off']) {
      await tester.pumpWidget(const SizedBox());
      await show(tester, _State(login));
      expect(find.byType(Text), findsNothing);
    }
    await tester.pumpWidget(const SizedBox());
    await show(tester, _State('needed', fp: ''));
    expect(find.text(t('login_plain')), findsOneWidget);
    expect(at('login_start'), findsNothing);
  });

  test('only a link of Steam is ever opened', () {
    for (final bad in ['http://s.team/q/1/2', 'https://s.team.evil.example/q/1/2', '$link\n', '$link?x=1', 'steam://q/1/2']) {
      expect(LoginInfo.fromJson({'url': bad}).url, '', reason: bad);
    }
    expect(LoginInfo.fromJson(const {'url': link}).url, link);
  });
}
