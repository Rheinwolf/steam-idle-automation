import 'dart:convert';
import 'dart:io';

import 'community_login.dart';
import 'play_detect.dart';
import 'safe_store.dart';

/// Pause while you play on another device (v3.9.5, idea 5 of the checklist).
///
/// Same rules as the Python app's `other_device.py`. `PlayDetect` sees games on this
/// PC only; here Steam is asked what the account plays elsewhere (Steam Deck, laptop):
///
/// * `profile`: the one game the Steam profile shows (Web API key). Games this tool
///   idles show up there too, so a game counts only when neither this tool nor this PC
///   ran it recently.
/// * `devices`: every signed-in Steam client with its running games (Steam login). This
///   PC is left out, so even a game that is idled here counts when it runs on the Deck.
///
/// No answer is never read as "not playing".
const List<String> kOdSources = ['profile', 'devices'];
const List<String> kOdModes = ['playtime', 'achievements', 'cards'];
const List<String> kOdActions = ['pause', 'notify'];
const Duration kOdOwnGrace = Duration(seconds: 300); // the Steam profile lags behind a stopped game
const String kOdOwnFile = 'own_games.json'; // shared with the Python app
const int kOdCheckMin = 30, kOdCheckMax = 1800, kOdCheckDefault = 60;
const int kOdMaxDevices = 10;

/// What a source said; the names are part of the text keys (`od_state_…`).
enum OdState { ok, off, noKey, noLogin, hidden, denied, error }

const Map<OdState, String> kOdStateKey = {
  OdState.ok: 'od_state_ok',
  OdState.off: 'od_state_off',
  OdState.noKey: 'od_state_no_key',
  OdState.noLogin: 'od_state_no_login',
  OdState.hidden: 'od_state_hidden',
  OdState.denied: 'od_state_denied',
  OdState.error: 'od_state_error',
};

typedef OdGame = ({int appid, String name}); // appid 0 = a non-Steam game

class OdHit {
  const OdHit(this.appid, {this.name = '', this.device = '', this.source = 'profile'});
  final int appid;
  final String name;
  final String device; // '' = only the profile knows
  final String source;
}

class OdDevice {
  OdDevice(this.name, {this.here = false, this.reachable = true, this.games = const []});
  final String name;
  bool here;
  final bool reachable;
  final List<OdGame> games;
}

class OdResult {
  OdResult({List<OdHit>? hits, Map<String, OdState>? states, List<OdDevice>? devices, this.partial = false})
      : hits = hits ?? [],
        states = states ?? {},
        devices = devices ?? [];
  List<OdHit> hits;
  final Map<String, OdState> states;
  List<OdDevice> devices;
  bool partial; // a device that counts did not say what it runs

  Set<String> get answered => {
        for (final e in states.entries)
          if (e.value == OdState.ok && !(e.key == 'devices' && partial)) e.key,
      };
}

class _Denied implements Exception {
  const _Denied();
}

// -- options -----------------------------------------------------------------
int _clamp(Object? value, int low, int high, int fallback) {
  final v = value is num ? value : num.tryParse('$value'.trim().replaceAll(',', '.'));
  return v == null || !v.isFinite ? fallback : v.toInt().clamp(low, high);
}

List<String> odParseNames(Object? value) {
  final parts = value is Iterable ? value : '${value ?? ''}'.replaceAll(';', ',').split(',');
  final out = <String>[];
  for (final part in parts) {
    final name = '$part'.trim();
    if (name.isNotEmpty && !out.any((n) => n.toLowerCase() == name.toLowerCase())) out.add(name);
  }
  return out.take(50).toList();
}

/// The `other_device_*` values of config.json (same keys and limits as in the Python app).
class OdOptions {
  const OdOptions({
    this.enabled = true,
    this.action = 'pause',
    this.modes = kOdModes,
    this.profile = true,
    this.devices = true,
    this.checkSeconds = kOdCheckDefault,
    this.resumeMinutes = 2,
    this.errorMinutes = 15,
    this.nonsteam = false,
    this.skipDevices = const [],
  });

  factory OdOptions.fromConfig(Map<String, dynamic> raw) {
    final action = raw['other_device_action'];
    final modes = raw['other_device_modes'];
    return OdOptions(
      enabled: raw['other_device_enabled'] != false,
      action: kOdActions.contains(action) ? action as String : 'pause',
      modes: modes is List ? [for (final m in kOdModes) if (modes.contains(m)) m] : kOdModes,
      profile: raw['other_device_profile'] != false,
      devices: raw['other_device_devices'] != false,
      checkSeconds: _clamp(raw['other_device_check_seconds'], kOdCheckMin, kOdCheckMax, kOdCheckDefault),
      resumeMinutes: _clamp(raw['other_device_resume_minutes'], 0, 240, 2),
      errorMinutes: _clamp(raw['other_device_error_minutes'], 0, 1440, 15),
      nonsteam: raw['other_device_nonsteam'] == true,
      skipDevices: odParseNames(raw['other_device_skip_devices']),
    );
  }

  final bool enabled;
  final String action;
  final List<String> modes;
  final bool profile;
  final bool devices;
  final int checkSeconds;
  final int resumeMinutes;
  final int errorMinutes;
  final bool nonsteam;
  final List<String> skipDevices;

  Map<String, dynamic> toConfig() => {
        'other_device_enabled': enabled,
        'other_device_action': action,
        'other_device_modes': modes,
        'other_device_profile': profile,
        'other_device_devices': devices,
        'other_device_check_seconds': checkSeconds,
        'other_device_resume_minutes': resumeMinutes,
        'other_device_error_minutes': errorMinutes,
        'other_device_nonsteam': nonsteam,
        'other_device_skip_devices': skipDevices,
      };

  /// A copy with some config values replaced, cleaned like a loaded file.
  OdOptions patched(Map<String, dynamic> patch) => OdOptions.fromConfig({...toConfig(), ...patch});
}

// -- Steam answers -----------------------------------------------------------
/// AppID of a `gameid`; 0 for non-Steam shortcuts, `null` when nothing runs.
int? odSplitGameId(Object? raw) {
  final gid = BigInt.tryParse('$raw'); // shortcut ids do not fit into a signed 64-bit number
  if (gid == null || gid <= BigInt.zero) return null;
  return gid < BigInt.from(0x80000000) ? gid.toInt() : 0;
}

/// State and game of a GetPlayerSummaries answer. A private profile is hidden, not "no game".
(OdState, OdGame?) odParseSummary(Object? payload, String steamId) {
  final body = payload is Map ? payload['response'] : null;
  final players = body is Map ? body['players'] : null;
  for (final p in players is List ? players : const []) {
    if (p is! Map || '${p['steamid']}' != steamId) continue;
    final appid = odSplitGameId(p['gameid']);
    if (appid != null) return (OdState.ok, (appid: appid, name: '${p['gameextrainfo'] ?? ''}'));
    return (p['communityvisibilitystate'] == 3 ? OdState.ok : OdState.hidden, null);
  }
  return (OdState.error, null);
}

/// Instance id and machine name of every signed-in Steam client.
List<(String, String)> odParseSessions(Object? payload) {
  final body = payload is Map ? payload['response'] : null;
  final rows = body is Map ? body['sessions'] : null;
  return [
    for (final r in rows is List ? rows : const [])
      if (r is Map && r['client_instanceid'] != null) ('${r['client_instanceid']}', '${r['machine_name'] ?? ''}'),
  ];
}

/// Running games of a GetClientInfo answer; `null` when the client did not answer.
List<OdGame>? odParseRunning(Object? payload) {
  final body = payload is Map ? payload['response'] : null;
  final info = body is Map ? body['client_info'] : null;
  if (info is! Map || info.isEmpty) return null;
  final rows = info['running_games'];
  final out = <OdGame>[];
  for (final r in rows is List ? rows : const []) {
    final appid = r is Map ? odSplitGameId(r['appid']) : null;
    if (appid != null) out.add((appid: appid, name: '${(r as Map)['extra_info'] ?? ''}'));
  }
  return out;
}

/// The access token inside `steamLoginSecure` (`steamid||token`), '' when missing or expired.
String odTokenFromLogin(String value, {DateTime? now}) {
  try {
    final raw = Uri.decodeComponent(value.trim());
    final cut = raw.indexOf('||');
    final token = cut < 0 ? '' : raw.substring(cut + 2);
    final parts = token.split('.');
    if (parts.length != 3) return '';
    final claims = jsonDecode(utf8.decode(base64Url.decode(base64Url.normalize(parts[1]))));
    final exp = claims is Map ? (claims['exp'] ?? 0) as num : 0;
    final seconds = (now ?? DateTime.now()).millisecondsSinceEpoch / 1000;
    return exp == 0 || exp > seconds ? token : '';
  } catch (_) {
    return '';
  }
}

/// Steam reports the computer name; Windows may cut it to 15 characters.
bool odIsThisPc(String name, String host) {
  final a = name.trim().toLowerCase();
  final b = host.trim().toLowerCase().split('.').first;
  if (a.isEmpty || b.isEmpty) return false;
  return a.split('.').first == b ||
      (b.length > 15 && a == b.substring(0, 15)) ||
      (a.length > 15 && b == a.substring(0, 15));
}

String odHostName() {
  final name = Platform.environment['COMPUTERNAME'] ?? '';
  return name.isNotEmpty ? name : Platform.localHostname;
}

// -- asking ------------------------------------------------------------------
typedef OdGet = Future<(int, String)> Function(Uri uri, String cookies);

Future<(int, String)> odHttpGet(Uri uri, String cookies) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final req = await client.getUrl(uri);
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
    if (cookies.isNotEmpty) req.headers.set(HttpHeaders.cookieHeader, cookies);
    final resp = await req.close().timeout(const Duration(seconds: 15));
    final text = await resp.transform(const Utf8Decoder(allowMalformed: true)).join().timeout(const Duration(seconds: 15));
    return (resp.statusCode, text);
  } finally {
    client.close(force: true);
  }
}

/// Asks both sources once; never throws.
class OdProber {
  /// [ownFile]: where the own games are noted for the next start. Right after an update the Steam
  /// profile still shows a game of the previous version; it must not count as another device (v4.1.5).
  OdProber({OdGet? get, Future<Set<int>> Function()? local, String? host, DateTime Function()? clock, String Function()? ownFile})
      : _get = get ?? odHttpGet,
        _local = local ?? PlayDetect.runningAppIds,
        _host = host ?? odHostName(),
        _clock = clock ?? DateTime.now,
        _ownFile = ownFile;

  final OdGet _get;
  final Future<Set<int>> Function() _local;
  final String _host;
  final DateTime Function() _clock;
  final String Function()? _ownFile;
  final Map<int, DateTime> _own = {};

  void remember(Iterable<int> appids) {
    final now = _clock();
    for (final a in appids) {
      _own[a] = now;
    }
  }

  void _dropOld() {
    final now = _clock();
    _own.removeWhere((_, seen) => now.isBefore(seen) || now.difference(seen) > kOdOwnGrace);
  }

  /// Adds what the previous program noted and writes the list for the next one. Never throws.
  Future<void> syncOwn() async {
    final file = _ownFile;
    if (file == null) {
      _dropOld();
      return;
    }
    try {
      final path = file();
      final raw = await SafeStore.readJson(path, fallback: const <String, dynamic>{}, expect: (v) => v is Map);
      for (final e in (raw as Map).entries) {
        final appid = int.tryParse('${e.key}');
        final at = e.value;
        if (appid == null || at is! num || !at.isFinite) continue;
        final seen = DateTime.fromMillisecondsSinceEpoch((at * 1000).round());
        final known = _own[appid];
        if (known == null || seen.isAfter(known)) _own[appid] = seen;
      }
      _dropOld();
      await SafeStore.atomicWriteJson(path, {for (final e in _own.entries) '${e.key}': e.value.millisecondsSinceEpoch / 1000});
    } catch (_) {
      _dropOld(); // not readable or writable: as before, only this run is remembered
    }
  }

  Future<OdResult> probe(
    OdOptions opts, {
    required String apiKey,
    required String steamId,
    String sessionId = '',
    String loginSecure = '',
    Iterable<int> ours = const [],
    Iterable<int> ignored = const [],
  }) async {
    final res = OdResult();
    remember(ours);
    final skip = {...PlayDetect.defaultIgnored, ...ignored};
    final key = apiKey.trim();
    final sid = steamId.trim();
    OdGame? profileGame;

    if (!opts.profile) {
      res.states['profile'] = OdState.off;
    } else if (key.length != 32 || !RegExp(r'^\d+$').hasMatch(sid)) {
      res.states['profile'] = OdState.noKey;
    } else {
      try {
        final uri = Uri.https('api.steampowered.com', '/ISteamUser/GetPlayerSummaries/v2/', {'key': key, 'steamids': sid});
        final (state, game) = odParseSummary(await _json(uri), sid);
        res.states['profile'] = state;
        profileGame = game;
      } catch (e) {
        res.states['profile'] = e is _Denied ? OdState.denied : OdState.error;
      }
    }

    if (!opts.devices) {
      res.states['devices'] = OdState.off;
    } else if (loginSecure.trim().isEmpty) {
      res.states['devices'] = OdState.noLogin;
    } else {
      try {
        res.devices = await _devices(sessionId, loginSecure);
        res.states['devices'] = OdState.ok;
      } catch (e) {
        res.states['devices'] = e is _Denied ? OdState.denied : OdState.error;
      }
    }

    // Read this PC last: a game started here a second ago must not look like another device.
    try {
      remember(await _local());
    } catch (_) {}
    await syncOwn();
    final own = _own.keys.toSet();

    // The profile does not say where a non-Steam game runs; only the device list does.
    final g = profileGame;
    if (g != null && g.appid != 0 && !own.contains(g.appid) && !skip.contains(g.appid)) {
      res.hits.add(OdHit(g.appid, name: g.name));
    }

    _markHere(res.devices, own);
    final knownHere = res.devices.any((d) => d.here);
    final skipNames = {for (final n in opts.skipDevices) n.toLowerCase()};
    bool skipped(OdDevice d) => skipNames.contains(d.name.toLowerCase());
    final skippedGames = <int>{};
    for (final dev in res.devices) {
      if (dev.here) continue;
      if (skipped(dev)) {
        skippedGames.addAll(dev.games.map((g) => g.appid));
        continue;
      }
      for (final g in dev.games) {
        if (skip.contains(g.appid) || (g.appid == 0 && !opts.nonsteam) || (!knownHere && own.contains(g.appid))) continue;
        res.hits.add(OdHit(g.appid, name: g.name, device: dev.name, source: 'devices'));
      }
    }
    // A game on a device that does not count must not come back through the profile,
    // and a game both sources know is named once, with its device.
    final named = {for (final h in res.hits) if (h.source == 'devices') h.appid};
    res.hits = [
      for (final h in res.hits)
        if (h.source == 'devices' || (!skippedGames.contains(h.appid) && !named.contains(h.appid))) h,
    ];
    res.partial = res.devices.any((d) => !d.reachable && !d.here && !skipped(d));
    return res;
  }

  void _markHere(List<OdDevice> devices, Set<int> own) {
    for (final d in devices) {
      d.here = odIsThisPc(d.name, _host);
    }
    if (devices.any((d) => d.here)) return;
    int shared(OdDevice d) => d.games.map((g) => g.appid).toSet().intersection(own).length;
    final match = devices.where((d) => shared(d) > 0).toList();
    // renamed PC: the client that runs several of our games
    if (match.length == 1 && shared(match.single) > 1) match.single.here = true;
  }

  Future<Object?> _json(Uri uri, [String cookies = '']) async {
    final (status, body) = await _get(uri, cookies);
    if (status == 401 || status == 403) throw const _Denied();
    if (status != 200) throw HttpException('HTTP $status'); // never the address: it holds the key
    return jsonDecode(body);
  }

  Future<Object?> _comm(String method, String token, [Map<String, String> params = const {}]) =>
      _json(Uri.https('api.steampowered.com', '/IClientCommService/$method/v1/', {'access_token': token, ...params}));

  Future<List<OdDevice>> _devices(String sessionId, String loginSecure) async {
    var token = odTokenFromLogin(loginSecure);
    Object? payload;
    try {
      if (token.isEmpty) throw const _Denied();
      payload = await _comm('GetAllClientLogonInfo', token);
    } on _Denied {
      token = await _communityToken(sessionId, loginSecure);
      payload = await _comm('GetAllClientLogonInfo', token);
    }
    final out = <OdDevice>[];
    for (final (instance, name) in odParseSessions(payload).take(kOdMaxDevices)) {
      List<OdGame>? games;
      try {
        games = odParseRunning(await _comm('GetClientInfo', token, {'client_instanceid': instance}));
      } catch (_) {}
      out.add(OdDevice(name.isEmpty ? '?' : name, reachable: games != null, games: games ?? const []));
    }
    return out;
  }

  /// The community token for other helpers; `null` = signed out.
  Future<String?> communityToken(String sessionId, String loginSecure) async {
    try {
      return await _communityToken(sessionId, loginSecure);
    } on _Denied {
      return null;
    }
  }

  /// A fresh web token from the community site, for logins whose own token the API refuses.
  Future<String> _communityToken(String sessionId, String loginSecure) async {
    Object? data;
    try {
      data = await _json(Uri.https('steamcommunity.com', '/pointssummary/ajaxgetasyncconfig'),
          'sessionid=$sessionId; steamLoginSecure=${await CommunityLogin.secureFor(loginSecure)}');
    } on FormatException {
      throw const _Denied(); // the sign-in page instead of JSON: the login has expired
    }
    final inner = data is Map ? data['data'] : null;
    final token = inner is Map ? '${inner['webapi_token'] ?? ''}' : '';
    if (token.isEmpty) throw const _Denied();
    return token;
  }
}

// -- deciding ----------------------------------------------------------------
enum OdAction { none, pause, resume, giveUp }

/// Turns answers into pause, resume or giving up.
class OdWatcher {
  OdWatcher({DateTime Function()? clock}) : _clock = clock ?? DateTime.now;

  final DateTime Function() _clock;
  bool active = false;
  List<OdHit> hits = const [];
  Set<String> _triggers = const {};
  DateTime? _quietSince;
  DateTime? _silentSince;

  void reset() {
    active = false;
    hits = const [];
    _triggers = const {};
    _quietSince = _silentSince = null;
  }

  OdAction update(OdResult res, {required int resumeMinutes, required int errorMinutes}) {
    final now = _clock();
    if (res.hits.isNotEmpty) {
      _quietSince = _silentSince = null;
      hits = res.hits;
      _triggers = {for (final h in res.hits) h.source};
      if (active) return OdAction.none;
      active = true;
      return OdAction.pause;
    }
    if (!active) return OdAction.none;
    if (res.answered.containsAll(_triggers)) {
      _silentSince = null;
      if (now.difference(_quietSince ??= now) < Duration(minutes: resumeMinutes)) return OdAction.none;
      reset();
      return OdAction.resume;
    }
    // the source that saw the game does not answer: unknown, so keep waiting
    _quietSince = null;
    if (errorMinutes > 0 && now.difference(_silentSince ??= now) >= Duration(minutes: errorMinutes)) {
      reset();
      return OdAction.giveUp;
    }
    return OdAction.none;
  }
}
