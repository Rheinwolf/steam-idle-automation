import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data';

import 'cache_store.dart';
import 'market.dart';

/// Which missing trading cards the exchange bot of SteamCardExchange has in stock (v4.3.4).
///
/// Only shown and linked: nothing here sends a trade offer or touches Steam. Twin of the Python
/// app's `trade_stock.py`, both are checked with `tests/fixtures/shared/trade_stock.json`.
/// One public list holds every game and is kept for hours; no login, cookie or account number
/// goes along. It only counts different cards per game, the page of one game names them.
const String kTradeSite = 'https://www.steamcardexchange.net';
const String kTradeListUrl = '$kTradeSite/api/request.php?GetInventory';
const String kTradeMatcherUrl = 'https://www.steamtradematcher.com/'; // card for card with people, needs a login there
const String kTradeUserAgent = 'SteamIdleAutomation (card stock)';
const String kTradeStockFile = 'trade_stock.json'; // a document in steam_cache.db
const int _maxBytes = 20000000;

String tradeGameUrl(int appid) => '$kTradeSite/index.php?inventorygame-appid-$appid';

/// The site did not answer or answered something else than its list.
class TradeError implements Exception {
  const TradeError(this.why);
  final String why;
  @override
  String toString() => why;
}

int _whole(Object? value) => value is int ? math.max(0, value) : throw const FormatException();

class BotGame {
  const BotGame(this.worth, this.total, this.stocked, this.open);

  final int worth; // credits per card
  final int total; // different cards of the set
  final int stocked; // how many of them the bot has
  final bool open; // the site pauses trading for games whose cards are new

  /// `[[appid, name, state, enabled, marketable], worth, stock, [total, different, sets]]` per game.
  static Map<int, BotGame> parse(Object? data) {
    final out = <int, BotGame>{};
    final rows = data is Map ? data['data'] : null;
    if (rows is! List) return out;
    for (final row in rows) {
      if (row is! List || row.length != 4) continue;
      final about = row[0], cards = row[3];
      if (about is! List || about.length < 4 || cards is! List || cards.length != 3) continue;
      try {
        final total = _whole(cards[0]);
        out[_whole(about[0])] = BotGame(
            _whole(row[1]), total, math.min(_whole(cards[1]), total), about[3] == true || about[3] is num && about[3] != 0);
      } on FormatException {
        continue;
      }
    }
    return out;
  }
}

class BotCard {
  const BotCard(this.name, this.stock, this.price);

  final String name;
  final int stock;
  final int? price; // credits; the last copy costs more

  static const String _head = '<div class="text-sm break-words">';
  static final RegExp _stock = RegExp(r'Stock:\s*(\d+)');
  static final RegExp _price = RegExp(r'You Pay\):\s*(?:<[^>]*>\s*)*(\d+)');

  /// The cards on the page of one game.
  static List<BotCard> parse(String page) {
    final out = <BotCard>[];
    for (final chunk in page.split(_head).skip(1)) {
      final end = chunk.indexOf('</div>');
      if (end < 0) continue;
      final rest = chunk.substring(end);
      final stock = _stock.firstMatch(rest);
      if (stock == null) continue;
      final price = _price.firstMatch(rest);
      out.add(BotCard(
          plainText(chunk.substring(0, end)), int.parse(stock[1]!), price == null ? null : int.parse(price[1]!)));
    }
    return out;
  }

  /// Card names without the small differences between Steam and the site.
  static String same(String name) => name
      .replaceFirst(RegExp(r'\(Trading Card\)\s*$', caseSensitive: false), '')
      .trim()
      .replaceAll(RegExp(r'\s+'), ' ')
      .toLowerCase();

  static BotCard? find(Iterable<BotCard> cards, String name) {
    final wanted = same(name);
    return cards.where((c) => same(c.name) == wanted).firstOrNull;
  }
}

/// How many of the missing cards are certainly and at most in stock.
///
/// With 5 of 8 cards in stock and 4 missing, at most 3 of the 4 can be sold out: one is certain.
(int, int) tradeAvailable(MarketBadge badge, BotGame? game) {
  if (game == null || badge.foil || badge.ready || badge.missing == 0 || !game.open) return (0, 0);
  final most = math.min(badge.missing, game.stocked);
  if (game.total != badge.total) return (0, most); // the site knows another set: nothing is certain
  return (math.max(0, badge.missing - (game.total - game.stocked)), most);
}

/// How many missing cards of an opened set are in stock; `null` when a name is unknown there.
int? tradeExact(Iterable<MarketSetCard> cards, List<BotCard> bot) {
  var found = 0;
  for (final c in cards.where((c) => c.owned == 0)) {
    final there = BotCard.find(bot, c.name);
    if (there == null) return null;
    if (there.stock > 0) found++;
  }
  return found;
}

/// Does the badge list show this one with the chosen filter? [found]: a better count than the list's.
bool tradeFits(MarketBadge badge, BotGame? game, Map<String, Object> o, [(int, int)? found]) {
  final wanted = o['market_trade_filter'];
  if (wanted == 'all') return true;
  final (certain, most) = found ?? tradeAvailable(badge, game);
  if (most == 0 || wanted == 'complete' && certain < badge.missing) return false;
  final missing = o['market_trade_max_missing']! as int, credits = o['market_trade_max_credits']! as int;
  return (missing == 0 || badge.missing <= missing) && (credits == 0 || game == null || game.worth <= credits);
}

/// The last list and the pages already read, in the cache database next to the other caches.
class TradeStockBook {
  TradeStockBook(this.path) {
    _read();
  }

  int _seen = 0;

  /// The cache overview refreshed or deleted it: what was in memory does not come back.
  void _lookAgain() {
    if (_seen != CacheStore.generation(path)) _read();
  }

  void _read() {
    _seen = CacheStore.generation(path);
    games = {};
    pages.clear();
    final raw = CacheStore.load(path) ?? const <String, dynamic>{};
    final when = raw['time'], list = raw['games'], read = raw['pages'];
    time = when is num ? when.toDouble() : 0;
    if (list is Map) {
      list.forEach((k, v) {
        final id = int.tryParse('$k');
        if (id != null && v is List && v.length == 4 && v.every((x) => x is int)) {
          games[id] = BotGame(v[0] as int, v[1] as int, v[2] as int, v[3] != 0);
        }
      });
    }
    if (read is Map) {
      read.forEach((k, v) {
        final id = int.tryParse('$k');
        if (id == null || v is! Map || v['time'] is! num || v['cards'] is! List) return;
        pages[id] = (
          (v['time'] as num).toDouble(),
          [
            for (final c in v['cards'] as List)
              if (c is List && c.length == 3 && c[1] is int) BotCard('${c[0]}', c[1] as int, c[2] as int?),
          ]
        );
      });
    }
  }

  final String path;
  double time = 0;
  Map<int, BotGame> games = {};
  final Map<int, (double, List<BotCard>)> pages = {};

  static bool _young(double when, num hours, double? now) {
    final age = (now ?? marketNow()) - when;
    return age >= 0 && age < hours * 3600;
  }

  bool fresh(num hours, {double? now}) {
    _lookAgain();
    return games.isNotEmpty && _young(time, hours, now);
  }

  List<BotCard>? cards(int appid, num hours, {double? now}) {
    _lookAgain();
    final page = pages[appid];
    return page != null && page.$2.isNotEmpty && _young(page.$1, hours, now) ? page.$2 : null;
  }

  void put(Map<int, BotGame> list, {double? now}) {
    games = list;
    time = now ?? marketNow();
    _save();
  }

  void putCards(int appid, List<BotCard> cards, {double? now}) {
    pages[appid] = (now ?? marketNow(), cards);
    _save();
  }

  void _save() => CacheStore.save(path, {
        'time': time,
        'games': {
          for (final e in games.entries)
            '${e.key}': [e.value.worth, e.value.total, e.value.stocked, e.value.open ? 1 : 0],
        },
        'pages': {
          for (final e in pages.entries)
            '${e.key}': {
              'time': e.value.$1,
              'cards': [for (final c in e.value.$2) [c.name, c.stock, c.price]],
            },
        },
      });
}

/// Status and text of one answer.
typedef TradeGet = Future<(int, String)> Function(Uri uri, Map<String, String> headers);

/// Two kinds of requests, both without any login.
class TradeClient {
  TradeClient({TradeGet? get}) : _raw = get ?? _http;

  final TradeGet _raw;

  static Future<(int, String)> _http(Uri uri, Map<String, String> headers) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.getUrl(uri);
      headers.forEach(req.headers.set);
      final resp = await req.close().timeout(const Duration(seconds: 30));
      final bytes = BytesBuilder(copy: false);
      await for (final part in resp.timeout(const Duration(seconds: 30))) {
        bytes.add(part);
        if (bytes.length > _maxBytes) throw const TradeError('?');
      }
      return (resp.statusCode, utf8.decode(bytes.takeBytes(), allowMalformed: true));
    } finally {
      client.close(force: true);
    }
  }

  Future<String> _get(String url) async {
    final int status;
    final String text;
    try {
      (status, text) = await _raw(Uri.parse(url), {HttpHeaders.userAgentHeader: kTradeUserAgent});
    } on TradeError {
      rethrow;
    } catch (e) {
      throw TradeError(e is SocketException ? e.message : '${e.runtimeType}');
    }
    if (status != 200) throw TradeError('HTTP $status');
    return text;
  }

  Future<Map<int, BotGame>> stock() async {
    final text = await _get(kTradeListUrl);
    Map<int, BotGame> games;
    try {
      games = BotGame.parse(jsonDecode(text));
    } on FormatException {
      games = const {};
    }
    if (games.isEmpty) throw const TradeError('?');
    return games;
  }

  Future<List<BotCard>> cards(int appid) async => BotCard.parse(await _get(tradeGameUrl(appid)));
}
