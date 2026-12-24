/// Data of the phone remote API v1 (docs/REMOTE_API.md).
///
/// Every field has a default and unknown fields are ignored, because the PC
/// may add fields at any time inside API version 1.
library;

import '../l10n/l10n.dart';
import '../shared/relay_letter.dart' show RelayWay;

int _i(Object? v, [int d = 0]) => v is num ? v.toInt() : (v is String ? int.tryParse(v) ?? d : d);
double _d(Object? v, [double d = 0]) => v is num ? v.toDouble() : (v is String ? double.tryParse(v) ?? d : d);
double? _dn(Object? v) => v is num ? v.toDouble() : null;
String _s(Object? v, [String d = '']) => v == null ? d : v.toString();
bool _b(Object? v, [bool d = false]) => v is bool ? v : d;
Map<String, dynamic> _m(Object? v) => v is Map ? v.cast<String, dynamic>() : const {};
List<Map<String, dynamic>> _ml(Object? v) =>
    v is List ? v.whereType<Map>().map((e) => e.cast<String, dynamic>()).toList() : const [];

/// One paired PC, as stored on the phone.
class Pc {
  const Pc({
    required this.id,
    required this.host,
    required this.port,
    required this.token,
    String? name,
    this.app = '',
    this.os = '',
    this.version = '',
    this.notify = true,
    this.lastSeq = -1,
    this.fp = '',
    this.secret = '',
    this.offlineAlarm = true,
    this.offlineMinutes = 30,
    this.lastOkMs = 0,
    this.offlineAlerted = false,
    this.relay,
  }) : name = name ?? host;

  /// "Windows 11", "Ubuntu 24.04" and so on, sent by the PC since v4.7.9; '' = not known.
  final String os;
  final String id, host, token, name, app, version;

  /// Pinned SHA-256 fingerprint of the PC's certificate (hex); empty = plain HTTP.
  final String fp;

  /// Pairing secret: lets the phone check a renewed certificate without a new QR code.
  final String secret;
  final int port;
  final bool notify;
  final int lastSeq;

  /// Offline alarm: tell me when this PC was reachable and then stays unreachable for [offlineMinutes].
  final bool offlineAlarm;
  final int offlineMinutes;

  /// Last time the background check reached the PC (ms since epoch), 0 = never.
  final int lastOkMs;

  /// The offline alarm was already shown for this outage (no repeat until the PC is back).
  final bool offlineAlerted;

  /// v4.5.9: the way to this PC on the road, learned from it at home; `null` = none.
  final RelayWay? relay;

  bool get encrypted => fp.isNotEmpty;
  String get baseUrl => '${encrypted ? 'https' : 'http'}://${host.contains(':') ? '[$host]' : host}:$port';
  /// "Desktop app (Windows 11)"; the system comes from the PC (v4.7.9), older ones do not send it.
  String get programLabel => app.isEmpty && os.isEmpty ? '' : '${t('app_desktop')}${os.isEmpty ? '' : ' ($os)'}';

  Pc copyWith({String? host, String? token, String? name, String? app, String? os, String? version, bool? notify, int? lastSeq, String? fp, String? secret,
          bool? offlineAlarm, int? offlineMinutes, int? lastOkMs, bool? offlineAlerted, RelayWay? Function()? relay}) =>
      Pc(
        id: id, host: host ?? this.host, port: port, token: token ?? this.token, name: name ?? this.name,
        app: app ?? this.app, os: os ?? this.os, version: version ?? this.version, notify: notify ?? this.notify,
        lastSeq: lastSeq ?? this.lastSeq, fp: fp ?? this.fp, secret: secret ?? this.secret,
        offlineAlarm: offlineAlarm ?? this.offlineAlarm, offlineMinutes: offlineMinutes ?? this.offlineMinutes,
        lastOkMs: lastOkMs ?? this.lastOkMs, offlineAlerted: offlineAlerted ?? this.offlineAlerted,
        relay: relay == null ? this.relay : relay(),
      );

  Map<String, dynamic> toJson() => {
        'id': id, 'host': host, 'port': port, 'token': token, 'name': name, 'app': app, 'os': os,
        'version': version, 'notify': notify, 'lastSeq': lastSeq, 'fp': fp, 'secret': secret,
        'offlineAlarm': offlineAlarm, 'offlineMinutes': offlineMinutes, 'lastOkMs': lastOkMs, 'offlineAlerted': offlineAlerted,
        'relay': ?relay?.toJson(),
      };

  factory Pc.fromJson(Map<String, dynamic> j) => Pc(
        id: _s(j['id']), host: _s(j['host']), port: _i(j['port'], 8765), token: _s(j['token']),
        name: _s(j['name'], _s(j['host'])), app: _s(j['app']), os: _s(j['os']), version: _s(j['version']),
        notify: _b(j['notify'], true), lastSeq: _i(j['lastSeq'], -1), fp: _s(j['fp']), secret: _s(j['secret']),
        offlineAlarm: _b(j['offlineAlarm'], true), offlineMinutes: _i(j['offlineMinutes'], 30).clamp(15, 24 * 60),
        lastOkMs: _i(j['lastOkMs'], 0), offlineAlerted: _b(j['offlineAlerted'], false),
        relay: RelayWay.from(j['relay']),
      );

  @override
  bool operator ==(Object other) => other is Pc && other.toJson().toString() == toJson().toString();
  @override
  int get hashCode => toJson().toString().hashCode;
}

class Ping {
  const Ping({this.app = '', this.version = '', this.api = 1, this.name = '', this.capabilities = const {}, this.tls = false});
  final String app, version, name;
  final int api;
  final bool tls;
  final Set<String> capabilities;

  /// Buttons are shown only for actions the PC announces (empty list = old PC, show all).
  bool can(String action) => capabilities.isEmpty || capabilities.contains('action:$action');

  /// v4.3.1: the PC can send push messages through ntfy (an old PC cannot).
  bool get canPush => capabilities.contains('push');

  /// v4.7.5: the PC tells this app at once, and sends a test the same way.
  bool get canNotifyTest => capabilities.contains('action:notify_test');

  /// The PC answers `details`, `game` and `achievements` (v4.4.8+).
  /// The PC can be reached on the road (v4.5.9).
  bool get canRelay => capabilities.contains('relay');
  bool get canDetails => capabilities.contains('details');

  /// The PC keeps a history of the pings and measures the way to the phone (v4.7.2+).
  bool get canPings => capabilities.contains('pings');

  factory Ping.fromJson(Map<String, dynamic> j) => Ping(
        app: _s(j['app']), version: _s(j['version']), api: _i(j['api'], 1), name: _s(j['name']), tls: _b(j['tls'], false),
        capabilities: (j['capabilities'] is List ? (j['capabilities'] as List) : const []).map((e) => '$e').toSet(),
      );
}

/// Answer of `GET /api/v1/push`. [topic] is empty when the line is not encrypted.
class PushInfo {
  const PushInfo({this.enabled = false, this.topic = '', this.server = '', this.subscribe = '', this.state = '', this.error = ''});
  final bool enabled;
  final String topic, server, subscribe, state, error;

  factory PushInfo.fromJson(Map<String, dynamic> j) => PushInfo(
        enabled: _b(j['enabled'], false), topic: _s(j['topic']), server: _s(j['server']),
        subscribe: _s(j['subscribe']), state: _s(j['state']), error: _s(j['error']),
      );
}

/// Answer of `GET /api/v1/steam_login` (v4.4.6). [url] is empty until Steam has answered and when the line is not encrypted.
class LoginInfo {
  const LoginInfo({this.login = '', this.state = 'idle', this.url = '', this.device = '', this.text = ''});
  final String login, state, url, device, text;

  bool get busy => !const ['idle', 'done', 'failed'].contains(state);

  factory LoginInfo.fromJson(Map<String, dynamic> j) {
    final url = _s(j['url']);
    return LoginInfo(
      login: _s(j['login']), state: _s(j['state'], 'idle'), device: _s(j['device']), text: _s(j['text']),
      url: RegExp(r'^https://s\.team/q/\d{1,4}/\d{1,20}$').hasMatch(url) ? url : '', // only ever Steam's own sign-in
    );
  }
}

class Library {
  const Library({this.total = 0, this.loading = false, this.source = ''});
  final int total;
  final bool loading;
  final String source;
}

class Playtime {
  const Playtime({
    this.running = false, this.standby = false, this.slots = 0, this.active = 0, this.open = 0,
    this.done = 0, this.total = 0, this.progress = 0, this.eta = '', this.etaSub = '',
  });
  final bool running, standby;
  final int slots, active, open, done, total;
  final double progress;
  final String eta, etaSub;
}

class Achievements {
  const Achievements({
    this.running = false, this.standby = false, this.slots = 0, this.active = 0, this.openGames = 0,
    this.unlocked = 0, this.total = 0, this.eta = '', this.etaSub = '',
  });
  final bool running, standby;
  final int slots, active, openGames, unlocked, total;
  final String eta, etaSub;
  double get progress => total > 0 ? unlocked / total : 0;
}

class Free {
  const Free({
    this.running = false, this.available = true, this.waiting = 0, this.claimed = 0, this.skipped = 0,
    this.total = 0, this.claimedSession = 0, this.pauseReason = '', this.pauseUntil, this.login = '',
  });
  final bool running, available;
  final int waiting, claimed, skipped, total, claimedSession;
  final String pauseReason;

  /// v4.4.6: '' (older PC), off, ok, none, needed or running.
  final String login;
  final int? pauseUntil;
}

/// One row of a list: a playtime/achievements game or a free package.
class Game {
  const Game({
    required this.appid, required this.name, this.mode = '', this.state = '', this.hours,
    this.targetHours, this.progress = 0, this.achUnlocked = 0, this.achTotal = -1, this.subid = 0, this.detail = '',
  });
  final int appid, achUnlocked, achTotal, subid;
  final String name, mode, state, detail;
  final double? hours, targetHours;
  final double progress;

  String get capsuleUrl => 'https://cdn.cloudflare.steamstatic.com/steam/apps/$appid/capsule_184x69.jpg';
  String get headerUrl => 'https://cdn.cloudflare.steamstatic.com/steam/apps/$appid/header.jpg';

  factory Game.fromJson(Map<String, dynamic> j) => Game(
        appid: _i(j['appid']), name: _s(j['name'], '${_i(j['appid'])}'), mode: _s(j['mode']),
        state: _s(j['state']), hours: _dn(j['hours']), targetHours: _dn(j['target_hours']),
        progress: _d(j['progress']), achUnlocked: _i(j['ach_unlocked']), achTotal: _i(j['ach_total'], -1),
        subid: _i(j['subid']), detail: _s(j['detail']),
      );
}

class Status {
  const Status({
    this.app = '', this.os = '', this.version = '', this.host = '', this.time = 0, this.library = const Library(),
    this.playtime = const Playtime(), this.achievements = const Achievements(), this.free = const Free(),
    this.active = const [], this.playPaused = '', this.achPaused = '', this.tripwire, this.events,
  });
  /// Why a running mode waits: own_play, other_device, schedule, steam or ''.
  final String playPaused, achPaused;

  /// `null` when the PC does not send them (old version or server mode).
  final Map<String, dynamic>? tripwire, events;
  final String app, os, version, host;
  final int time;
  final Library library;
  final Playtime playtime;
  final Achievements achievements;
  final Free free;
  final List<Game> active;

  factory Status.fromJson(Map<String, dynamic> j) {
    final lib = _m(j['library']), pt = _m(j['playtime']), ach = _m(j['achievements']), fr = _m(j['free']);
    return Status(
      app: _s(j['app']), os: _s(j['os']), version: _s(j['version']), host: _s(j['host']), time: _i(j['time']),
      library: Library(total: _i(lib['total']), loading: _b(lib['loading']), source: _s(lib['source'])),
      playtime: Playtime(
        running: _b(pt['running']), standby: _b(pt['standby']), slots: _i(pt['slots']), active: _i(pt['active']),
        open: _i(pt['open']), done: _i(pt['done']), total: _i(pt['total']), progress: _d(pt['progress']),
        eta: _s(pt['eta']), etaSub: _s(pt['eta_sub']),
      ),
      achievements: Achievements(
        running: _b(ach['running']), standby: _b(ach['standby']), slots: _i(ach['slots']), active: _i(ach['active']),
        openGames: _i(ach['open_games']), unlocked: _i(ach['unlocked']), total: _i(ach['total']),
        eta: _s(ach['eta']), etaSub: _s(ach['eta_sub']),
      ),
      free: Free(
        running: _b(fr['running']), available: _b(fr['available'], true), waiting: _i(fr['waiting']),
        claimed: _i(fr['claimed']), skipped: _i(fr['skipped']), total: _i(fr['total']),
        claimedSession: _i(fr['claimed_session']), login: _s(fr['login']), pauseReason: _s(fr['pause_reason']),
        pauseUntil: fr['pause_until'] is num ? (fr['pause_until'] as num).toInt() : null,
      ),
      active: _ml(j['active']).map(Game.fromJson).toList(),
      playPaused: _s(pt['paused']), achPaused: _s(ach['paused']),
      tripwire: j['tripwire'] is Map ? _m(j['tripwire']) : null,
      events: j['steam_events'] is Map ? _m(j['steam_events']) : null,
    );
  }
}

class GamePage {
  const GamePage(this.total, this.offset, this.items);
  final int total, offset;
  final List<Game> items;
  factory GamePage.fromJson(Map<String, dynamic> j) =>
      GamePage(_i(j['total']), _i(j['offset']), _ml(j['items']).map(Game.fromJson).toList());
}

class RemoteEvent {
  const RemoteEvent({required this.seq, this.time = 0, this.kind = '', this.appid = 0, this.name = '', this.mode = '', this.text = '', this.count = 0});
  final int seq, time, appid, count;
  final String kind, name, mode;

  /// A ready-made message of the PC program (kind `notice`), in the PC program's language.
  final String text;
  factory RemoteEvent.fromJson(Map<String, dynamic> j) => RemoteEvent(
        seq: _i(j['seq']), time: _i(j['time']), kind: _s(j['kind']), appid: _i(j['appid']),
        name: _s(j['name']), mode: _s(j['mode']), text: _s(j['text']), count: _i(j['count']),
      );
}

class EventPage {
  const EventPage(this.seq, this.events, [this.wait = 0]);
  final int seq;

  /// Seconds the PC was ready to wait for news; 0 = it answered at once (an older PC program always does).
  final int wait;
  final List<RemoteEvent> events;
  factory EventPage.fromJson(Map<String, dynamic> j) =>
      EventPage(_i(j['seq']), _ml(j['events']).map(RemoteEvent.fromJson).toList(), _i(j['wait']));
}

/// The lists of `GET /api/v1/games` and their filter values.
enum GameList {
  playtime('playtime', ['all', 'running', 'open', 'done']),
  achievements('achievements', ['all', 'open', 'done', 'checked', 'skipped']),
  free('free', ['all', 'waiting', 'claimed', 'cooldown', 'skipped']);

  const GameList(this.api, this.filters);
  final String api;
  final List<String> filters;
}
