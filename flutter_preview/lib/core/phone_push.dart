import 'dart:async';
import 'dart:collection';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'package:flutter/foundation.dart';

import 'l10n.dart';
import 'phone_push_texts.dart';
import 'remote_server.dart';
import 'safe_store.dart';

/// Messages that reach the phone even when its app is closed (v4.3.1). Twin of `phone_push.py`, which
/// explains the idea: this PC posts to a private channel of an ntfy server, the free app "ntfy" shows it.
const String kPushServer = 'https://ntfy.sh';
const String kPushStateFile = 'phone_push.json';
const String kPushAppStore = 'https://apps.apple.com/us/app/ntfy/id1625396347';
const String kPushPlayStore = 'https://play.google.com/store/apps/details?id=io.heckel.ntfy';
const String kPushClick = 'steamidle://open';
const String kPushAlarmId = 'sia-offline';

const List<String> kPushTell = ['game', 'finished', 'stopped', 'standby', 'free', 'notice', 'offline', 'started'];
/// Switched on and off in their own settings, not in "push_tell".
const List<String> kPushOwnSwitch = ['morning'];
const List<String> kPushDefaultTell = ['game', 'finished', 'stopped', 'standby', 'free', 'notice', 'offline'];
const Map<String, bool> kPushSwitches = {
  'push_enabled': false,
  'push_offline_running': true,
  'push_names': true,
  'push_pc_name': false,
  'push_quiet': false,
  'push_alarm_loud': false,
  'push_click': true,
};

/// key: (default, lowest, highest)
const Map<String, (int, int, int)> kPushLimits = {
  'push_offline_minutes': (30, 20, 1440),
  'push_collect_minutes': (5, 0, 120),
  'push_priority': (3, 1, 5),
  'push_quiet_from': (22, 0, 23),
  'push_quiet_to': (8, 0, 23),
  'push_day_max': (100, 1, 1000),
};
const Map<String, String> _tags = {
  'game': 'video_game',
  'finished': 'white_check_mark',
  'stopped': 'warning',
  'standby': 'hourglass',
  'free': 'gift',
  'notice': 'bell',
  'morning': 'sunrise',
  'started': 'arrow_forward',
  'offline': 'rotating_light',
  'back': 'satellite',
  'test': 'tada',
};

const Duration _look = Duration(seconds: 10); // how often the state of the runs is compared
const Duration kPushGrace = Duration(minutes: 3); // after a start the runs may still be coming back
const Duration kPushMaxAge = Duration(hours: 6); // nobody wants yesterday's news
const Duration _late = Duration(minutes: 15); // from here on the message names the time it belongs to
const List<int> _retry = [15, 60, 300, 900, 1800];
const Duration _quotaRetry = Duration(hours: 1);
const String _letters = 'abcdefghjkmnpqrstuvwxyz23456789'; // no 0/o, 1/i/l: the name may have to be typed

/// Text of the push messages (same texts as the Python app); fills named placeholders.
String ppT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kPpDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// About 79 random bits: whoever knows the name can read along, so it must not be guessable.
String newPushTopic() {
  final r = math.Random.secure();
  String part() => [for (var i = 0; i < 4; i++) _letters[r.nextInt(_letters.length)]].join();
  return 'sia-${[for (var i = 0; i < 4; i++) part()].join('-')}';
}

bool validPushTopic(Object? text) => RegExp(r'^[-_A-Za-z0-9]{1,64}$').hasMatch('${text ?? ''}'.trim());

/// `https://host[:port][/path]` without a trailing slash; '' = not usable.
String cleanPushServer(Object? text) {
  var raw = '${text ?? ''}'.trim();
  if (raw.isNotEmpty && !raw.contains('://')) raw = 'https://$raw';
  final url = RegExp(r'\s').hasMatch(raw) ? null : Uri.tryParse(raw);
  final fine = url != null &&
      (url.scheme == 'http' || url.scheme == 'https') &&
      url.host.isNotEmpty &&
      !url.authority.contains('@') &&
      !url.hasQuery &&
      !url.hasFragment &&
      url.port > 0 &&
      url.port < 65536;
  return fine ? raw.replaceAll(RegExp(r'/+$'), '') : '';
}

/// All `push_*` settings, checked.
Map<String, dynamic> pushOptions(Map<String, dynamic> raw) {
  int limit(Object? value, (int, int, int) l) {
    final v = value is num ? value : num.tryParse('$value'.trim());
    return v == null || !v.isFinite ? l.$1 : v.toInt().clamp(l.$2, l.$3);
  }

  final tell = raw['push_tell'], topic = '${raw['push_topic'] ?? ''}'.trim(), token = '${raw['push_token'] ?? ''}'.trim();
  final server = cleanPushServer(raw['push_server']);
  return {
    for (final e in kPushSwitches.entries) e.key: raw[e.key] is bool ? raw[e.key] : e.value,
    for (final e in kPushLimits.entries) e.key: limit(raw[e.key], e.value),
    'push_tell': tell is List ? [for (final k in kPushTell) if (tell.contains(k)) k] : kPushDefaultTell,
    'push_server': server.isEmpty ? kPushServer : server,
    'push_topic': validPushTopic(topic) ? topic : '',
    'push_token': RegExp(r'^[\x21-\x7e]*$').hasMatch(token) ? token : '',
  };
}

/// Opens the channel in the ntfy app on Android; iPhones have no such link.
String pushSubscribeUrl(String server, String topic) {
  final url = Uri.parse(server);
  return 'ntfy://${url.authority}${url.path}/${Uri.encodeComponent(topic)}${url.scheme == 'http' ? '?secure=false' : ''}';
}

bool pushQuietAt(Map<String, dynamic> o, int hour) {
  final start = o['push_quiet_from'] as int, end = o['push_quiet_to'] as int;
  if (o['push_quiet'] != true || start == end) return false;
  return start < end ? start <= hour && hour < end : hour >= start || hour < end;
}

/// 1 = shows up silently … 5 = urgent.
int pushPriority(String kind, Map<String, dynamic> o, DateTime when) {
  final own = o['push_priority'] as int, level = kind == 'offline' ? math.max(4, own) : own;
  if (kind == 'test' || (kind == 'offline' && o['push_alarm_loud'] == true)) return level;
  return pushQuietAt(o, when.hour) ? math.min(level, 2) : level;
}

/// ntfy turns messages above 4096 bytes into an attachment.
String cutPushText(String text, [int limit = 3500]) {
  final raw = utf8.encode(text);
  if (raw.length <= limit) return text;
  var end = limit;
  while (end > 0 && (raw[end] & 0xc0) == 0x80) {
    end--; // in the middle of a letter
  }
  return '${utf8.decode(raw.sublist(0, end)).trimRight()} …';
}

/// Pushed back at half time, so one lost attempt does not ring the alarm.
Duration pushRenew(Map<String, dynamic> o) =>
    Duration(seconds: ((o['push_offline_minutes'] as int) * 30).clamp(600, 240 * 60));

class PushError implements Exception {
  const PushError(this.code, [this.detail = '']); // code: net | quota | login | http
  final String code, detail;
  @override
  String toString() => detail.isEmpty ? code : detail;
}

/// One request; answers with the HTTP status and the body.
typedef PushOpener = Future<(int, String)> Function(
    String method, Uri url, Map<String, String> headers, String? body, Duration timeout);

Future<(int, String)> _open(String method, Uri url, Map<String, String> headers, String? body, Duration timeout) async {
  final client = HttpClient()..connectionTimeout = timeout;
  Future<(int, String)> run() async {
    final req = await client.openUrl(method, url);
    req.followRedirects = false; // it would carry the token to another address
    headers.forEach(req.headers.set);
    if (body != null) {
      final data = utf8.encode(body);
      req.contentLength = data.length;
      req.add(data);
    }
    final res = await req.close();
    final out = <int>[];
    await for (final part in res) {
      out.addAll(part);
      if (out.length >= 65536) break;
    }
    return (res.statusCode, utf8.decode(out, allowMalformed: true));
  }

  try {
    return await run().timeout(timeout);
  } finally {
    client.close(force: true);
  }
}

/// One request to the ntfy server; throws [PushError].
Future<void> pushCall(Map<String, dynamic> o, String method,
    {String path = '', Map<String, dynamic>? body, PushOpener opener = _open, Duration timeout = const Duration(seconds: 15)}) async {
  final token = o['push_token'] as String;
  final int status;
  final String text;
  try {
    (status, text) = await opener(
        method,
        Uri.parse('${o['push_server']}/$path'),
        {
          'User-Agent': 'SteamIdleAutomation',
          'Content-Type': 'application/json',
          if (token.isNotEmpty) 'Authorization': 'Bearer $token',
        },
        body == null ? null : jsonEncode(body),
        timeout);
  } on Exception catch (e) {
    throw PushError('net', e is SocketException ? e.osError?.message ?? 'SocketException' : '${e.runtimeType}');
  }
  if (status == 401 || status == 403) throw PushError('login', '$status');
  if (status == 429) throw const PushError('quota', '429');
  if (status >= 500 || status == 408) throw PushError('net', 'HTTP $status');
  if (status < 200 || status >= 300) throw PushError('http', 'HTTP $status');
  if (body == null) return;
  Object? answer;
  try {
    answer = jsonDecode(text);
  } on FormatException {
    answer = null;
  }
  // some other web page answered with "200 OK"
  if (answer is! Map || !answer.containsKey('id')) throw const PushError('http', 'no ntfy server');
}

class _Message {
  _Message(this.kind, this.text, {this.title = '', this.done});
  final String kind, text, title;
  final void Function(bool ok)? done;
  late DateTime at;
}

/// [status] = `remoteStatus` of the program, [save] stores settings, [folder] is the data folder.
class PhonePush extends ChangeNotifier {
  PhonePush({
    required this.status,
    required this.save,
    required this.log,
    required this.folder,
    this.t = ppT,
    this.opener = _open,
    this.clock = DateTime.now,
  });

  final Map<String, dynamic> Function() status;
  final void Function(Map<String, dynamic> patch) save;
  final void Function(String text) log;
  final String Function() folder;
  final String Function(String key, [Map<String, Object?> args]) t;
  final PushOpener opener;
  final DateTime Function() clock;

  Map<String, dynamic> _o = pushOptions(const {});
  RemoteEventFeed _feed = RemoteEventFeed(maxLength: 1);
  DateTime? _nextLook, _flushAt, _alarmAt, _alarmNext, _last, _retryAt;
  late final DateTime _started = clock();
  List<String> _games = []; // finished games that wait to be told together
  int _free = 0, _sent = 0, _failures = 0;
  final Queue<_Message> _queue = Queue();
  bool? _alarmWant; // null = leave it as it is
  Map<String, dynamic> _alarmHome = const {}; // the channel the alarm was scheduled on
  String _day = '', _error = '', _detail = '';
  bool _busy = false, _closing = false, _gone = false, _loaded = false;
  Future<void> _work = Future.value();

  Map<String, dynamic> get options => _o;
  bool on(String key) => _o[key] == true;
  int number(String key) => _o[key] as int;
  String text(String key) => _o[key] as String;
  List<String> get tell => (_o['push_tell'] as List).cast<String>();
  bool get sending => _queue.any((m) => m.kind == 'test');
  String get error => _error;
  DateTime? get alarmAt => _alarmAt;
  int get sentToday => _day == _today() ? _sent : 0;

  /// Everything that waits has been tried once (tests).
  @visibleForTesting
  Future<void> get settled => _work;

  // -- from the program -------------------------------------------------------------------------------
  /// The settings as they were read from config.json.
  void setOptions(Map<String, dynamic> raw) {
    final o = pushOptions(raw);
    final moved = _alarmAt != null && (o['push_server'] != _alarmHome['push_server'] || o['push_topic'] != _alarmHome['push_topic']);
    _o = o;
    if (_alarmAt != null && (moved || !on('push_enabled'))) _alarmWant = false;
    if (!on('push_enabled')) {
      for (final m in _queue.where((m) => m.kind != 'test').toList()) {
        _drop(m);
      }
      if (_queue.isEmpty) _error = '';
    }
    _begin();
    _changed();
  }

  /// The owner changed something: save it and try again at once.
  void patch(Map<String, dynamic> values) {
    final next = pushOptions({..._o, ...values});
    if (next['push_enabled'] == true && (next['push_topic'] as String).isEmpty) next['push_topic'] = newPushTopic();
    save({
      for (final k in next.keys)
        if (values.containsKey(k) || '${next[k]}' != '${_o[k]}') k: next[k],
    });
    _retryAt = _alarmNext = null;
    _failures = 0;
    setOptions(next);
  }

  /// About once a second.
  void tick() {
    if (_closing || _gone) return;
    if (!_loaded) _load();
    if (!on('push_enabled')) {
      _feed = RemoteEventFeed(maxLength: 1);
      _begin(); // an alarm may still have to be taken away
      return;
    }
    if (text('push_topic').isEmpty) patch(const {});
    final now = clock();
    if (_nextLook == null || !now.isBefore(_nextLook!)) {
      final watch = Stopwatch()..start();
      _lookAround();
      final rest = watch.elapsed * 50;
      _nextLook = now.add(rest > _look ? rest : _look);
    }
    if (_flushAt != null && !now.isBefore(_flushAt!)) _flush();
    _begin();
  }

  /// One message of another part of the program. [kind] = an entry of [kPushTell] or [kPushOwnSwitch].
  ///
  /// False = not wanted (push or this kind is switched off), nothing happens and [done] stays silent.
  /// Otherwise [done] is called once: true = the server has taken it, false = given up (refused, too old,
  /// daily limit, program closing).
  bool send(String kind, String title, String text, {void Function(bool ok)? done}) {
    if (_closing || !on('push_enabled') || !(kPushOwnSwitch.contains(kind) || tell.contains(kind))) return false;
    _put(_Message(kind, text, title: title, done: done));
    return true;
  }

  /// At once, whatever is switched off.
  void test() {
    if (text('push_topic').isEmpty) patch({'push_topic': newPushTopic()});
    _retryAt = null;
    _error = '';
    _queue.addFirst(_Message('test', t('pp_test_text'))..at = clock());
    _begin();
    _changed();
  }

  /// The program ends. For an update the alarm stays: it rings when the new version never comes up.
  Future<void> close({bool update = false, Duration wait = const Duration(seconds: 5)}) async {
    if (_closing) return _work.timeout(wait, onTimeout: () {});
    _flush();
    _closing = true;
    _alarmWant = update || _alarmAt == null ? null : false;
    _alarmNext = _retryAt = null;
    _begin();
    await _work.timeout(wait, onTimeout: () {});
  }

  @override
  void dispose() {
    _gone = true;
    super.dispose();
  }

  /// The state in one or two sentences.
  String line() {
    if (sending) return t('pp_state_sending');
    if (_error.isNotEmpty) return t('pp_err_$_error', {'error': _detail});
    final parts = [if (_last != null) t('pp_state_last', {'time': _hm(_last!), 'count': sentToday})];
    if (!on('push_enabled')) return parts.isEmpty ? t('pp_state_off') : parts.first;
    if (_alarmAt != null && _alarmAt!.isAfter(clock())) parts.add(t('pp_state_alarm', {'time': _hm(_alarmAt!)}));
    return parts.isEmpty ? t('pp_state_wait') : parts.join(' · ');
  }

  /// What the phone app may know; the channel name only travels over an encrypted line.
  Map<String, dynamic> answer(bool encrypted) {
    final topic = encrypted ? text('push_topic') : '';
    return {
      'enabled': on('push_enabled'),
      'server': text('push_server'),
      'state': line(),
      'error': _error,
      'encrypted': encrypted,
      'topic': topic,
      'subscribe': topic.isEmpty ? '' : pushSubscribeUrl(text('push_server'), topic),
    };
  }

  /// `push_on` / `push_off` / `push_test` of the phone app; null = not ours.
  Map<String, dynamic>? action(String name) {
    switch (name) {
      case 'push_on' || 'push_off':
        patch({'push_enabled': name == 'push_on'});
        return {'ok': true, 'message': line()};
      case 'push_test':
        test();
        return {'ok': true, 'message': t('pp_state_sending')};
    }
    return null;
  }

  // -- what is worth a message ---------------------------------------------------------------------------
  void _lookAround() {
    final s = status();
    final running = RemoteEventFeed.modes.any((m) => (s[m] as Map?)?['running'] == true);
    final events = _feed.observe(s);
    const single = ['game_finished', 'free_claimed']; // the last game belongs before "all done"
    for (final first in const [true, false]) {
      events.where((e) => single.contains(e['kind']) == first).forEach(_event);
    }
    if (tell.contains('offline') && (running || !on('push_offline_running'))) {
      _alarmWant = true;
    } else if (clock().difference(_started) > kPushGrace || _alarmNext != null) {
      _alarmWant = _alarmAt != null ? false : null;
    }
  }

  void _event(Map<String, dynamic> event) {
    final kind = event['kind'] as String;
    void collect() => _flushAt ??= clock().add(Duration(minutes: number('push_collect_minutes')));
    if (kind == 'game_finished') {
      if (!tell.contains('game')) return;
      _games.add('${event['name'] ?? event['appid'] ?? ''}');
      collect();
    } else if (kind == 'free_claimed') {
      if (!tell.contains('free')) return;
      _free += (event['count'] as num?)?.toInt() ?? 0;
      collect();
    } else {
      final [mode, what] = kind.split('_');
      if (!tell.contains(what)) return;
      _flush(); // first the last games, then "all done"
      final name = t(mode == 'free' ? 'view_free' : 'autostart_mode_$mode').replaceFirst(RegExp(r'^[^\p{L}\p{N}]+', unicode: true), '');
      _put(_Message(what, t('pp_msg_$what', {'mode': name})));
    }
  }

  void _flush() {
    final games = _games, free = _free;
    _games = [];
    _free = 0;
    _flushAt = null;
    if (!on('push_enabled')) return;
    if (games.isNotEmpty) {
      _put(_Message(
          'game',
          !on('push_names')
              ? t('pp_msg_count', {'count': games.length})
              : games.length == 1
                  ? t('pp_msg_game', {'name': games.first})
                  : t('pp_msg_games', {'count': games.length, 'names': games.take(8).join(', ') + (games.length > 8 ? ' …' : '')})));
    }
    if (free > 0) _put(_Message('free', t('pp_msg_free', {'count': free})));
  }

  void _put(_Message m) {
    if (_queue.length >= 100) _drop(_queue.first);
    _queue.add(m..at = clock());
    _begin();
  }

  // -- sending -------------------------------------------------------------------------------------------
  void _begin() {
    if (_busy || _gone && !_closing) return;
    if (_job(clock()).isEmpty) return;
    _busy = true;
    _work = _run();
  }

  String _job(DateTime now) {
    if (_retryAt != null && now.isBefore(_retryAt!)) return '';
    final due = switch (_alarmWant) {
      null => false,
      true => _alarmNext == null || !now.isBefore(_alarmNext!),
      false => _alarmAt != null,
    };
    return due ? 'alarm' : (_queue.isNotEmpty ? 'message' : '');
  }

  Future<void> _run() async {
    try {
      for (var job = _job(clock()); job.isNotEmpty; job = _job(clock())) {
        final message = job == 'message' ? _queue.first : null;
        final o = {..._o};
        try {
          if (message != null) {
            await _send(message, o);
          } else if (_alarmWant == true) {
            await _arm(o);
          } else {
            await _disarm({...o, ..._alarmHome});
          }
        } on PushError catch (e) {
          _failed(e, message);
        } catch (e) {
          _failed(PushError('http', '${e.runtimeType}'), message);
        }
        _changed();
      }
    } finally {
      _busy = false;
    }
  }

  Future<void> _call(Map<String, dynamic> o, String method, {String path = '', Map<String, dynamic>? body}) =>
      pushCall(o, method, path: path, body: body, opener: opener, timeout: Duration(seconds: _closing ? 4 : 15));

  Map<String, dynamic> _body(String kind, String text, Map<String, dynamic> o, DateTime when, [String title = '']) {
    final name = o['push_pc_name'] == true ? 'Steam Idle · ${Platform.localHostname}' : 'Steam Idle';
    final full = title.isEmpty ? name : '$name: $title';
    return {
      'topic': o['push_topic'],
      'title': String.fromCharCodes(full.runes.take(200)),
      'message': cutPushText(text),
      'priority': pushPriority(kind, o, when),
      'tags': [_tags[kind] ?? 'bell'],
      if (o['push_click'] == true) 'click': kPushClick,
    };
  }

  Future<void> _send(_Message m, Map<String, dynamic> o) async {
    final now = clock(), age = now.difference(m.at);
    if (_day != _today()) {
      _day = _today();
      _sent = 0;
    }
    final full = _sent >= (o['push_day_max'] as int);
    if (m.kind != 'test' && (age > kPushMaxAge || full)) {
      _drop(m);
      if (full && _error != 'limit') {
        _error = 'limit';
        _detail = '';
        log(t('pp_err_limit'));
      }
      return;
    }
    final text = m.kind != 'test' && age > _late ? '${m.text} (${_hm(m.at)})' : m.text;
    await _call(o, 'POST', body: _body(m.kind, text, o, now, m.title));
    _drop(m, true);
    _sent++;
    _last = now;
    _good();
    _store();
  }

  Future<void> _arm(Map<String, dynamic> o) async {
    final now = clock(), minutes = o['push_offline_minutes'] as int, rang = _rang(now);
    final at = now.add(Duration(minutes: minutes));
    await _call(o, 'POST', body: {
      ..._body('offline', t('pp_msg_offline', {'minutes': minutes}), o, at),
      'delay': '${minutes}m',
      'sequence_id': kPushAlarmId,
    });
    _alarmAt = at;
    _alarmNext = now.add(pushRenew(o));
    _rememberHome(o);
    _good();
    _store();
    if (rang) _back(now);
  }

  Future<void> _disarm(Map<String, dynamic> o) async {
    final now = clock(), rang = _rang(now);
    if (!rang && '${o['push_topic']}'.isNotEmpty) {
      await _call(o, 'DELETE', path: '${Uri.encodeComponent('${o['push_topic']}')}/$kPushAlarmId');
    }
    _alarmAt = _alarmNext = null;
    _alarmWant = null;
    _good();
    _store();
    if (rang && on('push_enabled') && !_closing) _back(now);
  }

  bool _rang(DateTime now) => _alarmAt != null && !_alarmAt!.isAfter(now);
  void _back(DateTime now) => _queue.addFirst(_Message('back', t('pp_msg_back'))..at = now);
  void _rememberHome(Map<String, dynamic> o) =>
      _alarmHome = {for (final k in const ['push_server', 'push_topic', 'push_token']) k: o[k]};

  void _good() {
    _failures = 0;
    _retryAt = null;
    _error = _detail = '';
  }

  void _drop(_Message m, [bool sent = false]) {
    if (!_queue.remove(m)) return;
    try {
      m.done?.call(sent);
    } catch (_) {
      // its problem, not ours
    }
  }

  void _failed(PushError e, _Message? m) {
    final fresh = _error != e.code;
    _error = e.code;
    _detail = e.detail;
    // a test answers now; a refused message stays refused
    if (m != null && (m.kind == 'test' || e.code == 'http')) _drop(m);
    _retryAt = clock().add(e.code == 'quota' || e.code == 'login'
        ? _quotaRetry
        : Duration(seconds: _retry[math.min(_failures, _retry.length - 1)]));
    _failures++;
    if (_closing) {
      _queue.toList().forEach(_drop); // one attempt has to do
      _alarmWant = null;
    }
    if (fresh) log('${t('pp_title')}: ${t('pp_err_${e.code}', {'error': e.detail})}');
  }

  void _changed() {
    if (!_gone) notifyListeners();
  }

  static String _two(int v) => v.toString().padLeft(2, '0');
  static String _hm(DateTime d) => '${_two(d.hour)}:${_two(d.minute)}';
  String _today() {
    final d = clock();
    return '${d.year}-${_two(d.month)}-${_two(d.day)}';
  }

  // -- what outlives the program ----------------------------------------------------------------------------
  File get _file => File('${folder()}${Platform.pathSeparator}$kPushStateFile');

  void _load() {
    _loaded = true;
    try {
      final data = jsonDecode(_file.readAsStringSync()) as Map;
      final alarm = (data['alarm_at'] as num?)?.toInt() ?? 0;
      _day = '${data['day'] ?? ''}';
      _sent = math.max(0, (data['sent'] as num?)?.toInt() ?? 0);
      if (alarm > 0 && _alarmAt == null && text('push_topic').isNotEmpty) {
        _alarmAt = DateTime.fromMillisecondsSinceEpoch(alarm * 1000);
        _rememberHome(_o);
      }
    } catch (_) {
      // then it counts from zero
    }
  }

  void _store() {
    if (folder().isEmpty) return;
    try {
      SafeStore.atomicWriteTextSync(
          _file.path,
          SafeStore.encode({
            'alarm_at': _alarmAt == null ? 0 : _alarmAt!.millisecondsSinceEpoch ~/ 1000,
            'day': _day,
            'sent': _sent,
          }));
    } catch (_) {
      // then a restart counts from zero
    }
  }
}
