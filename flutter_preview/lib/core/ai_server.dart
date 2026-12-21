import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data' show BytesBuilder;

import 'mcp_core.dart';
import 'mcp_tools.dart';
import 'remote_server.dart';

/// AI assistants: the MCP endpoint `http://127.0.0.1:<port>/mcp`, v3.9.9 (port of `ai_server.py`).
///
/// * Listens on 127.0.0.1 only, so nothing on the network can reach it.
/// * Needs its own key (`Authorization: Bearer <ai key>`), not the phone's pairing code.
/// * Requests with a foreign `Host` or `Origin` are refused, so a web page cannot misuse it.
const int kAiDefaultPort = 8766;
const int kAiMaxBody = 1000000;
const String kAiSelfTest = 'self-test';
const List<String> _localHosts = ['127.0.0.1', 'localhost', '[::1]', '::1'];

/// "sia_" and 32 URL-safe characters: long enough that guessing is pointless.
String generateAiKey() {
  final r = math.Random.secure();
  return 'sia_${base64Url.encode(List.generate(24, (_) => r.nextInt(256)))}';
}

String maskAiKey(String key) =>
    key.length > 12 ? '${key.substring(0, 6)}${'•' * 10}${key.substring(key.length - 4)}' : '•' * 8;

String aiEndpoint(int port) => 'http://127.0.0.1:$port/mcp';

bool aiHostAllowed(String? header) {
  final host = (header ?? '').trim().toLowerCase();
  if (host.isEmpty) return true; // HTTP/1.0 clients; the socket is loopback-only anyway
  if (host.startsWith('[')) return _localHosts.contains('${host.split(']').first}]');
  return _localHosts.contains(':'.allMatches(host).length == 1 ? host.split(':').first : host);
}

/// No Origin (desktop apps, curl) is fine; a web page must come from this PC itself.
bool aiOriginAllowed(String? origin) {
  if (origin == null || origin.isEmpty) return true;
  final m = RegExp(r'^(https?)://(\[[^\]]+\]|[^:/]+)(:\d+)?/?$').firstMatch(origin.trim().toLowerCase());
  return m != null && _localHosts.contains(m[2]);
}

bool _sameKey(String given, String expected) {
  final a = utf8.encode(given), b = utf8.encode(expected);
  if (b.isEmpty) return false;
  var diff = a.length ^ b.length;
  for (var i = 0; i < b.length; i++) {
    diff |= (i < a.length ? a[i] : 0) ^ b[i];
  }
  return diff == 0;
}

/// Knocks at the own door like an AI app would: (ok, number of tools or the reason).
Future<(bool, String)> aiSelfTest(int port, String key) async {
  final client = HttpClient()
    ..connectionTimeout = const Duration(seconds: 5)
    ..findProxy = (_) => 'DIRECT';
  try {
    final req = await client.postUrl(Uri.parse(aiEndpoint(port)));
    req.headers
      ..contentType = ContentType.json
      ..set('Authorization', 'Bearer $key')
      ..set('X-Sia-Client', kAiSelfTest);
    req.write(jsonEncode({'jsonrpc': '2.0', 'id': 1, 'method': 'tools/list'}));
    final res = await req.close().timeout(const Duration(seconds: 5));
    final body = await utf8.decodeStream(res).timeout(const Duration(seconds: 5));
    if (res.statusCode != 200) return (false, 'HTTP ${res.statusCode}');
    return (true, '${(((jsonDecode(body) as Map)['result'] as Map)['tools'] as List).length}');
  } catch (e) {
    return (false, '${e.runtimeType}');
  } finally {
    client.close(force: true);
  }
}

class AiServer {
  AiServer({
    required RemoteBridge bridge,
    required this.version,
    required bool Function() controlAllowed,
    List<String> Function()? blocked,
    int Function()? maxPage,
    String Function()? language,
    Future<String?> Function(String file)? page,
  }) : _bridge = bridge {
    core = McpCore(bridge,
        version: version,
        controlAllowed: controlAllowed,
        events: feed.since,
        blocked: blocked,
        maxPage: maxPage,
        language: language,
        page: page);
  }

  final RemoteBridge _bridge;
  final String version;
  final RemoteEventFeed feed = RemoteEventFeed();
  late final McpCore core;

  int maxFailures = kAiLimits['ai_lock_tries']!.$3;
  int lockoutSeconds = kAiLimits['ai_lock_seconds']!.$3;

  /// "Claude Desktop 1.2" – shown in the settings.
  String lastClient = '';
  DateTime? lastSeen;

  /// "claude-plugin/1.0.0" when the Claude plugin/extension was here.
  String lastBridge = '';
  DateTime? bridgeSeen;

  HttpServer? _server;
  Timer? _watch;
  String _key = '';
  int _failures = 0;
  final Stopwatch _clock = Stopwatch()..start();
  Duration _lockedUntil = Duration.zero;

  bool get running => _server != null;
  int get port => _server?.port ?? 0;

  /// Starts (or restarts). Throws a [SocketException] when the port is taken.
  Future<void> start(int port, String key) async {
    await stop();
    _key = key;
    _failures = 0;
    _lockedUntil = Duration.zero;
    final server = await HttpServer.bind(InternetAddress.loopbackIPv4, port, shared: false);
    server.idleTimeout = const Duration(seconds: 60);
    _server = server;
    server.listen((req) => unawaited(_handle(req)), onError: (_) {});
    _watch = Timer.periodic(const Duration(seconds: 5), (_) {
      try {
        feed.observe(_bridge.remoteStatus());
      } catch (_) {
        // Interface busy: next tick.
      }
    });
  }

  Future<void> stop() async {
    _watch?.cancel();
    _watch = null;
    final s = _server;
    _server = null;
    if (s != null) await s.close(force: true);
  }

  /// 200 ok, 401 wrong key, 429 locked (too many wrong keys). Loopback only, so one counter.
  int checkAuth(String header) {
    if (_clock.elapsed < _lockedUntil) return 429;
    final given = header.toLowerCase().startsWith('bearer ') ? header.substring(7).trim() : '';
    if (_sameKey(given, _key)) {
      _failures = 0;
      return 200;
    }
    if (++_failures >= maxFailures) {
      _lockedUntil = _clock.elapsed + Duration(seconds: lockoutSeconds);
      _failures = 0;
    }
    return 401;
  }

  Future<void> _send(HttpRequest req, int status, [Object? json, Map<String, String> extra = const {}]) async {
    final res = req.response..statusCode = status;
    res.headers
      ..set('Cache-Control', 'no-store')
      ..set('X-Content-Type-Options', 'nosniff');
    extra.forEach(res.headers.set);
    if (json == null) {
      res.contentLength = 0;
    } else {
      final body = utf8.encode(jsonEncode(json));
      res.headers.contentType = ContentType('application', 'json', charset: 'utf-8');
      res.contentLength = body.length;
      if (req.method != 'HEAD') res.add(body);
    }
    await res.close();
  }

  /// The body, or null when it is too big. The rest of a too big one is read and thrown away (up to a
  /// limit): hanging up in the middle would cost the sender the answer – Windows drops it then.
  static Future<String?> _readBody(HttpRequest req) async {
    final buf = BytesBuilder(copy: false);
    var size = 0;
    await for (final chunk in req) {
      size += chunk.length;
      if (size > kAiMaxBody * 8) return null;
      if (size <= kAiMaxBody) buf.add(chunk);
    }
    return size > kAiMaxBody ? null : utf8.decode(buf.takeBytes(), allowMalformed: true);
  }

  Future<void> _handle(HttpRequest req) async {
    try {
      String? header(String name) => req.headers[name]?.first;
      if (!aiHostAllowed(header('host')) || !aiOriginAllowed(header('origin'))) {
        return await _send(req, 403, {'error': 'forbidden origin'});
      }
      final path = req.uri.path;
      if (req.method != 'POST') {
        // No server-to-client stream and no sessions: every answer comes with its request.
        if (path == '/mcp' || req.method != 'GET') return await _send(req, 405, null, {'Allow': 'POST'});
        return path == '/' || path == '/health'
            ? await _send(req, 200, {'name': mcpData['serverName'], 'version': version, 'mcp': '/mcp'})
            : await _send(req, 404, {'error': 'not found'});
      }
      if (path != '/mcp') return await _send(req, 404, {'error': 'not found'});
      switch (checkAuth(header('authorization') ?? '')) {
        case 429:
          return await _send(req, 429, {'error': 'too many wrong keys, wait a minute'});
        case 401:
          return await _send(
              req, 401, {'error': 'wrong or missing key'}, {'WWW-Authenticate': 'Bearer realm="steam-idle"'});
      }
      final raw = await _readBody(req);
      if (raw == null) return await _send(req, 413, {'error': 'bad body'});
      if (raw.isEmpty) return await _send(req, 400, {'error': 'bad body'});
      final Object? payload;
      try {
        payload = jsonDecode(raw);
      } on FormatException {
        return await _send(req, 400, {
          'jsonrpc': '2.0',
          'id': null,
          'error': {'code': -32700, 'message': 'parse error'}
        });
      }
      final wrong = headerProblem(payload, header);
      if (wrong != null) return await _send(req, 400, wrong);
      _remember(payload, header('x-sia-client') ?? '');
      final answer = await core.handlePayload(payload);
      await _send(req, answer == null ? 202 : mcpHttpStatus(payload, answer), answer);
    } catch (_) {
      // Never crash the app, never leak details.
      try {
        await _send(req, 500, {'error': 'internal error'});
      } catch (_) {}
    }
  }

  void _remember(Object? payload, String bridge) {
    if (bridge == kAiSelfTest) return; // the program asking itself is no AI app
    lastSeen = DateTime.now();
    if (RegExp(r'^claude-plugin/[0-9.]{1,20}$').hasMatch(bridge)) {
      lastBridge = bridge;
      bridgeSeen = lastSeen;
    }
    if (payload is! Map || payload['params'] is! Map) return;
    final params = payload['params'] as Map;
    final info = payload['method'] == 'initialize'
        ? params['clientInfo']
        : (modernVersion(payload) != null ? (params['_meta'] as Map)[kMetaClient] : null);
    if (info is! Map) return;
    String cut(Object? v, int n) => '${v ?? ''}'.substring(0, math.min(n, '${v ?? ''}'.length));
    lastClient = '${cut(info['title'] ?? info['name'], 60)} ${cut(info['version'], 20)}'.trim();
  }
}
