import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'relay_letter.dart';
import 'relay_worker.dart';
import 'remote_server.dart';

/// v4.5.9: sets up the user's own letter box at Cloudflare and checks the way through Tailscale
/// (same as `relay_setup.py`). The token is used once; it is neither stored nor written to the log.
const String kCloudflareApi = 'https://api.cloudflare.com/client/v4';
const String kCloudflareSignUp = 'https://dash.cloudflare.com/sign-up';
const String _compatibility = '2026-06-01', _class = 'RelayBox', _migration = 'v1';
const String _letters = 'abcdefghijkmnpqrstuvwxyz23456789';

typedef SetUp = Future<Map<String, dynamic>> Function(String token, String oldUrl, void Function(int step) step);

/// Cloudflare's page "create token" with the two rights already chosen.
String cloudflareTokenUrl() => Uri.https('dash.cloudflare.com', '/profile/api-tokens', {
      'permissionGroupKeys': jsonEncode([
        {'key': 'workers_scripts', 'type': 'edit'},
        {'key': 'account_settings', 'type': 'read'},
      ]),
      'accountId': '*',
      'zoneId': 'all',
      'name': 'Steam Idle Automation',
    }).toString();

/// code: token (wrong or expired) | rights | account | net | http | slow
class SetupError implements Exception {
  const SetupError(this.code, [this.detail = '']);
  final String code;
  final String detail;
}

/// '' = this cannot be a token.
String cleanCloudflareToken(String text) =>
    RegExp(r'^(?:Bearer\s+)?([-_A-Za-z0-9]{30,200})$').firstMatch(text.trim())?[1] ?? '';

String _word(int length) {
  final r = math.Random.secure();
  return [for (var i = 0; i < length; i++) _letters[r.nextInt(_letters.length)]].join();
}

class _Cloudflare {
  _Cloudflare(this._token, this._base);
  final String _token, _base;

  Future<dynamic> call(String method, String path, {Object? body, String kind = 'application/json', Object? missing}) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    Future<(int, Map)> run() async {
      final req = await client.openUrl(method, Uri.parse('$_base$path'));
      req.followRedirects = false;
      req.headers.set('Authorization', 'Bearer $_token');
      if (body != null) {
        final data = body is List<int> ? body : utf8.encode(jsonEncode(body));
        req.headers.set('Content-Type', kind);
        req.contentLength = data.length;
        req.add(data);
      }
      final res = await req.close();
      final text = await utf8.decodeStream(res);
      try {
        return (res.statusCode, jsonDecode(text) as Map);
      } catch (_) {
        if (res.statusCode < 300) throw const SetupError('http', 'answer');
        return (res.statusCode, const {});
      }
    }

    final int status;
    final Map got;
    try {
      (status, got) = await run().timeout(const Duration(seconds: 40));
    } on SetupError {
      rethrow;
    } catch (e) {
      throw SetupError('net', '${e.runtimeType}');
    } finally {
      client.close(force: true);
    }
    if (status < 300) return got['result'];
    if (status == 404 && missing != null) return missing;
    final errors = got['errors'];
    var text = [if (errors is List) for (final e in errors) if (e is Map) '${e['message']} (${e['code']})'].join('; ');
    if (text.isEmpty) text = 'HTTP $status';
    if (text.length > 300) text = text.substring(0, 300);
    final low = text.toLowerCase();
    throw SetupError(
        switch (status) {
          400 when low.contains('header') || low.contains('token') => 'token',
          401 => 'token',
          403 => 'rights',
          _ => status >= 500 ? 'net' : 'http',
        },
        text);
  }
}

/// The box is there and has the version this program needs.
Future<bool> relayAnswers(String url, String access) async {
  try {
    final got = jsonDecode(utf8.decode(await relayRequest(url, access, '/health', timeout: const Duration(seconds: 10))));
    return got is Map && got['relay'] == 1 && got['version'] is int && (got['version'] as int) >= kRelayVersion;
  } catch (_) {
    return false;
  }
}

Future<Map<String, dynamic>> setUpRelay(String token, String oldUrl, void Function(int step) step,
    {String base = kCloudflareApi,
    Future<bool> Function(String url, String access) ready = relayAnswers,
    Duration wait = const Duration(seconds: 3)}) async {
  token = cleanCloudflareToken(token);
  if (token.isEmpty) throw const SetupError('token');
  final cf = _Cloudflare(token, base);
  step(1);
  final accounts = [
    for (final a in (await cf.call('GET', '/accounts?per_page=50') as List? ?? const []))
      if (a is Map && a['id'] != null) '/accounts/${Uri.encodeComponent('${a['id']}')}/workers',
  ];
  if (accounts.isEmpty) throw const SetupError('account');
  // the box of an earlier setup is replaced instead of making a second one
  final name = RegExp(r'^https://(steam-idle-relay-[a-z0-9]+)\.[-a-z0-9]+\.workers\.dev$').firstMatch(oldUrl)?[1] ??
      'steam-idle-relay-${_word(5)}';
  var account = accounts.first;
  Map? script;
  for (final a in accounts) {
    for (final s in (await cf.call('GET', '$a/scripts') as List? ?? const [])) {
      if (s is Map && s['id'] == name) script = s;
    }
    if (script != null) {
      account = a;
      break;
    }
  }
  final found = await cf.call('GET', '$account/subdomain', missing: const {});
  var sub = found is Map ? '${found['subdomain'] ?? ''}' : '';
  for (var attempt = 0; attempt < 3 && sub.isEmpty; attempt++) {
    try {
      final made = await cf.call('PUT', '$account/subdomain', body: {'subdomain': 'sia-${_word(8)}'});
      sub = made is Map ? '${made['subdomain'] ?? ''}' : '';
    } on SetupError catch (e) {
      if (e.code != 'http' || attempt == 2) rethrow;
    }
  }
  if (!RegExp(r'^[-a-z0-9]+$').hasMatch(sub)) throw const SetupError('http', 'workers.dev');
  step(2);
  final access = newRelayKey(), key = newRelayKey(), edge = 'sia${_word(24)}';
  final metadata = jsonEncode({
    'main_module': 'worker.js',
    'compatibility_date': _compatibility,
    'observability': {'enabled': false},
    'bindings': [
      {'type': 'durable_object_namespace', 'name': 'BOX', 'class_name': _class},
      {'type': 'secret_text', 'name': 'ACCESS_PC', 'text': access},
      {'type': 'secret_text', 'name': 'ACCESS', 'text': relayPhoneAccess(access)},
    ],
    if (script?['migration_tag'] != _migration)
      'migrations': {
        'new_tag': _migration,
        'new_sqlite_classes': [_class],
      },
  });
  final body = StringBuffer();
  for (final (part, kind, text) in [
    ('name="metadata"', 'application/json', metadata),
    ('name="worker.js"; filename="worker.js"', 'application/javascript+module', kRelayWorker),
  ]) {
    body.write('--$edge\r\nContent-Disposition: form-data; $part\r\nContent-Type: $kind\r\n\r\n$text\r\n');
  }
  body.write('--$edge--\r\n');
  await cf.call('PUT', '$account/scripts/$name', body: utf8.encode('$body'), kind: 'multipart/form-data; boundary=$edge');
  await cf.call('POST', '$account/scripts/$name/subdomain', body: {'enabled': true, 'previews_enabled': false});
  final url = 'https://$name.$sub.workers.dev';
  step(3);
  for (var i = 0; i < 50; i++) {
    if (await ready(url, access)) return {'remote_relay_url': url, 'remote_relay_access': access, 'remote_relay_key': key};
    await Future<void>.delayed(wait);
  }
  throw const SetupError('slow');
}

// -- Tailscale: the other way, and why it may not work ------------------------------------------------------
String _tailscaleProgram() {
  final env = Platform.environment;
  final places = [
    if (Platform.isWindows)
      for (final v in const ['ProgramFiles', 'ProgramFiles(x86)'])
        if (env[v] != null) '${env[v]}\\Tailscale\\tailscale.exe',
    if (Platform.isMacOS) '/Applications/Tailscale.app/Contents/MacOS/Tailscale',
    if (!Platform.isWindows)
      for (final dir in (env['PATH'] ?? '').split(':'))
        if (dir.isNotEmpty) '$dir/tailscale',
  ];
  return places.firstWhere((p) => File(p).existsSync(), orElse: () => '');
}

Future<Map<String, dynamic>> _tailscaleStatus(String program) async {
  final done = await Process.run(program, ['status', '--json'], stdoutEncoding: utf8).timeout(const Duration(seconds: 15));
  return jsonDecode('${done.stdout}') as Map<String, dynamic>;
}

Future<bool> _reach(String ip, int port) async {
  try {
    (await Socket.connect(ip, port, timeout: const Duration(seconds: 4))).destroy();
    return true;
  } catch (_) {
    return false;
  }
}

/// What works and what does not, in the order one would look for the fault: (fine, text key, values).
Future<List<(bool, String, Map<String, Object?>)>> tailscaleCheck(int? port,
    {String Function() program = _tailscaleProgram,
    Future<Map<String, dynamic>> Function(String program) status = _tailscaleStatus,
    Future<bool> Function(String ip, int port) reach = _reach}) async {
  final path = program();
  if (path.isEmpty) return [(false, 'rl_ts_missing', const {})];
  var got = const <String, dynamic>{};
  try {
    got = await status(path);
  } catch (_) {}
  final me = got['Self'], ips = me is Map ? me['TailscaleIPs'] : null;
  final mine = [if (ips is List) for (final ip in ips) if (RemoteServer.kindOf('$ip') == RemoteAddressKind.tailscale) '$ip'];
  if (got['BackendState'] != 'Running' || mine.isEmpty) return [(false, 'rl_ts_off', const {})];
  final ip = mine.first, out = <(bool, String, Map<String, Object?>)>[(true, 'rl_ts_on', {'ip': mine.first})];
  if (port == null) {
    out.add((false, 'rl_state_home', const {}));
  } else {
    final open = await reach(ip, port);
    out.add(open ? (true, 'rl_ts_server', const {}) : (false, 'rl_ts_no_server', {'port': port}));
  }
  final peers = got['Peer'];
  final phones = [
    if (peers is Map)
      for (final p in peers.values)
        if (p is Map && const {'ios', 'android'}.contains('${p['OS']}'.toLowerCase())) p,
  ];
  if (phones.isEmpty) out.add((false, 'rl_ts_no_phone', const {}));
  for (final p in phones) {
    final name = '${p['HostName'] ?? p['OS']}', seen = DateTime.tryParse('${p['LastSeen']}')?.toLocal();
    out.add(p['Online'] == true
        ? (true, 'rl_ts_phone_on', {'name': name})
        : (false, 'rl_ts_phone_off', {
            'name': name,
            'time': seen == null || seen.year <= 2000 ? '–' : seen.toIso8601String().substring(0, 16).replaceFirst('T', ' '),
          }));
  }
  if (out.every((row) => row.$1)) out.add((true, 'rl_ts_scan', {'ip': ip}));
  return out;
}
