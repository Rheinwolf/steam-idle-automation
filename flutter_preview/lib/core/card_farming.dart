import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'community_login.dart';

/// Trading card farming (#15 of the comparison checklist).
///
/// Same rules as the Python app's `card_farming.py`: read the owner's badges page
/// on steamcommunity.com (`/profiles/<steamid>/badges/?l=english&p=N`, all pages),
/// keep the games that show "N card drops remaining", idle up to N of them, look at
/// the page again every few minutes, stop games whose drops are used up and start
/// the next ones until nothing is left.
class CardGame {
  const CardGame({required this.appid, required this.name, required this.drops, this.hours = 0});

  final int appid;
  final String name;
  final int drops;
  final double hours;
}

class CardFarming {
  CardFarming._();

  static const String badgesUrl = 'https://steamcommunity.com/profiles/{steamid}/badges/';
  static const int maxPages = 40;
  static const int defaultCheckMinutes = 20;
  static const int minCheckMinutes = 5;
  static const int maxCheckMinutes = 120;

  static final RegExp rowSplit = RegExp(r'<div class="badge_row[ "]');
  static final RegExp appidRe = RegExp(r'''/gamecards/(\d+)/?(\?[^"']*)?["']''');
  static final RegExp _dropsRe = RegExp(r'(\d[\d,.]*)\s+card drops?\s+remaining', caseSensitive: false);
  static final RegExp _noDropsRe = RegExp(r'No card drops remaining', caseSensitive: false);
  static final RegExp titleRe = RegExp(r'<div class="badge_title">\s*([\s\S]*?)(?:&nbsp;|<span|</div>)');
  static final RegExp _hoursRe = RegExp(r'([\d,.]+)\s+hrs? on record', caseSensitive: false);
  static final RegExp _pageRe = RegExp(r'class="pagelink"[^>]*>\s*(\d+)\s*<');
  static final RegExp _loginRe = RegExp(r'g_steamID\s*=\s*false|/login/home|id="loginForm"', caseSensitive: false);
  static final RegExp _tagRe = RegExp(r'<[^>]+>');

  static String unescape(String s) => s
      .replaceAll('&amp;', '&')
      .replaceAll('&quot;', '"')
      .replaceAll('&#39;', "'")
      .replaceAll('&lt;', '<')
      .replaceAll('&gt;', '>')
      .replaceAll('&nbsp;', ' ');

  static double _number(String s) => double.tryParse(s.replaceAll(',', '')) ?? 0;

  /// The SteamID64 in front of `||` (or `%7C%7C`) in steamLoginSecure.
  static int? steamIdFromLoginSecure(String value) {
    final raw = value.trim().replaceAll(RegExp('%7C%7C', caseSensitive: false), '||');
    final head = raw.split('||').first;
    if (head.length == 17 && head.startsWith('7656') && int.tryParse(head) != null) return int.parse(head);
    return null;
  }

  /// Games on one badges page with a card counter (0 included).
  static List<CardGame> parsePage(String page) {
    final out = <CardGame>[];
    final seen = <int>{};
    final chunks = page.split(rowSplit);
    for (final chunk in chunks.skip(1)) {
      final am = appidRe.firstMatch(chunk);
      if (am == null || (am.group(2) ?? '').contains('border=1')) continue;
      final appid = int.parse(am.group(1)!);
      if (seen.contains(appid)) continue;
      int drops;
      final dm = _dropsRe.firstMatch(chunk);
      if (dm != null) {
        drops = _number(dm.group(1)!).toInt();
      } else if (_noDropsRe.hasMatch(chunk)) {
        drops = 0;
      } else {
        continue;
      }
      final tm = titleRe.firstMatch(chunk);
      final name = tm == null ? '' : unescape(tm.group(1)!.replaceAll(_tagRe, '')).trim();
      final hm = _hoursRe.firstMatch(chunk);
      out.add(CardGame(
          appid: appid, name: name.isEmpty ? 'App $appid' : name, drops: drops, hours: hm == null ? 0 : _number(hm.group(1)!)));
      seen.add(appid);
    }
    return out;
  }

  static int pageCount(String page) {
    var most = 1;
    for (final m in _pageRe.allMatches(page)) {
      final n = int.parse(m.group(1)!);
      if (n > most) most = n;
    }
    return most;
  }

  static bool looksLoggedOut(String page, String finalUrl) => finalUrl.contains('/login') || _loginRe.hasMatch(page);

  /// v4.0.4: which game is farmed first.
  static const List<String> orders = [
    'fewest_drops', 'most_drops', 'least_played', 'most_played', 'name', 'appid', 'random', //
  ];
  static const double warmupMaxHours = 10;

  static String normalizeOrder(Object? value) => orders.contains(value) ? value! as String : orders.first;

  /// The same shuffle in both programs, and the same one in every round of a run.
  static int _mix(int appid, int seed) => ((appid ^ seed) * 2654435761) % 4294967296;

  /// Games with drops left in the chosen order (fewest drops first finishes badges early).
  static List<CardGame> withDrops(Iterable<CardGame> games,
      {Iterable<int> excluded = const [], String order = 'fewest_drops', int seed = 0}) {
    final skip = excluded.toSet();
    num rank(CardGame g) => switch (order) {
          'fewest_drops' => g.drops,
          'most_drops' => -g.drops,
          'least_played' => g.hours,
          'most_played' => -g.hours,
          'appid' => g.appid,
          'random' => _mix(g.appid, seed),
          _ => 0,
        };
    final left = games.where((g) => g.drops > 0 && !skip.contains(g.appid)).toList()
      ..sort((a, b) {
        final d = rank(a).compareTo(rank(b));
        if (d != 0) return d;
        final n = a.name.toLowerCase().compareTo(b.name.toLowerCase());
        return n != 0 ? n : a.appid.compareTo(b.appid);
      });
    return left;
  }

  /// The games that should run now. Many games only drop cards after some hours: while any game is
  /// below [warmupHours], those run first and side by side, then farming goes on as usual.
  static List<CardGame> pickRound(List<CardGame> todo, int parallel, {double warmupHours = 0, int warmupParallel = 1}) {
    final cold = todo.where((g) => g.hours < warmupHours).toList();
    return cold.isNotEmpty
        ? cold.take(warmupParallel < 1 ? 1 : warmupParallel).toList()
        : todo.take(parallel < 1 ? 1 : parallel).toList();
  }

  static int normalizeCheckMinutes(Object? value) {
    final v = value is num ? value.toInt() : int.tryParse('$value'.trim());
    if (v == null) return defaultCheckMinutes;
    return v.clamp(minCheckMinutes, maxCheckMinutes);
  }

  /// Every game with a card counter; `null` when Steam Community sees no login.
  static Future<List<CardGame>?> fetch(String sessionId, String loginSecure, int steamId,
      {Future<(int, String, String)> Function(Uri uri, String cookies)? get}) async {
    final secure = await CommunityLogin.secureFor(loginSecure);
    final cookies = 'sessionid=$sessionId; steamLoginSecure=$secure';
    final out = <CardGame>[];
    final seen = <int>{};
    var pages = 1;
    for (var p = 1; p <= pages && p <= maxPages; p++) {
      final uri = Uri.parse('${badgesUrl.replaceAll('{steamid}', '$steamId')}?l=english&p=$p');
      final (status, body, finalUrl) = await (get ?? _get)(uri, cookies);
      if (status != 200 || looksLoggedOut(body, finalUrl)) return null;
      if (p == 1) pages = pageCount(body);
      for (final g in parsePage(body)) {
        if (seen.add(g.appid)) out.add(g);
      }
    }
    return out;
  }

  static Future<(int, String, String)> _get(Uri uri, String cookies) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.getUrl(uri);
      req.headers.set(HttpHeaders.cookieHeader, cookies);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      final resp = await req.close().timeout(const Duration(seconds: 30));
      final text = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
      final last = resp.redirects.isNotEmpty ? resp.redirects.last.location.toString() : uri.toString();
      return (resp.statusCode, text, last);
    } finally {
      client.close(force: true);
    }
  }
}

enum CardEvent { round, started, finished, auth, error, done, stopped, ended }

/// The farming loop. Start/stop of the real games is passed in, so it runs in
/// tests without Steam.
class CardFarmer {
  CardFarmer({
    required this.fetch,
    required this.startGame,
    required this.stopGame,
    required this.isRunning,
    required this.onEvent,
    int maxParallel = 1,
    int checkMinutes = CardFarming.defaultCheckMinutes,
    Iterable<int> excluded = const [],
    this.order = 'fewest_drops',
    this.warmupHours = 0,
    this.warmupParallel = 1,
    this.seed = 0,
    this.wait,
  })  : maxParallel = maxParallel < 1 ? 1 : maxParallel,
        checkEvery = Duration(minutes: CardFarming.normalizeCheckMinutes(checkMinutes)),
        excluded = excluded.toSet();

  final Future<List<CardGame>?> Function() fetch;
  final Future<bool> Function(CardGame game) startGame;
  final Future<void> Function(int appid) stopGame;
  final bool Function(int appid) isRunning;
  final void Function(CardEvent event, [Object? data]) onEvent;
  final int maxParallel;
  final Duration checkEvery;
  final Set<int> excluded;
  String order;
  final double warmupHours;
  final int warmupParallel;
  final int seed;
  final Future<void> Function(Duration)? wait;

  final Map<int, CardGame> running = {};
  List<CardGame> todo = const [];
  int rounds = 0;
  bool authFailed = false;
  bool _stop = false;
  bool _paused = false;
  Completer<void>? _sleeper;

  bool get stopping => _stop;
  bool get paused => _paused;

  /// #16: while you play yourself every farmed game stops; farming goes on afterwards.
  void setPaused(bool value) {
    _paused = value;
    final s = _sleeper;
    if (value && s != null && !s.isCompleted) s.complete();
  }

  Future<void> _hold() async {
    if (!_paused) return;
    await _stopAll();
    while (_paused && !_stop) {
      final w = wait;
      if (w != null) {
        await w(const Duration(seconds: 1));
      } else {
        await Future<void>.delayed(const Duration(seconds: 1));
      }
    }
  }

  void stop() {
    _stop = true;
    final s = _sleeper;
    if (s != null && !s.isCompleted) s.complete();
  }

  Future<void> _stopAll() async {
    for (final id in running.keys.toList()) {
      running.remove(id);
      await stopGame(id);
    }
  }

  /// One look at the badges page; false when farming should end.
  Future<bool> runRound() async {
    List<CardGame>? cards;
    try {
      cards = await fetch();
    } catch (e) {
      onEvent(CardEvent.error, '$e');
      return running.isNotEmpty || rounds > 0;
    }
    rounds++;
    if (cards == null) {
      authFailed = true;
      onEvent(CardEvent.auth);
      return false;
    }
    final byId = {for (final c in cards) c.appid: c};
    for (final id in running.keys.toList()) {
      final now = byId[id];
      if (now == null || now.drops <= 0) {
        final g = running.remove(id)!;
        await stopGame(id);
        onEvent(CardEvent.finished, g);
      } else if (!isRunning(id)) {
        running.remove(id);
      }
    }
    todo = CardFarming.withDrops(cards, excluded: excluded, order: order, seed: seed);
    onEvent(CardEvent.round, List<CardGame>.of(todo));
    if (todo.isEmpty) return false;
    final wanted =
        CardFarming.pickRound(todo, maxParallel, warmupHours: warmupHours, warmupParallel: warmupParallel);
    if (warmupHours > 0) {
      // the warm-up is over for a game, or it has just begun
      for (final id in running.keys.toList()) {
        if (wanted.any((g) => g.appid == id)) continue;
        running.remove(id);
        await stopGame(id);
      }
    }
    for (final g in [...wanted, ...todo.where((g) => !wanted.contains(g))]) {
      if (running.length >= wanted.length) break;
      if (running.containsKey(g.appid)) continue;
      if (await startGame(g)) {
        running[g.appid] = g;
        onEvent(CardEvent.started, g);
      }
    }
    return true;
  }

  Future<void> _pause() async {
    final w = wait;
    if (w != null) {
      await w(checkEvery);
      return;
    }
    final c = _sleeper = Completer<void>();
    final timer = Timer(checkEvery, () {
      if (!c.isCompleted) c.complete();
    });
    await c.future;
    timer.cancel();
  }

  Future<void> run() async {
    try {
      while (!_stop) {
        await _hold();
        if (_stop) break;
        if (!await runRound()) {
          if (!_stop && !authFailed && rounds > 0 && todo.isEmpty) {
            await _stopAll();
            onEvent(CardEvent.done);
          }
          break;
        }
        await _pause();
      }
    } finally {
      await _stopAll();
      if (_stop) onEvent(CardEvent.stopped);
      onEvent(CardEvent.ended);
    }
  }
}
