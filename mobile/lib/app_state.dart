import 'dart:async';
import 'dart:math';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart' show HapticFeedback;

import 'api/api.dart';
import 'api/app_prefs.dart';
import 'api/models.dart';
import 'api/pairing.dart';
import 'api/pc_store.dart';
import 'api/ping_history.dart';
import 'api/log_terminal.dart';
import 'api/ping_log.dart';
import 'api/reach.dart';
import 'background.dart';
import 'l10n/l10n.dart';
import 'live.dart';

/// True when the search box uses the PC's column-filter rules instead of a plain word.
bool isAdvancedQuery(String q) => RegExp(r'[!<>=|]|\.\.').hasMatch(q);

enum Conn { connecting, online, offline, auth, locked, tooNew, cert }

class ListState {
  const ListState({this.list = GameList.playtime, this.filter = 'all', this.query = '', this.items = const [], this.total = 0, this.loading = false});
  final GameList list;
  final String filter, query;
  final List<Game> items;
  final int total;
  final bool loading;

  ListState copyWith({String? filter, String? query, List<Game>? items, int? total, bool? loading}) => ListState(
        list: list, filter: filter ?? this.filter, query: query ?? this.query, items: items ?? this.items,
        total: total ?? this.total, loading: loading ?? this.loading);
}

/// Everything the screens show, in one place (like the "brain" behind the buttons).
class AppState extends ChangeNotifier {
  AppState({PcStore? store}) : _store = store ?? PcStore();
  final PcStore _store;

  List<Pc> pcs = [];
  bool loaded = false;

  /// Start screen and hidden PCs (v3.6.5).
  AppPrefs prefs = const AppPrefs();

  /// The overview also lists the hidden PCs (tapped "show").
  bool showHidden = false;

  /// PCs listed in the overview.
  List<Pc> get shownPcs => showHidden ? pcs : pcs.where((p) => !prefs.hidden.contains(p.id)).toList();

  void toggleShowHidden() {
    showHidden = !showHidden;
    notifyListeners();
  }

  Future<void> setPrefs(AppPrefs p) async {
    if (p.road != prefs.road) Api.forgetWays();
    prefs = p;
    Api.roadMode = p.road;
    await _store.savePrefs(p);
    unawaited(Live.sync(_store));
    notifyListeners();
  }

  // ---- the open PC ----
  String? openId;
  Status? status;
  Ping? ping;
  PushInfo? push;

  /// Statistics, rank and schedules; loaded when a page needs them.
  Map<String, dynamic>? details;
  Conn conn = Conn.connecting;

  /// Why the letter box did not help either (v4.5.9), '' = not asked. A `road_…` text exists for some.
  String roadError = '';
  ListState lists = const ListState();
  final terminal = LogTerminal();
  int _fails = 0;
  int _listToken = 0;
  Timer? _debounce;

  // ---- ping (v4.6.8) ----
  PingLog pings = PingLog();

  /// Runs while a round trip is on its way.
  Stopwatch? pinging;

  /// Sends one round trip after the other and notes how long each took.
  Future<void> measure() async {
    final pc = current;
    if (pinging != null || pc == null) return;
    final log = pings..begin(), api = _api(pc);
    Reach? way;
    unawaited(HapticFeedback.lightImpact());
    for (var n = 0; n < prefs.pingCount; n++) {
      if (n > 0) await Future<void>.delayed(const Duration(milliseconds: 200));
      pinging = Stopwatch()..start();
      notifyListeners();
      PingShot shot;
      final at = DateTime.now().millisecondsSinceEpoch;
      try {
        final (ms, far) = await api.timedPing();
        shot = PingShot(ms, way = Reach.of(pc.host, far: far));
        if (identical(log, pings)) _unsent.add({'t': at, 'ms': ms});
      } on RoadError catch (e) {
        shot = PingShot(null, Reach.cloudflare, e.code);
      } on ApiError {
        shot = const PingShot(null);
      }
      log.add(shot); // of the PC it was started for, also when another one is open by now
      if (shot.ms == null || !identical(log, pings)) break;
    }
    if (log.result != null && identical(log, pings) && (ping?.canPings ?? false)) await _share(pc, api, log, way);
    pinging = null;
    unawaited(HapticFeedback.mediumImpact());
    notifyListeners();
    if (identical(log, pings)) await loadPings();
  }

  // ---- the history on the PC (v4.7.2) ----
  PingHistory? pingHistory;

  /// Measurements the PC does not know yet, at most what fits into one call.
  final List<Map<String, Object>> _unsent = [];

  /// Brings the measurements to the PC and lets it measure the other direction: every mark goes straight back.
  Future<void> _share(Pc pc, Api api, PingLog log, Reach? way) async {
    if (prefs.pingId.isEmpty) {
      final dice = Random.secure();
      await setPrefs(prefs.copyWith(pingId: String.fromCharCodes([for (var i = 0; i < 8; i++) 97 + dice.nextInt(26)])));
    }
    if (_unsent.length > 20) _unsent.removeRange(0, _unsent.length - 20);
    final me = {'phone': prefs.pingId, 'name': defaultTargetPlatform == TargetPlatform.iOS ? 'iPhone' : 'Android', 'way': way?.name ?? ''};
    final rounds = prefs.pingBoth ? prefs.pingCount : 0, times = <double>[];
    try {
      var got = await api.sendPings({...me, 'shots': List.of(_unsent), 'next': rounds > 0});
      if (!identical(log, pings)) return;
      _unsent.clear();
      for (var n = 1; n <= rounds && got['mark'] is String && identical(log, pings); n++) {
        pinging = Stopwatch()..start();
        got = await api.sendPings({...me, 'mark': got['mark'] as Object, 'next': n < rounds});
        if (got['ms'] case final num ms) times.add(ms.toDouble());
      }
    } on ApiError {
      // the phone's own number is there; what the PC missed goes along next time
    }
    if (times.isNotEmpty) log.down = times.reduce((a, b) => a + b) / times.length;
  }

  Future<void> loadPings() async {
    final pc = current, period = prefs.pingPeriod;
    if (pc == null || !(ping?.canPings ?? false)) return;
    try {
      final got = await _api(pc).pings(since: PingHistory.since(period, DateTime.now()));
      if (openId != pc.id || prefs.pingPeriod != period) return;
      pingHistory = got;
      notifyListeners();
    } on ApiError {
      // the last history stays
    }
  }

  /// Short messages for a snackbar; the remote page listens and shows them.
  final messages = StreamController<String>.broadcast();

  // ---- pairing ----
  bool pairBusy = false;
  String pairError = '';

  /// Set when the user typed an address of an encrypted PC: the fingerprint to
  /// compare with the PC's screen before pairing ([pairConfirmTarget] then pairs).
  String pairConfirmFp = '';
  PairTarget? pairConfirmTarget;

  /// API client that stores a renewed certificate pin of [pc] right away.
  Api _api(Pc pc) => Api.forPc(pc, onPinChanged: (fp) {
        unawaited(_saveAll([for (final p in pcs) p.id == pc.id ? p.copyWith(fp: fp) : p]));
      }, onHostChanged: (host) {
        // v3.6.5: the PC answered at a new address (router gave it another IP): remember it.
        unawaited(_saveAll([for (final p in pcs) p.id == pc.id ? p.copyWith(host: host) : p]));
      });

  Pc? get current => pcs.where((p) => p.id == openId).firstOrNull;

  Future<void> init() async {
    pcs = await _store.load();
    prefs = await _store.loadPrefs();
    Api.roadMode = prefs.road;
    loaded = true;
    openId = startPc;
    notifyListeners();
    if (pcs.any((p) => p.notify)) unawaited(_watch());
    if (openId != null) unawaited(open(openId!));
  }

  String? get startPc => prefs.startPc([for (final p in pcs) p.id]);

  /// The name of a PC; the same PC paired under two addresses also gets its address.
  String label(Pc pc) => pcs.where((p) => p.name == pc.name).length > 1 ? '${pc.name} (${pc.host})' : pc.name;

  /// How the open PC is reached right now, `null` while it does not answer.
  Reach? get reach {
    final pc = current;
    if (pc == null || conn != Conn.online) return null;
    final only = Api.roadMode == 'only' && pc.relay != null && pc.secret.isNotEmpty;
    return Reach.of(pc.host, far: only || Api.wayOf(pc) == true);
  }

  Future<void> setOverview(bool on) => setPrefs(prefs.withOverview(on, [for (final p in pcs) p.id], open: openId));

  /// The settings were closed on the overview: if it was switched off there, go to the main PC.
  void leaveOverview() {
    final id = startPc;
    if (!prefs.overview && openId == null && id != null) unawaited(open(id));
  }

  /// The back key: to the overview, or without it from another PC to the main PC.
  void back() {
    if (prefs.overview) return close();
    final id = startPc;
    if (id != null && id != openId) unawaited(open(id));
  }

  Future<void> open(String id) async {
    if (pcs.every((p) => p.id != id)) return;
    openId = id;
    if (prefs.lastOpen != id) {
      prefs = prefs.copyWith(lastOpen: id);
      unawaited(_store.savePrefs(prefs));
    }
    status = null;
    ping = null;
    pings = PingLog();
    pingHistory = null;
    _unsent.clear();
    push = null;
    details = null;
    terminal.reset();
    conn = Conn.connecting;
    roadError = '';
    _fails = 0;
    lists = const ListState();
    notifyListeners();
    await refresh();
    await _loadPing();
  }

  void close() {
    openId = null;
    notifyListeners();
  }

  Future<void> _loadPing() async {
    final pc = current;
    if (pc == null) return;
    try {
      ping = await _api(pc).ping();
      if (ping!.canRelay && pc.encrypted) unawaited(_learnRoad(pc));
    } on TooNewError {
      conn = Conn.tooNew;
    } on ApiError {
      // try again with the next status poll
    }
    notifyListeners();
  }

  /// Whenever the PC answers: does it have a letter box for the road, and is it still the same?
  Future<void> _learnRoad(Pc pc) async {
    try {
      final way = await _api(pc).road();
      if (way == current?.relay || openId != pc.id) return;
      await _saveAll([for (final p in pcs) p.id == pc.id ? p.copyWith(relay: () => way) : p]);
      notifyListeners();
    } on ApiError {
      // next time
    }
  }

  /// One poll of `GET /status` (every 3 seconds while the overview is on screen).
  Future<void> refresh() async {
    final pc = current;
    if (pc == null) return;
    try {
      final s = await _api(pc).status();
      if (openId != pc.id) return;
      status = s;
      conn = Conn.online;
      roadError = '';
      _fails = 0;
      if (ping == null) unawaited(_loadPing());
      if (s.host.isNotEmpty && (s.host != pc.name || s.version != pc.version || s.app != pc.app || s.os != pc.os)) {
        await _saveAll([for (final p in pcs) p.id == pc.id ? p.copyWith(name: s.host, version: s.version, app: s.app, os: s.os) : p]);
      }
    } on AuthError {
      conn = Conn.auth;
    } on LockedError {
      conn = Conn.locked;
    } on CertError {
      conn = Conn.cert;
    } on ApiError catch (e) {
      roadError = e is RoadError ? e.code : '';
      _fails++;
      if (_fails >= 2 || status == null) conn = Conn.offline;
    }
    notifyListeners();
  }

  Future<void> action(String name, [Map<String, Object> extra = const {}]) async {
    final pc = current;
    if (pc == null) return;
    try {
      final msg = await _api(pc).action(name, extra);
      messages.add(msg.isEmpty ? 'sent' : '=$msg');
    } on ServerError catch (e) {
      messages.add('=${e.text}');
    } on AuthError {
      conn = Conn.auth;
      notifyListeners();
    } on CertError {
      conn = Conn.cert;
      notifyListeners();
    } on ApiError {
      messages.add('err_offline');
    }
    await Future<void>.delayed(const Duration(milliseconds: 600));
    await refresh();
    if (lists.items.isNotEmpty) reloadList();
  }

  // ---- detail pages (v4.4.8) ----
  Future<T?> _ask<T>(Future<T> Function(Api api) call) async {
    final pc = current;
    if (pc == null || !(ping?.canDetails ?? false)) return null;
    try {
      final got = await call(_api(pc));
      return openId == pc.id ? got : null;
    } on ApiError {
      return null; // the page keeps what it shows
    }
  }

  Future<void> loadDetails() async {
    final d = await _ask((a) => a.details());
    if (d == null) return;
    details = d;
    notifyListeners();
  }

  Future<Map<String, dynamic>?> gameDetails(int appid) => _ask((a) => a.game(appid));

  Future<List<Map<String, dynamic>>?> achievementList(int appid) => _ask((a) async {
        final items = (await a.achievements(appid))['items'];
        return [for (final x in items is List ? items : const []) if (x is Map) x.cast<String, dynamic>()];
      });

  // ---- push messages through ntfy (v4.3.1) ----
  Future<void> loadPush() async {
    final pc = current;
    if (pc == null) return;
    try {
      final p = await _api(pc).push();
      if (openId != pc.id) return;
      push = p;
      notifyListeners();
    } on ApiError {
      // keep what is shown
    }
  }

  Future<void> pushAction(String name) async {
    final id = openId;
    await action(name);
    await loadPush();
    final pc = current;
    if (name == 'push_on' && pc != null && pc.id == id && pc.notify && push?.enabled == true) {
      await setNotify(pc.id, false); // the same news would arrive twice
      messages.add('push_twice');
    } else if (name == 'push_off' && pc != null && pc.id == id && !pc.notify && push?.enabled == false) {
      await setNotify(pc.id, true); // never leave the phone without any news by accident
      messages.add('push_own_on');
    }
  }

  // ---- Steam sign-in handed to this phone (v4.4.6) ----
  /// `null` = no answer.
  Future<LoginInfo?> steamLogin() async {
    final pc = current;
    if (pc == null) return null;
    try {
      return await _api(pc).steamLogin();
    } on ApiError {
      return null;
    }
  }

  Future<bool> steamLoginAction(String name) async {
    final pc = current;
    if (pc == null) return false;
    try {
      await _api(pc).action(name);
      return true;
    } on ServerError catch (e) {
      messages.add('=${e.text}');
    } on ApiError {
      messages.add('err_offline');
    }
    return false;
  }

  // ---- lists ----
  void setList(GameList l) {
    lists = ListState(list: l);
    reloadList();
  }

  void setFilter(String f) {
    lists = lists.copyWith(filter: f);
    reloadList();
  }

  void setQuery(String q) {
    lists = lists.copyWith(query: q);
    notifyListeners();
    _debounce?.cancel();
    _debounce = Timer(const Duration(milliseconds: 350), reloadList);
  }

  void reloadList() => _loadPage(0);
  void loadMore() => _loadPage(lists.items.length);

  Future<void> _loadPage(int offset) async {
    final pc = current;
    if (pc == null) return;
    final token = ++_listToken;
    final st = lists;
    lists = st.copyWith(loading: true);
    notifyListeners();
    try {
      // Search rules like on the PC (`>20`, `!demo`, `a | b`, `5..10`) are applied on the phone,
      // so the PC is asked for everything; a plain word is searched by the PC itself.
      final advanced = isAdvancedQuery(st.query);
      final page = await _api(pc).games(st.list, st.filter, advanced ? '' : st.query.trim(), offset, limit: advanced ? 200 : 50);
      if (token != _listToken) return;
      lists = lists.copyWith(items: offset == 0 ? page.items : [...lists.items, ...page.items], total: page.total, loading: false);
    } on ApiError {
      if (token != _listToken) return;
      lists = lists.copyWith(loading: false);
    }
    notifyListeners();
  }

  /// The log page was opened. [calm]: the phone is set to less movement.
  Future<void> openLog({bool calm = false}) =>
      terminal.phase == TermPhase.failed || prefs.termReplay == 'always' ? reloadLog(calm: calm) : loadLog(calm: calm);

  /// Every few seconds while the log is open.
  Future<void> loadLog({bool calm = false}) async {
    final pc = current;
    if (pc == null) return;
    if (terminal.phase == TermPhase.idle) return reloadLog(calm: calm);
    if (terminal.phase == TermPhase.live && !await terminal.follow(lines: prefs.logLines, fetch: _api(pc).logPage)) {
      await reloadLog(calm: calm);
    }
  }

  Future<void> reloadLog({bool calm = false}) async {
    final pc = current;
    if (pc == null) return;
    await terminal.load(lines: prefs.logLines, speed: calm ? 0 : prefs.termSpeed,
        facts: () => _lineFacts(pc), reason: _logReason, fetch: _api(pc).logPage);
  }

  /// How the log comes here: the way and what seals it.
  static List<String> _lineFacts(Pc pc) {
    final only = Api.roadMode == 'only' && pc.relay != null && pc.secret.isNotEmpty, far = only || Api.wayOf(pc) == true;
    return [
      t('term_way', [reachText(Reach.of(pc.host, far: far))]),
      t('term_sealed', [far ? 'AES-256-GCM' : (pc.fp.isNotEmpty ? 'TLS' : t('term_unsealed'))]),
    ];
  }

  static String _logReason(Object error) => switch (error) {
        ServerError(:final text) => text, // e.g. switched off on the road
        AuthError() => t('err_auth'),
        LockedError() => t('err_locked'),
        TooNewError() => t('err_api'),
        CertError() => t('conn_cert'),
        RoadError(code: 'offline' || 'silent') => t('road_offline'),
        RoadError(code: final code && ('key' || 'limit' || 'gone')) => t('road_$code'),
        _ => t('offline_banner'),
      };

  // ---- pairing and PC management ----
  Future<bool> pair(PairTarget? target) async {
    if (target == null) {
      pairError = 'err_link';
      notifyListeners();
      return false;
    }
    pairBusy = true;
    pairError = '';
    pairConfirmFp = '';
    pairConfirmTarget = null;
    notifyListeners();
    try {
      if (target.fp.isEmpty && target.https != false) {
        // Typed address (or an https link without fingerprint): look at the PC's
        // certificate and let the user compare it with the PC's screen first.
        try {
          final (_, seen) = await Api.probe(target.host, target.port);
          if (seen.isNotEmpty) {
            pairConfirmFp = seen;
            pairConfirmTarget = target.withFp(seen);
            pairBusy = false;
            notifyListeners();
            return false;
          }
        } on ApiError {
          if (target.https == true) rethrow;
          // Typed address: maybe an older PC program without encryption.
        }
        target = target.plain();
      }
      final api = Api.forTarget(target);
      final p = await api.ping();
      final s = await api.status(); // proves the code
      var secret = target.secret;
      if (target.fp.isNotEmpty && secret.isEmpty) {
        try {
          secret = await api.pairingSecret();
        } on ApiError {
          secret = '';
        }
      }
      final tg = target;
      final existing = pcs.where((x) => x.host == tg.host && x.port == tg.port).firstOrNull;
      final pc = (existing ?? Pc(id: _newId(), host: target.host, port: target.port, token: target.token)).copyWith(
        token: target.token,
        name: s.host.isNotEmpty ? s.host : (p.name.isNotEmpty ? p.name : target.host),
        app: p.app,
        version: p.version,
        lastSeq: -1,
        fp: target.fp,
        secret: secret,
      );
      await _saveAll([...pcs.where((x) => x.id != pc.id), pc]);
      if (pc.notify) unawaited(_watch());
      pairBusy = false;
      await open(pc.id);
      return true;
    } on AuthError {
      pairError = 'err_auth';
    } on LockedError {
      pairError = 'err_locked';
    } on TooNewError {
      pairError = 'err_api';
    } on CertError {
      pairError = 'err_cert';
    } on ServerError catch (e) {
      pairError = '=${e.text}';
    } on ApiError {
      pairError = 'err_offline';
    }
    pairBusy = false;
    notifyListeners();
    return false;
  }

  /// Offline alarm (checklist L): on/off and after how many minutes without an answer.
  Future<void> setOfflineAlarm(String id, {bool? on, int? minutes}) async {
    await _saveAll([for (final p in pcs) p.id == id ? p.copyWith(offlineAlarm: on, offlineMinutes: minutes) : p]);
    notifyListeners();
  }

  Future<void> setNotify(String id, bool on) async {
    await _saveAll([for (final p in pcs) p.id == id ? p.copyWith(notify: on) : p]);
    on ? await _watch() : await Live.sync(_store);
    notifyListeners();
  }

  /// Everything the notifications of this app need: Android's and Apple's permission, the check now and then, the line.
  Future<void> _watch() async {
    try {
      await Background.requestPermission();
    } on Object {
      // no such thing here (tests)
    }
    await Background.schedule();
    await Live.sync(_store);
  }

  /// The PC sends a test the way all news go; without the open line this app fetches it itself.
  Future<void> testNotify() async {
    final alone = !await Live.running;
    if (alone) await Background.checkAll(); // so that the test is not taken for old news
    await action('notify_test');
    if (alone) await Background.checkAll();
  }

  Future<void> forget(String id) async {
    await _saveAll(pcs.where((p) => p.id != id).toList());
    unawaited(_store.forgetWatch(id).catchError((Object _) {}));
    unawaited(Live.sync(_store));
    if (prefs.hidden.contains(id) || prefs.start == id) {
      await setPrefs(prefs.copyWith(start: prefs.start == id ? 'auto' : null, hidden: {...prefs.hidden}..remove(id)));
    }
    openId = prefs.overview ? null : startPc;
    notifyListeners();
    if (openId != null) await open(openId!);
  }

  Future<void> _saveAll(List<Pc> list) async {
    // The background check may have advanced lastSeq in the meantime: keep the newer value.
    final stored = {for (final p in await _store.load()) p.id: p};
    final merged = [for (final p in list) stored[p.id] == null ? p : p.copyWith(lastSeq: max(p.lastSeq, stored[p.id]!.lastSeq))];
    await _store.save(merged);
    pcs = merged;
  }

  static String _newId() {
    final r = Random.secure();
    return List.generate(16, (_) => r.nextInt(256).toRadixString(16).padLeft(2, '0')).join();
  }

  @override
  void dispose() {
    _debounce?.cancel();
    messages.close();
    super.dispose();
  }
}
