import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'cache_store.dart';
import 'card_farming.dart';
import 'community_login.dart';
import 'safe_store.dart';

/// Trading cards, booster packs, inventory and Community Market (v4.0.4, v4.3.2) – rules and requests, no window.
///
/// Twin of the Python app's `market.py`; both are checked with `tests/fixtures/shared/market.json`.
/// Reading comes first. Selling is off until the person turns it on, and nothing leaves the
/// inventory without a [MarketPlan] that was shown and confirmed. A sale whose answer got lost is
/// never repeated. Steam asks for every listing in its own mobile app; that stays with Steam.
///
/// Amounts are whole numbers in hundredths of the wallet currency.
const String kMarketHost = 'https://steamcommunity.com';
const int kSteamApp = 753; // Steam's own items: cards, boosters, backgrounds, gems
const int kSteamContext = 6;
const String kSackOfGems = '753-Sack of Gems';
const int kGemsPerSack = 1000;
const String kMarketPricesFile = 'market_prices.json'; // a document in steam_cache.db
const String kMarketLogFile = 'market_log.json'; // what was listed, for the daily limits
const int kMarketLogKeep = 2000;
const int kMarketListingPage = 50;
const int _cooldown = 84; // Steam's number for "changed too often"
const int _currencyBase = 2000; // listings number their currency 2003 instead of 3

const List<String> kMarketKinds = ['card', 'foil', 'booster', 'background', 'emoticon', 'gems', 'other'];
const Map<String, String> _classes = {
  'item_class_2': 'card',
  'item_class_3': 'background',
  'item_class_4': 'emoticon',
  'item_class_5': 'booster',
  'item_class_7': 'gems',
};
const List<String> kMarketStrategies = ['lowest', 'undercut', 'median', 'higher'];
const List<String> kTradeFilters = ['all', 'some', 'complete']; // badges with cards at the exchange bot (v4.3.4)

/// Steam's currency numbers (what a wallet can have).
const Map<int, String> kMarketCurrencies = {
  1: 'USD', 2: 'GBP', 3: 'EUR', 4: 'CHF', 5: 'RUB', 6: 'PLN', 7: 'BRL', 8: 'JPY', 9: 'NOK', 10: 'IDR', //
  11: 'MYR', 12: 'PHP', 13: 'SGD', 14: 'THB', 15: 'VND', 16: 'KRW', 18: 'UAH', 19: 'MXN', 20: 'CAD', 21: 'AUD', //
  22: 'NZD', 23: 'CNY', 24: 'INR', 25: 'CLP', 26: 'PEN', 27: 'COP', 28: 'ZAR', 29: 'HKD', 30: 'TWD', 31: 'SAR', //
  32: 'AED', 34: 'ARS', 35: 'ILS', 37: 'KZT', 38: 'KWD', 39: 'QAR', 40: 'CRC', 41: 'UYU', //
};

/// config.json, same keys and defaults as Python.
const Map<String, Object> kMarketDefaults = {
  'market_sell_enabled': false, // without this nothing can be listed
  'market_strategy': 'lowest',
  'market_undercut': 1,
  'market_adjust_percent': 0,
  'market_min_price': 0.05,
  'market_review_above': 2.0,
  'market_keep_copies': 1,
  'market_keep_foil': true,
  'market_kinds': 'card',
  'market_exclude': '',
  'market_daily_items': 50,
  'market_daily_value': 0.0,
  'market_price_pause': 4.0,
  'market_sell_pause': 5.0,
  'market_backoff_minutes': 5,
  'market_price_hours': 12,
  'market_currency': 3,
  'market_destroy_enabled': false, // gems, badges and boosters: cannot be undone
  // v4.3.2: buy orders
  'market_orders_with_prices': false,
  'market_order_min_percent': 70, // of the cheapest offer
  'market_order_levels': 1, // price steps of buy orders, from the highest down
  // v4.3.2: new prices for own listings
  'market_reprice_raise': true,
  'market_reprice_max_drop': 50, // percent
  'market_reprice_min_change': 1,
  'market_reprice_min_days': 0,
  // v4.3.2: booster packs
  'market_booster_keep': 0,
  'market_booster_gems_keep': 0,
  'market_booster_untradable': false, // also use gems that make an untradable pack
  'market_booster_max': 10, // packs made in one go, 0 = no limit
  // missing cards at the bot of SteamCardExchange (v4.3.4), only shown: trade_stock.dart
  'market_trade_bot': true,
  'market_trade_auto': false,
  'market_trade_details': true,
  'market_trade_hours': 6,
  'market_trade_filter': 'all',
  'market_trade_max_missing': 0,
  'market_trade_max_credits': 0,
};

const Map<String, (num, num)> kMarketRanges = {
  'market_undercut': (0, 1000),
  'market_adjust_percent': (-50, 200),
  'market_min_price': (0.03, 10000.0),
  'market_review_above': (0.0, 100000.0),
  'market_keep_copies': (0, 100),
  'market_daily_items': (0, 1000),
  'market_daily_value': (0.0, 1000000.0),
  'market_price_pause': (2.0, 60.0),
  'market_sell_pause': (2.0, 120.0),
  'market_backoff_minutes': (1, 120),
  'market_price_hours': (1, 720),
  'market_order_min_percent': (0, 100),
  'market_order_levels': (1, 20),
  'market_reprice_max_drop': (1, 100),
  'market_reprice_min_change': (1, 10000),
  'market_reprice_min_days': (0, 365),
  'market_booster_keep': (0, 1000),
  'market_booster_gems_keep': (0, 10000000),
  'market_booster_max': (0, 1000),
  'market_trade_hours': (1, 168),
  'market_trade_max_missing': (0, 100),
  'market_trade_max_credits': (0, 1000),
};

double marketDouble(Object? value, double fallback) {
  final n = value is num ? value.toDouble() : double.tryParse('$value'.trim().replaceAll(',', '.'));
  return n == null || !n.isFinite ? fallback : n;
}

int marketInt(Object? value, int fallback) => value is int ? value : marketDouble(value, fallback.toDouble()).truncate();

Set<int> marketAppIds(Object? text) =>
    {for (final m in RegExp(r'\d+').allMatches('${text ?? ''}')) int.tryParse(m[0]!) ?? 0}..remove(0);

/// Every `market_*` option of [raw], cleaned up.
Map<String, Object> marketOptions(Map<dynamic, dynamic> raw) {
  final out = <String, Object>{};
  kMarketDefaults.forEach((key, standard) {
    final value = raw[key] ?? standard;
    final range = kMarketRanges[key];
    if (standard is bool) {
      out[key] = standard ? value != false : value == true;
    } else if (range != null) {
      out[key] = standard is int
          ? marketInt(value, standard).clamp(range.$1.toInt(), range.$2.toInt())
          : marketDouble(value, standard as double).clamp(range.$1.toDouble(), range.$2.toDouble());
    } else {
      out[key] = value as Object;
    }
  });
  if (!kMarketStrategies.contains(out['market_strategy'])) out['market_strategy'] = 'lowest';
  if (!kTradeFilters.contains(out['market_trade_filter'])) out['market_trade_filter'] = 'all';
  final wanted = {for (final m in RegExp('[a-z]+').allMatches('${out['market_kinds']}')) m[0]!};
  out['market_kinds'] = kMarketKinds.where(wanted.contains).join(',');
  out['market_exclude'] = (marketAppIds(out['market_exclude']).toList()..sort()).join(', ');
  final currency = marketInt(out['market_currency'], 3);
  out['market_currency'] = kMarketCurrencies.containsKey(currency) ? currency : 3;
  return out;
}

// -- money ---------------------------------------------------------------------------------------

/// `0,59€` -> 59, `$1,234.56` -> 123456, `¥ 12` -> 1200, `1,--€` -> 100.
int? parseMoney(Object? text) {
  var raw = _unescape('${text ?? ''}').replaceAll(RegExp(r'[^\d.,-]'), '').replaceAll('--', '00');
  raw = raw.replaceAll(RegExp(r'^[.,-]+|[.,-]+$'), '');
  if (!raw.contains(RegExp(r'\d'))) return null;
  final m = RegExp(r'[.,](\d{1,2})$').firstMatch(raw);
  final cents = m == null ? 0 : int.parse(m[1]!.padRight(2, '0'));
  final whole = (m == null ? raw : raw.substring(0, m.start)).replaceAll(RegExp(r'\D'), '');
  return (int.tryParse(whole) ?? 0) * 100 + cents;
}

String moneyText(int cents, int currency, {bool comma = false}) {
  final text = (cents / 100).toStringAsFixed(2);
  return '${comma ? text.replaceAll('.', ',') : text} ${kMarketCurrencies[currency] ?? ''}'.trim();
}

class MarketWallet {
  const MarketWallet(
      {this.currency = 3,
      this.steamFee = 0.05,
      this.gameFee = 0.10,
      this.feeMinimum = 1,
      this.increment = 1,
      this.known = false});

  final int currency;
  final double steamFee;
  final double gameFee;
  final int feeMinimum;
  final int increment;
  final bool known; // read from Steam; without it nothing can be sold

  /// The wallet facts Steam puts into its own pages, as plain JSON or inside a quoted script.
  static MarketWallet parse(String page) {
    String? fact(String name) =>
        RegExp('\\\\?"wallet_$name\\\\?"\\s*:\\s*(?:\\\\?")?([\\d.]+)').firstMatch(page)?[1];
    final currency = marketInt(fact('currency'), 0);
    if (!kMarketCurrencies.containsKey(currency)) return const MarketWallet();
    return MarketWallet(
        currency: currency,
        steamFee: marketDouble(fact('fee_percent'), 0.05),
        gameFee: marketDouble(fact('publisher_fee_percent_default'), 0.10),
        feeMinimum: math.max(1, marketInt(fact('fee_minimum'), 1)),
        increment: math.max(1, marketInt(fact('currency_increment'), 1)),
        known: true);
  }

  /// What the buyer pays when the seller asks for [net].
  int buyerPays(int net, [double? fee]) {
    // rounding noise: 0.10 * 30 must not become 2
    int part(double rate) => rate > 0 ? math.max(feeMinimum, (net * rate + 1e-6).floor()) : 0;
    return net + part(steamFee) + part(fee ?? gameFee);
  }

  /// The most the seller can ask for so that the buyer pays at most [price] (0 = impossible).
  int sellerGets(int price, [double? fee]) {
    var low = 0;
    var high = math.max(0, price);
    while (low < high) {
      final middle = (low + high + 1) ~/ 2;
      if (buyerPays(middle, fee) <= price) {
        low = middle;
      } else {
        high = middle - 1;
      }
    }
    return low - low % increment;
  }
}

// -- inventory -----------------------------------------------------------------------------------

/// Equal things of the inventory in one line.
class MarketItem {
  const MarketItem({
    required this.hashName,
    required this.name,
    this.game = '',
    this.gameAppid = 0,
    this.kind = 'other',
    this.marketable = false,
    this.tradable = false,
    this.assets = const [],
    this.count = 0,
    this.gameFee,
    this.gemType = (0, 0, 0),
    this.note = '',
    this.app = kSteamApp,
    this.context = kSteamContext,
    this.type = '',
  });

  final String hashName;
  final String name;
  final String game;
  final int gameAppid;
  final String kind;
  final bool marketable;
  final bool tradable;
  final List<String> assets; // asset ids, one per piece (a stack counts once)
  final int count;
  final double? gameFee;
  final (int, int, int) gemType; // app, item type, border: for the gem value
  final String note; // e.g. "Tradable After: …" from Steam
  final int app; // whose inventory it lies in; Steam's own items by default
  final int context;
  final String type; // Steam's own word for it, e.g. "Base Grade Container"

  /// Its name on the market, unique over all games (see [splitMarketKey]).
  String get marketKey => marketKeyOf(app, hashName);
  String get key => '$marketKey|${marketable ? 1 : 0}${tradable ? 1 : 0}';
  bool get isFoil => kind == 'foil';
  bool get stacked => count > assets.length;

  MarketItem withPieces(List<String> assets, int count) => MarketItem(
      hashName: hashName,
      name: name,
      game: game,
      gameAppid: gameAppid,
      kind: kind,
      marketable: marketable,
      tradable: tradable,
      assets: assets,
      count: count,
      gameFee: gameFee,
      gemType: gemType,
      note: note,
      app: app,
      context: context,
      type: type);

  static final RegExp _goo =
      RegExp(r"GetGooValue\(\s*'[^']*'\s*,\s*'[^']*'\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)");

  static MarketItem _describe(Map<dynamic, dynamic> d, int appId, int context, String owner) {
    final tags = <String, Map<dynamic, dynamic>>{
      for (final t in _maps(d['tags'])) '${t['category']}': t,
    };
    var kind = _classes['${tags['item_class']?['internal_name']}'] ?? 'other';
    if (kind == 'card' && '${tags['cardborder']?['internal_name']}' == 'cardborder_1') kind = 'foil';
    final game = tags['Game'] ?? const {};
    final hash = _text(d['market_hash_name'], _text(d['market_name'], _text(d['name'])));
    final app = RegExp(r'\d+').firstMatch('${game['internal_name'] ?? ''}')?[0] ??
        RegExp(r'^\d+(?=-)').firstMatch(hash)?[0];
    var goo = (0, 0, 0);
    for (final a in _maps(d['owner_actions'])) {
      final m = _goo.firstMatch('${a['link'] ?? ''}');
      if (m == null) continue;
      goo = (int.parse(m[1]!), int.parse(m[2]!), int.parse(m[3]!));
      break;
    }
    var note = '';
    for (final o in _maps(d['owner_descriptions'])) {
      final value = '${o['value'] ?? ''}';
      if (!value.toLowerCase().contains('after')) continue;
      note = value.replaceAll(RegExp(r'<[^>]+>|\[/?\w+[^\]]*\]'), '').trim();
      break;
    }
    bool yes(Object? v) => v == true || '$v' == '1';
    if (appId != kSteamApp) {
      // the item belongs to the game whose inventory this is
      return MarketItem(
          hashName: hash,
          name: _text(d['name'], hash),
          game: owner.isEmpty ? 'App $appId' : owner,
          gameAppid: appId,
          marketable: yes(d['marketable']),
          tradable: yes(d['tradable']),
          gameFee: d['market_fee'] == null ? null : marketDouble(d['market_fee'], 0.10),
          note: note,
          app: appId,
          context: context,
          type: _text(d['type']));
    }
    return MarketItem(
        hashName: hash,
        name: _text(d['name'], hash),
        game: _text(game['localized_tag_name'], _text(game['name'], _text(d['type']))),
        gameAppid: int.tryParse(app ?? '') ?? 0,
        kind: kind,
        marketable: yes(d['marketable']),
        tradable: yes(d['tradable']),
        gameFee: d['market_fee'] == null ? null : marketDouble(d['market_fee'], 0.10),
        gemType: goo,
        note: note,
        app: appId,
        context: context,
        type: _text(d['type']));
  }

  /// Steam's inventory answers as lines, sorted by game and name.
  static List<MarketItem> parse(Iterable<Object?> pages,
      {int app = kSteamApp, int context = kSteamContext, String owner = ''}) {
    final about = <String, MarketItem>{};
    final found = <String, (MarketItem, List<String>, int)>{};
    for (final page in pages) {
      if (page is! Map) continue;
      for (final d in _maps(page['descriptions'])) {
        about['${d['classid']}|${d['instanceid'] ?? '0'}'] = _describe(d, app, context, owner);
      }
      for (final a in _maps(page['assets'])) {
        final item = about['${a['classid']}|${a['instanceid'] ?? '0'}'];
        final id = '${a['assetid'] ?? ''}';
        if (item == null || !_digits.hasMatch(id)) continue;
        final (_, assets, count) = found[item.key] ?? (item, <String>[], 0);
        if (!assets.contains(id)) assets.add(id);
        found[item.key] = (item, assets, count + math.max(1, marketInt(a['amount'], 1)));
      }
    }
    return [for (final (item, assets, count) in found.values) item.withPieces(assets, count)]..sort(byGameAndName);
  }

  static int byGameAndName(MarketItem a, MarketItem b) => _order([
        a.game.toLowerCase().compareTo(b.game.toLowerCase()),
        a.name.toLowerCase().compareTo(b.name.toLowerCase()),
        a.key.compareTo(b.key),
      ]);
}

/// Steam's own items keep their plain name, those of a game get its number in front: `730:Glove Case`.
String marketKeyOf(int app, String hashName) => app == kSteamApp || hashName.isEmpty ? hashName : '$app:$hashName';

/// The game and the plain market name of a [marketKeyOf].
(int, String) splitMarketKey(String key) {
  final m = RegExp(r'^(\d+):(.+)', dotAll: true).firstMatch(key);
  return m == null ? (kSteamApp, key) : (int.parse(m[1]!), m[2]!);
}

final RegExp _digits = RegExp(r'^\d+$');

int _order(List<int> parts) => parts.firstWhere((x) => x != 0, orElse: () => 0);

String _text(Object? value, [String fallback = '']) => value == null || '$value'.isEmpty ? fallback : '$value';

Iterable<Map<dynamic, dynamic>> _maps(Object? list) =>
    list is List ? list.whereType<Map<dynamic, dynamic>>() : const [];

String _unescape(String s) => CardFarming.unescape(s.replaceAllMapped(RegExp(r'&#(x?)([0-9a-fA-F]+);'), (m) {
      final code = int.tryParse(m[2]!, radix: m[1]!.isEmpty ? 10 : 16);
      return code == null || code > 0x10FFFF ? m[0]! : String.fromCharCode(code);
    }));

// -- prices --------------------------------------------------------------------------------------
class MarketPrice {
  const MarketPrice({this.lowest, this.median, this.volume = 0, this.time = 0});

  final int? lowest;
  final int? median;
  final int volume;
  final double time;

  bool get known => lowest != null || median != null;

  static MarketPrice parse(Object? data, double now) {
    if (data is! Map || data['success'] != true && data['success'] != 1) return MarketPrice(time: now);
    return MarketPrice(
        lowest: parseMoney(data['lowest_price']),
        median: parseMoney(data['median_price']),
        volume: int.tryParse('${data['volume'] ?? ''}'.replaceAll(RegExp(r'\D'), '')) ?? 0,
        time: now);
  }

  /// What the buyer should pay by the chosen rule; `null` without a market price.
  int? asking(Map<String, Object> o) {
    if (!known) return null;
    final low = lowest ?? median!;
    final mid = median ?? lowest!;
    final base = switch (o['market_strategy']) {
      'undercut' => low - (o['market_undercut']! as int),
      'median' => mid,
      'higher' => math.max(low, mid),
      _ => low,
    };
    return ((base * (100 + (o['market_adjust_percent']! as int)) + 50) / 100).floor();
  }
}

/// Buy orders of one item: [levels] are price and pieces wanted, the highest price first.
class MarketOrders {
  const MarketOrders({this.levels = const [], this.count = 0, this.lowest, this.time = 0});

  static const int levelsKept = 20;

  final List<(int, int)> levels;
  final int count; // pieces wanted altogether
  final int? lowest; // cheapest offer at the same moment
  final double time;

  int? get highest => levels.isEmpty ? null : levels.first.$1;

  /// The order book of one item. Steam answers in the wallet's currency; any other is an error.
  static MarketOrders parse(Object? data, int currency, double now) {
    final book = MarketClient._ok(data) ? (data! as Map)['data'] : null;
    if (book is! Map) return MarketOrders(time: now); // nobody ever traded it
    final own = marketInt(book['eCurrency'], 0);
    if (own != currency) throw MarketError('currency', kMarketCurrencies[own] ?? '');
    final flat = [for (final n in book['rgCompactBuyOrders'] is List ? book['rgCompactBuyOrders'] as List : const []) marketInt(n, 0)];
    final levels = [
      for (var i = 0; i + 1 < flat.length; i += 2)
        if (flat[i] > 0 && flat[i + 1] > 0) (flat[i], flat[i + 1])
    ]..sort((a, b) => _order([b.$1.compareTo(a.$1), b.$2.compareTo(a.$2)]));
    final top = marketInt(book['amtMaxBuyOrder'], 0);
    if (top > 0 && levels.isEmpty) levels.add((top, 1));
    final low = marketInt(book['amtMinSellOrder'], 0);
    return MarketOrders(
        levels: levels.take(levelsKept).toList(),
        count: marketInt(book['cBuyOrders'], 0),
        lowest: low == 0 ? null : low,
        time: now);
  }
}

double marketNow() => DateTime.now().millisecondsSinceEpoch / 1000;

/// Prices and buy orders already asked for, in the cache database next to the other caches.
class MarketPriceBook {
  MarketPriceBook(this.path) {
    _read();
  }

  int _seen = 0;

  void _read() {
    _seen = CacheStore.generation(path);
    entries.clear();
    final raw = CacheStore.load(path)?['prices'];
    if (raw is Map) {
      raw.forEach((k, v) {
        if (v is Map) entries['$k'] = Map<String, dynamic>.from(v);
      });
    }
  }

  final String path;
  final Map<String, Map<String, dynamic>> entries = {};

  /// The cache overview refreshed or deleted the prices: what was in memory does not come back.
  void _lookAgain() {
    if (_seen != CacheStore.generation(path)) _read();
  }

  MarketPrice? get(String hash, int currency, num hours, {double? now}) {
    _lookAgain();
    final e = entries['$currency|$hash'];
    if (e == null) return null;
    final time = marketDouble(e['time'], 0);
    final age = (now ?? marketNow()) - time;
    if (age < 0 || age >= hours * 3600) return null;
    return MarketPrice(
        lowest: e['lowest'] as int?, median: e['median'] as int?, volume: marketInt(e['volume'], 0), time: time);
  }

  void put(String hash, int currency, MarketPrice price) => (entries['$currency|$hash'] ??= {}).addAll({
        'lowest': price.lowest,
        'median': price.median,
        'volume': price.volume,
        'time': price.time,
      });

  MarketOrders? orders(String hash, int currency, num hours, {double? now}) {
    _lookAgain();
    final e = entries['$currency|$hash'];
    if (e == null || e['orders_time'] == null) return null;
    final time = marketDouble(e['orders_time'], 0);
    final age = (now ?? marketNow()) - time;
    if (age < 0 || age >= hours * 3600) return null;
    final rows = e['orders'];
    return MarketOrders(
        levels: [
          for (final x in rows is List ? rows : const [])
            if (x is List && x.length == 2) (marketInt(x[0], 0), marketInt(x[1], 0))
        ],
        count: marketInt(e['orders_count'], 0),
        lowest: e['orders_lowest'] as int?,
        time: time);
  }

  void putOrders(String hash, int currency, MarketOrders o) => (entries['$currency|$hash'] ??= {}).addAll({
        'orders': [for (final (price, n) in o.levels) [price, n]],
        'orders_count': o.count,
        'orders_lowest': o.lowest,
        'orders_time': o.time,
      });

  void save() => CacheStore.save(path, {'prices': entries});
}

// -- the plan ------------------------------------------------------------------------------------
class MarketLine {
  const MarketLine(this.item, this.assets, this.price, this.net);

  final MarketItem item;
  final List<String> assets;
  final int price; // the buyer pays
  final int net; // the seller gets, per piece
}

class MarketPlan {
  MarketPlan(this.currency, {this.toOrders = false});

  final int currency;
  final bool toOrders; // priced for the buy orders, not by the price rule
  final List<MarketLine> lines = [];
  final List<(MarketItem, String)> skipped = [];

  int get pieces => lines.fold<int>(0, (s, x) => s + x.assets.length);
  int get net => lines.fold<int>(0, (s, x) => s + x.net * x.assets.length);
  int get gross => lines.fold<int>(0, (s, x) => s + x.price * x.assets.length);

  /// Prices with the pieces wanted there, or why there is none.
  static (List<(int, int)>, String) _orderSteps(MarketOrders? orders, MarketPrice? price, Map<String, Object> o) {
    if (orders == null || orders.levels.isEmpty) return (const [], 'no_order');
    final offer = orders.lowest ?? price?.lowest ?? 0;
    final steps = [
      for (final (p, n) in orders.levels.take(o['market_order_levels']! as int))
        if (p * 100 >= offer * (o['market_order_min_percent']! as int)) (p, n)
    ];
    return (steps, steps.isEmpty ? 'order_low' : '');
  }

  /// What would be listed at which price. Nothing is sent.
  ///
  /// With [orders] every piece gets the price of the buy order it would meet: it sells at once, and if
  /// that order is gone by then it stays on the market at this price. It is never sold for less.
  static MarketPlan make(Iterable<MarketItem> items, Map<String, MarketPrice> prices, MarketWallet wallet,
      Map<String, Object> o, {int soldItems = 0, int soldValue = 0, Map<String, MarketOrders>? orders}) {
    final chosen = items.toList();
    final plan = MarketPlan(wallet.currency, toOrders: orders != null);
    final never = marketAppIds(o['market_exclude']);
    final floor = ((o['market_min_price']! as num) * 100).round();
    final review = ((o['market_review_above']! as num) * 100).round();
    final copies = o['market_keep_copies']! as int;
    final perDay = o['market_daily_items']! as int;
    final perDayValue = ((o['market_daily_value']! as num) * 100).round();
    var room = perDay > 0 ? perDay - soldItems : 1 << 30;
    var budget = perDayValue > 0 ? perDayValue - soldValue : 1 << 40;
    final keep = <String, int>{}; // pieces of one kind can be spread over two lines (one still locked)
    for (final item in chosen) {
      final hash = item.marketKey;
      final int spare = math.min(item.count, item.assets.length) - math.max(0, copies - (keep[hash] ?? 0));
      final asked = orders == null ? prices[hash]?.asking(o) : null;
      final (steps, missing) = orders != null
          ? _orderSteps(orders[hash], prices[hash], o)
          : asked == null
              ? (const <(int, int)>[], 'no_price')
              : ([(asked, 1 << 30)], '');
      final priced = <(int, int, int)>[]; // the buyer pays, the seller gets, pieces wanted
      for (final (price, wanted) in steps) {
        final net = wallet.sellerGets(price, item.gameFee);
        final pays = net > 0 ? wallet.buyerPays(net, item.gameFee) : 0;
        if (net > 0 && pays >= floor) priced.add((pays, net, wanted));
      }
      final dear = review > 0 && priced.isNotEmpty && priced.first.$1 > review;
      final why = !item.marketable
          ? 'not_marketable'
          : item.stacked
              ? 'stack'
              : never.contains(item.gameAppid)
                  ? 'excluded'
                  : item.isFoil && o['market_keep_foil'] == true
                      ? 'foil'
                      : spare <= 0
                          ? 'kept'
                          : missing.isNotEmpty
                              ? missing
                              : priced.isEmpty
                                  ? 'too_cheap'
                                  : dear && chosen.length > 1
                                      ? 'review'
                                      : '';
      var taken = 0;
      final most = dear ? 1 : spare;
      if (why.isEmpty) {
        for (final (pays, net, wanted) in priced) {
          final pieces = [most - taken, wanted, room, math.max(0, budget) ~/ net].reduce(math.min);
          if (pieces <= 0) break;
          plan.lines.add(MarketLine(item, item.assets.sublist(taken, taken + pieces), pays, net));
          taken += pieces;
          room -= pieces;
          budget -= pieces * net;
        }
      }
      if (taken == 0) {
        plan.skipped.add((item, why.isEmpty ? 'limit' : why));
        continue;
      }
      keep[hash] = (keep[hash] ?? 0) + item.count - taken;
    }
    return plan;
  }

  /// What the "suggest" button marks: the chosen kinds with more pieces than stay here.
  static List<MarketItem> suggested(Iterable<MarketItem> items, Map<String, Object> o) {
    final kinds = '${o['market_kinds']}'.split(',').toSet();
    final never = marketAppIds(o['market_exclude']);
    return [
      for (final i in items)
        if (i.marketable &&
            kinds.contains(i.kind) &&
            !never.contains(i.gameAppid) &&
            i.count > (o['market_keep_copies']! as int) &&
            !(i.isFoil && o['market_keep_foil'] == true))
          i
    ];
  }
}

/// What was listed (both programs write it), for the daily limits and as a memory.
class MarketSalesLog {
  MarketSalesLog(this.path);

  final String path;

  Future<List<Map<dynamic, dynamic>>> entries() async {
    final data = await SafeStore.readJson(path, expect: (v) => v is Map);
    return data is Map ? _maps(data['sales']).toList() : [];
  }

  Future<void> add(int steamId, MarketLine line, int currency, {double? now}) => SafeStore.withLock(path, () async {
        final sales = await entries();
        sales.add({
          'time': (now ?? marketNow()).round(),
          'account': '$steamId',
          'name': line.item.name,
          'hash_name': line.item.marketKey,
          'price': line.price,
          'net': line.net,
          'currency': currency,
        });
        await SafeStore.atomicWriteJson(
            path, {'sales': sales.sublist(math.max(0, sales.length - kMarketLogKeep))});
      });

  /// Pieces and amount of this account since midnight.
  Future<(int, int)> today(int steamId, {DateTime? now}) async {
    final day = now ?? DateTime.now();
    var pieces = 0;
    var value = 0;
    for (final e in await entries()) {
      final t = DateTime.fromMillisecondsSinceEpoch(marketInt(e['time'], 0) * 1000);
      if ('${e['account']}' != '$steamId' || t.year != day.year || t.month != day.month || t.day != day.day) continue;
      pieces++;
      value += marketInt(e['net'], 0);
    }
    return (pieces, value);
  }
}

// -- badges --------------------------------------------------------------------------------------
class MarketBadge {
  const MarketBadge(this.appid, this.name,
      {this.foil = false, this.level = 0, this.have = 0, this.total = 0, this.ready = false, this.drops = 0});

  final int appid;
  final String name;
  final bool foil;
  final int level;
  final int have; // different cards of the set
  final int total;
  final bool ready; // Steam offers to craft it now
  final int drops;

  String get key => '$appid${foil ? 'f' : ''}';
  int get missing => math.max(0, total - have);

  static final RegExp _set = RegExp(r'(\d+)\s+of\s+(\d+)\s+cards?\s+collected', caseSensitive: false);
  static final RegExp _level = RegExp(r'Level\s+(\d+)\s*,', caseSensitive: false);
  static final RegExp _left = RegExp(r'(\d+)\s+card drops?\s+remaining', caseSensitive: false);

  static List<MarketBadge> parse(String page) {
    final out = <String, MarketBadge>{};
    for (final chunk in page.split(CardFarming.rowSplit).skip(1)) {
      final app = CardFarming.appidRe.firstMatch(chunk);
      if (app == null) continue;
      final cards = _set.firstMatch(chunk);
      final ready = chunk.contains('badge_craft_button');
      if (cards == null && !ready) continue;
      final name = plainText(CardFarming.titleRe.firstMatch(chunk)?[1] ?? '');
      final badge = MarketBadge(int.parse(app[1]!), name.isEmpty ? 'App ${app[1]}' : name,
          foil: (app[2] ?? '').contains('border=1'),
          level: int.parse(_level.firstMatch(chunk)?[1] ?? '0'),
          have: int.parse(cards?[1] ?? '0'),
          total: int.parse(cards?[2] ?? '0'),
          ready: ready,
          drops: int.parse(_left.firstMatch(chunk)?[1] ?? '0'));
      out.putIfAbsent(badge.key, () => badge);
    }
    return out.values.toList();
  }
}

/// Text of a piece of a web page.
String plainText(String markup) => _unescape(markup.replaceAll(RegExp(r'<[^>]+>'), '')).trim();

class MarketSetCard {
  const MarketSetCard(this.name, this.owned);

  final String name;
  final int owned;

  static final RegExp _split = RegExp(r'<div class="badge_card_set_card\b');
  static final RegExp _label = RegExp(
      r'class="badge_card_set_text(?!_)[^"]*"[^>]*>\s*(?:<div class="badge_card_set_text_qty"[^>]*>\s*\((\d+)\)\s*</div>)?'
      r'\s*(.*?)\s*</div>',
      dotAll: true);

  /// The cards of one badge with how many of each are owned.
  static List<MarketSetCard> parse(String page) {
    final out = <MarketSetCard>[];
    for (final chunk in page.split(_split).skip(1)) {
      final m = _label.firstMatch(chunk); // the first text is the name, the second "1 of 8, Series 1"
      final name = m == null ? '' : plainText(m[2]!);
      if (name.isEmpty || out.any((c) => c.name == name)) continue;
      final head = chunk.substring(0, math.min(80, chunk.length));
      out.add(MarketSetCard(name, int.tryParse(m![1] ?? '') ?? (head.contains('unowned') ? 0 : 1)));
    }
    return out;
  }

  /// Market names a card can have: Steam adds "(Trading Card)" when the name is taken twice.
  static List<String> hashNames(int appid, String name, {bool foil = false}) {
    final clean = name.replaceAll('/', '-');
    return foil
        ? ['$appid-$clean (Foil)', '$appid-$clean (Foil Trading Card)']
        : ['$appid-$clean', '$appid-$clean (Trading Card)'];
  }
}

// -- own listings --------------------------------------------------------------------------------
class MarketListing {
  const MarketListing(this.id, this.name, this.game, this.price, this.net,
      {this.created = 0,
      this.waiting = false,
      this.hashName = '',
      this.held = false,
      this.currency = 0,
      this.gamePart = 0});

  /// Steam's three lists, in the order they are shown.
  static const List<String> parts = ['pendingconfirmation', 'active', 'onhold'];

  final String id;
  final String name;
  final String game;
  final int price;
  final int net;
  final double created;
  final bool waiting; // not confirmed in the Steam app yet
  final String hashName;
  final bool held; // Steam keeps it back for some days
  final int currency; // Steam's number for it, 0 = unknown
  final int gamePart; // the game's share of the price

  bool get active => !waiting && !held;

  MarketListing withPrice(int price, int net) => MarketListing(id, name, game, price, net,
      created: created, waiting: waiting, hashName: hashName, held: held, currency: currency, gamePart: gamePart);

  /// The game's share as a rate; `null` = the usual one.
  double? fee(MarketWallet wallet) => net <= 0 || wallet.buyerPays(net) == price ? null : gamePart / net;

  /// One page of the own listings. `price` there is what the seller gets, the fees come on top.
  static List<MarketListing> parse(Object? data, [String part = 'active']) {
    final out = <MarketListing>[];
    for (final entry in _maps(data is Map ? data['rgItems'] : null)) {
      final row = entry['listing'];
      if (row is! Map || !_digits.hasMatch('${row['listingid'] ?? ''}')) continue;
      final about = entry['description'] is Map ? entry['description'] as Map : const {};
      int each(String key) => marketInt(row['${key}_per_unit'] ?? row[key], 0);
      final original = marketInt(row['original_price_per_unit'], 0);
      final net = original != 0 ? original : each('price');
      final game = each('publisher_fee');
      final currency = marketInt(row['currencyid'], 0);
      out.add(MarketListing('${row['listingid']}', _text(about['name'], _text(about['market_name'], '?')),
          _text(about['type']), net + each('steam_fee') + game, net,
          created: marketInt(row['time_created'], 0).toDouble(),
          waiting: part == 'pendingconfirmation',
          hashName: marketKeyOf(marketInt(about['appid'], kSteamApp), _text(about['market_hash_name'])),
          held: part == 'onhold',
          currency: currency > _currencyBase ? currency - _currencyBase : currency,
          gamePart: game));
    }
    return out;
  }
}

class MarketNewPrice {
  const MarketNewPrice(this.listing, this.price, this.net);

  final MarketListing listing;
  final int price;
  final int net;
}

class MarketPricePlan {
  MarketPricePlan(this.currency);

  final int currency;
  final List<MarketNewPrice> lines = [];
  final List<(MarketListing, String)> skipped = [];

  /// New prices for own listings by the price rule. [every] = all own ones: nobody undercuts themselves.
  static MarketPricePlan make(Iterable<MarketListing> listings, Iterable<MarketListing> every,
      Map<String, MarketPrice> prices, MarketWallet wallet, Map<String, Object> o, {double? now}) {
    final plan = MarketPricePlan(wallet.currency);
    final time = now ?? marketNow();
    final floor = ((o['market_min_price']! as num) * 100).round();
    final mine = <String, int>{};
    for (final x in every) {
      if (x.active && x.hashName.isNotEmpty) mine[x.hashName] = math.min(x.price, mine[x.hashName] ?? x.price);
    }
    for (final x in listings) {
      final price = prices[x.hashName];
      final low = price?.lowest;
      final own = mine[x.hashName];
      var wanted = price?.asking(o);
      // the cheapest offer is already an own one
      if (wanted != null && low != null && own != null && wanted < own && own <= low) wanted = own;
      final fee = x.fee(wallet);
      final net = wanted == null || wanted == 0 ? 0 : wallet.sellerGets(wanted, fee);
      final pays = net > 0 ? wallet.buyerPays(net, fee) : 0;
      final change = pays - x.price;
      final why = !x.active
          ? 'waiting'
          : x.currency != wallet.currency
              ? 'currency'
              : time - x.created < (o['market_reprice_min_days']! as int) * 86400
                  ? 'young'
                  : wanted == null
                      ? 'no_price'
                      : wanted == own && own == x.price
                          ? 'cheapest'
                          : net <= 0 || pays < floor
                              ? 'too_cheap'
                              : net == x.net || change.abs() < (o['market_reprice_min_change']! as int)
                                  ? 'same'
                                  : change > 0 && o['market_reprice_raise'] != true
                                      ? 'raise'
                                      : -change * 100 > x.price * (o['market_reprice_max_drop']! as int)
                                          ? 'drop'
                                          : '';
      if (why.isEmpty) {
        plan.lines.add(MarketNewPrice(x, pays, net));
      } else {
        plan.skipped.add((x, why));
      }
    }
    return plan;
  }
}

// -- booster packs -------------------------------------------------------------------------------
class GemPurse {
  const GemPurse([this.total = 0, this.tradable = 0, this.untradable = 0]);

  final int total;
  final int tradable;
  final int untradable;
}

/// A game whose booster pack can be made from gems.
class MarketBooster {
  const MarketBooster(this.appid, this.name, {this.series = 1, this.gems = 0, this.ready = true, this.when = ''});

  final int appid;
  final String name;
  final int series;
  final int gems;
  final bool ready;
  final String when; // Steam's own words when it is possible again

  String get hashName => '$appid-${name.replaceAll('/', '-')} Booster Pack';

  MarketBooster made() => MarketBooster(appid, name, series: series, gems: gems, ready: false, when: when);

  /// Where the JSON array that begins at [start] ends (0 = never).
  static int _arrayEnd(String text, int start) {
    var depth = 0;
    var quoted = false;
    for (var i = start; i < text.length; i++) {
      final c = text[i];
      if (quoted) {
        if (c == r'\') {
          i++;
        } else if (c == '"') {
          quoted = false;
        }
      } else if (c == '"') {
        quoted = true;
      } else if (c == '[') {
        depth++;
      } else if (c == ']' && --depth == 0) {
        return i + 1;
      }
    }
    return 0;
  }

  /// Steam's booster creator: the games with their price, and the own gems. `null` = not that page.
  static (List<MarketBooster>, GemPurse)? parsePage(String page) {
    final call = page.indexOf('CBoosterCreatorPage.Init(');
    final start = call < 0 ? -1 : page.indexOf('[', call);
    final end = start < 0 ? 0 : _arrayEnd(page, start);
    if (end == 0) return null;
    final Object? rows;
    try {
      rows = jsonDecode(page.substring(start, end));
    } on FormatException {
      return null;
    }
    final games = [
      for (final r in _maps(rows))
        if (marketInt(r['appid'], 0) > 0)
          MarketBooster(marketInt(r['appid'], 0), _text(r['name'], '${r['appid']}'),
              series: marketInt(r['series'], 1),
              gems: marketInt(r['price'], 0),
              ready: !const {true, 1}.contains(r['unavailable']),
              when: _text(r['available_at_time']))
    ]..sort((a, b) => a.name.toLowerCase().compareTo(b.name.toLowerCase()));
    final rest = page.substring(end, math.min(end + 600, page.length));
    final gems = [for (final m in RegExp(r'parseFloat\(\s*"?([\d.]+)').allMatches(rest).take(3)) marketInt(m[1], 0)];
    int gem(int i) => i < gems.length ? gems[i] : 0;
    return (games, GemPurse(gem(0), gem(1), gem(2)));
  }

  /// Which packs the gems are enough for, and why the others are left out.
  static (List<MarketBooster>, List<(MarketBooster, String)>) plan(
      Iterable<MarketBooster> chosen, GemPurse purse, Map<String, Object> o) {
    var left = (o['market_booster_untradable'] == true ? purse.total : purse.tradable) -
        (o['market_booster_gems_keep']! as int);
    final most = o['market_booster_max']! as int;
    final take = <MarketBooster>[];
    final skipped = <(MarketBooster, String)>[];
    for (final b in chosen) {
      final why = !b.ready
          ? 'later'
          : most > 0 && take.length >= most
              ? 'many'
              : b.gems <= 0 || b.gems > left
                  ? 'gems'
                  : '';
      if (why.isEmpty) {
        take.add(b);
        left -= b.gems;
      } else {
        skipped.add((b, why));
      }
    }
    return (take, skipped);
  }
}

// -- requests ------------------------------------------------------------------------------------

/// [code]: login | limit | refused | unknown | private | offline | currency | cooldown; [detail] is Steam's own text.
class MarketError implements Exception {
  const MarketError(this.code, [this.detail = '']);

  final String code;
  final String detail;

  @override
  String toString() => detail.isEmpty ? code : '$code: $detail';
}

/// Status, text and last address of one answer.
typedef MarketSend = Future<(int, String, String)> Function(Uri uri, Map<String, String> headers, String? body);

String marketUrl(String key) {
  final (app, name) = splitMarketKey(key);
  return '$kMarketHost/market/listings/$app/${Uri.encodeComponent(name)}';
}

/// One request at a time to steamcommunity.com with the login the app already has.
class MarketClient {
  MarketClient(this.sessionId, this.loginSecure, this.steamId, {MarketSend? send}) : _raw = send ?? _http;

  final String sessionId;
  final String loginSecure;
  final int steamId;
  final MarketSend _raw;

  static Future<(int, String, String)> _http(Uri uri, Map<String, String> headers, String? body) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.openUrl(body == null ? 'GET' : 'POST', uri);
      headers.forEach(req.headers.set);
      if (body != null) {
        final bytes = utf8.encode(body);
        req.contentLength = bytes.length;
        req.add(bytes);
      }
      final resp = await req.close().timeout(const Duration(seconds: 30));
      final text =
          await resp.transform(const Utf8Decoder(allowMalformed: true)).join().timeout(const Duration(seconds: 30));
      final last = resp.redirects.isNotEmpty
          ? '${resp.redirects.last.location}'
          : resp.isRedirect
              ? resp.headers.value(HttpHeaders.locationHeader) ?? '$uri'
              : '$uri';
      return (resp.statusCode, text, last);
    } finally {
      client.close(force: true);
    }
  }

  Future<(String, String)> _send(String path,
      {Map<String, Object> query = const {},
      Map<String, Object>? form,
      Map<String, Object>? body,
      Map<String, String> extra = const {},
      String referer = ''}) async {
    String encode(Map<String, Object> m) =>
        m.entries.map((e) => '${e.key}=${Uri.encodeQueryComponent('${e.value}')}').join('&');
    final secure = await CommunityLogin.secureFor(loginSecure);
    final headers = {
      HttpHeaders.cookieHeader: 'sessionid=$sessionId; steamLoginSecure=$secure',
      HttpHeaders.userAgentHeader: 'Mozilla/5.0',
      HttpHeaders.acceptLanguageHeader: 'en',
      ...extra,
      if (body != null) ...{
        'Origin': kMarketHost,
        'Referer': referer,
        HttpHeaders.contentTypeHeader: 'application/json; charset=utf-8',
      } else if (form != null) ...{
        'Origin': kMarketHost,
        'Referer': referer.isEmpty ? '$kMarketHost/profiles/$steamId/inventory/' : referer,
        HttpHeaders.contentTypeHeader: 'application/x-www-form-urlencoded; charset=UTF-8',
      },
    };
    final int status;
    final String text, url;
    try {
      (status, text, url) = await _raw(Uri.parse('$kMarketHost$path${query.isEmpty ? '' : '?${encode(query)}'}'),
          headers,
          body != null
              ? jsonEncode(body)
              : form == null
                  ? null
                  : encode({...form, 'sessionid': sessionId}));
    } on MarketError {
      rethrow;
    } catch (e) {
      // also timeouts: did Steam get it? Nobody knows.
      throw MarketError('offline', e is SocketException ? e.message : '${e.runtimeType}');
    }
    if (status < 400) return (text, url);
    if (status == 429) throw const MarketError('limit');
    if (status == 401) throw const MarketError('login');
    final message = _message(text);
    if (status < 500 || message.isNotEmpty) throw MarketError('refused', message.isEmpty ? 'HTTP $status' : message);
    throw MarketError('unknown', 'HTTP $status');
  }

  Future<Object?> _json(String path,
      {Map<String, Object> query = const {},
      Map<String, Object>? form,
      Map<String, Object>? body,
      Map<String, String> extra = const {},
      String referer = ''}) async {
    final (text, url) = await _send(path, query: query, form: form, body: body, extra: extra, referer: referer);
    if (url.contains('/login')) throw const MarketError('login');
    try {
      return jsonDecode(text);
    } on FormatException {
      throw MarketError(CardFarming.looksLoggedOut(text, url) ? 'login' : 'unknown');
    }
  }

  /// A page of the logged-in person as text.
  Future<String> pageText(String path, Map<String, Object> query) async {
    final (text, url) = await _send(path, query: query);
    if (CardFarming.looksLoggedOut(text, url)) throw const MarketError('login');
    return text;
  }

  /// Steam's own explanation inside an answer, without markup.
  static String _message(String text) {
    Object? data;
    try {
      data = jsonDecode(text);
    } on FormatException {
      return '';
    }
    return data is Map ? _reason(data) : '';
  }

  static String _reason(Object? data) {
    if (data is! Map) return '';
    final found = _text(data['message'], _text(data['Error'], _text(data['error'])));
    final plain = _unescape(found.replaceAll(RegExp(r'<[^>]+>'), ' ')).trim();
    return plain.length > 300 ? plain.substring(0, 300) : plain;
  }

  /// Steam's own words or at least its number for what went wrong.
  static String _resultText(Object? answer) {
    final said = _reason(answer);
    if (said.isNotEmpty || answer is! Map) return said.isEmpty ? 'Steam: $answer' : said;
    final codes = [marketInt(answer['eUpdateResult'], 0), marketInt(answer['eResult'], 0)];
    return 'Steam: ${codes.firstWhere((c) => c != 0 && c != 1, orElse: () => codes.last)}';
  }

  static bool _ok(Object? data) => data is Map && (data['success'] == true || data['success'] == 1);

  // reading
  /// Currency and fees. The inventory page has them; the market page is only the second try.
  Future<MarketWallet> wallet() async {
    var found = const MarketWallet();
    for (final path in ['/profiles/$steamId/inventory/', '/market/']) {
      found = MarketWallet.parse(await pageText(path, {'l': 'english'}));
      if (found.known) break;
    }
    return found;
  }

  Future<List<MarketItem>> inventory(Future<void> Function() pause,
      {int app = kSteamApp, int context = kSteamContext, String owner = ''}) async {
    final pages = <Object?>[];
    var start = '';
    for (var number = 0; number < 50; number++) {
      if (number > 0) await pause();
      final page = await _json('/inventory/$steamId/$app/$context',
          query: {'l': 'english', 'count': 2000, if (start.isNotEmpty) 'start_assetid': start});
      if (!_ok(page)) throw MarketError(page == null ? 'private' : 'refused', _reason(page));
      pages.add(page);
      final map = page! as Map;
      start = _text(map['last_assetid']);
      if (map['more_items'] != 1 && map['more_items'] != true || start.isEmpty) break;
    }
    return MarketItem.parse(pages, app: app, context: context, owner: owner);
  }

  Future<MarketPrice> price(String key, int currency) async {
    final (app, name) = splitMarketKey(key);
    Object? data;
    try {
      data = await _json('/market/priceoverview/',
          query: {'appid': app, 'currency': currency, 'market_hash_name': name});
    } on MarketError catch (e) {
      if (const {'limit', 'offline', 'login'}.contains(e.code)) rethrow;
      // Steam answers 500 for things nobody has ever offered
    }
    return MarketPrice.parse(data, marketNow());
  }

  Future<int> gemValue(MarketItem item) async {
    final (app, kind, border) = item.gemType;
    if (app == 0) return 0;
    final data = await _json('/auction/ajaxgetgoovalueforitemtype/',
        query: {'appid': app, 'item_type': kind, 'border_color': border});
    return _ok(data) ? marketInt((data! as Map)['goo_value'], 0) : 0;
  }

  Future<List<MarketBadge>> badges(Future<void> Function() pause) async {
    final out = <String, MarketBadge>{};
    var pages = 1;
    for (var p = 1; p <= pages && p <= CardFarming.maxPages; p++) {
      if (p > 1) await pause();
      final page = await pageText('/profiles/$steamId/badges/', {'l': 'english', 'p': p});
      if (p == 1) pages = CardFarming.pageCount(page);
      for (final b in MarketBadge.parse(page)) {
        out.putIfAbsent(b.key, () => b);
      }
    }
    return out.values.toList()
      ..sort((a, b) => _order([
            (a.ready ? 0 : 1) - (b.ready ? 0 : 1),
            a.missing - b.missing,
            a.name.toLowerCase().compareTo(b.name.toLowerCase()),
            (a.foil ? 1 : 0) - (b.foil ? 1 : 0),
          ]));
  }

  Future<List<MarketSetCard>> cardSet(MarketBadge badge) async => MarketSetCard.parse(await pageText(
      '/profiles/$steamId/gamecards/${badge.appid}/', {'l': 'english', if (badge.foil) 'border': 1}));

  /// Steam's data address of the new market: a method name and its arguments.
  Future<Object?> _ask(String path, String method, List<Object> args, {bool change = false}) async {
    final extra = {'x-valve-request-type': change ? 'mutationAction' : 'queryAction'};
    final answer = change
        ? await _json(path, body: {'m': method, 'mp': args}, extra: extra, referer: '$kMarketHost/market/')
        : await _json(path, query: {'q': method, 'qp': jsonEncode(args)}, extra: extra);
    if (answer is! Map || !answer.containsKey('data')) throw const MarketError('unknown');
    return answer['data'];
  }

  /// The buy orders of one item, highest first.
  Future<MarketOrders> orders(String key, int currency) async {
    final (app, hashName) = splitMarketKey(key);
    return MarketOrders.parse(await _ask('/market/orderbook', 'Load', [app, hashName]), currency, marketNow());
  }

  Future<List<MarketListing>> listings(Future<void> Function() pause) async {
    final out = <String, MarketListing>{};
    var asked = false;
    for (final part in MarketListing.parts) {
      var start = 0;
      for (var number = 0; number < 50; number++) {
        if (asked) await pause();
        asked = true;
        final data = await _ask('/market/actions', 'QueryMyListings', [
          start,
          kMarketListingPage,
          {'category': part, 'bGetAllData': true},
        ]);
        if (data is! Map || marketInt(data['eResult'], 0) != 1) throw MarketError('refused', _resultText(data));
        for (final row in MarketListing.parse(data, part)) {
          out.putIfAbsent(row.id, () => row);
        }
        final got = data['rgItems'] is List ? (data['rgItems'] as List).length : 0;
        start += got;
        if (got == 0 || start >= marketInt(data['cTotal'], 0)) break;
      }
    }
    return out.values.toList();
  }

  Future<(List<MarketBooster>, GemPurse)> boosterGames() async {
    final found = MarketBooster.parsePage(await pageText('/tradingcards/boostercreator/', {'l': 'english'}));
    if (found == null) throw const MarketError('unknown');
    return found;
  }

  // changing – only ever called by MarketDesk after a confirmation
  /// Lists one piece; true when Steam wants a confirmation in its app or by e-mail.
  Future<bool> sell(String asset, int net, {int app = kSteamApp, int context = kSteamContext}) async {
    final data = await _json('/market/sellitem/',
        form: {'appid': app, 'contextid': context, 'assetid': asset, 'amount': 1, 'price': net});
    if (!_ok(data)) throw MarketError('refused', _reason(data));
    final map = data! as Map;
    return const {true, 1}.contains(map['needs_mobile_confirmation']) ||
        const {true, 1}.contains(map['needs_email_confirmation']);
  }

  Future<void> cancel(String id) async {
    final answer = await _ask('/market/actions', 'CancelSellListing', ['${int.parse(id)}'], change: true);
    if (marketInt(answer is Map ? answer['eResult'] : answer, 0) != 1) throw MarketError('refused', _resultText(answer));
  }

  /// Changes the price of an own listing, which stays on the market the whole time; true when Steam
  /// wants a confirmation.
  Future<bool> reprice(MarketListing listing, int net) async {
    final answer = await _ask(
        '/market/actions', 'UpdateSellListingPrice', [listing.id, net, _currencyBase + listing.currency],
        change: true);
    if (answer is! Map) throw const MarketError('unknown');
    final whole = marketInt(answer['eResult'], 0);
    final update = marketInt(answer['eUpdateResult'], 0);
    if (whole == _cooldown || update == _cooldown) {
      throw MarketError('cooldown', '${math.max(1, (marketInt(answer['csecCooldown'], 60) / 60).ceil())} min');
    }
    if (whole != 1 || update != 1) throw MarketError('refused', _resultText(answer));
    return const {true, 1}.contains(answer['bRequiresConfirmation']);
  }

  /// Opens one pack for good; the names of the cards that were inside.
  Future<List<String>> openBooster(MarketItem item, String asset) async {
    final data = await _json('/profiles/$steamId/ajaxunpackbooster/',
        form: {'appid': item.gameAppid, 'communityitemid': asset});
    final cards = data is Map ? _maps(data['rgItems']).toList() : const <Map<dynamic, dynamic>>[];
    if (cards.isEmpty) throw MarketError('refused', _reason(data));
    return [for (final c in cards) '${_text(c['name'], '?')}${const {true, 1}.contains(c['foil']) ? ' ★' : ''}'];
  }

  /// Spends gems on one pack; the gems that are left. [purse] decides which gems Steam may take.
  Future<GemPurse> createBooster(MarketBooster b, GemPurse purse) async {
    // 1 = tradable gems only, 2 = no difference (there are no others), 3 = the others too
    final kind = purse.untradable == 0 ? 2 : (purse.tradable >= b.gems ? 1 : 3);
    final data = await _json('/tradingcards/ajaxcreatebooster/',
        form: {'appid': b.appid, 'series': b.series, 'tradability_preference': kind},
        referer: '$kMarketHost/tradingcards/boostercreator/');
    final made = data is Map ? data['purchase_result'] : null;
    if (made is! Map || !const {true, 1}.contains(made['success'] ?? 1)) throw MarketError('refused', _reason(data));
    final left = data! as Map;
    return GemPurse(
        marketInt(left['goo_amount'], math.max(0, purse.total - b.gems)),
        marketInt(left['tradable_goo_amount'], math.max(0, purse.tradable - b.gems)),
        marketInt(left['untradable_goo_amount'], purse.untradable));
  }

  /// Destroys one item. Steam refuses when it would give anything else than [expected].
  Future<int> toGems(MarketItem item, String asset, int expected) async {
    final data = await _json('/profiles/$steamId/ajaxgrindintogoo/', form: {
      'appid': item.gemType.$1,
      'assetid': asset,
      'contextid': kSteamContext,
      'goo_value_expected': expected,
    });
    if (!_ok(data)) throw MarketError('refused', _reason(data));
    return marketInt('${(data! as Map)['goo_value_received'] ?? expected}'.trim(), expected);
  }

  /// Uses up one set of cards for one badge level.
  Future<void> craft(MarketBadge badge) async {
    final data = await _json('/profiles/$steamId/ajaxcraftbadge/',
        form: {'appid': badge.appid, 'series': 1, 'border_color': badge.foil ? 1 : 0, 'levels': 1},
        referer: '$kMarketHost/profiles/$steamId/gamecards/${badge.appid}/');
    if (!_ok(data)) throw MarketError('refused', _reason(data));
  }
}
