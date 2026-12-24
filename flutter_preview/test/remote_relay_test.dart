import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/relay_letter.dart';
import 'package:steam_idle_preview/core/relay_setup.dart';
import 'package:steam_idle_preview/core/relay_texts.dart';
import 'package:steam_idle_preview/core/remote_relay.dart';
import 'package:steam_idle_preview/core/remote_server.dart';
import 'package:steam_idle_preview/core/remote_tls.dart';
import 'package:steam_idle_preview/phone_relay_card.dart';
import 'package:steam_idle_preview/theme.dart';

/// Phone remote on the road (v4.5.9). Same cases as `tests/test_remote_relay.py`; both read the same letters.
/// With SIA_RELAY_URL and SIA_RELAY_ACCESS the round trip also runs against the real relay_worker.js.
const _secret = 'a-pairing-secret-of-the-tests-0123456789';

Uint8List _raw(Object? hex) =>
    Uint8List.fromList([for (var i = 0; i < '$hex'.length; i += 2) int.parse('$hex'.substring(i, i + 2), radix: 16)]);

/// Stand-in for relay_worker.js.
class _Box {
  _Box(this.access);
  final String access;
  late final HttpServer http;
  WebSocket? line;
  int _n = 0;
  final Map<int, Completer<Uint8List>> _waiting = {};
  final List<Uint8List> letters = [];
  String get url => 'http://127.0.0.1:${http.port}';

  Future<void> open() async {
    http = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    http.listen(_serve);
  }

  Future<void> _serve(HttpRequest req) async {
    final key = req.headers.value('authorization') ?? '', res = req.response;
    final pc = key == 'Bearer $access', phone = key == 'Bearer ${relayPhoneAccess(access)}';
    Future<void> say(int status, [List<int> body = const []]) {
      res.statusCode = status;
      res.add(body);
      return res.close();
    }

    if (req.uri.path == '/pc' && pc) {
      final old = line, now = line = await WebSocketTransformer.upgrade(req);
      unawaited(old?.close(4001));
      now.listen((data) {
        if (data == 'ping') now.add('pong');
        if (data is List<int>) _waiting.remove(data[15])?.complete(Uint8List.fromList(data.sublist(16)));
      }, onDone: () {
        if (identical(line, now)) line = null;
      });
    } else if (req.uri.path == '/health' && (pc || phone)) {
      await say(200, utf8.encode('{"relay":1,"version":1,"pc":${line != null}}'));
    } else if (req.uri.path == '/call' && phone) {
      final letter = Uint8List.fromList(await req.expand((e) => e).toList());
      letters.add(letter);
      if (line == null) return say(503);
      final id = ++_n, done = _waiting[id] = Completer<Uint8List>();
      line!.add([...List.filled(15, 0), id, ...letter]);
      final got = await done.future;
      await say(got[0] == 0 ? 200 : 409, got.sublist(1));
    } else {
      await say(404);
    }
  }

  Future<void> close() => http.close(force: true);
}

class _Bridge implements RemoteBridge, RemoteOnTheRoad {
  RemoteRelay? relay;
  final List<String> done = [];
  @override
  Map<String, dynamic> remoteStatus() => {'playtime': {'running': true}};
  @override
  Map<String, dynamic> remoteList(String list, String filter, String query, int offset, int limit) => {
        'items': [for (var i = 0; i < 200; i++) {'appid': i, 'name': 'Ein Spiel mit Umlaut ä $i ${'x' * 300}'}],
      };
  @override
  List<String> remoteLog(int n) => ['line'];
  @override
  Future<Map<String, dynamic>> remoteAction(String action, Map<String, dynamic> body) async {
    done.add(action);
    return {'ok': true, 'message': action};
  }

  @override
  Map<String, dynamic> remotePush(bool encrypted) => {};
  @override
  Map<String, dynamic> remoteSteamLogin(bool encrypted) => {'state': 'idle'};
  @override
  Map<String, dynamic> remoteRelay(bool encrypted) => relay!.answer(encrypted);
}

Matcher _fails(String code) => throwsA(isA<RelayError>().having((e) => e.code, 'code', code));

Future<void> _until(bool Function() ok) async {
  for (var i = 0; i < 200 && !ok(); i++) {
    await Future<void>.delayed(const Duration(milliseconds: 25));
  }
  expect(ok(), isTrue);
}

void main() {
  setUpAll(() => HttpOverrides.global = _RealHttp());

  test('the same letters as in the Python program and the phone apps', () {
    final v = jsonDecode(File('../tests/fixtures/shared/relay_vectors.json').readAsStringSync()) as Map<String, dynamic>;
    final keys = RelayKeys.of(v['key'] as String, v['pair_secret'] as String);
    expect(keys.up, _raw(v['up']));
    expect(keys.down, _raw(v['down']));
    expect(relayPhoneAccess(v['access_pc'] as String), v['access']);
    final ask = _raw(v['ask_letter']), answer = _raw(v['answer_letter']);
    expect(openLetter(keys.up, ask, relayAsk), v['ask']);
    expect(openLetter(keys.down, answer, relayReplyTo(ask)), v['answer']);
    // the other way round: our letter opens again, a changed one does not
    final ours = sealLetter(keys.up, v['ask'] as Map<String, dynamic>, relayAsk, _raw(v['ask_nonce']));
    expect(openLetter(keys.up, ours, relayAsk), v['ask']);
    expect(ours.sublist(0, 13), ask.sublist(0, 13));
    for (final (key, letter, bound) in [
      (keys.down, ask, relayAsk),
      (keys.up, Uint8List.fromList([...ask]..[20] ^= 1), relayAsk),
      (keys.down, answer, relayReplyTo(answer)),
      (keys.up, ask.sublist(0, 20), relayAsk),
    ]) {
      expect(() => openLetter(key, letter, bound), throwsA(isA<LetterError>()));
    }
  });

  test('addresses, options and what the phone gets', () {
    for (final (text, want) in [
      ('https://A.b.workers.dev/', 'https://a.b.workers.dev'),
      ('a.workers.dev', 'https://a.workers.dev'),
      ('http://a.workers.dev', ''),
      ('http://127.0.0.1:9', 'http://127.0.0.1:9'),
      ('https://a/b', ''),
      ('https://u@a', ''),
      ('https://', ''),
      ('', ''),
    ]) {
      expect(cleanRelayUrl(text), want, reason: text);
    }
    final o = relayOptions({'remote_relay': 'yes', 'remote_relay_log': false, 'remote_relay_key': 'x'});
    expect(o['remote_relay'], isFalse);
    expect(o['remote_relay_log'], isFalse);
    expect(o['remote_relay_actions'], isTrue);
    expect(o['remote_relay_key'], '');
  });

  group('there and back', () {
    late Directory dir;
    late RemoteServer server;
    late _Bridge bridge;
    late _Box box;
    late RemoteRelay relay;
    final saved = <String, dynamic>{}, log = <String>[];
    final key = newRelayKey();
    final realUrl = Platform.environment['SIA_RELAY_URL'] ?? '';
    final access = realUrl.isEmpty ? newRelayKey() : Platform.environment['SIA_RELAY_ACCESS']!;

    setUp(() async {
      dir = Directory.systemTemp.createTempSync('sia_relay');
      bridge = _Bridge();
      server = RemoteServer(bridge: bridge, appKind: 'flutter', version: '0');
      await server.start(
          port: 0, token: 'ABCDEFGH', tls: RemoteCertStore(dir).ensure('never', 1, 'days', starting: true), pairSecret: _secret);
      box = _Box(access);
      await box.open();
      relay = bridge.relay = RemoteRelay(server: () => server, save: saved.addAll, log: log.add);
      relay.setOptions({
        'remote_relay': true,
        'remote_relay_url': realUrl.isEmpty ? box.url : realUrl,
        'remote_relay_access': access,
        'remote_relay_key': key,
      });
      await _until(() => relay.state == 'on');
    });
    tearDown(() async {
      relay.dispose();
      await server.stop();
      await box.close();
      dir.deleteSync(recursive: true);
    });

    test('the phone learns the way at home and uses it on the road', () async {
      final (status, told) = await askHome(RelayHome.of(server)!, 'GET', '/api/v1/relay', null);
      expect(status, 200);
      final way = RelayWay.from(told)!;
      expect(way.access, isNot(access));
      expect(RelayWay.from(relay.answer(false)), isNull);
      expect(jsonEncode(relay.answer(false)), isNot(contains(key)));

      Future<(int, dynamic)> ask(String path, [Object? body]) =>
          relayCall(way, _secret, body == null ? 'GET' : 'POST', '/api/v1/$path', body: body);
      expect((await ask('status')).$2['playtime'], {'running': true});
      final list = (await ask('games?list=playtime&limit=200')).$2['items'] as List;
      expect(list.length, 200);
      expect(list.last['name'], startsWith('Ein Spiel mit Umlaut ä 199'));
      expect((await ask('action', {'action': 'playtime_start'})).$2['ok'], isTrue);
      expect(bridge.done, ['playtime_start']);
      if (realUrl.isEmpty) {
        final seen = box.letters.map(latin1.decode).join();
        expect(seen, isNot(contains('playtime')));
      }
      expect(await relay.check(), greaterThan(0));
      expect(relay.line(), contains(':'));

      relay.patch({'remote_relay_actions': false, 'remote_relay_login': false, 'remote_relay_log': false});
      expect(saved['remote_relay_log'], isFalse);
      for (final (path, body) in [
        ('action', {'action': 'playtime_stop'}),
        ('steam_login', null),
        ('log', null),
      ]) {
        final (s, c) = await ask(path, body);
        expect(s, 403);
        expect(c['error'], isNotEmpty);
      }
      expect(bridge.done.length, 1);
      expect((await ask('status')).$1, 200);
      await expectLater(relayCall(way, 'another-secret-0123456789', 'GET', '/api/v1/status'), _fails('key'));
      await expectLater(relayCall(RelayWay(url: way.url, access: newRelayKey(), key: key), _secret, 'GET', '/api/v1/ping'),
          _fails('gone'));

      relay.patch({'remote_relay': false});
      expect(relay.state, 'off');
      if (realUrl.isEmpty) {
        await _until(() => box.line == null);
        await expectLater(ask('status'), _fails('offline'));
      }
      expect(RelayWay.from(relay.answer(true)), isNull);
    });

    test('a wrong clock is corrected once and an old letter is not carried out twice', () async {
      var now = DateTime.now().add(const Duration(hours: 1)), asked = 0;
      final post = RelayPostman(clock: () => now, ask: (_, _, _, _) async => (200, {'n': ++asked}));
      final slow = RemoteRelay(server: () => server, save: (_) {}, log: log.add, postman: post);
      addTearDown(slow.dispose);
      slow.setOptions(relay.options); // takes the place of the other line
      await _until(() => slow.state == 'on' && relay.state == 'error');
      expect(relay.line(), rlT('rl_err_replaced'));
      final way = RelayWay.from(slow.answer(true))!;
      int? offset;
      final (status, _) = await relayCall(way, _secret, 'GET', '/api/v1/ping', onClock: (o) => offset = o);
      expect(status, 200);
      expect(offset, inInclusiveRange(3590, 3610));

      now = DateTime.now();
      final keys = RelayKeys.of(key, _secret), t = now.millisecondsSinceEpoch ~/ 1000, home = RelayHome.of(server);
      Future<Map<String, dynamic>> give(Uint8List letter) async =>
          openLetter(keys.down, (await post.answer(letter, slow.options, home))!, relayReplyTo(letter));
      final letter = sealLetter(keys.up, {'v': 1, 't': t, 'm': 'GET', 'p': '/api/v1/ping'}, relayAsk);
      expect((await give(letter))['s'], 200);
      expect((await give(letter))['s'], 409);
      final before = asked;
      for (final (m, p) in [('PUT', '/api/v1/ping'), ('GET', '/index.html'), ('GET', '/api/v1/../x'), ('GET', 7)]) {
        expect((await give(sealLetter(keys.up, {'v': 1, 't': t, 'm': m, 'p': p}, relayAsk)))['s'], 400);
      }
      expect(asked, before);
    });
  });

  test('the setup puts the box into the account', () async {
    final asked = <(String, String, String)>[];
    final http = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    addTearDown(() => http.close(force: true));
    var deny = 0;
    http.listen((req) async {
      final body = await utf8.decodeStream(req), path = req.uri.path;
      asked.add((req.method, path, body));
      expect(req.headers.value('authorization'), 'Bearer ${'t' * 40}');
      final status = deny != 0 ? deny : (req.method == 'GET' && path.endsWith('/subdomain') ? 404 : 200);
      req.response.statusCode = status;
      req.response.write(jsonEncode({
        'errors': status == 200 ? [] : [{'code': 10000, 'message': 'Authentication error'}],
        'result': status != 200
            ? null
            : path == '/accounts'
                ? [{'id': 'acc1'}]
                : path.endsWith('/scripts')
                    ? []
                    : {'subdomain': 'sia-me'},
      }));
      await req.response.close();
    });
    final steps = <int>[], base = 'http://127.0.0.1:${http.port}';
    var tries = 0;
    Future<Map<String, dynamic>> go(String token) => setUpRelay(token, '', steps.add,
        base: base, ready: (_, _) async => ++tries > 1, wait: Duration.zero);
    final got = await go(' Bearer ${'t' * 40} ');
    expect(steps, [1, 2, 3]);
    expect(got['remote_relay_url'], matches(RegExp(r'^https://steam-idle-relay-[a-z0-9]{5}\.sia-me\.workers\.dev$')));
    expect(relayOptions(got)['remote_relay_key'], got['remote_relay_key']);
    final upload = asked.firstWhere((a) => a.$1 == 'PUT' && a.$2.contains('/scripts/')).$3;
    expect(upload, contains('new_sqlite_classes'));
    expect(upload, contains(relayPhoneAccess('${got['remote_relay_access']}')));
    expect(upload, isNot(contains('${got['remote_relay_key']}'))); // Cloudflare never gets the key of the letters
    expect(upload, contains('class RelayBox'));
    Matcher fails(String code) => throwsA(isA<SetupError>().having((e) => e.code, 'code', code));
    await expectLater(go('short'), fails('token'));
    deny = 403;
    await expectLater(go('t' * 40), fails('rights'));
    deny = 401;
    await expectLater(go('t' * 40), fails('token'));
  });

  test('the Tailscale check names the missing piece', () async {
    Future<List<String>> run(Map<String, dynamic> status, {String program = 'x', bool open = true, int? port = 8765}) async => [
          for (final (ok, key, _) in await tailscaleCheck(port,
              program: () => program, status: (_) async => status, reach: (_, _) async => open))
            '${ok ? '+' : '-'}$key',
        ];
    Map<String, dynamic> net(bool phone) => {
          'BackendState': 'Running',
          'Self': {'TailscaleIPs': ['100.87.1.2']},
          'Peer': {'a': {'OS': 'iOS', 'HostName': 'iPhone', 'Online': phone, 'LastSeen': '2026-12-21T10:00:00Z'}},
        };
    expect(await run({}, program: ''), ['-rl_ts_missing']);
    expect(await run({'BackendState': 'Stopped'}), ['-rl_ts_off']);
    expect(await run(net(false), open: false), ['+rl_ts_on', '-rl_ts_no_server', '-rl_ts_phone_off']);
    expect(await run(net(true)), ['+rl_ts_on', '+rl_ts_server', '+rl_ts_phone_on', '+rl_ts_scan']);
    expect(await run({...net(true), 'Peer': null}), ['+rl_ts_on', '+rl_ts_server', '-rl_ts_no_phone']);
  });

  testWidgets('the settings card', (tester) async {
    final saved = <String, dynamic>{}, opened = <String>[];
    String? given;
    final relay = RemoteRelay(
      server: () => null,
      save: saved.addAll,
      log: (_) {},
      setUp: (token, _, step) async {
        given = token;
        if (token == 'bad') throw const SetupError('rights');
        step(3);
        return {'remote_relay_url': 'https://a.b.workers.dev', 'remote_relay_access': 'A' * 43, 'remote_relay_key': 'E' * 43};
      },
    );
    addTearDown(relay.dispose);
    await tester.binding.setSurfaceSize(const Size(700, 1700));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: Column(children: [
            RelayWayLine(palette: AppPalette.of(AppStylePreset.steamNeon), relay: relay),
            PhoneRelayCard(
                palette: AppPalette.of(AppStylePreset.steamNeon), relay: relay, confirm: (_) async => true, openUrl: opened.add),
          ]),
        ),
      ),
    ));
    Finder at(String key) => find.byKey(ValueKey(key));
    expect(tester.widget<Text>(at('relay_way')).data, rlT('rl_now_never'));
    expect(tester.widget<Checkbox>(at('remote_relay')).onChanged, isNull);
    await tester.tap(at('relay_token_page'));
    expect(opened.single, startsWith('https://dash.cloudflare.com/profile/api-tokens?'));
    await tester.enterText(at('relay_token'), 'bad');
    await tester.tap(at('relay_set_up'));
    await tester.pump();
    expect(find.text(rlT('rl_setup_rights', {'error': ''})), findsOneWidget);
    await tester.enterText(at('relay_token'), 'good');
    await tester.tap(at('relay_set_up'));
    await tester.pump();
    expect(given, 'good');
    await tester.pump();
    expect(at('relay_token'), findsNothing); // set up: the steps are out of the way
    expect(saved['remote_relay'], isTrue);
    expect(saved.values, isNot(contains('good')));
    expect(find.text(rlT('rl_state_home')), findsOneWidget);
    relay.postman.last = DateTime.now();
    await tester.pump(const Duration(seconds: 3));
    expect(tester.widget<Text>(at('relay_way')).data, rlT('rl_now', {'ways': 'Cloudflare'}));
    relay.postman.last = DateTime.now().subtract(const Duration(hours: 1));
    expect(relay.wayLine(), contains('Cloudflare'));
    expect(relay.wayLine(), isNot(rlT('rl_now', {'ways': 'Cloudflare'})));
    await tester.tap(at('remote_relay_actions'));
    expect(saved['remote_relay_actions'], isFalse);
    await tester.tap(at('relay_remove'));
    await tester.pump();
    expect(saved['remote_relay_url'], '');
    expect(relay.isSetUp, isFalse);
    expect(tester.takeException(), isNull);
  });

  test('every text is there in English', () {
    L10n.setLanguage('en');
    addTearDown(() => L10n.setLanguage('de'));
    for (final key in kRelayDe.keys) {
      expect(rlT(key), isNot(kRelayDe[key]), reason: key);
    }
  });

  testWidgets('the address in the QR code stays until another one is confirmed', (tester) async {
    const found = [
      RemoteAddress('192.168.0.5', 'lan', RemoteAddressKind.home),
      RemoteAddress('100.70.1.2', 'ts', RemoteAddressKind.tailscale),
    ];
    expect(RemoteServer.usedAddress(found, ''), 0);
    expect(RemoteServer.usedAddress(found, '100.70.1.2'), 1);
    expect(RemoteServer.usedAddress(found, '100.99.9.9'), 1);
    expect(RemoteServer.usedAddress(found, '8.8.8.8'), 0);
    expect(RemoteServer.usedAddress(const [], '8.8.8.8'), -1);
    expect([for (final x in [' 10.0.0.3 ', null, '1.2.3', '1.2.3.256', '01.2.3.4']) RemoteServer.plainIp(x)],
        ['10.0.0.3', '', '', '', '']);
    var yes = false;
    final asked = <String>[], chosen = <String>[];
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: PhoneAddressPicker(
          palette: AppPalette.of(AppStylePreset.steamNeon),
          addresses: found,
          used: 0,
          label: (a) => a.ip,
          confirm: (message) async {
            asked.add(message);
            return yes;
          },
          onChosen: chosen.add,
        ),
      ),
    ));
    await tester.tap(find.byKey(const ValueKey('phone_address_0')));
    await tester.tap(find.byKey(const ValueKey('phone_address_1')));
    await tester.pump();
    expect(asked.single, allOf(contains('192.168.0.5'), contains('100.70.1.2')));
    expect(chosen, isEmpty);
    yes = true;
    await tester.tap(find.byKey(const ValueKey('phone_address_1')));
    await tester.pump();
    expect(chosen, ['100.70.1.2']);
  });
}

class _RealHttp extends HttpOverrides {}
