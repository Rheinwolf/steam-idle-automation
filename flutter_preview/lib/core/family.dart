import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'cache_dir.dart';
import 'config_store.dart';
import 'debug_log.dart';
import 'family_texts.dart';
import 'licence.dart';
import 'licence_texts.dart';
import 'other_device.dart';
import 'playlists.dart' show kPlaylistHold, playlistT;
import 'price_target.dart';
import 'run_control.dart';
import 'safe_store.dart';

/// Steam Families (v4.1.2): which games come from the family, whose they are, and when to leave them alone.
///
/// Read only, with three questions to Steam ([kFamilyMethods]). Same rules, options and cache file as
/// `src/steam_idle/family.py`; both are checked against `tests/fixtures/shared/family.json`.
/// Borrowed games are shown at once but only join a run when that is switched on, because a running game
/// occupies somebody's copy. Starting a single game by hand always works.
const String kFamGroup = 'GetFamilyGroupForUser', kFamLibrary = 'GetSharedLibraryApps', kFamPlaytime = 'GetPlaytimeSummary';
const Map<String, String> kFamilyMethods = {kFamGroup: 'GET', kFamLibrary: 'GET', kFamPlaytime: 'POST'};
const String kFamilyFile = 'family.json';
const int _version = 1;
const double _retrySeconds = 600;

const Map<String, Object> kFamilyDefaults = {
  'family_enabled': true,
  'include_family': true,
  'family_show_all': true,
  'family_owner_column': true,
  'family_playtime': true,
  'family_idle': false,
  'family_achievements': false,
  'family_quiet_days': 14,
  'family_min_copies': 1,
  'family_max_parallel': 0,
  'family_guard_own_days': 0,
  'family_skip_members': <String>[],
  'family_refresh_hours': 24,
};
/// Options that change which games are listed: the library is read again.
const List<String> kFamilyReload = [
  'family_enabled', 'include_family', 'family_show_all', 'family_playtime', 'family_refresh_hours', //
];
const Map<String, (int, int)> kFamilyLimits = {
  'family_quiet_days': (0, 365),
  'family_min_copies': (1, 6),
  'family_max_parallel': (0, 32),
  'family_guard_own_days': (0, 365),
  'family_refresh_hours': (1, 720),
};

/// Same words as in the Python app (text key `fam_state_<word>`).
class FamState {
  static const member = 'member', none = 'none', off = 'off', noLogin = 'no_login', otherAccount = 'other_account';
  static const denied = 'denied', error = 'error', unknown = 'unknown';
}

/// Why a game is held back (text key `fam_hold_<word>`).
const List<String> kFamilyHolds = ['off', 'member', 'copies', 'in_use', 'no_data'];

Map<String, Object> normalizeFamily(Map<String, dynamic> raw) {
  final out = <String, Object>{};
  kFamilyDefaults.forEach((key, fallback) {
    final value = raw[key];
    if (fallback is bool) {
      out[key] = value is bool ? value : fallback;
    } else if (fallback is List) {
      out[key] = odParseNames(value);
    } else {
      final n = value is num ? value.toDouble() : double.tryParse('$value'.trim()) ?? double.nan;
      final (low, high) = kFamilyLimits[key]!;
      out[key] = (n.isFinite ? n.truncate() : fallback as int).clamp(low, high);
    }
  });
  return out;
}

/// Steam's number for "not shared" as one of a few words (text key `fam_why_<word>`).
String familyWhyNotShared(int reason) => switch (reason) {
      0 => '',
      1 => 'partner',
      3 => 'free',
      4 => 'private',
      7 => 'dlc',
      8 => 'unreleased',
      9 => 'parent',
      24 => 'pending',
      25 => 'refund',
      2 || >= 10 && <= 26 => 'license',
      _ => 'other',
    };

class FamMember {
  const FamMember(this.steamId, {this.name = '', this.role = ''});
  final String steamId;
  final String name;
  final String role;

  String get label => name.isNotEmpty ? name : '…${steamId.substring(math.max(0, steamId.length - 4))}';
}

class FamApp {
  const FamApp(this.appid, this.name, this.owners, [this.reason = 0]);
  final int appid;
  final String name;
  final List<String> owners;
  final int reason; // 0 = shared
}

/// One line of the member table.
class FamRow {
  const FamRow(this.member, this.me, this.owned, this.shared, this.only, this.borrowed);
  final FamMember member;
  final bool me;
  final int owned, shared, only, borrowed;
}

int _int(Object? v) {
  final n = v is num ? v.toDouble() : double.tryParse('${v ?? ''}');
  return n == null || !n.isFinite ? 0 : n.truncate();
}

Map _body(Object? payload) {
  final body = payload is Map ? payload['response'] : null;
  if (body is! Map) throw const FormatException('unexpected answer');
  return body;
}

Iterable<Map> _rows(Object? v) => v is List ? v.whereType<Map>() : const [];

/// `(family id, name, members)`; `null` = this account is in no family.
(String, String, List<FamMember>)? familyParseGroup(Object? payload) {
  final body = _body(payload);
  if (body['is_not_member_of_any_group'] == true) return null;
  final id = '${body['family_groupid'] ?? '0'}';
  if (id == '0' || id.isEmpty) throw const FormatException('no family id'); // an empty answer is not "no family"
  final group = body['family_group'];
  return (
    id,
    group is Map ? '${group['name'] ?? ''}' : '',
    [
      for (final m in _rows(group is Map ? group['members'] : null))
        if ('${m['steamid'] ?? ''}'.isNotEmpty)
          FamMember('${m['steamid']}', role: const {1: 'adult', 2: 'child'}[_int(m['role'])] ?? '')
    ],
  );
}

Map<int, FamApp> familyParseLibrary(Object? payload) => {
      for (final r in _rows(_body(payload)['apps']))
        if (_int(r['appid']) > 0)
          _int(r['appid']): FamApp(
              _int(r['appid']),
              '${r['name'] ?? ''}'.isEmpty ? 'App ${_int(r['appid'])}' : '${r['name']}',
              [for (final o in r['owner_steamids'] is List ? r['owner_steamids'] as List : const []) '$o'],
              _int(r['exclude_reason']))
    };

Map<int, Map<String, (int, int)>> familyParsePlaytime(Object? payload) {
  final out = <int, Map<String, (int, int)>>{};
  for (final r in _rows(_body(payload)['entries'])) {
    final appid = _int(r['appid']), who = '${r['steamid'] ?? ''}';
    if (appid <= 0 || who.isEmpty) continue;
    final (sec, last) = out.putIfAbsent(appid, () => {})[who] ?? (0, 0);
    out[appid]![who] = (sec + math.max(0, _int(r['seconds_played'])), math.max(last, _int(r['latest_played'])));
  }
  return out;
}

/// The family as Steam described it at [fetched] (unix seconds).
class FamilyShare {
  FamilyShare(this.steamId,
      {this.name = '', this.members = const [], this.apps = const {}, this.play = const {}, this.playKnown = false, this.fetched = 0});

  final String steamId;
  final String name;
  List<FamMember> members;
  Map<int, FamApp> apps;
  Map<int, Map<String, (int, int)>> play; // appid -> who -> (seconds, last)
  bool playKnown;
  final double fetched;

  FamMember member(String id) => members.firstWhere((m) => m.steamId == id, orElse: () => FamMember(id));
  List<String> owners(int appid) => [for (final o in apps[appid]?.owners ?? const <String>[]) member(o).label];

  bool isBorrowed(int appid) {
    final a = apps[appid];
    return a != null && a.reason == 0 && a.owners.isNotEmpty && !a.owners.contains(steamId);
  }

  int get borrowedCount => apps.keys.where(isBorrowed).length;
  double minutes(int appid) => ((play[appid]?[steamId]?.$1 ?? 0) ~/ 60).toDouble();

  /// Who else played it last, and when.
  (String, int)? lastOther(int appid) {
    (String, int)? best;
    play[appid]?.forEach((who, v) {
      if (who == steamId || v.$2 <= 0) return;
      if (best == null || v.$2 > best!.$2 || (v.$2 == best!.$2 && who.compareTo(best!.$1) > 0)) best = (who, v.$2);
    });
    return best == null ? null : (member(best!.$1).label, best!.$2);
  }

  int othersSince(int appid, double since) =>
      (play[appid] ?? const {}).entries.where((e) => e.key != steamId && e.value.$2 >= since).length;

  List<FamRow> rows() {
    final out = [
      for (final m in members)
        () {
          final mine = apps.values.where((a) => a.owners.contains(m.steamId));
          final shared = mine.where((a) => a.reason == 0);
          final borrowed = play.entries.where((e) {
            final a = apps[e.key];
            return a != null && a.reason == 0 && e.value.containsKey(m.steamId) && !a.owners.contains(m.steamId);
          }).length;
          return FamRow(m, m.steamId == steamId, mine.length, shared.length,
              shared.where((a) => a.owners.length == 1).length, borrowed);
        }()
    ];
    return out
      ..sort((a, b) => a.me != b.me
          ? (a.me ? -1 : 1)
          : a.member.label.toLowerCase().compareTo(b.member.label.toLowerCase()));
  }

  /// My games the others cannot play, by reason; free games are left out (everybody can have them).
  Map<String, List<String>> notShared() {
    final out = <String, List<String>>{};
    for (final a in apps.values) {
      final why = familyWhyNotShared(a.reason);
      if (why.isNotEmpty && why != 'free' && a.owners.contains(steamId)) out.putIfAbsent(why, () => []).add(a.name);
    }
    final keys = out.keys.toList()
      ..sort((a, b) => out[a]!.length != out[b]!.length ? out[b]!.length - out[a]!.length : a.compareTo(b));
    return {for (final k in keys) k: out[k]!..sort((a, b) => a.toLowerCase().compareTo(b.toLowerCase()))};
  }

  Map<String, Object?> toJson() {
    final ids = apps.keys.toList()..sort();
    final played = play.keys.toList()..sort();
    return {
      'version': _version,
      'steam_id': steamId,
      'fetched': fetched,
      'name': name,
      'members': [
        for (final m in members) {'steam_id': m.steamId, 'name': m.name, 'role': m.role}
      ],
      'play_known': playKnown,
      'apps': {
        for (final id in ids) '$id': {'name': apps[id]!.name, 'owners': apps[id]!.owners, 'reason': apps[id]!.reason}
      },
      'play': {
        for (final id in played) '$id': {for (final e in play[id]!.entries) e.key: [e.value.$1, e.value.$2]}
      },
    };
  }

  static FamilyShare? fromJson(Object? raw) {
    if (raw is! Map || raw['version'] != _version || '${raw['steam_id'] ?? ''}'.isEmpty) return null;
    try {
      return FamilyShare('${raw['steam_id']}',
          name: '${raw['name'] ?? ''}',
          members: [
            for (final m in raw['members'] as List? ?? const [])
              FamMember('${(m as Map)['steam_id']}', name: '${m['name'] ?? ''}', role: '${m['role'] ?? ''}')
          ],
          apps: {
            for (final e in (raw['apps'] as Map? ?? const {}).entries)
              int.parse('${e.key}'): FamApp(int.parse('${e.key}'), '${(e.value as Map)['name'] ?? 'App ${e.key}'}',
                  [for (final o in (e.value as Map)['owners'] as List? ?? const []) '$o'], _int((e.value as Map)['reason']))
          },
          play: {
            for (final e in (raw['play'] as Map? ?? const {}).entries)
              int.parse('${e.key}'): {
                for (final w in (e.value as Map).entries) '${w.key}': (_int((w.value as List)[0]), _int((w.value as List)[1]))
              }
          },
          playKnown: raw['play_known'] == true,
          fetched: (raw['fetched'] as num? ?? 0).toDouble());
    } catch (_) {
      return null; // a damaged file is simply read again from Steam
    }
  }
}

/// One request: `(status, body)`. [post] sends a form.
typedef FamilyHttp = Future<(int, String)> Function(Uri uri, {Map<String, String>? post});

Future<(int, String)> familyHttp(Uri uri, {Map<String, String>? post}) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final req = post == null ? await client.getUrl(uri) : await client.postUrl(uri);
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
    if (post != null) {
      req.headers.contentType = ContentType('application', 'x-www-form-urlencoded');
      req.write(Uri(queryParameters: post).query);
    }
    final resp = await req.close().timeout(const Duration(seconds: 30));
    final text = await resp.transform(const Utf8Decoder(allowMalformed: true)).join().timeout(const Duration(seconds: 30));
    return (resp.statusCode, text);
  } finally {
    client.close(force: true);
  }
}

class _Denied implements Exception {
  const _Denied();
}

/// Asks Steam once; the token never reaches a log or an error text.
class FamilyReader {
  FamilyReader({FamilyHttp? http, Future<String?> Function(String sessionId, String login)? freshToken})
      : _http = http ?? familyHttp,
        _fresh = freshToken ?? OdProber().communityToken;

  final FamilyHttp _http;
  final Future<String?> Function(String, String) _fresh;
  String _token = '';

  Future<(String, FamilyShare?)> read(Map<String, Object> opts,
      {required String apiKey, required String steamId, String sessionId = '', String loginSecure = '', required double now}) async {
    if (opts['family_enabled'] != true) return (FamState.off, null);
    final me = familyLoginId(loginSecure);
    if (me.isEmpty) return (FamState.noLogin, null);
    if (steamId.isNotEmpty && steamId != me) return (FamState.otherAccount, null);
    try {
      _token = odTokenFromLogin(loginSecure);
      const ask = {'include_family_group_response': '1'};
      (String, String, List<FamMember>)? group;
      try {
        if (_token.isEmpty) throw const _Denied();
        group = familyParseGroup(await _ask(kFamGroup, ask));
      } on _Denied {
        _token = await _fresh(sessionId, loginSecure) ?? '';
        if (_token.isEmpty) rethrow;
        group = familyParseGroup(await _ask(kFamGroup, ask));
      }
      if (group == null) return (FamState.none, null);
      final (id, name, members) = group;
      final share = FamilyShare(me, name: name, fetched: now);
      share.apps = familyParseLibrary(await _ask(kFamLibrary, {
        'family_groupid': id,
        'include_own': '1',
        'include_excluded': '1',
        'include_free': '0',
        'include_non_games': '0',
        'language': 'english',
        'steamid': me,
      }));
      if (opts['family_playtime'] == true) {
        try {
          share.play = familyParsePlaytime(await _ask(kFamPlaytime, {'family_groupid': id}));
          share.playKnown = true;
        } catch (e) {
          DebugLogger.instance.warn('lib', 'Steam family playtimes not readable (${e.runtimeType})');
        }
      }
      share.members = await _named(members, apiKey);
      DebugLogger.instance
          .debug('lib', 'Steam family: members=${members.length} apps=${share.apps.length} played=${share.play.length}');
      return (FamState.member, share);
    } on _Denied {
      return (FamState.denied, null);
    } catch (e) {
      DebugLogger.instance.warn('lib', 'Steam family not readable (${e.runtimeType})'); // the text could hold the address
      return (FamState.error, null);
    }
  }

  Future<Object?> _ask(String method, Map<String, String> params) {
    final post = kFamilyMethods[method] == 'POST';
    return _json(
        Uri.https('api.steampowered.com', '/IFamilyGroupsService/$method/v1/', {'access_token': _token, if (!post) ...params}),
        post ? params : null);
  }

  Future<Object?> _json(Uri uri, [Map<String, String>? post]) async {
    final (status, body) = await _http(uri, post: post);
    if (status == 401 || status == 403) throw const _Denied();
    if (status != 200) throw HttpException('HTTP $status');
    return jsonDecode(body);
  }

  /// Profile names are a bonus: without them the table shows the last digits of the ID.
  Future<List<FamMember>> _named(List<FamMember> members, String apiKey) async {
    if (members.isEmpty) return members;
    try {
      final key = apiKey.trim();
      final data = _body(await _json(Uri.https('api.steampowered.com', '/ISteamUser/GetPlayerSummaries/v2/', {
        if (key.length == 32) 'key': key else 'access_token': _token,
        'steamids': members.map((m) => m.steamId).join(','),
      })));
      final names = {for (final p in _rows(data['players'])) '${p['steamid']}': '${p['personaname'] ?? ''}'};
      return [for (final m in members) FamMember(m.steamId, name: names[m.steamId] ?? '', role: m.role)];
    } catch (_) {
      return members;
    }
  }
}

/// The SteamID64 inside the saved login, "" without one.
String familyLoginId(String loginSecure) {
  try {
    final id = Uri.decodeComponent(loginSecure.trim()).split('||').first;
    return RegExp(r'^\d+$').hasMatch(id) ? id : '';
  } catch (_) {
    return '';
  }
}

/// Text of the family view in the chosen language, with named placeholders filled in.
String famT(String key, [Map<String, Object?> args = const {}]) => familyText(key, args);

/// The current family (one per process) and what it means for library and runs.
class Family {
  static FamilyShare? share;
  static String state = FamState.unknown;
  static FamilyReader reader = FamilyReader();
  static bool force = false; // the next library load asks Steam, however fresh the saved answer is
  static final Map<String, double> _failed = {};

  static void reset() {
    share = null;
    state = FamState.unknown;
    force = false;
    _failed.clear();
  }

  /// The family from the cache file or fresh from Steam. An error keeps the last known family; only Steam's
  /// own "in no family" (or switching the option off) removes it.
  static Future<(String, FamilyShare?)> refresh(Map<String, Object> opts, String cacheDir,
      {required String steamId, String apiKey = '', String sessionId = '', String loginSecure = '', double? now}) async {
    final again = force;
    force = false;
    final stamp = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    (String, FamilyShare?) done(String s, FamilyShare? f) {
      state = s;
      share = f;
      return (s, f);
    }

    if (opts['family_enabled'] != true) return done(FamState.off, null);
    final path = '$cacheDir${Platform.pathSeparator}$kFamilyFile';
    final read = await SafeStore.readJson(path, fallback: null);
    final raw = read is Map ? read : const <String, Object?>{};
    final me = steamId.isNotEmpty ? steamId : familyLoginId(loginSecure);
    final mine = me.isNotEmpty && raw['steam_id'] == me;
    final none = raw['state'] == FamState.none;
    final old = mine && !none ? FamilyShare.fromJson(raw) : null;
    final age = stamp - _int(raw['fetched']);
    final complete = old == null || old.playKnown || opts['family_playtime'] != true;
    if (mine && !again && age >= 0 && age < (opts['family_refresh_hours']! as int) * 3600 && (none || (old != null && complete))) {
      return none ? done(FamState.none, null) : done(FamState.member, old);
    }
    if (!again && stamp - (_failed[me] ?? 0) < _retrySeconds) {
      return done(state == FamState.denied ? FamState.denied : FamState.error, old);
    }
    final (fresh, found) =
        await reader.read(opts, apiKey: apiKey, steamId: steamId, sessionId: sessionId, loginSecure: loginSecure, now: stamp);
    _failed.remove(me);
    if (fresh == FamState.member || fresh == FamState.none) {
      try {
        await SafeStore.atomicWriteJson(
            path, found?.toJson() ?? {'version': _version, 'steam_id': me, 'fetched': stamp, 'state': FamState.none},
            keepBackup: false);
      } catch (e) {
        DebugLogger.instance.warn('lib', '$kFamilyFile not saved: ${e.runtimeType}');
      }
      return done(fresh, found);
    }
    if (fresh == FamState.denied || fresh == FamState.error) _failed[me] = stamp;
    return done(fresh, old);
  }

  /// [refresh] with everything the library loader knows.
  static Future<FamilyShare?> load(AppConfig cfg, String steamId) async {
    final (_, found) = await refresh(cfg.familyOptions, CacheDir.of(cfg.dataDirPath),
        steamId: steamId, apiKey: cfg.apiKey, sessionId: cfg.freeSessionId, loginSecure: cfg.freeSteamLoginSecure);
    return found;
  }

  /// Marks borrowed games and adds the ones that were never played here. [keep]: AppIDs that are own, free or
  /// typed in by hand; those are never "borrowed".
  static void applyToLibrary(Map<int, PreviewGame> byId, FamilyShare? share, Map<String, Object> opts,
      {required Set<int> keep, required bool Function(int appid, String name) isSystem, required LoadedUserState user}) {
    if (share == null) return;
    for (final g in byId.values) {
      if (keep.contains(g.appid) || g.isFree || !share.isBorrowed(g.appid)) continue;
      g.isFamily = true;
      g.playtimeMinutes = math.max(g.playtimeMinutes, share.minutes(g.appid));
    }
    if (opts['family_show_all'] != true) return;
    final cfg = user.config;
    for (final a in share.apps.values) {
      if (byId.containsKey(a.appid) || !share.isBorrowed(a.appid) || isSystem(a.appid, a.name)) continue;
      final minutes = share.minutes(a.appid);
      byId[a.appid] = PreviewGame(
        appid: a.appid,
        name: a.name,
        playtimeMinutes: minutes,
        targetMinutes: PriceTarget.targetMinutesFor(a.appid, cfg),
        achUnlocked: 0,
        achTotal: -1,
        isFamily: true,
        state: cfg.excluded.contains(a.appid)
            ? GameRunState.excluded
            : (RunControl.isPlaytimeDone(user.doneAppIds, a.appid, minutes, cfg) ? GameRunState.done : GameRunState.queued),
      );
    }
  }

  /// Why this game does not join a run by itself ("" = it may).
  static String holdReason(PreviewGame g, FamilyShare? share, Map<String, Object> opts,
      {bool achievements = false, required double now}) {
    final app = share?.apps[g.appid];
    final int days;
    if (g.isFamily) {
      if (opts[achievements ? 'family_achievements' : 'family_idle'] != true) return 'off';
      if (share == null || app == null) return 'no_data';
      final skip = {for (final n in opts['family_skip_members']! as List) '$n'.toLowerCase()};
      if (app.owners.any((o) => skip.contains(o) || skip.contains(share.member(o).name.toLowerCase()))) return 'member';
      if (app.owners.length < (opts['family_min_copies']! as int)) return 'copies';
      days = opts['family_quiet_days']! as int;
      if (days > 0 && !share.playKnown) return 'no_data';
    } else if (!g.isFree && share != null && app != null && app.reason == 0 && app.owners.contains(share.steamId)) {
      days = opts['family_guard_own_days']! as int;
    } else {
      return '';
    }
    return days > 0 && share.othersSince(g.appid, now - days * 86400) >= app.owners.length ? 'in_use' : '';
  }

  /// Works out once which games stay out of the runs ([PreviewGame.ptHold], [PreviewGame.achHold]).
  static void updateHeld(Iterable<PreviewGame> games, Map<String, Object> opts, {double? now}) {
    final stamp = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    for (final g in games) {
      final missing = Licence.held(g, now: stamp); // v4.1.8: comes before every family rule
      g.ptHold = missing.isNotEmpty ? missing : holdReason(g, share, opts, now: stamp);
      g.achHold = missing.isNotEmpty ? missing : holdReason(g, share, opts, achievements: true, now: stamp);
    }
  }

  /// How many more borrowed games may start (`null` = no limit of their own).
  static int? room(Iterable<int> active, Map<String, Object> opts) {
    final limit = opts['family_max_parallel']! as int, s = share;
    return limit <= 0 || s == null ? null : math.max(0, limit - active.where(s.isBorrowed).length);
  }

  /// [games] with at most [borrowed] games of the family (`null` = all).
  static Iterable<PreviewGame> limit(Iterable<PreviewGame> games, int? borrowed) sync* {
    var left = borrowed ?? -1;
    for (final g in games) {
      if (g.isFamily && left == 0) continue;
      if (g.isFamily && left > 0) left--;
      yield g;
    }
  }

  // -- texts -------------------------------------------------------------------------------
  static String holdText(String hold) => switch (hold) {
        Licence.noLicence => licT('fam_hold_no_licence'),
        kPlaylistHold => playlistT('pl_state_out'),
        _ => famT('fam_hold_$hold'),
      };

  /// Short tag of a game that stays out of the run.
  static String holdTag(String hold) =>
      hold == Licence.noLicence || hold == kPlaylistHold ? holdText(hold) : '👪 ${famT('st_kind_family')}';

  /// Everything known about a game that stays out: missing licence, or the rule with the owner.
  static String holdTip(PreviewGame g, String hold) => hold == Licence.noLicence
      ? Licence.tip(g)
      : hold == kPlaylistHold
      ? holdText(hold)
      : [holdText(hold), tip(g.appid)].where((s) => s.isNotEmpty).join('\n');

  /// The "Owner" column: only borrowed games have somebody else's name there.
  static String ownerText(int appid) => share?.isBorrowed(appid) == true ? share!.owners(appid).join(', ') : '';

  static String _date(num seconds, {bool time = false}) {
    final d = DateTime.fromMillisecondsSinceEpoch((seconds * 1000).round());
    return d.toString().substring(0, time ? 16 : 10);
  }

  /// Owner and who played it last, for a borrowed game or an own one that others play.
  static String tip(int appid) {
    final s = share;
    if (s == null || !s.apps.containsKey(appid)) return '';
    final last = s.lastOther(appid);
    return [
      if (s.isBorrowed(appid)) famT('fam_tip_owners', {'names': ownerText(appid)}),
      if (last != null) famT('fam_tip_last', {'name': last.$1, 'date': _date(last.$2)}),
    ].join('\n');
  }

  static bool showsOwner(Map<String, Object> opts) => opts['family_owner_column'] == true && (share?.borrowedCount ?? 0) > 0;

  /// One line for the log; "" when there is nothing to report, which is normal for most accounts.
  static String statusLine(Iterable<PreviewGame> games) {
    if (const [FamState.off, FamState.unknown, FamState.none, FamState.noLogin].contains(state)) return '';
    final head = state == FamState.member ? '' : famT('fam_state_$state');
    if (share == null) return head;
    final rows = games.where((g) => g.isFamily).toList();
    final text = famT('fam_log_loaded', {
      'members': share!.members.length,
      'count': rows.length,
      'idle': rows.where((g) => g.ptHold.isEmpty).length,
      'ach': rows.where((g) => g.achHold.isEmpty).length,
    });
    return head.isEmpty ? text : '$head $text';
  }

  /// The state for the settings page: always says something.
  static String about(Iterable<PreviewGame> games) {
    final line = statusLine(games);
    final text = line.isEmpty ? famT('fam_state_$state') : line;
    return share == null || share!.fetched <= 0 ? text : '$text\n${famT('fam_age', {'time': _date(share!.fetched, time: true)})}';
  }

  /// "My games the family cannot play", one line per reason.
  static String notSharedText({int names = 12}) {
    final rows = share?.notShared() ?? const <String, List<String>>{};
    if (rows.isEmpty) return '';
    return [
      famT('fam_not_shared', {'count': rows.values.fold<int>(0, (a, l) => a + l.length)}),
      for (final e in rows.entries)
        '• ${famT('fam_why_${e.key}')} (${e.value.length}): ${e.value.take(names).join(', ')}'
            '${e.value.length > names ? ' … (+${e.value.length - names})' : ''}',
    ].join('\n');
  }
}
