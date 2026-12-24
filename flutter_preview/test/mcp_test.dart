import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/ai_panel.dart';
import 'package:steam_idle_preview/core/ai_server.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/master_key.dart';
import 'package:steam_idle_preview/core/mcp_core.dart';
import 'package:steam_idle_preview/core/mcp_setup.dart';
import 'package:steam_idle_preview/core/mcp_tools.dart';
import 'package:steam_idle_preview/core/remote_server.dart';
import 'package:steam_idle_preview/theme.dart';

class _FakeBridge implements RemoteBridge {
  @override
  Map<String, dynamic> remotePush(bool encrypted) => {'enabled': true, 'topic': encrypted ? 'sia-a' : ''};

  @override
  Map<String, dynamic> remoteSteamLogin(bool encrypted) =>
      {'state': 'code', 'url': encrypted ? 'https://s.team/q/1/2' : ''};

  final List<(String, Map<String, dynamic>)> actions = [];
  final rows = [
    {'appid': 10, 'name': 'Alpha', 'state': 'queued', 'hours': 1.5, 'progress': 0.9, 'ach_total': 10, 'ach_unlocked': 4, 'ach_tab': 'open'},
    {'appid': 20, 'name': 'Beta', 'state': 'done', 'hours': 9.0, 'progress': 1.0, 'ach_total': 5, 'ach_unlocked': 5, 'ach_tab': 'done'},
    {'appid': 30, 'name': 'Gamma', 'state': 'running', 'hours': 0.2, 'progress': 0.1, 'ach_total': -1, 'ach_unlocked': 0, 'ach_tab': 'open'},
  ];

  @override
  Map<String, dynamic> remoteStatus() => {'library': 3, 'playtime': {'running': true}};

  @override
  Map<String, dynamic> remoteList(String list, String filter, String query, int offset, int limit) => remotePage([
        for (final r in rows)
          if ('${r['name']} ${r['appid']}'.toLowerCase().contains(query.toLowerCase())) r
      ], offset, limit);

  @override
  List<String> remoteLog(int n) => ['ok', 'api_key=ABCDEF0123456789ABCDEF0123456789', 'steamLoginSecure=7656%7C%7Cabcdef'];

  @override
  Future<Map<String, dynamic>> remoteAction(String action, Map<String, dynamic> body) async {
    actions.add((action, body));
    if (action == 'achievements_start' && body['confirm'] != true) return {'ok': false, 'error': 'confirm required'};
    return {'ok': true, 'message': 'done $action'};
  }
}

const _key = 'sia_testkey_0123456789';
Map<String, dynamic> _rpc(String method, [Map<String, dynamic>? params]) =>
    {'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': ?params};
Map<String, dynamic> _modern(String method, [Map<String, dynamic> params = const {}, String version = '2026-07-28']) =>
    _rpc(method, {
      ...params,
      '_meta': {
        kMetaVersion: version,
        kMetaClient: {'name': 'Claude', 'version': '9'}
      }
    });

void main() {
  late _FakeBridge bridge;
  late Directory dir;
  var control = false;
  var blocked = <String>[];
  var pages = <String>[];
  setUp(() {
    bridge = _FakeBridge();
    control = false;
    blocked = [];
    pages = [];
    dir = Directory.systemTemp.createTempSync('sia_mcp_');
    MasterKey.setKeyDir(dir.path);
  });
  tearDown(() {
    MasterKey.setKeyDir(null);
    dir.deleteSync(recursive: true);
  });

  McpCore core({int page = 200}) => McpCore(bridge,
      version: '9.9.9',
      controlAllowed: () => control,
      events: (s) => {'seq': s, 'events': []},
      blocked: () => blocked,
      maxPage: () => page,
      page: (file) async {
        pages.add(file);
        return file == 'FAQ.md' ? null : '# $file';
      });

  Future<(Object?, bool)> tool(McpCore c, String name, [Map<String, dynamic> args = const {}]) async {
    final res = (await c.handle(_rpc('tools/call', {'name': name, 'arguments': args})))!['result'] as Map;
    final text = ((res['content'] as List).first as Map)['text'] as String;
    return (res['isError'] == true ? text : (text.startsWith('{') ? jsonDecode(text) : text), res['isError'] == true);
  }

  group('protocol', () {
    test('old clients: initialize, notifications, batch', () async {
      final c = core();
      final init = (await c.handle(_rpc('initialize', {'protocolVersion': '2025-06-18'})))!['result'] as Map;
      expect(init['protocolVersion'], '2025-06-18');
      expect(init.containsKey('resultType'), isFalse);
      expect(await c.handle({'jsonrpc': '2.0', 'method': 'notifications/initialized'}), isNull);
      expect((await c.handlePayload([_rpc('ping'), {'jsonrpc': '2.0', 'method': 'x'}])) as List, hasLength(1));
      expect(((await c.handle(_rpc('nope')))!['error'] as Map)['code'], -32601);
      expect(((await c.handle('text'))!['error'] as Map)['code'], -32600);
    });

    test('2026-07-28: discover, metadata, unknown version, removed methods', () async {
      final c = core();
      final d = (await c.handle(_modern('server/discover')))!['result'] as Map;
      expect(d['supportedVersions'], ['2026-07-28']);
      expect(d['resultType'], 'complete');
      expect(d['cacheScope'], 'private');
      expect((d['_meta'] as Map).containsKey(kMetaServer), isTrue);
      final bad = (await c.handle(_modern('tools/list', {}, '2031-01-01')))!['error'] as Map;
      expect(bad['code'], kUnsupportedVersion);
      expect((bad['data'] as Map)['requested'], '2031-01-01');
      expect(((await c.handle(_modern('initialize')))!['error'] as Map)['code'], -32601);
      expect(((await c.handle(_modern('resources/read', {'uri': 'sia://x'})))!['error'] as Map)['code'], -32602);
      expect(((await c.handle(_rpc('resources/read', {'uri': 'sia://x'})))!['error'] as Map)['code'], -32002);
    });

    test('headers must repeat the body, also as base64', () {
      final msg = _modern('tools/call', {'name': 'Größe'});
      final h = {'MCP-Protocol-Version': '2026-07-28', 'Mcp-Method': 'tools/call',
        'Mcp-Name': '=?base64?${base64Encode(utf8.encode('Größe'))}?='};
      expect(headerProblem(msg, (n) => h[n]), isNull);
      h['Mcp-Name'] = '=?base64?###?=';
      expect((headerProblem(msg, (n) => h[n])!['error'] as Map)['code'], kHeaderMismatch);
      h.remove('Mcp-Name');
      expect(headerProblem(msg, (n) => h[n]), isNotNull);
      expect(headerProblem(_rpc('tools/list'), (_) => null), isNull);
    });
  });

  group('tools', () {
    test('reading works without control, sorting and filters like Python', () async {
      final c = core();
      expect((await tool(c, 'get_status')).$1, containsPair('ai_control_allowed', false));
      expect((await tool(c, 'get_status')).$1, containsPair('language', 'en'));
      List names(Object? r) => [for (final i in (r as Map)['items'] as List) (i as Map)['name']];
      expect(names((await tool(c, 'search_games', {'sort_by': 'hours_desc'})).$1), ['Beta', 'Alpha', 'Gamma']);
      expect(names((await tool(c, 'search_games', {'list': 'achievements', 'state': 'open'})).$1), ['Alpha', 'Gamma']);
      expect(names((await tool(c, 'search_games', {'min_open_achievements': 1})).$1), ['Alpha']);
      final page = (await tool(c, 'search_games', {'limit': 2})).$1 as Map;
      expect(page['next_offset'], 2);
      expect((((await tool(c, 'find_game', {'query': '20'})).$1 as Map)['playtime'] as Map)['total'], 1);
      final stats = (await tool(c, 'library_stats')).$1 as Map;
      expect(stats['hours_total'], 10.7);
      expect(stats['achievements_unlocked'], 9);
      expect(((stats['closest_to_done'] as List).first as Map)['name'], 'Alpha');
      expect((await tool(c, 'search_games', {'list': 'nope'})).$2, isTrue);
    });

    test('control is off by default; achievements need confirm', () async {
      final c = core();
      expect(await tool(c, 'start_mode', {'mode': 'playtime'}), (mcpData['controlOff'], true));
      expect(bridge.actions, isEmpty);
      control = true;
      expect((await tool(c, 'start_mode', {'mode': 'playtime'})).$2, isFalse);
      expect(bridge.actions.single.$2['source'], 'ai');
      expect((await tool(c, 'start_mode', {'mode': 'achievements'})).$1, contains('Ask the user first'));
      expect((await tool(c, 'start_mode', {'mode': 'achievements', 'confirm': 'yes'})).$2, isTrue);
      expect((await tool(c, 'start_mode', {'mode': 'achievements', 'confirm': true})).$2, isFalse);
      expect((await tool(c, 'set_playtime_slots', {'value': 99})).$2, isTrue);
      expect((await tool(c, 'toggle_game', {'appid': 0})).$2, isTrue);
    });

    test('turned-off tools vanish and cannot be reached another way; page size', () async {
      blocked = ['get_status', 'get_help'];
      final c = core(page: 20);
      final tools = ((await c.handle(_rpc('tools/list')))!['result'] as Map)['tools'] as List;
      expect(tools, hasLength(mcpToolNames.length - 2));
      final search = tools.firstWhere((t) => (t as Map)['name'] == 'search_games') as Map;
      expect((((search['inputSchema'] as Map)['properties'] as Map)['limit'] as Map)['maximum'], 20);
      expect((await tool(c, 'get_status')).$2, isTrue);
      final read = (await c.handle(_rpc('resources/read', {'uri': 'sia://status'})))!['result'] as Map;
      expect(jsonEncode(read), isNot(contains('library')));
      expect(((await c.handle(_rpc('resources/list')))!['result'] as Map)['resources'], isEmpty);
      expect(cleanBlockedTools(['toggle_game', 'x', 'get_log']), ['get_log', 'toggle_game']);
    });

    test('secrets never leave through the log', () async {
      final text = jsonEncode((await tool(core(), 'get_log')).$1);
      expect(text, isNot(contains('0123456789ABCDEF')));
      expect(text, isNot(contains('7656')));
      expect(redact('Authorization: Bearer abcdefgh1234'), isNot(contains('abcdefgh1234')));
    });

    test('manual: list, language, unknown language, offline', () async {
      final c = core();
      expect(((await tool(c, 'get_help')).$1 as Map)['pages'], isNotEmpty);
      expect((await tool(c, 'get_help', {'topic': 'playtime', 'language': 'de'})).$1, '# de-Playtime.md');
      await tool(c, 'get_help', {'topic': 'playtime', 'language': 'de'});
      expect(pages, ['de-Playtime.md'], reason: 'loaded once');
      expect((await tool(c, 'get_help', {'topic': 'Playtime', 'language': '../../x'})).$1, '# Playtime.md');
      expect((await tool(c, 'get_help', {'topic': 'FAQ'})).$1, contains(kWikiOnline));
      expect((await tool(c, 'get_help', {'topic': 'zzz'})).$2, isTrue);
    });
  });

  group('server', () {
    late AiServer server;
    setUp(() async {
      server = AiServer(bridge: bridge, version: '9.9.9', controlAllowed: () => control, blocked: () => blocked);
      await server.start(0, _key);
    });
    tearDown(() => server.stop());

    Future<int> post(Object? body, {Map<String, String> headers = const {}, String key = _key, String path = '/mcp'}) =>
        HttpOverrides.runZoned(() async {
          final client = HttpClient();
          try {
            final req = await client.postUrl(Uri.parse('http://127.0.0.1:${server.port}$path'));
            req.headers.set('Authorization', 'Bearer $key');
            headers.forEach(req.headers.set);
            req.write(body is String ? body : jsonEncode(body));
            final res = await req.close();
            await res.drain<void>();
            return res.statusCode;
          } finally {
            client.close(force: true);
          }
        }, createHttpClient: (c) => _RealHttp().createHttpClient(c));

    test('key, host, origin, size and lock', () async {
      expect(await post(_rpc('tools/list')), 200);
      expect(await post(_rpc('tools/list'), headers: {'Origin': 'https://evil.example'}), 403);
      expect(await post(_rpc('tools/list'), headers: {'Origin': 'null'}), 403);
      expect(await post(_rpc('tools/list'), headers: {'Host': 'evil.example'}), 403);
      expect(await post('{'), 400);
      expect(await post('x' * (kAiMaxBody + 1)), 413);
      expect(await post(_rpc('tools/list'), path: '/api/v1/status'), 404);
      expect(await post({'jsonrpc': '2.0', 'method': 'notifications/initialized'}), 202);
      expect(await post(_modern('tools/list')), 400, reason: 'headers missing');
      server.maxFailures = 3;
      for (var i = 0; i < 3; i++) {
        expect(await post(_rpc('tools/list'), key: 'wrong'), 401);
      }
      expect(await post(_rpc('tools/list')), 429);
    });

    test('self test answers and is no visitor', () async {
      final ok = await HttpOverrides.runZoned(() => aiSelfTest(server.port, _key),
          createHttpClient: (c) => _RealHttp().createHttpClient(c));
      expect(ok, (true, '${mcpToolNames.length}'));
      expect(server.lastSeen, isNull);
      expect(aiSteps(ok, server, opened: false).map((s) => s.$1), [AiLamp.ok, AiLamp.off, AiLamp.off]);
      expect(aiSteps(null, server, opened: true)[1].$1, AiLamp.wait);
    });

    test('the Claude extension connects through ai-connection.json', () async {
      final file = await writeAiConnection(server.port, _key);
      if (!Platform.isWindows) expect(file.statSync().modeString(), 'rw-------');
      final node = await Process.start('node', ['../integrations/claude-plugin/server/index.js'],
          environment: {'SIA_KEY_DIR': dir.path});
      final lines = node.stdout.transform(utf8.decoder).transform(const LineSplitter()).asBroadcastStream();
      final first = lines.first;
      node.stdin.writeln(jsonEncode(_rpc('initialize', {
        'protocolVersion': '2025-11-25',
        'clientInfo': {'name': 'Claude', 'version': '1.0'}
      })));
      await node.stdin.flush();
      final res = jsonDecode(await first.timeout(const Duration(seconds: 40))) as Map;
      expect(((res['result'] as Map)['serverInfo'] as Map)['version'], '9.9.9');
      expect(server.lastBridge, startsWith('claude-plugin/'));
      expect(aiSteps((true, '12'), server, opened: true).map((s) => s.$1), everyElement(AiLamp.ok));
      await node.stdin.close();
      node.kill();
      removeAiConnection();
      expect(aiConnectionFile().existsSync(), isFalse);
      // Node's first start on a busy Windows machine takes a while, and the extension itself waits up to 30 s.
    }, timeout: const Timeout(Duration(minutes: 1)),
        skip: Process.runSync('which', ['node'], runInShell: true).exitCode != 0 ? 'no Node here' : false);
  });

  test('keys and texts for other apps', () {
    expect(generateAiKey(), matches(r'^sia_[A-Za-z0-9_-]{32}$'));
    expect(generateAiKey(), isNot(generateAiKey()));
    expect(maskAiKey(_key), isNot(contains('testkey')));
    for (final client in kAiClients.keys) {
      final s = aiSnippet(client, 8766, _key);
      expect(s, allOf(contains('http://127.0.0.1:8766/mcp'), contains('Bearer $_key')), reason: client);
      if (s.startsWith('{')) expect(jsonDecode(s), isA<Map>());
    }
  });

  testWidgets('settings card and connect window, also narrow', (tester) async {
    L10n.setLanguage('de');
    tester.view.physicalSize = const Size(700, 1400);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final ai = AiController(bridge: bridge, version: '9.9.9', log: (_, {warn = false}) {});
    addTearDown(ai.dispose);
    final p = AppPalette.of(AppStylePreset.values.first);
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: AiPanel(ai: ai, p: p, confirm: ({required title, required message, okLabel = ''}) async => false),
        ),
      ),
    ));
    expect(find.byKey(const ValueKey('ai_connect')), findsNothing, reason: 'off by default');
    expect(tester.widget<Switch>(find.byKey(const ValueKey('ai_control_switch'))).onChanged, isNull);
    await tester.runAsync(() async {
      await ai.server.start(0, _key);
      ai
        ..enabled = true
        ..key = _key;
      ai.notifyListeners();
    });
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('ai_control_switch')));
    await tester.pump();
    expect(ai.control, isFalse, reason: 'the question was answered with no');
    await tester.tap(find.byKey(const ValueKey('ai_advanced')));
    await tester.pump();
    for (final name in mcpToolNames) {
      expect(find.byKey(ValueKey('ai_tool_$name')), findsOneWidget);
    }
    await tester.ensureVisible(find.byKey(const ValueKey('ai_connect')));
    await tester.tap(find.byKey(const ValueKey('ai_connect')));
    await tester.pump(const Duration(milliseconds: 400));
    expect(find.byKey(const ValueKey('ai_wiz_open')), findsOneWidget);
    expect(find.text(tr('Claude verbinden')), findsWidgets);
    await tester.tap(find.text(tr('Schließen')));
    await tester.pump(const Duration(milliseconds: 400));
    await tester.pump(const Duration(milliseconds: 400));
    await tester.runAsync(ai.stop);
  });
}

class _RealHttp extends HttpOverrides {}
