import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/phone_login.dart';
import 'package:steam_idle_preview/core/qr_login.dart';
import 'package:steam_idle_preview/core/secret_box.dart';
import 'package:steam_idle_preview/core/steam_login.dart';
import 'package:steam_idle_preview/phone_login_card.dart';
import 'package:steam_idle_preview/theme.dart';

/// Steam sign-in handed to the phone (v4.4.6). Same cases as `tests/test_phone_login.py`; never the real Steam.
const me = 76561198000000001, other = 76561198000000002;
const url1 = 'https://s.team/q/1/111', url2 = 'https://s.team/q/1/222';

String token([int who = me, int exp = 4000000000]) =>
    'h.${base64Url.encode(utf8.encode(jsonEncode({'sub': '$who', 'exp': exp}))).replaceAll('=', '')}.sig';

class FakeSteam {
  FakeSteam([this.polls = const []]);
  List<Map<String, Object>> polls;
  final List<(String, Map<String, String>)> calls = [];
  int loginError = 0;
  String fresh = '';

  Future<QrReply> call(String url, Map<String, String> form, Map<String, String> headers) async {
    calls.add((url, form));
    const fine = {'x-eresult': '1'};
    if (url.contains('BeginAuthSessionViaQR')) {
      return QrReply([
        ...Pb.uint(1, -5), // above 2^63 on the wire
        ...Pb.text(2, url1), ...Pb.text(3, 'req'), 0x25, 0, 0, 0x80, 0x3f, //
      ], headers: fine);
    }
    if (url.contains('PollAuthSessionStatus')) {
      final step = polls.isEmpty ? const <String, Object>{} : polls.first;
      polls = polls.skip(1).toList();
      if (step['fail'] case final String code) throw QrLoginError(code);
      if (step['eresult'] case final int code) return QrReply(const [], headers: {'x-eresult': '$code'});
      return QrReply([
        if (step['url'] case final String u) ...[...Pb.uint(1, 77), ...Pb.text(2, u)],
        if (step['token'] case final String t) ...Pb.text(3, t),
        if (step['scanned'] == true) ...Pb.uint(5, 1),
      ], headers: fine);
    }
    if (url == QrLogin.finalizeUrl) {
      return QrReply(
          utf8.encode(jsonEncode(loginError != 0
              ? {'error': loginError}
              : {
                  'transfer_info': [
                    for (final h in ['evil.example', QrLogin.storeHost, QrLogin.communityHost])
                      {'url': 'https://$h/login/settoken', 'params': {'nonce': 'n', 'auth': 'a'}},
                  ],
                })),
          cookies: [if (fresh.isNotEmpty) 'steamRefresh_steam=$me%7C%7C$fresh; Path=/']);
    }
    return QrReply(const [], cookies: ['steamLoginSecure=$me%7C%7C${Uri.parse(url).host}.x.y; Secure']);
  }
}

Future<(bool, String)> good({required String sessionId, required String steamLoginSecure}) async => (true, 'Tester');

Future<(QrResult, List<(String, String)>, FakeSteam)> login(List<Map<String, Object>> polls,
    {DateTime Function()? clock, bool Function()? cancelled}) async {
  final steam = FakeSteam(polls), events = <(String, String)>[];
  final res = await QrLogin.run(
      name: 'PC',
      minutes: 2,
      cancelled: cancelled ?? () => false,
      onEvent: (p, u) => events.add((p, u)),
      steamId: () => '$me',
      post: steam.call,
      verify: good,
      clock: clock ?? DateTime.now,
      pause: (_) async {});
  return (res, events, steam);
}

void main() {
  late Directory dir;
  setUp(() {
    dir = Directory.systemTemp.createTempSync('sia_login');
    SecretBox.setKeySource(() => Uint8List.fromList(List.filled(32, 7)));
  });
  tearDown(() {
    SecretBox.setKeySource(null);
    dir.deleteSync(recursive: true);
  });

  test('approved on the phone', () async {
    final (res, events, steam) = await login([
      {}, {'url': url2}, {'scanned': true}, {'token': token()}, //
    ]);
    expect(res.ok, isTrue);
    expect(events, [('code', url1), ('code', url2), ('scanned', ''), ('finishing', '')]);
    expect(res.store, contains(QrLogin.storeHost));
    expect(res.community, contains(QrLogin.communityHost));
    expect((res.user, res.sessionId.length), ('Tester', 24));
    expect(steam.calls.where((c) => c.$1.contains('evil')), isEmpty);
    final sent = Pb.decode(base64.decode(steam.calls[1].$2['input_protobuf_encoded']!));
    expect(sent[1], -5); // Steam's number goes back unchanged
  });

  test('how it can end', () async {
    for (final (polls, reason) in <(List<Map<String, Object>>, String)>[
      ([{'eresult': 9}], 'expired'),
      ([{'eresult': 84}], 'rate_limited'),
      ([{'url': 'https://evil.example/q/1/2'}], 'protocol'),
      ([for (var i = 0; i < 12; i++) {'fail': 'network'}], 'network'),
      ([{'token': token(other)}], 'account'),
    ]) {
      final (res, _, steam) = await login(polls);
      expect((res.ok, res.reason), (false, reason));
      expect(steam.calls.where((c) => c.$1 == QrLogin.finalizeUrl), isEmpty);
    }
    var now = DateTime(2026);
    expect((await login([], clock: () => now = now.add(const Duration(seconds: 40)))).$1.reason, 'timeout');
    expect((await login([], cancelled: () => true)).$1.cancelled, isTrue);
  });

  test('short outage', () async {
    final (res, events, _) = await login([{'fail': 'network'}, {}, {'token': token()}]);
    expect(res.ok, isTrue);
    expect([for (final e in events) e.$1], ['code', 'offline', 'code', 'finishing']);
  });

  test('broken messages', () {
    for (final raw in [[0x08], [0x12, 0x7f, 1], [0x0b], List.filled(12, 0xff)]) {
      expect(() => Pb.decode(raw), throwsFormatException);
    }
    expect(Pb.decode(Pb.uint(1, -1)), {1: -1});
  });

  test('the kept login is sealed, renews itself and goes away when dead', () async {
    final path = '${dir.path}/p', newer = token(me, 4100000000);
    expect(await QrLogin.save(path, token()), isTrue);
    expect([for (final f in Directory(path).listSync()) f.uri.pathSegments.last], [QrLogin.tokenFile]);
    final raw = File('$path/${QrLogin.tokenFile}').readAsStringSync();
    expect(raw, contains(SecretBox.prefix));
    expect(raw, isNot(contains(token().split('.')[1])));
    final steam = FakeSteam()..fresh = newer;
    expect((await QrLogin.renew(path, '$me%7C%7Cx', post: steam.call, verify: good))!.ok, isTrue);
    expect(await QrLogin.load(path), newer);
    expect(await QrLogin.renew(path, '$other%7C%7Cx', post: steam.call, verify: good), isNull);
    await QrLogin.renew(path, '', post: (_, _, _) async => throw const QrLoginError('network'), verify: good);
    expect(await QrLogin.load(path), newer, reason: 'an outage must not cost the login');
    await QrLogin.dropOther(path, '$me%7C%7Cx');
    expect(await QrLogin.load(path), newer);
    steam.loginError = 15;
    expect((await QrLogin.renew(path, '', post: steam.call, verify: good))!.reason, 'denied');
    expect(await QrLogin.load(path), '');
    await QrLogin.save(path, token());
    await QrLogin.dropOther(path, '$other%7C%7Cx');
    expect(await QrLogin.load(path), '');
  });

  test('a run-out login asks no browser when there never was one', () async {
    final path = '${dir.path}/p';
    await QrLogin.save(path, token(me, 5));
    final res = await SteamMiniBrowserLogin.refreshCookiesHeadless(profileDir: path);
    expect(res.ok, isFalse);
    expect(await QrLogin.load(path), '');
  });

  group('what the phone may do', () {
    late PhoneLogin desk;
    late Completer<QrResult> steam;
    late void Function(String, String)? event;
    var starts = 0, waiting = false, blocked = false;
    var cookies = ('', '');
    final log = <String>[], told = <String>[];
    final saved = <String, Object>{};
    final fine = QrResult(ok: true, sessionId: 'sid', store: '$me%7C%7Cx', user: 'Tester', token: token());

    setUp(() {
      steam = Completer();
      starts = 0;
      waiting = blocked = false;
      cookies = ('', '');
      for (final l in [log, told]) {
        l.clear();
      }
      desk = PhoneLogin(
        folder: () => '${dir.path}/p',
        save: saved.addAll,
        take: (r) async => cookies = (r.sessionId, r.store),
        login: () => cookies,
        steamId: () => '$me',
        tell: (a, b) => told.add('$a $b'),
        log: log.add,
        waiting: () => waiting,
        blocked: () => blocked,
        run: ({required name, required minutes, required cancelled, onEvent, steamId}) {
          starts++;
          (event = onEvent)?.call('code', url1);
          return steam.future;
        },
      )..setOptions({'phone_login_name': ' My\tPC '});
    });

    test('one tap', () async {
      expect(desk.state(), 'none');
      expect(desk.action('steam_login_start', true)!['ok'], isTrue);
      expect(desk.action('steam_login_start', true)!['ok'], isTrue);
      expect(starts, 1);
      final got = desk.answer(true);
      expect((got['state'], got['url'], got['device'], got['login']), ('code', url1, 'My PC', 'running'));
      expect(got['seconds_left'], greaterThan(200));
      expect(desk.answer(false)['url'], '');
      event!('scanned', '');
      expect(desk.answer(true)['url'], url1);
      steam.complete(fine);
      await pumpEventQueue();
      // the login is written to disk: a slow computer needs longer, a fast one does not wait
      for (var i = 0; i < 200 && desk.answer(true)['state'] != 'done'; i++) {
        await Future<void>.delayed(const Duration(milliseconds: 50));
      }
      expect((desk.answer(true)['state'], desk.answer(true)['url'], cookies.$1), ('done', '', 'sid'));
      expect(await QrLogin.load('${dir.path}/p'), token());
      expect(log.join(), isNot(contains('s.team')));
    });

    test('refusals, cancel and an account switch in between', () async {
      expect(desk.action('push_on', true), isNull);
      expect(desk.action('steam_login_start', false)!['ok'], isFalse);
      blocked = true;
      expect(desk.action('steam_login_start', true)!['ok'], isFalse);
      blocked = false;
      desk.action('steam_login_start', true);
      desk.action('steam_login_cancel', true);
      expect(desk.answer(true)['state'], 'idle');
      desk.action('steam_login_start', true);
      blocked = true;
      steam.complete(fine);
      await pumpEventQueue();
      expect((desk.answer(true)['state'], cookies.$1), ('idle', ''));
      desk.patch({'phone_login': false});
      expect(desk.state(), 'off');
      expect(desk.action('steam_login_start', true)!['ok'], isFalse);
      expect(saved['phone_login'], false);
    });

    test('state, message and failure text', () async {
      cookies = ('s', '$me%7C%7C${token()}');
      expect(desk.state(), 'ok');
      waiting = true;
      expect(desk.state(), 'needed');
      waiting = false;
      cookies = ('s', '$me%7C%7C${token(me, 5)}');
      expect(desk.state(), 'none');
      desk.needed();
      desk.patch({'phone_login_notify': false});
      desk.needed();
      expect(told.length, 1);
      expect(told.single, isNot(contains('http')));
      desk.action('steam_login_start', true);
      steam.complete(const QrResult(ok: false, reason: 'expired'));
      await pumpEventQueue();
      expect(desk.answer(true)['state'], 'failed');
      expect(desk.answer(true)['text'], plT('pl_err_timeout'));
    });

    testWidgets('settings card', (tester) async {
      await tester.pumpWidget(MaterialApp(
          home: Scaffold(body: SingleChildScrollView(child: PhoneLoginCard(palette: AppPalette.of(AppStylePreset.steamNeon), login: desk)))));
      await tester.enterText(find.byKey(const ValueKey('phone_login_minutes')), '99');
      await tester.testTextInput.receiveAction(TextInputAction.done);
      await tester.pump();
      expect((desk.options['phone_login_minutes'], find.text('30').evaluate().length), (30, 1));
      await tester.tap(find.byKey(const ValueKey('phone_login_notify')));
      await tester.pump();
      expect(desk.on('phone_login_notify'), isFalse);
    });
  });
}
