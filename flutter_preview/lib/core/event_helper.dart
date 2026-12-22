import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'other_device.dart' show OdGet, OdProber, odHttpGet, odTokenFromLogin;
import 'safe_store.dart';

/// Steam event helper (v4.0.5): discovery queue, free sale stickers and the dates of Steam's events.
///
/// Twin of the Python app's `event_helper.py`: same rules, same `event_*` options and the same state
/// file, so nothing is done twice on one day. It never buys, spends points, votes or ignores a game.
const String kEvStateFile = 'event_helper.json';
const String kEvQueuePage = 'https://store.steampowered.com/explore?dq=widget';
const String kEvItemsPage = 'https://steamcommunity.com/my/itemcollection';
const List<String> kEvModes = ['off', 'remind', 'auto'];
const Map<String, int> kEvQueueTypes = {'new': 0, 'soon': 1, 'releases': 3};
const List<String> kEvNotices = ['sale', 'open', 'ending', 'awards', 'nextfest', 'fest'];
const List<String> kEvDefaultNotices = ['sale', 'open', 'ending', 'awards', 'nextfest'];

/// default, lowest, highest
const Map<String, (int, int, int)> kEvLimits = {
  'event_check_hours': (6, 1, 48),
  'event_start_hour': (0, 0, 23),
  'event_queues_max': (3, 1, 10),
  'event_item_seconds': (5, 1, 60),
  'event_days_before': (1, 0, 14),
  'event_last_days': (2, 0, 14),
};
const Map<String, bool> kEvSwitches = {
  'event_queue': true,
  'event_queue_always': false,
  'event_sticker': true,
  'event_desktop': true,
  'event_phone': true,
};

const int kEvDay = 86400;
const int kEvBusySeconds = 900;
const int _calendarDays = 3;

/// What went wrong; the names are part of the text keys (`ev_err_…`).
class EvError implements Exception {
  const EvError(this.kind, [this.detail = '']);
  final String kind; // login | changed | network | busy
  final String detail;
  @override
  String toString() => detail.isEmpty ? kind : '$kind: $detail';
}

class EvEvent {
  const EvEvent(this.kind, this.name, this.start, this.end, {this.cancelled = false});
  final String kind; // sale | fest | nextfest | awards
  final String name;
  final int start;
  final int end;
  final bool cancelled;
  bool running(num now) => !cancelled && start <= now && now < end;
}

class EvReward {
  const EvReward(this.id, this.start, this.end, this.total, [this.names = const []]);
  final int id;
  final int start;
  final int end;
  final int total;
  final List<String> names;
  bool running(num now) => start <= now && now < end;
}

class EvNotice {
  const EvNotice(this.key, this.kind, this.name, this.until, {this.earned = 0, this.total = 0, this.soon = false});
  final String key; // told once per key
  final String kind;
  final String name;
  final int until;
  final int earned; // -1 = not known
  final int total;
  final bool soon;
}

/// What one run did.
class EvReport {
  int queues = 0;
  int apps = 0;
  int gained = 0;
  bool sticker = false;
  bool stopped = false;
  bool capped = false; // Steam counted no further queue today
  String error = '';
}

class EvOverview {
  const EvOverview({
    this.checked = 0,
    this.reward,
    this.earned,
    this.events = const [],
    this.queuesToday = 0,
    this.capped = false,
    this.stickerNext = 0,
    this.error = '',
  });
  final int checked;
  final EvReward? reward;
  final int? earned; // null = not known (no login)
  final List<EvEvent> events;
  final int queuesToday;
  final bool capped;
  final int stickerNext;
  final String error;

  int get open => reward == null ? 0 : max(0, reward!.total - (earned ?? 0));
}

class EvOutcome {
  const EvOutcome(this.overview, this.notices, this.report);
  final EvOverview overview;
  final List<EvNotice> notices;
  final EvReport? report;
}

// -- options -----------------------------------------------------------------
class EvOptions {
  const EvOptions._(this._values);

  factory EvOptions.fromConfig(Map<String, dynamic> raw) {
    final notify = raw['event_notify'];
    return EvOptions._({
      'event_mode': kEvModes.contains(raw['event_mode']) ? raw['event_mode'] : 'remind',
      'event_queue_type': kEvQueueTypes.containsKey(raw['event_queue_type']) ? raw['event_queue_type'] : 'new',
      for (final e in kEvSwitches.entries) e.key: raw[e.key] is bool ? raw[e.key] : e.value,
      for (final e in kEvLimits.entries) e.key: _limit(raw[e.key], e.value),
      'event_notify': notify is List ? [for (final n in kEvNotices) if (notify.contains(n)) n] : kEvDefaultNotices,
    });
  }

  static final EvOptions defaults = EvOptions.fromConfig(const {});
  final Map<String, dynamic> _values;

  static int _limit(Object? value, (int, int, int) limits) {
    final v = value is num ? value : num.tryParse('$value'.trim());
    return v == null || !v.isFinite ? limits.$1 : v.toInt().clamp(limits.$2, limits.$3);
  }

  String get mode => _values['event_mode'] as String;
  String get queueType => _values['event_queue_type'] as String;
  List<String> get notify => (_values['event_notify'] as List).cast<String>();
  bool on(String key) => _values[key] as bool;
  int number(String key) => _values[key] as int;
  Map<String, dynamic> toConfig() => {..._values};
  EvOptions patched(Map<String, dynamic> patch) => EvOptions.fromConfig({..._values, ...patch});
}

// -- dates ---------------------------------------------------------------------
DateTime _nthSunday(int year, int month, int nth) =>
    DateTime.utc(year, month, 1 + (7 - DateTime.utc(year, month).weekday) % 7 + 7 * (nth - 1));

/// 10 in the morning in Seattle: the moment Steam's events and days change (summer time included).
int evSteamTime(int year, int month, int day) {
  final d = DateTime.utc(year, month, day);
  final summer = !d.isBefore(_nthSunday(year, 3, 2)) && d.isBefore(_nthSunday(year, 11, 1));
  return DateTime.utc(year, month, day, summer ? 17 : 18).millisecondsSinceEpoch ~/ 1000;
}

DateTime _utc(num now) => DateTime.fromMillisecondsSinceEpoch((now * 1000).toInt(), isUtc: true);
DateTime _local(num now) => DateTime.fromMillisecondsSinceEpoch((now * 1000).toInt());

String evSteamDay(num now) {
  final d = _utc(now);
  final day = now >= evSteamTime(d.year, d.month, d.day) ? d : DateTime.utc(d.year, d.month, d.day - 1);
  return day.toIso8601String().substring(0, 10);
}

const List<String> _months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
final RegExp _headline = RegExp(r'<h2[^>]*>(.*?)</h2>', dotAll: true);
final RegExp _row = RegExp(r'<tr[^>]*>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>', dotAll: true);
final RegExp _dayPart = RegExp(r'(?:([A-Za-z]{3,9})\.?\s+)?(\d{1,2})(?:\s*,\s*(\d{4}))?');

String _plain(String text) => text
    .replaceAll(RegExp(r'<[^>]+>'), ' ')
    .replaceAll('&nbsp;', ' ')
    .replaceAll('&quot;', '"')
    .replaceAll('&#39;', "'")
    .replaceAll('&lt;', '<')
    .replaceAll('&gt;', '>')
    .replaceAll('&amp;', '&')
    .split(RegExp(r'\s+'))
    .where((w) => w.isNotEmpty)
    .join(' ');

int _month(String? name) => name == null || name.length < 3 ? 0 : _months.indexOf(name.substring(0, 3).toLowerCase()) + 1;

bool _real(int y, int m, int d) => DateTime.utc(y, m, d).month == m && d > 0;

(int, int)? _span(String text, [int year = 0]) {
  final parts = _dayPart.allMatches(text).toList();
  if (parts.length != 2) return null;
  final (a, b) = (parts[0], parts[1]);
  final m1 = _month(a[1]), m2 = b[1] == null ? m1 : _month(b[1]);
  final d1 = int.parse(a[2]!), d2 = int.parse(b[2]!);
  final y1 = int.tryParse(a[3] ?? ''), y2 = int.tryParse(b[3] ?? '');
  var endYear = y2 ?? y1 ?? year;
  if (m1 == 0 || m2 == 0 || endYear == 0) return null;
  int startYear;
  if (y1 != null) {
    startYear = y1;
  } else if (y2 != null) {
    startYear = endYear - (m1 > m2 ? 1 : 0);
  } else {
    startYear = endYear;
    endYear += m1 > m2 ? 1 : 0;
  }
  if (!_real(startYear, m1, d1) || !_real(endYear, m2, d2)) return null;
  final start = evSteamTime(startYear, m1, d1), end = evSteamTime(endYear, m2, d2);
  return start < end ? (start, end) : null;
}

String _cut(String s, int n) => s.length > n ? s.substring(0, n) : s;

/// The public list for developers: seasonal sales, themed fests and Next Fest.
List<EvEvent> evParseCalendar(String page) {
  final found = <(String, int), EvEvent>{};
  void add(String kind, String name, (int, int)? span, [bool cancelled = false]) {
    if (span == null || name.isEmpty) return;
    found.putIfAbsent((name, span.$1), () => EvEvent(kind, _cut(name, 80), span.$1, span.$2, cancelled: cancelled));
  }

  var festYear = 0, pos = 0;
  void fests(String block) {
    if (festYear == 0) return;
    for (final r in _row.allMatches(block)) {
      add('fest', _plain(r[2]!), _span(_plain(r[1]!), festYear));
    }
  }

  for (final m in _headline.allMatches(page)) {
    fests(page.substring(pos, m.start));
    pos = m.end;
    final title = _plain(m[1]!);
    festYear = int.tryParse(RegExp(r'^(\d{4}) Fests$').firstMatch(title)?[1] ?? '') ?? 0;
    final parts = [for (final p in title.split('|')) p.trim()];
    if (parts.length < 2) continue;
    final name = parts[0].toLowerCase();
    final kind = name.contains('next fest') ? 'nextfest' : name.indexOf(' sale') > 0 ? 'sale' : '';
    if (kind.isNotEmpty) {
      add(kind, parts[0], _span(parts[1]), parts.skip(1).any((p) => p.toLowerCase().contains('cancel')));
    }
  }
  fests(page.substring(pos));
  return found.values.toList()..sort(_byStart);
}

int _byStart(EvEvent a, EvEvent b) {
  final s = a.start.compareTo(b.start);
  if (s != 0) return s;
  final k = a.kind.compareTo(b.kind);
  return k != 0 ? k : a.name.compareTo(b.name);
}

/// Read on 2026-12-22; only used while Steam's own page cannot be read.
final List<EvEvent> kEvBuiltIn = [
  EvEvent('sale', 'Winter Sale 2026', evSteamTime(2026, 12, 17), evSteamTime(2027, 1, 4)),
  EvEvent('nextfest', 'Next Fest', evSteamTime(2027, 2, 22), evSteamTime(2027, 3, 1), cancelled: true),
  EvEvent('sale', 'Spring Sale 2027', evSteamTime(2027, 3, 18), evSteamTime(2027, 3, 25)),
  EvEvent('nextfest', 'Next Fest', evSteamTime(2027, 6, 14), evSteamTime(2027, 6, 21)),
  EvEvent('sale', 'Summer Sale 2027', evSteamTime(2027, 6, 24), evSteamTime(2027, 7, 8)),
];

/// The Steam Awards are voted on during the winter sale, until 2 January at the latest.
List<EvEvent> evWithAwards(List<EvEvent> events) {
  final out = [...events];
  for (final e in events) {
    if (e.kind != 'sale' || e.cancelled || !e.name.toLowerCase().startsWith('winter sale')) continue;
    final year = _utc(e.start).year;
    final end = min(e.end, evSteamTime(year + 1, 1, 2));
    if (e.start < end) out.add(EvEvent('awards', 'Steam Awards $year', e.start, end));
  }
  return out..sort(_byStart);
}

String evAwardsPage(EvEvent e) => 'https://store.steampowered.com/steamawards/${_utc(e.start).year}';

// -- talking to Steam --------------------------------------------------------------
int _int(Object? v) => v is num ? v.toInt() : int.tryParse('$v') ?? 0;

/// status, body, Steam's own result number (0 = none); `body` null = GET
typedef EvHttp = Future<(int, String, int)> Function(Uri uri, String? body);

Future<(int, String, int)> evHttp(Uri uri, String? body) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 20);
  try {
    final req = await client.openUrl(body == null ? 'GET' : 'POST', uri);
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
    if (body != null) {
      req.headers.contentType = ContentType('application', 'x-www-form-urlencoded');
      req.write(body);
    }
    final res = await req.close().timeout(const Duration(seconds: 30));
    final text = await res.transform(const Utf8Decoder(allowMalformed: true)).join().timeout(const Duration(seconds: 30));
    return (res.statusCode, text, _int(res.headers.value('x-eresult')));
  } finally {
    client.close(force: true);
  }
}

EvReward? evParseReward(Map response) {
  final d = response['definition'];
  if (d == null) return null;
  if (d is! Map || _int(d['rtime_end_time']) == 0 || _int(d['num_items_per_def']) == 0) {
    throw const EvError('changed', 'reward definition');
  }
  final rows = response['reward_items'] ?? d['reward_items'];
  final names = <String>[];
  for (final item in rows is List ? rows : const []) {
    final info = item is Map ? item['community_definition'] : null;
    if (info is! Map) continue;
    final name = '${info['item_title'] ?? info['item_name'] ?? ''}'.trim();
    if (name.isNotEmpty) names.add(_cut(name, 60));
  }
  return EvReward(_int(d['sale_reward_def_id']), _int(d['rtime_start_time']), _int(d['rtime_end_time']),
      min(100, _int(d['num_items_per_def'])), names.take(20).toList());
}

class EvClient {
  EvClient({this.sessionId = '', this.loginSecure = '', this.language = 'english', this.country = '', EvHttp? http, OdGet? get})
      : _http = http ?? evHttp,
        _get = get ?? odHttpGet;

  final String sessionId;
  final String loginSecure;
  final String language;
  final String country;
  final EvHttp _http;
  final OdGet _get;
  String _token = '';
  bool _fresh = false;

  bool get signedIn => loginSecure.trim().isNotEmpty;

  Future<(String, int)> _open(Uri uri, [String? body]) async {
    final int code;
    final String text;
    final int result;
    try {
      (code, text, result) = await _http(uri, body);
    } on Exception catch (e) {
      throw EvError('network', '${e.runtimeType}'); // never the address: it holds the login
    }
    if (code == 401 || code == 403) throw EvError('login', '$code');
    if (code >= 300) throw EvError(code == 429 || code >= 500 ? 'busy' : 'changed', '$code');
    return (text, result);
  }

  Future<Map> _call(String method, Map<String, String> params,
      {bool post = false, bool login = true, List<int> allow = const []}) async {
    if (!login) return _ask(method, params, post, '', allow);
    if (!signedIn) throw const EvError('login', 'no login');
    if (_token.isEmpty) _token = odTokenFromLogin(loginSecure);
    if (_token.isNotEmpty) {
      try {
        return await _ask(method, params, post, _token, allow);
      } on EvError catch (e) {
        if (e.kind != 'login' || _fresh) rethrow;
      }
    }
    _token = await _communityToken();
    _fresh = true;
    return _ask(method, params, post, _token, allow);
  }

  /// The store login does not always open the web API; the community site hands out a key that does.
  Future<String> _communityToken() async {
    final String? token;
    try {
      token = await OdProber(get: _get).communityToken(sessionId, loginSecure);
    } on Exception catch (e) {
      throw EvError('network', '${e.runtimeType}');
    }
    if (token == null) throw const EvError('login', 'signed out');
    return token;
  }

  Future<Map> _ask(String method, Map<String, String> params, bool post, String token, List<int> allow) async {
    final uri = Uri.https('api.steampowered.com', '/$method/v1/', {
      if (token.isNotEmpty) 'access_token': token,
      if (!post) ...params,
    });
    final (text, result) = await _open(uri, post ? Uri(queryParameters: params).query : null);
    final name = method.split('/')[1];
    if (result != 0 && result != 1 && result != 29 && !allow.contains(result)) {
      // 29 = Steam has it already
      throw EvError(
          const [5, 15, 21, 26, 27, 65].contains(result)
              ? 'login'
              : const [10, 16, 20, 25, 84].contains(result)
                  ? 'busy'
                  : 'changed',
          '$name $result');
    }
    try {
      final response = (jsonDecode(text) as Map)['response'];
      if (response is Map) return response;
    } catch (_) {}
    throw EvError('changed', name);
  }

  Future<EvReward?> reward() async => evParseReward(await _call('ISaleItemRewardsService/GetCurrentDefinition',
      {'sale_def_type': '2', 'language': language, 'include_community_item_def': 'true'},
      login: false, allow: const [42])); // 42 = nothing on at the moment

  Future<List<EvEvent>> calendar() async {
    final (text, _) = await _open(Uri.https('partner.steamgames.com', '/doc/marketing/upcoming_events'));
    final events = evParseCalendar(text);
    if (events.isEmpty) throw const EvError('changed', 'calendar');
    return events;
  }

  Future<int> earned() async {
    final r = await _call('ISaleItemRewardsService/GetClaimedSaleRewards', {'sale_def_type': '2', 'language': language},
        allow: const [42]);
    return max(_int(r['num_items_earned']), _int(r['num_items_granted']));
  }

  /// Can the free item of the day be taken, and when is the next one? Many sales have none.
  Future<(bool, int)> sticker() async {
    final r =
        await _call('ISaleItemRewardsService/CanClaimItem', {'language': language}, allow: const [2, 8, 9, 42]);
    return (r['can_claim'] == true, _int(r['next_claim_time']));
  }

  Future<int> takeSticker() async =>
      _int((await _call('ISaleItemRewardsService/ClaimItem', {'language': language}, post: true))['next_claim_time']);

  /// The apps of the current queue; a finished one is replaced by a new one.
  Future<List<int>> queue(String kind) async {
    for (final rebuild in const ['false', 'true']) {
      final r = await _call('IStoreService/GetDiscoveryQueue', {
        'queue_type': '${kEvQueueTypes[kind]}',
        'rebuild_queue_if_stale': 'true',
        if (country.isNotEmpty) 'country_code': country,
        'rebuild_queue': rebuild,
      });
      final apps = r['appids'] ?? const [];
      if (apps is! List) throw const EvError('changed', 'GetDiscoveryQueue');
      final ids = [for (final a in apps) if (_int(a) > 0) _int(a)];
      if (ids.isNotEmpty) return ids.take(100).toList();
    }
    return const [];
  }

  Future<void> seen(String kind, int appid) => _call(
      'IStoreService/SkipDiscoveryQueueItem', {'queue_type': '${kEvQueueTypes[kind]}', 'appid': '$appid'},
      post: true);
}

// -- shared memory ----------------------------------------------------------------------
int _num(Object? v) => v is num && v.isFinite ? v.toInt() : 0;

Map<String, dynamic> evAccountState(Map data, String account) {
  final accounts = data['accounts'];
  final mine = accounts is Map ? accounts[account.isEmpty ? '-' : account] : null;
  return mine is Map ? {for (final e in mine.entries) '${e.key}': e.value} : {};
}

/// What the saved state says at [now]; asks nobody.
EvOverview evOverview(Map data, String account, num now) {
  EvReward? reward;
  final r = data['reward'];
  if (r is Map && [r['id'], r['start'], r['end'], r['total']].every((v) => v is num)) {
    final names = r['names'];
    reward = EvReward(_num(r['id']), _num(r['start']), _num(r['end']), _num(r['total']),
        [for (final n in names is List ? names : const []) '$n']);
    if (!reward.running(now)) reward = null;
  }
  final rows = data['calendar'];
  var events = <EvEvent>[
    for (final e in rows is List ? rows : const [])
      if (e is Map &&
          const ['sale', 'fest', 'nextfest'].contains(e['kind']) &&
          e['start'] is num &&
          e['end'] is num &&
          _num(e['start']) < _num(e['end']))
        EvEvent('${e['kind']}', _cut('${e['name']}', 80), _num(e['start']), _num(e['end']),
            cancelled: e['cancelled'] == true),
  ];
  if (events.isEmpty) events = kEvBuiltIn;
  final mine = evAccountState(data, account);
  final today = mine['day'] == evSteamDay(now);
  return EvOverview(
    checked: _num(data['checked']),
    reward: reward,
    earned: reward != null && mine['def'] == reward.id ? _num(mine['earned']) : null,
    events: [for (final e in evWithAwards(events)) if (e.end > now) e],
    queuesToday: today ? _num(mine['queues']) : 0,
    capped: today && mine['capped'] == true,
    stickerNext: _num(mine['sticker_next']),
    error: data['error'] is String ? data['error'] as String : '',
  );
}

/// What is worth telling now and was not told yet.
List<EvNotice> evNotices(EvOverview view, EvOptions opts, String account, num now, [List<String> told = const []]) {
  final out = <EvNotice>[];
  final wanted = opts.notify;
  final before = opts.number('event_days_before') * kEvDay, last = opts.number('event_last_days') * kEvDay;
  void add(EvNotice n) {
    if (!told.contains(n.key)) out.add(n);
  }

  for (final e in view.events) {
    if (e.cancelled || !wanted.contains(e.kind)) continue;
    if (e.running(now)) {
      add(EvNotice('${e.kind}:${e.name}:${e.start}', e.kind, e.name, e.end));
    } else if (e.start - before <= now && now < e.start) {
      add(EvNotice('soon:${e.kind}:${e.name}:${e.start}', e.kind, e.name, e.start, soon: true));
    }
  }
  final r = view.reward;
  if (r != null && view.open > 0 && opts.on('event_queue')) {
    final sale = view.events.where((e) => e.kind == 'sale' && e.running(now));
    final name = sale.isEmpty ? '' : sale.first.name;
    if (r.end - last <= now && wanted.contains('ending')) {
      add(EvNotice('ending:${r.id}:$account', 'ending', name, r.end, earned: view.earned ?? -1, total: r.total));
    } else if (wanted.contains('open') && _local(now).hour >= opts.number('event_start_hour')) {
      add(EvNotice('open:${r.id}:$account:${evSteamDay(now)}', 'open', name, r.end,
          earned: view.earned ?? -1, total: r.total));
    }
  }
  if (wanted.contains('awards') && wanted.contains('ending')) {
    for (final e in view.events) {
      if (e.kind == 'awards' && e.running(now) && e.end - last <= now) {
        add(EvNotice('ending:${e.name}', 'ending', e.name, e.end));
      }
    }
  }
  return out;
}

// -- one round --------------------------------------------------------------------------
/// Checks and, if allowed, does the daily round.
class EvHelper {
  EvHelper(this.folder, {EvHttp? http, OdGet? get, num Function()? clock, Future<void> Function(Duration)? wait})
      : _http = http,
        _get = get,
        _clock = clock ?? (() => DateTime.now().millisecondsSinceEpoch / 1000),
        _wait = wait ?? ((d) => Future<void>.delayed(d));

  final String Function() folder;
  final EvHttp? _http;
  final OdGet? _get;
  final num Function() _clock;
  final Future<void> Function(Duration) _wait;
  bool stopping = false;

  String get _path => '${folder()}${Platform.pathSeparator}$kEvStateFile';

  num now() => _clock();

  Future<Map<String, dynamic>> load() async {
    final data = await SafeStore.readJson(_path, expect: (v) => v is Map);
    return data is Map ? {for (final e in data.entries) '${e.key}': e.value} : {};
  }

  Future<Map<String, dynamic>> change(Map<String, dynamic> values) async {
    final data = {...await load(), ...values};
    try {
      await SafeStore.atomicWriteJson(_path, data);
    } on FileSystemException {
      // kept in memory for this round
    }
    return data;
  }

  Future<EvOverview> view(String account) async => evOverview(await load(), account, _clock());

  Future<bool> due(EvOptions opts, String account) async {
    if (opts.mode == 'off') return false;
    final now = _clock(), data = await load();
    final busy = _num(data['busy']);
    if (busy <= now && now - busy < kEvBusySeconds) return false;
    final checked = _num(evAccountState(data, account)['checked']);
    if (checked > now || now - checked >= opts.number('event_check_hours') * 3600) return true;
    // The day has turned (or its hour has come) since the last look.
    final d = _local(now);
    final hour = DateTime(d.year, d.month, d.day, opts.number('event_start_hour')).millisecondsSinceEpoch / 1000;
    return evSteamDay(checked) != evSteamDay(now) || (checked < hour && hour <= now);
  }

  /// Look; with [run] also go through the queue. `null` = as the mode and the hour say.
  Future<EvOutcome> round(EvOptions opts,
      {String account = '',
      String sessionId = '',
      String loginSecure = '',
      String language = 'english',
      String country = '',
      bool? run,
      void Function(EvReport)? progress}) async {
    final begin = _clock();
    final client = EvClient(
        sessionId: sessionId, loginSecure: loginSecure, language: language, country: country, http: _http, get: _get);
    var data = await change({'busy': begin.toInt()});
    var error = '';
    EvReport? report;
    try {
      data = await change(await _look(client, data, begin));
    } on EvError catch (e) {
      error = e.kind;
    }
    final auto = run ?? (opts.mode == 'auto');
    try {
      final reward = evOverview(data, account, begin).reward;
      if (client.signedIn && reward != null) {
        await _note(account, {'def': reward.id, 'earned': await client.earned()});
      }
      if (run == true || (auto && _local(begin).hour >= opts.number('event_start_hour'))) {
        report = await _run(client, opts, account, progress ?? (_) {});
        if (report.error.isNotEmpty) error = report.error;
      }
    } on EvError catch (e) {
      error = e.kind;
      if (auto) report = EvReport()..error = e.kind;
    }
    final now = _clock();
    data = await _note(account, {'checked': now.toInt()}, {'checked': now.toInt(), 'error': error, 'busy': 0});
    final view = evOverview(data, account, now);
    final old = data['told'];
    final told = [for (final k in old is List ? old : const []) if (k is String) k];
    var news = evNotices(view, opts, account, now, told);
    if (report != null && report.error.isEmpty) news = [for (final n in news) if (n.kind != 'open') n];
    if (news.isNotEmpty) {
      final all = [...told, for (final n in news) n.key];
      await change({'told': all.sublist(max(0, all.length - 300))});
    }
    return EvOutcome(view, news, report);
  }

  static Future<Map<String, dynamic>> _look(EvClient client, Map data, num now) async {
    final r = await client.reward();
    final out = <String, dynamic>{
      'reward': r == null ? null : {'id': r.id, 'start': r.start, 'end': r.end, 'total': r.total, 'names': r.names},
    };
    final read = _num(data['calendar_read']);
    final rows = data['calendar'];
    if (rows is! List || rows.isEmpty || read > now || now - read >= _calendarDays * kEvDay) {
      try {
        out['calendar'] = [
          for (final e in await client.calendar())
            {'kind': e.kind, 'name': e.name, 'start': e.start, 'end': e.end, 'cancelled': e.cancelled},
        ];
        out['calendar_read'] = now.toInt();
      } on EvError {
        // the dates are a bonus: older or built-in ones stay
      }
    }
    return out;
  }

  Future<Map<String, dynamic>> _note(String account, Map<String, dynamic> values, [Map<String, dynamic>? more]) async {
    final data = await load();
    final accounts = data['accounts'];
    return change({
      'accounts': {
        if (accounts is Map) ...accounts,
        account.isEmpty ? '-' : account: {...evAccountState(data, account), ...values},
      },
      ...more ?? {'busy': _clock().toInt()},
    });
  }

  Future<EvReport> _run(EvClient client, EvOptions opts, String account, void Function(EvReport) progress) async {
    final rep = EvReport();
    try {
      if (opts.on('event_sticker')) {
        var (can, next) = await client.sticker();
        if (can) {
          final following = await client.takeSticker();
          if (following > 0) next = following;
          rep.sticker = true;
          progress(rep);
        }
        await _note(account, {'sticker_next': next});
      }
      if (opts.on('event_queue')) await _queues(client, opts, account, rep, progress);
    } on EvError catch (e) {
      rep.error = e.kind;
    }
    return rep;
  }

  Future<void> _queues(
      EvClient client, EvOptions opts, String account, EvReport rep, void Function(EvReport) progress) async {
    final kind = opts.queueType, always = opts.on('event_queue_always');
    while (!stopping) {
      final now = _clock();
      final view = await this.view(account);
      final wanted = view.reward != null && view.open > 0;
      if (!wanted && !always || view.queuesToday >= opts.number('event_queues_max')) return;
      if (view.capped && !always) {
        rep.capped = true;
        return;
      }
      final apps = await client.queue(kind);
      if (apps.isEmpty) throw const EvError('changed', 'empty queue');
      for (final appid in apps) {
        for (var i = 0; i < opts.number('event_item_seconds') && !stopping; i++) {
          await _wait(const Duration(seconds: 1));
        }
        if (stopping) {
          rep.stopped = true;
          return;
        }
        await client.seen(kind, appid);
        rep.apps++;
        progress(rep);
      }
      rep.queues++;
      await _note(account, {'day': evSteamDay(now), 'queues': view.queuesToday + 1, 'capped': view.capped});
      final reward = view.reward;
      if (reward != null) {
        final before = view.earned ?? 0, earned = await client.earned();
        await _note(account, {'def': reward.id, 'earned': earned});
        rep.gained += max(0, earned - before);
        if (wanted && earned <= before) {
          // Steam counts no more today: do not go on for nothing
          await _note(account, {'capped': true});
          rep.capped = true;
        }
      }
      progress(rep);
    }
    rep.stopped = true;
  }
}

// -- words ---------------------------------------------------------------------------------
typedef EvText = String Function(String key, [Map<String, Object?> args]);

String evDate(int stamp) {
  if (stamp <= 0) return '–';
  final t = DateTime.fromMillisecondsSinceEpoch(stamp * 1000);
  String two(int n) => n.toString().padLeft(2, '0');
  return '${t.year}-${two(t.month)}-${two(t.day)} ${two(t.hour)}:${two(t.minute)}';
}

String evNoticeText(EvText t, EvNotice n) {
  final date = evDate(n.until);
  final items = {'earned': n.earned < 0 ? '?' : n.earned, 'total': n.total, 'date': date};
  if (n.kind == 'open') return t('ev_msg_open', items);
  if (n.kind == 'ending' && n.total > 0) return t('ev_msg_ending', items);
  if (n.kind == 'ending' || n.kind == 'awards' && !n.soon) return t('ev_msg_awards', {'name': n.name, 'date': date});
  if (n.kind == 'nextfest' && !n.soon) return t('ev_msg_nextfest', {'date': date});
  return t(n.soon ? 'ev_msg_soon' : 'ev_msg_on', {'name': n.name, 'date': date});
}

/// One line about a run, '' when there was nothing to do.
String evReportText(EvText t, EvReport rep, EvOverview view) => [
      if (rep.sticker) t('ev_run_sticker'),
      if (rep.apps > 0) t('ev_run_queue', {'queues': rep.queues, 'apps': rep.apps}),
      if (view.reward != null && view.earned != null && (rep.apps > 0 || rep.sticker))
        t('ev_run_items', {'earned': view.earned, 'total': view.reward!.total}),
      if (rep.capped) t('ev_run_capped'),
      if (rep.stopped) t('ev_run_stopped'),
      if (rep.error.isNotEmpty) t('ev_err_${rep.error}'),
    ].join(' ');

/// Done today / still open.
List<String> evOverviewLines(EvText t, EvOverview view, num now, {required bool signedIn}) {
  final r = view.reward;
  return [
    if (r != null) ...[
      t('ev_now_items', {'earned': view.earned ?? '?', 'total': r.total, 'date': evDate(r.end)}),
      if (r.names.isNotEmpty) t('ev_now_names', {'names': r.names.join(', ')}),
      if (view.earned == null)
        t(signedIn ? 'ev_unknown' : 'ev_need_login')
      else
        view.open == 0 ? t('ev_now_done') : t('ev_now_open', {'count': view.open}),
    ] else if (view.checked > 0)
      t('ev_now_none'),
    if (view.queuesToday > 0) t('ev_today_queues', {'count': view.queuesToday}),
    if (view.stickerNext > now) t('ev_sticker_next', {'date': evDate(view.stickerNext)}),
    view.checked > 0 ? t('ev_checked', {'date': evDate(view.checked)}) : t('ev_never'),
    if (const ['login', 'changed', 'network', 'busy'].contains(view.error)) t('ev_err_${view.error}'),
  ];
}

List<String> evEventLines(EvText t, EvOverview view, num now, [int count = 8]) => [
      for (final e in view.events.take(count))
        t(e.cancelled ? 'ev_row_off' : e.running(now) ? 'ev_row_on' : 'ev_row_soon',
            {'name': e.name, 'start': evDate(e.start), 'end': evDate(e.end)}),
    ];
