import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'mcp_tools.dart';
import 'remote_server.dart';

/// AI assistants: the Model Context Protocol (MCP) part of the program, v3.9.9.
///
/// Port of `mcp_core.py`: same tools, texts and rules (they come from the generated
/// `mcp_tools.dart`), so an AI cannot tell which of the two apps it talks to.
///
/// * Read-only by default. Commands work only while *Allow control* is on.
/// * Unlocking achievements needs `confirm: true` – the AI must ask the user first.
/// * No keys, cookies, pairing codes or other secrets ever leave the program;
///   log lines go through [redact] before they are sent.
const String kMetaVersion = 'io.modelcontextprotocol/protocolVersion';
const String kMetaClient = 'io.modelcontextprotocol/clientInfo';
const String kMetaServer = 'io.modelcontextprotocol/serverInfo';
const int kHeaderMismatch = -32020;
const int kUnsupportedVersion = -32022;
const int kMaxRows = 50000;
const int kMaxDocChars = 40000;
const List<String> kMcpLists = ['playtime', 'achievements', 'free'];
const String kWikiOnline = 'https://github.com/Rheinwolf/steam-idle-automation/wiki';

/// Name, smallest, largest and recommended value of the limits (same as `AI_LIMITS` in config.py).
const Map<String, (int, int, int)> kAiLimits = {
  'ai_max_page': (10, 1000, 200),
  'ai_lock_tries': (3, 100, 10),
  'ai_lock_seconds': (10, 3600, 60),
};

List<Map<String, dynamic>> get _tools => (mcpData['tools'] as List).cast<Map<String, dynamic>>();
List<String> get mcpToolNames => [for (final t in _tools) t['name'] as String];
Set<String> get mcpControlTools => (mcpData['controlTools'] as List).cast<String>().toSet();
String mcpToolTitle(String name) =>
    (_tools.firstWhere((t) => t['name'] == name, orElse: () => const {})['title'] ?? name).toString();

/// Known tool names of the `ai_blocked_tools` setting, in the order of the tool list.
List<String> cleanBlockedTools(Object? value) {
  final given = value is Iterable ? value.map((e) => '$e').toSet() : const <String>{};
  return [
    for (final n in mcpToolNames)
      if (given.contains(n)) n
  ];
}

final List<(RegExp, String Function(Match))> _redactions = [
  (RegExp(r'\b[0-9a-f]{32}\b', caseSensitive: false), (_) => '[hidden-key]'), // Steam Web API key
  (RegExp(r'''\b(bearer)\s+([^\s,;&"']{6,})''', caseSensitive: false), (m) => '${m[1]} [hidden]'),
  (
    RegExp(
        r'''(steamLoginSecure|sessionid|access_token|refresh_token|token|password|passwort|secret|cookie|authorization|api[_ ]?key)(\s*[=:]\s*)([^\s,;&"']{6,})''',
        caseSensitive: false),
    (m) => '${m[1]}${m[2]}[hidden]'
  ),
  (RegExp(r'\beyJ[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]{5,}'), (_) => '[hidden-token]'), // JWT
  (RegExp(r'\b[A-Za-z0-9+/_\-]{48,}={0,2}'), (_) => '[hidden]'), // long base64 blobs
];

String redact(String text) {
  var out = text;
  for (final (rx, repl) in _redactions) {
    out = out.replaceAllMapped(rx, repl);
  }
  return out;
}

/// The protocol version a request names in `_meta` (2026-07-28 and later), null for older clients.
String? modernVersion(Object? msg) {
  final params = msg is Map ? msg['params'] : null;
  final meta = params is Map ? params['_meta'] : null;
  return meta is Map && meta.containsKey(kMetaVersion) ? '${meta[kMetaVersion]}' : null;
}

/// A friendly error that goes back to the AI as the tool's answer (`isError`).
class McpToolError implements Exception {
  McpToolError(this.message);
  final String message;
  @override
  String toString() => message;
}

class _RpcError implements Exception {
  _RpcError(this.code, this.message);
  final int code;
  final String message;
}

Map<String, dynamic> _error(Object? id, int code, String message, [Object? data]) => {
      'jsonrpc': '2.0',
      'id': id,
      'error': {'code': code, 'message': message, 'data': ?data},
    };

double _num(Object? v, [double fallback = 0]) {
  final d = v is num ? v.toDouble() : (v is bool ? (v ? 1.0 : 0.0) : double.tryParse('$v'));
  return d == null || !d.isFinite ? fallback : d;
}

int _openAch(Map row) {
  final total = _num(row['ach_total'], -1).toInt();
  return total > 0 ? math.max(0, total - _num(row['ach_unlocked']).toInt()) : 0;
}

String _pretty(Object? data) => const JsonEncoder.withIndent(' ').convert(data);
Map<String, dynamic> _map(Object? v) => v is Map ? v.cast<String, dynamic>() : <String, dynamic>{};

/// Loads a manual page (`Playtime.md`, `de-Playtime.md`) from the project's GitHub page:
/// first the one of this [version], then the newest. Null when there is none (or no internet).
Future<String?> fetchWikiPage(String file, String version) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 8);
  try {
    for (final ref in ['v$version', 'main']) {
      final uri = Uri.https('raw.githubusercontent.com', '/Rheinwolf/steam-idle-automation/$ref/docs/wiki/$file');
      final res = await (await client.getUrl(uri)).close().timeout(const Duration(seconds: 12));
      if (res.statusCode == 200) return await utf8.decodeStream(res).timeout(const Duration(seconds: 12));
      await res.drain<void>();
    }
  } catch (_) {
    // Offline: the caller names the online manual.
  } finally {
    client.close(force: true);
  }
  return null;
}

/// Answers MCP JSON-RPC messages.
class McpCore {
  McpCore(
    this.bridge, {
    required this.version,
    required this.controlAllowed,
    required this.events,
    List<String> Function()? blocked,
    int Function()? maxPage,
    String Function()? language,
    Future<String?> Function(String file)? page,
  })  : language = language ?? (() => 'en'),
        blocked = blocked ?? (() => const []),
        maxPage = maxPage ?? (() => kAiLimits['ai_max_page']!.$3),
        _page = page ?? ((file) => fetchWikiPage(file, version));

  final RemoteBridge bridge;
  final String version;
  final bool Function() controlAllowed;
  final Map<String, dynamic> Function(int since) events;
  final List<String> Function() blocked;
  final int Function() maxPage;
  final String Function() language;
  final Future<String?> Function(String file) _page;
  final Map<String, String> _pageCache = {};

  static final List<String> _modern = (mcpData['modernVersions'] as List).cast<String>();
  static final List<String> _old = (mcpData['protocolVersions'] as List).cast<String>();
  static final Map<String, dynamic> _cacheMs = _map(mcpData['cacheMs']);
  static final List<String> _wikiPages = (mcpData['wikiPages'] as List).cast<String>();
  static final List<String> _wikiLangs = (mcpData['wikiLangs'] as List).cast<String>();

  int get _pageLimit => maxPage().clamp(kAiLimits['ai_max_page']!.$1, kAiLimits['ai_max_page']!.$2);

  Map<String, dynamic> get _serverInfo =>
      {'name': mcpData['serverName'], 'title': 'Steam Idle Automation', 'version': version};

  /// The tools the user has not turned off, with the user's page size.
  List<Map<String, dynamic>> _visibleTools() {
    final off = blocked().toSet();
    final out = [
      for (final t in _tools)
        if (!off.contains(t['name'])) _map(jsonDecode(jsonEncode(t)))
    ];
    for (final t in out.where((t) => t['name'] == 'search_games')) {
      final limit = ((t['inputSchema'] as Map)['properties'] as Map)['limit'] as Map;
      limit['maximum'] = _pageLimit;
      limit['default'] = math.min(limit['default'] as int, _pageLimit);
    }
    return out;
  }

  /// A single message or a batch (list) – answers in the same shape, null if nothing to send.
  Future<Object?> handlePayload(Object? payload) async {
    if (payload is! List) return handle(payload);
    final out = <Object?>[];
    for (final m in payload) {
      final r = await handle(m);
      if (r != null) out.add(r);
    }
    return out.isEmpty ? null : out;
  }

  /// One message in, one answer out (null for notifications and answers).
  Future<Map<String, dynamic>?> handle(Object? msg) async {
    if (msg is! Map || msg['jsonrpc'] != '2.0') return _error(null, -32600, 'invalid request');
    if (!msg.containsKey('method')) return null; // an answer from the client (we never ask)
    final id = msg['id'];
    final note = !msg.containsKey('id');
    final method = '${msg['method'] ?? ''}';
    final modern = modernVersion(msg);
    if (modern != null && !_modern.contains(modern)) {
      return note
          ? null
          : _error(id, kUnsupportedVersion, 'Unsupported protocol version', {
              'supported': [..._modern, ..._old],
              'requested': modern,
            });
    }
    Map<String, dynamic> result;
    try {
      if (modern != null && const ['initialize', 'ping', 'logging/setLevel'].contains(method)) {
        throw _RpcError(-32601, 'method not found: $method');
      }
      result = await _dispatch(method, _map(msg['params']));
    } on _RpcError catch (e) {
      final code = modern != null && e.code == -32002 ? -32602 : e.code;
      return note ? null : _error(id, code, e.message);
    } catch (_) {
      return note ? null : _error(id, -32603, 'internal error'); // never leak details (paths) to the client
    }
    if (note) return null;
    if (modern != null || method == 'server/discover') {
      result = {
        ...result,
        'resultType': 'complete',
        '_meta': {kMetaServer: _serverInfo},
        if (_cacheMs.containsKey(method)) ...{'ttlMs': _cacheMs[method], 'cacheScope': 'private'},
      };
    }
    return {'jsonrpc': '2.0', 'id': id, 'result': result};
  }

  Future<Map<String, dynamic>> _dispatch(String method, Map<String, dynamic> params) async {
    switch (method) {
      case 'server/discover':
        return {
          'supportedVersions': _modern,
          'capabilities': {'tools': {}, 'resources': {}, 'prompts': {}},
          'instructions': mcpData['instructions'],
        };
      case 'initialize':
        final asked = '${params['protocolVersion'] ?? ''}';
        return {
          'protocolVersion': _old.contains(asked) ? asked : _old.first,
          'capabilities': {
            'tools': {'listChanged': false},
            'resources': {'listChanged': false},
            'prompts': {'listChanged': false},
          },
          'serverInfo': _serverInfo,
          'instructions': mcpData['instructions'],
        };
      case 'notifications/initialized' || 'notifications/cancelled' || 'ping' || 'logging/setLevel':
        return {};
      case 'tools/list':
        return {'tools': _visibleTools()};
      case 'tools/call':
        final name = '${params['name'] ?? ''}';
        if (!mcpToolNames.contains(name)) throw _RpcError(-32602, 'unknown tool: $name');
        try {
          final data = await callTool(name, _map(params['arguments']));
          return {
            'content': [
              {'type': 'text', 'text': data is String ? data : _pretty(data)}
            ],
            'isError': false,
          };
        } on McpToolError catch (e) {
          return {
            'content': [
              {'type': 'text', 'text': e.message}
            ],
            'isError': true,
          };
        }
      case 'resources/list':
        return {'resources': _resources()};
      case 'resources/templates/list':
        return {
          'resourceTemplates': [
            {
              'uriTemplate': 'sia://help/{language}/{page}',
              'name': 'help page',
              'description': 'A manual page in a language (en, de, fr, …).',
              'mimeType': 'text/markdown',
            }
          ]
        };
      case 'resources/read':
        return _readResource('${params['uri'] ?? ''}');
      case 'prompts/list':
        return {'prompts': mcpData['prompts']};
      case 'prompts/get':
        return _prompt('${params['name'] ?? ''}');
    }
    throw _RpcError(-32601, 'method not found: $method');
  }

  // -- tools -----------------------------------------------------------------
  Future<Object?> callTool(String name, Map<String, dynamic> args) async {
    if (blocked().contains(name)) {
      throw McpToolError((mcpData['toolBlocked'] as String).replaceAll('{name}', name));
    }
    if (mcpControlTools.contains(name) && !controlAllowed()) throw McpToolError(mcpData['controlOff'] as String);
    return switch (name) {
      'get_status' => {
          ...bridge.remoteStatus(),
          'ai_control_allowed': controlAllowed(),
          'program_version': version,
          'language': language(),
        },
      'search_games' => _searchGames(args),
      'find_game' => _findGame(args),
      'library_stats' => _libraryStats(args),
      'get_log' => _getLog(args),
      'get_events' => events(math.max(0, _num(args['since']).toInt())),
      'get_help' => await _getHelp(args),
      'start_mode' => await _action('${_mode(args)}_start',
          {if (args['mode'] == 'achievements' && args['confirm'] == true) 'confirm': true}),
      'stop_mode' => await _action('${_mode(args)}_stop'),
      'reload_library' => await _action('library_reload'),
      'set_playtime_slots' => await _setSlots(args),
      'toggle_game' => await _toggleGame(args),
      _ => throw McpToolError('unknown tool: $name'),
    };
  }

  String _mode(Map<String, dynamic> args) {
    final mode = '${args['mode'] ?? ''}';
    if (!kMcpLists.contains(mode)) throw McpToolError('mode must be playtime, achievements or free');
    return mode;
  }

  List<Map<String, dynamic>> _rows(String list, [String query = '']) {
    if (!kMcpLists.contains(list)) {
      throw McpToolError("unknown list '$list', use one of: ${kMcpLists.join(', ')}");
    }
    final items = bridge.remoteList(list, 'all', query, 0, kMaxRows)['items'];
    return [for (final r in (items as List? ?? const [])) _map(r)];
  }

  Map<String, dynamic> _searchGames(Map<String, dynamic> args) {
    final list = '${args['list'] ?? 'playtime'}';
    var rows = _rows(list, '${args['query'] ?? ''}');
    final state = '${args['state'] ?? ''}'.trim().toLowerCase();
    if (state.isNotEmpty) {
      rows = rows
          .where((r) => '${r['state'] ?? ''}' == state || (list == 'achievements' && '${r['ach_tab'] ?? ''}' == state))
          .toList();
    }
    void keep(String arg, bool Function(Map<String, dynamic> r, double v) test) {
      if (args.containsKey(arg)) rows = rows.where((r) => test(r, _num(args[arg]))).toList();
    }

    keep('min_progress', (r, v) => _num(r['progress']) >= v);
    keep('max_progress', (r, v) => _num(r['progress']) <= v);
    keep('min_hours', (r, v) => _num(r['hours']) >= v);
    keep('max_hours', (r, v) => _num(r['hours']) <= v);
    keep('min_open_achievements', (r, v) => _openAch(r) >= v.toInt());
    final Comparable Function(Map<String, dynamic>)? key = switch ('${args['sort_by'] ?? 'list'}') {
      'name' => (r) => '${r['name'] ?? ''}'.toLowerCase(),
      'progress' => (r) => _num(r['progress']),
      'progress_desc' => (r) => -_num(r['progress']),
      'hours' => (r) => _num(r['hours']),
      'hours_desc' => (r) => -_num(r['hours']),
      'open_achievements' => (r) => -_openAch(r),
      'achievements' => (r) => -_num(_num(r['ach_total']) != 0 ? r['ach_total'] : r['achievements']),
      _ => null,
    };
    if (key != null) rows = _sorted(rows, key);
    final offset = math.max(0, _num(args['offset']).toInt());
    final limit = _num(args['limit'], 50).toInt().clamp(1, _pageLimit);
    final items = rows.skip(offset).take(limit).toList();
    return {
      'list': list,
      'total': rows.length,
      'offset': offset,
      'count': items.length,
      'next_offset': offset + limit < rows.length ? offset + limit : null,
      'items': items,
    };
  }

  /// Stable, like Python's sort: equal rows keep the order of the list.
  static List<Map<String, dynamic>> _sorted(
      List<Map<String, dynamic>> rows, Comparable Function(Map<String, dynamic>) key) {
    final keyed = [for (var i = 0; i < rows.length; i++) (key(rows[i]), i, rows[i])];
    keyed.sort((a, b) {
      final c = a.$1.compareTo(b.$1);
      return c != 0 ? c : a.$2.compareTo(b.$2);
    });
    return [for (final k in keyed) k.$3];
  }

  Map<String, dynamic> _findGame(Map<String, dynamic> args) {
    final query = '${args['query'] ?? ''}'.trim();
    if (query.isEmpty) throw McpToolError('query is empty');
    final limit = _num(args['limit'], 10).toInt().clamp(1, 50);
    final out = <String, dynamic>{'query': query};
    for (final list in kMcpLists) {
      final rows = _rows(list, query);
      bool exact(Map r) => '${r['appid']}' == query || '${r['name'] ?? ''}'.toLowerCase() == query.toLowerCase();
      out[list] = {
        'total': rows.length,
        'items': [...rows.where(exact), ...rows.where((r) => !exact(r))].take(limit).toList(),
      };
    }
    return out;
  }

  Map<String, dynamic> _libraryStats(Map<String, dynamic> args) {
    final list = '${args['list'] ?? 'playtime'}';
    final rows = _rows(list);
    final top = _num(args['top'], 10).toInt().clamp(0, 50);
    Map<String, int> count(String field) {
      final m = <String, int>{};
      for (final r in rows) {
        final v = '${r[field] ?? ''}';
        m.update(v.isEmpty ? 'unknown' : v, (n) => n + 1, ifAbsent: () => 1);
      }
      return m;
    }

    double round(double v, int digits) => double.parse(v.toStringAsFixed(digits));
    double sum(Iterable<Map> of, String field) => of.fold(0.0, (s, r) => s + _num(r[field]));
    final out = <String, dynamic>{'list': list, 'total': rows.length, 'by_state': count('state')};
    if (list == 'free') {
      out['with_achievements'] = rows.where((r) => _num(r['achievements']) > 0).length;
      out['achievements_total'] = sum(rows, 'achievements').toInt();
      return out;
    }
    final hours = sum(rows, 'hours');
    out['hours_total'] = round(hours, 1);
    out['hours_average'] = rows.isEmpty ? 0.0 : round(hours / rows.length, 2);
    final known = rows.where((r) => _num(r['ach_total'], -1) > 0).toList();
    out['achievements_unlocked'] = sum(known, 'ach_unlocked').toInt();
    out['achievements_total'] = sum(known, 'ach_total').toInt();
    out['games_with_achievements'] = known.length;
    if (list == 'achievements') out['by_tab'] = count('ach_tab');
    if (top > 0) {
      final unfinished = rows.where((r) => _num(r['progress']) < 1.0 && r['state'] != 'excluded').toList();
      out['closest_to_done'] = [
        for (final r in _sorted(unfinished, (r) => -_num(r['progress'])).take(top))
          {
            'appid': r['appid'],
            'name': r['name'],
            'progress': round(_num(r['progress']), 3),
            'hours': r['hours'],
            'open_achievements': _openAch(r),
          }
      ];
    }
    return out;
  }

  Map<String, dynamic> _getLog(Map<String, dynamic> args) {
    final n = _num(args['lines'], 100).toInt().clamp(1, 1000);
    final needle = '${args['contains'] ?? ''}'.toLowerCase();
    final lines = bridge.remoteLog(needle.isEmpty ? n : 1000).map(redact);
    return {'lines': lines.where((l) => l.toLowerCase().contains(needle)).take(n).toList()};
  }

  Future<Object?> _getHelp(Map<String, dynamic> args) async {
    final topic = '${args['topic'] ?? ''}'.trim();
    if (topic.isEmpty) {
      return {
        'pages': [
          for (final p in _wikiPages) {'topic': p, 'title': p.replaceAll('-', ' ')}
        ],
        'languages': ['en', ..._wikiLangs],
        'online': kWikiOnline,
      };
    }
    final low = topic.toLowerCase();
    final match = _wikiPages.where((p) => p.toLowerCase() == low.replaceAll(' ', '-')).firstOrNull ??
        _wikiPages.where((p) => p.toLowerCase().contains(low)).firstOrNull;
    if (match == null) throw McpToolError("No page '$topic'. Pages: ${_wikiPages.join(', ')}");
    return _pageText(match, '${args['language'] ?? 'en'}'.trim());
  }

  Future<String> _pageText(String page, String lang) async {
    // Only known names reach the address; everything else is English.
    final file = _wikiLangs.contains(lang) ? '$lang-$page.md' : '$page.md';
    final text = _pageCache[file] ?? await _page(file);
    if (text == null) throw McpToolError('The manual page could not be loaded (no internet?). Online: $kWikiOnline');
    _pageCache[file] = text;
    return text.length <= kMaxDocChars ? text : '${text.substring(0, kMaxDocChars)}\n\n[…]';
  }

  Future<Map<String, dynamic>> _action(String action, [Map<String, dynamic> body = const {}]) async {
    final res = await bridge.remoteAction(action, {'action': action, 'source': 'ai', ...body});
    if (res['ok'] == false) {
      final err = '${res['error'] ?? 'failed'}';
      throw McpToolError(err == 'confirm required'
          ? 'Achievements need confirm=true. Ask the user first: unlocked achievements cannot be undone easily.'
          : redact(err));
    }
    return {'ok': true, 'message': redact('${res['message'] ?? 'ok'}')};
  }

  Future<Map<String, dynamic>> _setSlots(Map<String, dynamic> args) {
    final value = _num(args['value']).toInt();
    if (value < 1 || value > 32) throw McpToolError('value must be 1–32');
    return _action('set_playtime_slots', {'value': value});
  }

  Future<Map<String, dynamic>> _toggleGame(Map<String, dynamic> args) {
    final appid = _num(args['appid']).toInt();
    if (appid <= 0) throw McpToolError('appid must be a positive number');
    return _action('game_toggle', {'appid': appid});
  }

  // -- resources & prompts ---------------------------------------------------
  List<Map<String, dynamic>> _resources() {
    final off = blocked();
    return [
      if (!off.contains('get_status'))
        {
          'uri': 'sia://status',
          'name': 'status',
          'title': 'Live status',
          'description': 'The current overview as JSON.',
          'mimeType': 'application/json',
        },
      if (!off.contains('get_help'))
        for (final p in _wikiPages)
          {
            'uri': 'sia://help/en/$p',
            'name': p,
            'title': p.replaceAll('-', ' '),
            'description': 'Manual page (English; other languages: sia://help/<lang>/<page>).',
            'mimeType': 'text/markdown',
          },
    ];
  }

  Future<Map<String, dynamic>> _readResource(String uri) async {
    Map<String, dynamic> one(String mime, String text) => {
          'contents': [
            {'uri': uri, 'mimeType': mime, 'text': text}
          ]
        };
    if (uri == 'sia://status') {
      try {
        // Through callTool: a turned-off tool is not readable this way either.
        return one('application/json', _pretty(await callTool('get_status', const {})));
      } on McpToolError catch (e) {
        return one('application/json', jsonEncode({'error': e.message}));
      }
    }
    final m = RegExp(r'^sia://help/([A-Za-z\-]+)/([A-Za-z0-9\-]+)$').firstMatch(uri);
    if (m != null && !blocked().contains('get_help') && _wikiPages.contains(m[2])) {
      try {
        return one('text/markdown', await _pageText(m[2]!, m[1]!));
      } on McpToolError catch (e) {
        return one('text/markdown', e.message);
      }
    }
    throw _RpcError(-32002, 'resource not found: $uri');
  }

  Map<String, dynamic> _prompt(String name) {
    for (final p in mcpData['prompts'] as List) {
      if ((p as Map)['name'] == name) {
        return {
          'description': p['description'],
          'messages': [
            {
              'role': 'user',
              'content': {'type': 'text', 'text': (mcpData['promptTexts'] as Map)[name]},
            }
          ],
        };
      }
    }
    throw _RpcError(-32602, 'unknown prompt: $name');
  }
}

// -- HTTP headers of the 2026-07-28 protocol (they repeat parts of the body) --------------
const Map<String, String> _named = {'tools/call': 'name', 'prompts/get': 'name', 'resources/read': 'uri'};

String? _headerValue(String value) {
  if (!value.startsWith('=?base64?') || !value.endsWith('?=') || value.length < 11) return value;
  try {
    return utf8.decode(base64.decode(value.substring(9, value.length - 2)));
  } on FormatException {
    return null;
  }
}

/// JSON-RPC error when the headers of a 2026-07-28 request do not repeat its body, else null.
Map<String, dynamic>? headerProblem(Object? msg, String? Function(String name) header) {
  final version = modernVersion(msg);
  if (version == null) return null;
  final m = msg as Map;
  final method = '${m['method'] ?? ''}';
  final want = {
    'MCP-Protocol-Version': version,
    'Mcp-Method': method,
    if (_named.containsKey(method)) 'Mcp-Name': '${(m['params'] as Map)[_named[method]] ?? ''}',
  };
  for (final e in want.entries) {
    final given = header(e.key);
    if (given == null || _headerValue(given.trim()) != e.value) {
      return _error(m['id'], kHeaderMismatch, 'Header mismatch: ${e.key} is missing or does not match the body');
    }
  }
  return null;
}

/// HTTP status of an answer: 2026-07-28 wants 400/404 for some errors, older clients always 200.
int mcpHttpStatus(Object? msg, Object? answer) {
  if (modernVersion(msg) == null || answer is! Map) return 200;
  final code = answer['error'] is Map ? (answer['error'] as Map)['code'] : null;
  return switch (code) { kUnsupportedVersion || kHeaderMismatch => 400, -32601 => 404, _ => 200 };
}
