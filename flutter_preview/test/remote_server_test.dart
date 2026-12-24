import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/remote_server.dart';
import 'package:steam_idle_preview/core/remote_web_assets.dart';

class _FakeBridge implements RemoteBridge {
  @override
  Map<String, dynamic> remotePush(bool encrypted) => {'enabled': true, 'topic': encrypted ? 'sia-a' : ''};

  @override
  Map<String, dynamic> remoteSteamLogin(bool encrypted) =>
      {'state': 'code', 'url': encrypted ? 'https://s.team/q/1/2' : ''};

  final List<String> actions = [];

  @override
  Map<String, dynamic> remoteStatus() => {
        'playtime': {'running': true, 'slots': 29},
      };

  @override
  Map<String, dynamic> remoteList(String list, String filter, String query, int offset, int limit) =>
      remotePage([
        for (var i = 0; i < 120; i++) {'appid': i, 'name': 'Game $i', 'list': list, 'filter': filter, 'q': query}
      ], offset, limit);

  @override
  List<String> remoteLog(int n) => List.generate(n, (i) => 'line $i');

  @override
  Future<Map<String, dynamic>> remoteAction(String action, Map<String, dynamic> body) async {
    actions.add(action);
    if (action == 'boom') return {'ok': false, 'error': 'nope'};
    return {'ok': true, 'message': 'done $action'};
  }
}

void main() {
  late _FakeBridge bridge;
  late RemoteServer server;
  late HttpClient client;
  const token = 'ABCD2345';

  Future<(int, dynamic)> call(String method, String path, {String? auth, Object? body}) async {
    final req = await client.openUrl(method, Uri.parse('http://127.0.0.1:${server.port}$path'));
    if (auth != null) req.headers.set(HttpHeaders.authorizationHeader, 'Bearer $auth');
    if (body != null) {
      req.headers.contentType = ContentType.json;
      req.write(jsonEncode(body));
    }
    final res = await req.close();
    final text = await utf8.decoder.bind(res).join();
    dynamic decoded;
    try {
      decoded = jsonDecode(text);
    } catch (_) {
      decoded = text;
    }
    return (res.statusCode, decoded);
  }

  setUp(() async {
    bridge = _FakeBridge();
    server = RemoteServer(bridge: bridge, appKind: 'flutter', version: '3.0.0', maxFailures: 3);
    await server.start(port: 0, token: token, address: InternetAddress.loopbackIPv4);
    client = HttpClient();
  });

  tearDown(() async {
    client.close(force: true);
    await server.stop();
  });

  test('serves the page, icon and manifest without a code', () async {
    final (s1, page) = await call('GET', '/');
    expect(s1, 200);
    expect(page, kRemoteIndexHtml);
    final (s2, manifest) = await call('GET', '/manifest.webmanifest');
    expect(s2, 200);
    expect(manifest['display'], 'standalone');
    final (s3, ping) = await call('GET', '/api/v1/ping');
    expect(s3, 200);
    expect(ping['version'], '3.0.0');
  });

  test('API needs the code; typed in any form it works', () async {
    final (s1, _) = await call('GET', '/api/v1/status');
    expect(s1, 401);
    final (s2, status) = await call('GET', '/api/v1/status', auth: 'abcd-2345');
    expect(s2, 200);
    expect(status['app'], 'flutter');
    expect(status['playtime']['slots'], 29);
  });

  test('too many wrong codes lock the address out', () async {
    for (var i = 0; i < 3; i++) {
      final (s, _) = await call('GET', '/api/v1/status', auth: 'WRONG');
      expect(s, 401);
    }
    final (s, _) = await call('GET', '/api/v1/status', auth: token);
    expect(s, 429);
  });

  test('lists are paged and actions reach the app', () async {
    final (s1, page) = await call('GET', '/api/v1/games?list=achievements&filter=open&q=x&offset=100&limit=50', auth: token);
    expect(s1, 200);
    expect(page['total'], 120);
    expect((page['items'] as List).length, 20);
    expect(page['items'][0]['list'], 'achievements');
    final (s2, _) = await call('GET', '/api/v1/games?list=evil', auth: token);
    expect(s2, 400);
    final (s3, r) = await call('POST', '/api/v1/action', auth: token, body: {'action': 'playtime_start'});
    expect(s3, 200);
    expect(r['message'], 'done playtime_start');
    final (s4, _) = await call('POST', '/api/v1/action', auth: token, body: {'action': 'boom'});
    expect(s4, 400);
    expect(bridge.actions, ['playtime_start', 'boom']);
    final (s5, log) = await call('GET', '/api/v1/log?n=5', auth: token);
    expect(s5, 200);
    expect((log['lines'] as List).length, 5);
  });

  test('events endpoint, CORS preflight and capabilities', () async {
    final (s1, ev) = await call('GET', '/api/v1/events?since=0', auth: token);
    expect(s1, 200);
    expect(ev['seq'], 0);
    final (s2, _) = await call('OPTIONS', '/api/v1/status');
    expect(s2, 204);
    final (_, ping) = await call('GET', '/api/v1/ping');
    expect(ping['api'], 1);
    expect(ping['capabilities'], contains('action:game_toggle'));
  });

  test('status snapshots become events (same kinds as Python)', () {
    final feed = RemoteEventFeed();
    final idle = {
      'playtime': {'running': false, 'open': 5},
      'achievements': {'running': false, 'open_games': 3},
      'free': {'running': false, 'waiting': 9, 'claimed_session': 0},
      'active': <Map<String, dynamic>>[],
    };
    expect(feed.observe(idle), isEmpty);
    final running = {
      'playtime': {'running': true, 'open': 5},
      'achievements': {'running': false, 'open_games': 3},
      'free': {'running': true, 'waiting': 9, 'claimed_session': 2},
      'active': [
        {'mode': 'playtime', 'appid': 10, 'name': 'Alpha', 'progress': 0.99}
      ],
    };
    expect(feed.observe(running).map((e) => e['kind']), ['playtime_started', 'free_started', 'free_claimed']);
    final done = {
      'playtime': {'running': false, 'open': 0},
      'achievements': {'running': false, 'open_games': 3},
      'free': {'running': false, 'waiting': 4, 'claimed_session': 2},
      'active': <Map<String, dynamic>>[],
    };
    final evs = feed.observe(done);
    expect(evs.map((e) => e['kind']), ['playtime_finished', 'free_stopped', 'game_finished']);
    expect(evs.last['name'], 'Alpha');
    expect((feed.since(4)['events'] as List).first['kind'], 'free_stopped');
  });

  test('the status says why a mode waits (v4.3.5)', () {
    String reason(String mode, {bool own = false, Set<String> other = const {}, Set<String> plan = const {}}) =>
        pauseReason(mode, ownPlay: own, other: other, schedule: plan);
    expect(reason('playtime'), '');
    expect(reason('playtime', other: {'playtime'}), 'other_device');
    expect(reason('achievements', other: {'playtime'}), '');
    expect(reason('playtime', plan: {'playtime'}), 'schedule');
    expect(reason('playtime', own: true, other: {'playtime'}, plan: {'playtime'}), 'own_play');
  });

  test('pairing codes', () {
    final t = RemoteToken.generate();
    expect(t.length, 8);
    expect(RegExp(r'[01ILO]').hasMatch(t), isFalse);
    expect(RemoteToken.pretty('abcdefgh'), 'ABCD-EFGH');
    expect(RemoteToken.matches(' abcd efgh', 'ABCDEFGH'), isTrue);
    expect(RemoteToken.matches('', ''), isFalse);
    expect(RemoteServer.kindOf('100.101.2.3'), RemoteAddressKind.tailscale);
    expect(RemoteServer.kindOf('192.168.178.20'), RemoteAddressKind.home);
    expect(RemoteServer.kindOf('8.8.8.8'), RemoteAddressKind.other);
  });
}
