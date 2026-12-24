import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data';

import 'package:flutter/foundation.dart';

import 'l10n.dart';
import 'relay_letter.dart';
import 'relay_setup.dart';
import 'relay_texts.dart';
import 'remote_server.dart';
import 'remote_tls.dart';

/// v4.5.9: the PC's side of the phone remote on the road, without a VPN (same as `remote_relay.py`).
/// The PC holds one outgoing line to a "letter box" in the user's own Cloudflare account; the phone
/// drops sealed letters there. Cloudflare cannot read them.
const Map<String, bool> kRelaySwitches = {
  'remote_relay': false,
  'remote_relay_actions': true,
  'remote_relay_login': true,
  'remote_relay_log': true,
};
const List<String> kRelayTexts = ['remote_relay_url', 'remote_relay_access', 'remote_relay_key'];

/// What "disconnect" writes into the settings.
const Map<String, dynamic> kRelayForget = {
  'remote_relay': false,
  'remote_relay_url': '',
  'remote_relay_access': '',
  'remote_relay_key': '',
};
const String _api = '/api/v1/';

/// A phone that asked this lately is connected.
const Duration kRelayInUse = Duration(seconds: 90);

String rlT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kRelayDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// All `remote_relay*` settings, checked.
Map<String, dynamic> relayOptions(Map<String, dynamic> raw) => {
      for (final e in kRelaySwitches.entries) e.key: raw[e.key] is bool ? raw[e.key] : e.value,
      'remote_relay_url': cleanRelayUrl(raw['remote_relay_url']),
      for (final key in kRelayTexts.skip(1)) key: validRelayKey(raw[key]) ? raw[key] : '',
    };

/// Where a letter is answered: the running, encrypted phone remote.
class RelayHome {
  const RelayHome(this.port, this.pairSecret, this.fingerprint);
  final int port;
  final String pairSecret;
  final String fingerprint;

  static RelayHome? of(RemoteServer? server) {
    final tls = server?.tls;
    if (server == null || !server.running || tls == null || server.pairSecret.isEmpty) return null;
    return RelayHome(server.port, server.pairSecret, tls.fingerprint);
  }
}

typedef AskHome = Future<(int, dynamic)> Function(RelayHome home, String method, String path, Object? body);

/// This program's own web server, so the phone sees what it sees at home.
Future<(int, dynamic)> askHome(RelayHome home, String method, String path, Object? body) async {
  final client = HttpClient(context: SecurityContext(withTrustedRoots: false))
    ..connectionTimeout = const Duration(seconds: 5)
    ..findProxy = ((_) => 'DIRECT')
    ..badCertificateCallback = (cert, _, _) => RemoteTls.fingerprint(cert.der) == home.fingerprint;
  Future<(int, dynamic)> run() async {
    final req = await client.openUrl(method, Uri.parse('https://127.0.0.1:${home.port}$path'));
    req.headers.set('Authorization', 'SIA-OTP ${RemoteTls.otpCode(home.pairSecret)}');
    if (method == 'POST') {
      final data = utf8.encode(jsonEncode(body));
      req.headers.contentType = ContentType.json;
      req.contentLength = data.length;
      req.add(data);
    }
    final res = await req.close();
    final out = BytesBuilder(copy: false);
    await for (final part in res) {
      out.add(part);
      if (out.length > kRelayMaxAnswer) return (413, {'error': 'too large'});
    }
    return (res.statusCode, jsonDecode(utf8.decode(out.takeBytes())));
  }

  try {
    return await run().timeout(const Duration(seconds: 15));
  } finally {
    client.close(force: true);
  }
}

/// Name of the setting that holds this back on the road, '' = fine.
String relayRefused(Map<String, dynamic> o, String method, String path, Object? body) {
  final endpoint = Uri.parse(path).path.substring(_api.length);
  final action = method == 'POST' && body is Map ? '${body['action'] ?? ''}' : '';
  if (endpoint == 'steam_login' || action.startsWith('steam_login')) return o['remote_relay_login'] == true ? '' : 'login';
  if (method == 'POST' && o['remote_relay_actions'] != true) return 'actions';
  return endpoint == 'log' && o['remote_relay_log'] != true ? 'log' : '';
}

/// Opens the letters, has them answered and seals the answers.
class RelayPostman {
  RelayPostman({DateTime Function()? clock, AskHome? ask})
      : _clock = clock ?? DateTime.now,
        _ask = ask ?? askHome;
  final DateTime Function() _clock;
  final AskHome _ask;
  final Map<String, int> _seen = {};
  (String, String)? _made;
  RelayKeys? _keys;
  DateTime? last; // when a phone was served last

  int get _now => _clock().millisecondsSinceEpoch ~/ 1000;

  /// The sealed answer; null = not our key.
  Future<Uint8List?> answer(Uint8List letter, Map<String, dynamic> o, RelayHome? home) async {
    if (home == null) return null;
    final RelayKeys keys;
    final Map<String, dynamic> asked;
    try {
      final from = ('${o['remote_relay_key']}', home.pairSecret);
      if (_made != from) {
        _keys = RelayKeys.of(from.$1, from.$2);
        _made = from;
        _seen.clear();
      }
      keys = _keys!;
      asked = openLetter(keys.up, letter, relayAsk);
    } on LetterError {
      return null;
    }
    final (status, content) = await _handle(asked, base64.encode(letter.sublist(1, 13)), o, home);
    final out = {'v': 1, 't': _now, 's': status, 'b': content}, down = keys.down, bound = relayReplyTo(letter);
    final size = content is Map && content.values.any((v) => v is List && v.length > 40) ? 1 << 20 : 0;
    return relayAside(size, () => sealLetter(down, out, bound));
  }

  Future<(int, dynamic)> _handle(Map<String, dynamic> asked, String nonce, Map<String, dynamic> o, RelayHome home) async {
    final t = asked['t'], now = _now;
    if (t is! num || (now - t).abs() > kRelayWindow) return (408, {'error': 'clock'});
    _seen.removeWhere((_, until) => until < now);
    if (_seen.containsKey(nonce)) return (409, {'error': 'seen'});
    _seen[nonce] = now + 2 * kRelayWindow + 10;
    final method = asked['m'], path = asked['p'], body = asked['b'];
    if ((method != 'GET' && method != 'POST') ||
        path is! String ||
        !path.startsWith(_api) ||
        !RegExp(r'^[!-~]{1,2000}$').hasMatch(path) ||
        path.split('?').first.contains('..') ||
        Uri.tryParse(path) == null) {
      return (400, {'error': 'bad request'});
    }
    final held = relayRefused(o, method as String, path, body);
    if (held.isNotEmpty) return (403, {'ok': false, 'error': rlT('rl_held_$held')});
    if (path != '${_api}ping') last = _clock(); // ping: the test button, not a phone
    try {
      return await _ask(home, method, path, body);
    } catch (_) {
      return (502, {'error': 'internal error'});
    }
  }
}

/// The part the program uses. [tick] once a second or so; tells its listeners when something changed.
class RemoteRelay extends ChangeNotifier {
  RemoteRelay({required this.server, required this.save, required this.log, RelayPostman? postman, SetUp? setUp})
      : postman = postman ?? RelayPostman(),
        _setUp = setUp ?? setUpRelay;

  final RemoteServer? Function() server;
  final void Function(Map<String, dynamic> patch) save;
  final void Function(String text) log;
  final RelayPostman postman;
  final SetUp _setUp;

  Map<String, dynamic> options = relayOptions(const {});
  (String, String) _where = ('', '');
  int _run = 0; // a new number ends the older line
  WebSocket? _line;
  Timer? _again;
  bool _on = false, _gone = false;
  String _error = '', _detail = '', _told = '';
  int _open = 0, _fails = 0;

  bool testing = false, settingUp = false, checking = false;
  String said = '', tailscale = '';

  bool on(String key) => options[key] == true;
  String text(String key) => '${options[key] ?? ''}';
  bool get isSetUp => kRelayTexts.every((k) => text(k).isNotEmpty);

  void setOptions(Map<String, dynamic> raw) {
    options = relayOptions(raw);
    tick();
    _changed();
  }

  void patch(Map<String, dynamic> values) {
    final next = relayOptions({...options, ...values});
    save({for (final key in values.keys) key: next[key]});
    setOptions(next);
  }

  void _changed() {
    if (!_gone) notifyListeners();
  }

  /// Starts or ends the line when the settings or the phone remote changed.
  void tick() {
    if (_gone) return;
    final wanted = on('remote_relay') && isSetUp && RelayHome.of(server()) != null
        ? (text('remote_relay_url'), text('remote_relay_access'))
        : ('', '');
    if (wanted == _where) return;
    _where = wanted;
    _end();
    if (wanted.$1.isNotEmpty) unawaited(_work(++_run));
    _changed();
  }

  void _end() {
    _run++;
    _again?.cancel();
    _again = null;
    unawaited(_line?.close());
    _line = null;
    _on = false;
    _error = _detail = _told = '';
    _fails = 0;
  }

  @override
  void dispose() {
    _gone = true;
    _end();
    super.dispose();
  }

  /// What a phone gets at home, so it knows the way on the road. Without encryption it gets nothing.
  Map<String, dynamic> answer(bool encrypted) {
    final open = encrypted && on('remote_relay') && isSetUp;
    return {
      'enabled': open,
      'encrypted': encrypted,
      'url': open ? text('remote_relay_url') : '',
      'access': open ? relayPhoneAccess(text('remote_relay_access')) : '',
      'key': open ? text('remote_relay_key') : '',
    };
  }

  /// setup | off | home | on | error | connecting
  String get state => !isSetUp
      ? 'setup'
      : !on('remote_relay')
          ? 'off'
          : RelayHome.of(server()) == null
              ? 'home'
              : _on
                  ? 'on'
                  : _error.isNotEmpty
                      ? 'error'
                      : 'connecting';

  String line() {
    final s = state, last = postman.last;
    if (s == 'error') return rlT('rl_err_$_error', {'error': _detail});
    if (s != 'on' || last == null) return rlT('rl_state_$s');
    return '${rlT('rl_state_on')} · ${rlT('rl_state_phone', {'time': _clockOf(last)})}';
  }

  /// Whether the steps of the setup are of use: not done yet, or the box is gone or belongs to others.
  bool get needsSetup => state == 'setup' || state == 'error' && const {'gone', 'key', 'replaced'}.contains(_error);

  /// Which way phones use at this moment: Wi-Fi, Tailscale or Cloudflare.
  String wayLine() {
    final last = postman.last, now = DateTime.now();
    final seen = <(String, DateTime)>[
      for (final e in (server()?.seen ?? const {}).entries)
        (e.key == RemoteAddressKind.tailscale ? 'Tailscale' : rlT('rl_way_${e.key.name}'), e.value),
      if (last != null) ('Cloudflare', last),
    ]..sort((a, b) => b.$2.compareTo(a.$2));
    if (seen.isEmpty) return rlT('rl_now_never');
    final using = [for (final (name, at) in seen) if (now.difference(at) < kRelayInUse) name];
    if (using.isNotEmpty) return rlT('rl_now', {'ways': using.join(' + ')});
    final (name, at) = seen.first;
    return rlT('rl_now_last', {'way': name, 'time': _clockOf(at)});
  }

  static String _clockOf(DateTime at) => '${'${at.hour}'.padLeft(2, '0')}:${'${at.minute}'.padLeft(2, '0')}';

  Future<void> _work(int run) async {
    final (url, access) = _where;
    final begin = DateTime.now();
    var error = const RelayError('net');
    WebSocket? line;
    try {
      line = await WebSocket.connect('${url.replaceFirst('http', 'ws')}/pc', headers: {'Authorization': 'Bearer $access'})
          .timeout(const Duration(seconds: 20));
      if (run != _run) return;
      _line = line;
      _on = true;
      _error = '';
      _tell('rl_log_on');
      _changed();
      await _serve(line, run);
      if (line.closeCode == 4001) error = const RelayError('replaced');
    } on WebSocketException catch (e) {
      final status = e.httpStatusCode;
      error = status == null ? RelayError('net', '${e.runtimeType}') : RelayError(relayHttpCode(status), 'HTTP $status');
    } catch (e) {
      error = RelayError('net', '${e.runtimeType}');
    } finally {
      unawaited(line?.close());
    }
    if (run != _run) return;
    _line = null;
    _on = false;
    _error = error.code;
    _detail = error.detail;
    if (error.code != 'net') _tell('rl_err_${error.code}', {'error': error.detail});
    _changed();
    if (DateTime.now().difference(begin).inSeconds > 120) _fails = 0;
    final slow = const {'replaced', 'gone', 'limit'}.contains(error.code);
    final seconds = slow ? 120.0 : math.min(60, 2 << math.min(_fails++, 5)) * (0.8 + math.Random().nextDouble() / 2);
    _again = Timer(Duration(milliseconds: (seconds * 1000).round()), () => unawaited(_work(run)));
  }

  Future<void> _serve(WebSocket line, int run) async {
    var heard = DateTime.now();
    final keepAlive = Timer.periodic(const Duration(seconds: 30), (_) {
      if (DateTime.now().difference(heard).inSeconds > 75) {
        unawaited(line.close());
      } else {
        line.add('ping');
      }
    });
    try {
      await for (final got in line) {
        heard = DateTime.now();
        if (got is List<int> && got.length > 16 && _open < 8) unawaited(_letter(line, Uint8List.fromList(got), run));
      }
    } finally {
      keepAlive.cancel();
    }
  }

  Future<void> _letter(WebSocket line, Uint8List data, int run) async {
    _open++;
    try {
      final got = await postman.answer(data.sublist(16), options, RelayHome.of(server()));
      if (run != _run) return;
      line.add([...data.sublist(0, 16), got == null ? 1 : 0, ...?got]);
      _changed();
    } catch (_) {
      // the phone hears "silent" from the box and may ask again
    } finally {
      _open--;
    }
  }

  void _tell(String key, [Map<String, Object?> args = const {}]) {
    if (_told == key) return;
    _told = key;
    log(rlT(key, args));
  }

  /// Sends a letter the way a phone on the road does; milliseconds there and back.
  Future<int> check() async {
    final home = RelayHome.of(server());
    if (!isSetUp) throw const RelayError('gone');
    if (home == null) throw const RelayError('home');
    final watch = Stopwatch()..start();
    final way = RelayWay(
        url: text('remote_relay_url'), access: relayPhoneAccess(text('remote_relay_access')), key: text('remote_relay_key'));
    final (status, content) = await relayCall(way, home.pairSecret, 'GET', '${_api}ping');
    if (status != 200 || content is! Map || content['api'] == null) throw RelayError('http', 'HTTP $status');
    return math.max(1, watch.elapsedMilliseconds);
  }

  Future<void> test() async {
    if (testing) return;
    testing = true;
    said = rlT('rl_testing');
    _changed();
    try {
      said = rlT('rl_test_ok', {'ms': await check()});
    } on RelayError catch (e) {
      said = rlT(e.code == 'home' ? 'rl_state_home' : 'rl_err_${e.code}', {'error': e.detail});
    } catch (e) {
      said = rlT('rl_err_http', {'error': e.runtimeType});
    }
    testing = false;
    _changed();
  }

  /// Puts the box into the user's account. The token is used here and nowhere kept.
  Future<void> setUp(String token) async {
    if (settingUp) return;
    settingUp = true;
    said = rlT('rl_step_1');
    _changed();
    try {
      final got = await _setUp(token, text('remote_relay_url'), (n) {
        said = rlT('rl_step_$n');
        _changed();
      });
      patch({...got, 'remote_relay': true});
      said = rlT('rl_done');
    } on SetupError catch (e) {
      said = rlT('rl_setup_${e.code}', {'error': e.detail});
    } catch (e) {
      said = rlT('rl_setup_http', {'error': e.runtimeType});
    }
    settingUp = false;
    _changed();
  }

  void forget() {
    said = '';
    patch(kRelayForget);
  }

  Future<void> checkTailscale() async {
    if (checking) return;
    checking = true;
    tailscale = rlT('rl_testing');
    _changed();
    try {
      final rows = await tailscaleCheck(RelayHome.of(server())?.port);
      tailscale = [for (final (ok, key, args) in rows) '${ok ? '✓' : '✗'} ${rlT(key, args)}'].join('\n');
    } catch (e) {
      tailscale = '✗ ${e.runtimeType}';
    }
    checking = false;
    _changed();
  }
}
