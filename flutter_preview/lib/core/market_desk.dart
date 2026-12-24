import 'dart:async';
import 'dart:io';

import 'community_login.dart';
import 'debug_log.dart';
import 'kept.dart';
import 'l10n.dart';
import 'market.dart';
import 'market_texts.dart';
import 'trade_stock.dart';

/// Text of the market window (same texts as the Python app); fills named placeholders.
String marketT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kMarketDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

const double _sellPriceHours = 1; // before a sale older prices are asked for again
const double _sellOrderHours = 0.1; // buy orders move faster

/// The options page: key and kind of control; the rest is folded away under "Advanced".
const List<(String, String)> kMarketBasicOptions = [
  ('market_sell_enabled', 'check'),
  ('market_strategy', 'choice'),
  ('market_min_price', 'money'),
  ('market_keep_copies', 'int'),
  ('market_keep_foil', 'check'),
  ('market_daily_items', 'int'),
  ('market_trade_bot', 'check'),
  ('market_trade_filter', 'trade_filter'),
];
const List<(String, String)> kMarketMoreOptions = [
  ('market_undercut', 'int'),
  ('market_adjust_percent', 'int'),
  ('market_review_above', 'money'),
  ('market_daily_value', 'money'),
  ('market_kinds', 'kinds'),
  ('market_exclude', 'text'),
  ('market_price_pause', 'seconds'),
  ('market_sell_pause', 'seconds'),
  ('market_backoff_minutes', 'int'),
  ('market_price_hours', 'int'),
  ('market_currency', 'currency'),
  ('market_destroy_enabled', 'check'),
  ('market_orders_with_prices', 'check'),
  ('market_order_min_percent', 'int'),
  ('market_order_levels', 'int'),
  ('market_reprice_raise', 'check'),
  ('market_reprice_max_drop', 'int'),
  ('market_reprice_min_change', 'int'),
  ('market_reprice_min_days', 'int'),
  ('market_booster_keep', 'int'),
  ('market_booster_gems_keep', 'int'),
  ('market_booster_max', 'int'),
  ('market_booster_untradable', 'check'),
  ('market_trade_max_missing', 'int'),
  ('market_trade_max_credits', 'int'),
  ('market_trade_auto', 'check'),
  ('market_trade_details', 'check'),
  ('market_trade_hours', 'int'),
];

/// Choices of one word: values and the beginning of their texts.
const Map<String, (List<String>, String)> kMarketChoices = {
  'choice': (kMarketStrategies, 'mk_strategy_'),
  'trade_filter': (kTradeFilters, 'mk_trade_filter_'),
};

/// Something would be sent although it is switched off or was not confirmed.
class MarketNotAllowed implements Exception {
  const MarketNotAllowed(this.why);
  final String why;
  @override
  String toString() => why;
}

class _Stopped implements Exception {
  const _Stopped();
}

typedef GemPlan = List<(MarketItem, List<String>, int)>;
typedef UnpackPlan = List<(MarketItem, List<String>)>;

/// The Market window without a window (v4.0.4), twin of Python's `market_desk.py`: what is loaded,
/// what runs, what may be sent. One piece of work at a time; [changed] is called after every step.
/// Selling, new prices, turning into gems, crafting, booster packs and taking listings back need
/// `confirmed: true`, which the window only passes after the person has said yes to the exact list.
class MarketDesk {
  MarketDesk(this.source, this.client,
      {required String pricesPath, required String logPath, this.allowed = _yes, Future<void> Function(double)? sleep, TradeClient? trader, this.rules = _noRules})
      : book = MarketPriceBook(pricesPath),
        log = MarketSalesLog(logPath),
        stock = TradeStockBook('${File(pricesPath).parent.path}${Platform.pathSeparator}$kTradeStockFile'),
        trader = trader ?? TradeClient(),
        shelf = KeptShelf('${client.steamId}', File(pricesPath).parent.path),
        _sleep = sleep {
    _recall();
  }

  static Map<dynamic, dynamic> _noRules() => const {};

  /// v4.5.7: the lists of the last time, and those of them that Steam has not confirmed yet (-> their time).
  final KeptShelf shelf;
  final Map<String, double> old = {};
  final Map<dynamic, dynamic> Function() rules; // of the cache overview

  /// Only Steam's own inventory; the Inventory tab keeps all of them.
  String get itemsOnShelf => 'steam_items';
  static const _changes = {'sell', 'grind', 'unpack', 'craft', 'reprice', 'create', 'cancel'};

  /// Shows what was there last time. Before anything is sold, Steam is asked again ([_freshItems]).
  void _recall() {
    List<T> had<T>(String name, String stored, T Function(Map<dynamic, dynamic>) read) {
      final (rows, at) = shelf.list(stored, read);
      if (rows.isNotEmpty) old[name] = at;
      return rows;
    }

    items = had('items', itemsOnShelf, KeptShelf.item);
    badges = had('badges', 'badges', KeptShelf.badge);
    listings = had('listings', 'listings', KeptShelf.listing);
    boosters = had('boosters', 'boosters', KeptShelf.booster);
    if (old['items'] case final double at) status = keptAge(at);
  }

  List<Object> _list(String name) => switch (name) { 'items' => items, 'badges' => badges, 'listings' => listings, _ => boosters };

  void keep(List<String> names) {
    names.forEach(old.remove);
    shelf.put({
      for (final name in names)
        name == 'items' ? itemsOnShelf : name: switch (name) {
          'items' => [for (final i in items) KeptShelf.itemRow(i)],
          'badges' => [for (final b in badges) KeptShelf.badgeRow(b)],
          'listings' => [for (final x in listings) KeptShelf.listingRow(x)],
          _ => [for (final b in boosters) KeptShelf.boosterRow(b)],
        },
    });
  }

  /// The list was read just now, or is still young enough by the rule of the cache overview.
  bool young(String name) {
    final at = old[name];
    if (name == 'boosters' && at != null) return false; // the gems of this moment belong to it
    return _list(name).isNotEmpty &&
        (at == null || Kept.isYoung(at, Kept.hoursFor(rules(), Kept.inventory, Kept.inventoryHours)));
  }

  /// Lists from the cache come without the wallet: its currency has to be known before prices are asked for.
  Future<void> _needWallet() async {
    if (old.isNotEmpty && !wallet.known) wallet = await patient(client.wallet);
  }

  /// The chosen lines as Steam has them now; a kept list only says what was there last time.
  Future<List<MarketItem>> _freshItems(List<MarketItem> chosen) async {
    if (!old.containsKey('items')) return chosen;
    say(marketT('mk_loading'));
    await readItems();
    final wanted = {for (final i in chosen) i.key};
    return [for (final i in items) if (wanted.contains(i.key)) i];
  }

  Future<void> readItems() async {
    wallet = await patient(client.wallet);
    items = await patient(() => client.inventory(() => pause(2)));
    keep(const ['items']);
  }

  static bool _yes() => true;

  final Map<String, Object> Function() source;
  MarketClient client; // a renewed login of the same account gets a new one
  final MarketPriceBook book;
  final MarketSalesLog log;
  final TradeStockBook stock;
  final TradeClient trader;
  bool Function() allowed;
  void Function() changed = () {};
  final Future<void> Function(double)? _sleep;

  List<MarketItem> items = [];
  List<MarketBadge> badges = [];
  List<MarketListing> listings = [];
  List<MarketBooster> boosters = [];
  GemPurse purse = const GemPurse();
  final Map<String, List<MarketSetCard>> sets = {};
  final Map<(int, int, int), int> gems = {};
  MarketWallet wallet = const MarketWallet();
  Object? _ready; // a MarketPlan or MarketPricePlan made by a prepare…(), waits for the preview
  String status = '';
  bool problem = false;
  String busy = ''; // name of the running work
  int done = 0;
  int total = 0;
  bool _stop = false;
  Completer<void>? _sleeper;
  Future<void> finished = Future.value();

  Map<String, Object> _seen = const {};
  Map<String, Object> _clean = marketOptions(const {});

  /// Cleaned up again only after a change: a long list asks for them for every single line.
  Map<String, Object> get options {
    final now = source();
    if (now.length != _seen.length || now.entries.any((e) => _seen[e.key] != e.value)) {
      _seen = Map.of(now);
      _clean = marketOptions(now);
    }
    return _clean;
  }

  /// The rules of a sale; the inventory page has its own (see `inventory.dart`).
  Map<String, Object> get sellOptions => options;

  /// Items ([MarketItem.marketKey]) the person never wants to lose, whatever else is allowed (v4.3.6).
  Set<String> get protected {
    final keys = source()['inventory_protect'];
    return {if (keys is List) for (final k in keys) '$k'};
  }

  /// Before a sale prices older than this are asked for again.
  num get freshHours => _sellPriceHours;
  int get currency => wallet.known ? wallet.currency : options['market_currency']! as int;
  num number(String key) => options[key]! as num;

  String money(int? cents) => cents == null ? '–' : moneyText(cents, currency, comma: L10n.decimalComma);

  void say(String text, {bool problem = false}) {
    status = text;
    this.problem = problem;
    changed();
  }

  Future<void> pause(num seconds) async {
    final own = _sleep;
    if (own != null) {
      await own(seconds.toDouble());
    } else if (!_stop) {
      final c = _sleeper = Completer<void>();
      final timer = Timer(Duration(milliseconds: (seconds * 1000).round()), () {
        if (!c.isCompleted) c.complete();
      });
      await c.future;
      timer.cancel();
    }
    if (_stop) throw const _Stopped();
  }

  static String errorText(Object e) {
    if (e is! MarketError) return '$e';
    final text = marketT('mk_err_${e.code}');
    return e.detail.isEmpty ? text : '$text (${e.detail})';
  }

  /// Starts [work]; its answer becomes the status line.
  bool run(String name, Future<String> Function() work) {
    if (busy.isNotEmpty) return false;
    busy = name;
    done = total = 0;
    _stop = false;
    finished = () async {
      var text = '';
      var bad = false;
      try {
        text = await work();
      } on _Stopped {
        text = marketT('mk_stopped');
      } catch (e) {
        DebugLogger.instance.warn('market', '$name: $e');
        text = errorText(e);
        bad = true;
      }
      if (_changes.contains(name)) {
        // what was sold or used is gone from the kept lists, too
        keep([for (final n in const ['items', 'badges', 'listings', 'boosters']) if (!old.containsKey(n) && _list(n).isNotEmpty) n]);
      }
      busy = '';
      say(text, problem: bad);
    }();
    changed();
    return true;
  }

  void stop() {
    _stop = true;
    final s = _sleeper;
    if (s != null && !s.isCompleted) s.complete();
  }

  /// [ask] again after a long wait when Steam says "too many requests".
  Future<T> patient<T>(Future<T> Function() ask) async {
    for (var attempt = 1;; attempt++) {
      try {
        return await ask();
      } on MarketError catch (e) {
        if (e.code == 'login') CommunityLogin.forget(); // Steam ended it: the next try fetches a new one
        if (e.code != 'limit' || attempt == 3) rethrow;
      }
      final minutes = number('market_backoff_minutes') * attempt;
      say(marketT('mk_waiting', {'minutes': minutes}));
      await pause(minutes * 60);
    }
  }

  // -- reading ---------------------------------------------------------------------------------
  bool load() => run('load', () async {
        say(marketT('mk_loading'));
        await readItems();
        return summary();
      });

  String summary() {
    final value =
        items.where((i) => i.marketable).fold<int>(0, (s, i) => s + (netOf(i) ?? 0) * i.count);
    final text = marketT('mk_summary', {
      'lines': items.length,
      'pieces': items.fold<int>(0, (s, i) => s + i.count),
      'value': money(value),
    });
    return wallet.known ? text : '$text ${marketT('mk_no_wallet')}';
  }

  MarketPrice? _known(String hash) => book.get(hash, currency, number('market_price_hours'));
  MarketPrice? priceOf(MarketItem item) => _known(item.marketKey);

  /// What one piece brings by the chosen rule, after the fees.
  int? netOf(MarketItem item) {
    final price = priceOf(item)?.asking(options);
    return price == null || price == 0 ? null : wallet.sellerGets(price, item.gameFee);
  }

  int? gemsOf(MarketItem item) => item.gemType.$1 == 0 ? null : gems[item.gemType];

  /// What that many gems bring when a full sack is sold.
  int? gemMoney(int? gems) {
    final price = _known(kSackOfGems)?.asking(options);
    return gems == null || price == null || price == 0 ? null : gems * wallet.sellerGets(price) ~/ kGemsPerSack;
  }

  /// "sell", "gems" or "" when one of the two is not known.
  String better(MarketItem item) {
    final net = item.marketable ? netOf(item) : 0;
    final asGems = gemMoney(gemsOf(item));
    return net == null || asGems == null ? '' : (asGems > net ? 'gems' : 'sell');
  }

  String betterText(MarketItem item) {
    if (!item.marketable) return marketT('mk_locked');
    final found = better(item);
    return found.isEmpty ? '' : marketT('mk_better_$found');
  }

  Future<void> askPrices(Iterable<String> names, [num? hours]) async {
    await _needWallet();
    final money = currency;
    final fresh = hours ?? number('market_price_hours');
    final wanted = names.toSet().where((n) => book.get(n, money, fresh) == null).toList();
    done = 0;
    total = wanted.length;
    try {
      for (final name in wanted) {
        if (done > 0) await pause(number('market_price_pause'));
        book.put(name, money, await patient(() => client.price(name, money)));
        done++;
        say(marketT('mk_pricing', {'n': done, 'total': wanted.length}));
      }
    } finally {
      if (done > 0) book.save();
    }
  }

  bool loadPrices(Iterable<MarketItem> of) {
    final names = [for (final i in of) if (i.marketable) i.marketKey];
    return run('prices', () async {
      await askPrices(names);
      if (options['market_orders_with_prices'] == true) await _askOrders(names);
      return summary();
    });
  }

  MarketOrders? ordersOf(String hash, [num? hours]) =>
      book.orders(hash, currency, hours ?? number('market_price_hours'));

  /// The most somebody offers to pay right now, `null` = not asked for or nobody.
  int? highestOrder(String hash) => ordersOf(hash)?.highest;

  Future<void> _askOrders(Iterable<String> names, [num? hours]) async {
    await _needWallet();
    final money = currency;
    final wanted = names.toSet().where((n) => ordersOf(n, hours) == null).toList();
    done = 0;
    total = wanted.length;
    try {
      for (final name in wanted) {
        if (done > 0) await pause(number('market_price_pause'));
        book.putOrders(name, money, await patient(() => client.orders(name, money)));
        done++;
        say(marketT('mk_ordering', {'n': done, 'total': wanted.length}));
      }
    } finally {
      if (done > 0) book.save();
    }
  }

  bool loadOrders(Iterable<MarketItem> of) {
    final names = [for (final i in of) if (i.marketable) i.marketKey];
    return run('orders', () async {
      await _askOrders(names);
      return summary();
    });
  }

  bool loadGems(Iterable<MarketItem> of) {
    final kinds = {for (final i in of) if (i.gemType.$1 != 0) i.gemType: i};
    return run('gems', () async {
      await askPrices([kSackOfGems]);
      final wanted = kinds.keys.where((k) => !gems.containsKey(k)).toList();
      done = 0;
      for (final kind in wanted) {
        if (done > 0) await pause(1.5);
        gems[kind] = await patient(() => client.gemValue(kinds[kind]!));
        done++;
        say(marketT('mk_gemming', {'n': done, 'total': wanted.length}));
      }
      return summary();
    });
  }

  Future<void> _readBadges() async {
    badges = await patient(() => client.badges(() => pause(1.5)));
    keep(const ['badges']);
  }

  bool loadBadges() => run('badges', () async {
        say(marketT('mk_loading'));
        await _readBadges();
        final o = options;
        return o['market_trade_bot'] == true && o['market_trade_auto'] == true ? await _tradeText() : badgeSummary();
      });

  String badgeSummary() => marketT('mk_badge_summary', {
        'n': badges.length,
        'ready': badges.where((b) => b.ready).length,
        'almost': badges.where((b) => b.missing == 1).length,
      });

  // -- the exchange bot (v4.3.4): only looked at -----------------------------------------------
  /// Which missing cards the bot of SteamCardExchange has. One request for all games.
  bool loadTrade() => run('trade', () async {
        if (badges.isEmpty) {
          say(marketT('mk_loading'));
          await _readBadges();
        }
        return _tradeText(tell: true);
      });

  /// Fetches the list when the old one is too old; the badges stay useful when that fails.
  Future<String> _tradeText({bool tell = false}) async {
    if (!stock.fresh(number('market_trade_hours'))) {
      say(marketT('mk_trade_loading'));
      try {
        stock.put(await trader.stock());
      } on TradeError catch (e) {
        final text = marketT('mk_trade_failed', {'error': e.why});
        if (tell) throw TradeError(text);
        return '${badgeSummary()} $text';
      }
    }
    return tradeSummary();
  }

  /// The certain and the possible number of missing cards in stock; equal once the set was opened.
  (int, int) tradeRange(MarketBadge b) {
    final found = tradeAvailable(b, stock.games[b.appid]);
    final cards = found.$2 == 0 ? null : stock.cards(b.appid, number('market_trade_hours'));
    final set = sets[b.key];
    final exact = cards == null || set == null ? null : tradeExact(set, cards);
    return exact == null ? found : (exact, exact);
  }

  bool tradeComplete(MarketBadge b) {
    final (low, high) = tradeRange(b);
    return high > 0 && low == b.missing;
  }

  String tradeText(MarketBadge b) {
    if (stock.games.isEmpty || b.foil || b.ready || b.missing == 0) return '';
    final (low, high) = tradeRange(b);
    if (high == 0) return marketT('mk_trade_none');
    if (low == b.missing) return marketT('mk_trade_all', {'n': low});
    return marketT(low == high ? 'mk_trade_some' : 'mk_trade_range', {'low': low, 'n': high, 'total': b.missing});
  }

  /// Stock of one missing card, empty while the page of the game was not read.
  String botCardText(MarketBadge b, MarketSetCard card) {
    if (b.foil || card.owned > 0) return '';
    final found = BotCard.find(stock.cards(b.appid, number('market_trade_hours')) ?? const [], card.name);
    if (found == null) return '';
    return found.stock == 0
        ? marketT('mk_trade_none')
        : marketT('mk_trade_card', {'n': found.stock, 'credits': found.price ?? '?'});
  }

  /// The badge list with the chosen filter; without a list of the bot there is nothing to filter.
  List<MarketBadge> shownBadges() {
    final o = options;
    if (o['market_trade_bot'] != true || stock.games.isEmpty) return badges;
    return [for (final b in badges) if (tradeFits(b, stock.games[b.appid], o, tradeRange(b))) b];
  }

  String tradeSummary() {
    final at = DateTime.fromMillisecondsSinceEpoch((stock.time * 1000).round());
    String two(int n) => '$n'.padLeft(2, '0');
    return marketT('mk_trade_summary', {
      'some': badges.where((b) => tradeRange(b).$2 > 0).length,
      'complete': badges.where(tradeComplete).length,
      'time': '${two(at.hour)}:${two(at.minute)}',
    });
  }

  /// The bot's cards of one game, only after the list said that there are some.
  Future<void> _readBotPage(MarketBadge b) async {
    final o = options;
    if (o['market_trade_bot'] != true || o['market_trade_details'] != true || b.foil) return;
    if ((stock.games[b.appid]?.stocked ?? 0) == 0) return;
    if (stock.cards(b.appid, number('market_trade_hours')) != null) return;
    try {
      stock.putCards(b.appid, await trader.cards(b.appid));
    } on TradeError catch (e) {
      DebugLogger.instance.warn('market', 'exchange bot: $e'); // the prices are still worth showing
    }
  }

  String badgeState(MarketBadge b) =>
      b.ready ? marketT('mk_state_ready') : marketT('mk_state_missing', {'n': b.missing});

  /// Which cards are missing and what they cost now.
  bool loadSet(MarketBadge badge) => run('set', () async {
        say(marketT('mk_loading'));
        final cards = sets[badge.key] = await patient(() => client.cardSet(badge));
        await _readBotPage(badge);
        final missing = [for (final c in cards) if (c.owned == 0) c];
        List<String> names(MarketSetCard c) => MarketSetCard.hashNames(badge.appid, c.name, foil: badge.foil);
        await askPrices([for (final c in missing) names(c).first]);
        await askPrices([for (final c in missing) if (cardOffer(badge, c).$2 == null) names(c).last]);
        return setSummary(badge);
      });

  /// Market name and cheapest offer of one card of the set.
  (String, int?) cardOffer(MarketBadge badge, MarketSetCard card) {
    final names = MarketSetCard.hashNames(badge.appid, card.name, foil: badge.foil);
    for (final name in names) {
      final price = _known(name);
      if (price != null && price.known) return (name, price.lowest ?? price.median);
    }
    return (names.first, null);
  }

  String setSummary(MarketBadge badge) {
    final costs = [for (final c in sets[badge.key] ?? const <MarketSetCard>[]) if (c.owned == 0) cardOffer(badge, c).$2];
    return marketT('mk_set_summary', {
      'name': badge.name,
      'missing': costs.length,
      'cost': money(costs.fold<int>(0, (s, c) => s + (c ?? 0))),
      'unknown': costs.where((c) => c == null).length,
    });
  }

  bool loadListings() => run('listings', () async {
        say(marketT('mk_loading'));
        return _readListings();
      });

  Future<String> _readListings() async {
    listings = await patient(() => client.listings(() => pause(1.5)));
    keep(const ['listings']);
    return listingSummary();
  }

  String listingSummary() => marketT('mk_listing_summary', {
        'n': listings.length,
        'waiting': listings.where((x) => x.waiting).length,
        'value': money(listings.fold<int>(0, (s, x) => s + x.net)),
      });

  bool loadListingPrices() {
    final names = [for (final x in listings) if (x.hashName.isNotEmpty) x.hashName];
    return run('prices', () async {
      await askPrices(names);
      return listingSummary();
    });
  }

  /// The cheapest offer of everybody, to compare the own listing with.
  int? listingOffer(MarketListing x) => _known(x.hashName)?.lowest;

  String listingState(MarketListing x) => marketT(x.waiting
      ? 'mk_state_waiting'
      : x.held
          ? 'mk_state_hold'
          : 'mk_state_listed');

  // -- booster packs ---------------------------------------------------------------------------
  Future<void> _readBoosters() async {
    final (games, gems) = await patient(client.boosterGames);
    boosters = games;
    purse = gems;
    keep(const ['boosters']);
  }

  bool loadBoosters() => run('boosters', () async {
        say(marketT('mk_loading'));
        await _readBoosters();
        await askPrices([kSackOfGems]);
        return boosterSummary();
      });

  bool loadBoosterPrices(Iterable<MarketBooster> of) {
    final names = [kSackOfGems, for (final b in of) b.hashName];
    return run('prices', () async {
      await askPrices(names);
      return boosterSummary();
    });
  }

  String boosterSummary() => marketT('mk_booster_summary', {
        'n': boosters.length,
        'ready': boosters.where((b) => b.ready).length,
        'gems': purse.total,
        'tradable': purse.tradable,
      });

  /// What the pack brings by the chosen price rule, after the fees.
  int? boosterNet(MarketBooster b) {
    final price = _known(b.hashName)?.asking(options);
    return price == null || price == 0 ? null : wallet.sellerGets(price);
  }

  /// The pack against selling its gems as a sack; `null` while a price is missing.
  int? boosterProfit(MarketBooster b) {
    final net = boosterNet(b);
    final cost = gemMoney(b.gems);
    return net == null || cost == null ? null : net - cost;
  }

  String boosterState(MarketBooster b) {
    if (!b.ready) return marketT('mk_state_later', {'when': b.when.isEmpty ? '?' : b.when});
    final mine = options['market_booster_untradable'] == true ? purse.total : purse.tradable;
    return marketT(b.gems > mine ? 'mk_state_gems' : 'mk_state_possible');
  }

  // -- sending ---------------------------------------------------------------------------------
  Future<MarketPlan> plan(Iterable<MarketItem> of, {bool toOrders = false}) async {
    final (sold, value) = await log.today(client.steamId);
    final prices = <String, MarketPrice>{};
    for (final i in of) {
      final price = priceOf(i);
      if (price != null) prices[i.marketKey] = price;
    }
    final orders = <String, MarketOrders>{
      for (final i in of) i.marketKey: ?ordersOf(i.marketKey, _sellOrderHours),
    };
    final guard = protected;
    final plan = MarketPlan.make(of.where((i) => !guard.contains(i.marketKey)), prices, wallet, sellOptions,
        soldItems: sold, soldValue: value, orders: toOrders ? orders : null);
    plan.skipped.addAll([for (final i in of) if (guard.contains(i.marketKey)) (i, 'protected')]);
    return plan;
  }

  /// Fresh prices for the chosen items, then [takePlan] gives the plan to show.
  bool prepare(Iterable<MarketItem> of) {
    final chosen = of.toList();
    return run('prepare', () async {
      final now = await _freshItems(chosen);
      await askPrices([for (final i in now) if (i.marketable) i.marketKey], freshHours);
      _ready = await plan(now);
      return summary();
    });
  }

  /// The same for a sale to the buy orders, which are asked for right now.
  bool prepareOrders(Iterable<MarketItem> of) {
    final chosen = of.toList();
    return run('prepare', () async {
      final now = await _freshItems(chosen);
      await _askOrders([for (final i in now) if (i.marketable) i.marketKey], _sellOrderHours);
      _ready = await plan(now, toOrders: true);
      return summary();
    });
  }

  /// New prices for own listings by the price rule.
  bool prepareReprice(Iterable<MarketListing> of) {
    var chosen = of.toList();
    return run('prepare', () async {
      if (old.containsKey('listings')) {
        // prices may have changed since then
        final wanted = {for (final x in chosen) x.id};
        await _readListings();
        chosen = [for (final x in listings) if (wanted.contains(x.id)) x];
      }
      await askPrices([for (final x in chosen) if (x.active && x.hashName.isNotEmpty) x.hashName], _sellPriceHours);
      final prices = <String, MarketPrice>{
        for (final x in chosen) x.hashName: ?book.get(x.hashName, currency, _sellPriceHours),
      };
      _ready = MarketPricePlan.make(chosen, listings, prices, wallet, options);
      return listingSummary();
    });
  }

  /// The [MarketPlan] or [MarketPricePlan] that waits for its preview.
  Object? takePlan() {
    final plan = _ready;
    _ready = null;
    return plan;
  }

  List<MarketItem> suggested() => MarketPlan.suggested(items, options);

  /// What the question before a sale says, and the exact list below it.
  (String, String) preview(MarketPlan plan) {
    final head = plan.lines.isEmpty
        ? marketT('mk_plan_empty')
        : [
            marketT('mk_plan_text', {'pieces': plan.pieces, 'gross': money(plan.gross), 'net': money(plan.net)}),
            if (plan.toOrders) marketT('mk_order_note'),
          ].join(' ');
    final rows = [
      for (final x in plan.lines)
        '${x.assets.length} × ${x.item.name} (${x.item.game}): ${money(x.price)} → ${money(x.net)}',
      if (plan.skipped.isNotEmpty) ...[
        '',
        marketT('mk_skipped', {'n': plan.skipped.length}),
        for (final (item, why) in plan.skipped) '– ${item.name} (${item.game}): ${marketT('mk_skip_$why')}',
      ],
    ];
    return (head, rows.join('\n').trim());
  }

  (String, String) previewPrices(MarketPricePlan plan) {
    final head = plan.lines.isEmpty
        ? marketT('mk_price_empty')
        : marketT('mk_price_text', {
            'n': plan.lines.length,
            'old': money(plan.lines.fold<int>(0, (s, x) => s + x.listing.net)),
            'new': money(plan.lines.fold<int>(0, (s, x) => s + x.net)),
          });
    final rows = [
      for (final x in plan.lines)
        '${x.listing.name} (${x.listing.game}): ${money(x.listing.price)} → ${money(x.price)}',
      if (plan.skipped.isNotEmpty) ...[
        '',
        marketT('mk_skipped', {'n': plan.skipped.length}),
        for (final (x, why) in plan.skipped) '– ${x.name} (${x.game}): ${marketT('mk_skip_$why')}',
      ],
    ];
    return (head, rows.join('\n').trim());
  }

  void _permit(String key, bool confirmed) {
    if (!confirmed || key.isNotEmpty && options[key] != true) {
      throw MarketNotAllowed(key.isEmpty ? 'confirmation' : key);
    }
    if (!allowed()) throw const MarketNotAllowed('busy');
  }

  /// Sends one after the other: how many went through, Steam's refusal, and a text when it had to break off.
  /// A lost answer ends it, because nobody knows whether Steam did it. Nothing is ever sent twice.
  Future<(int, String, String)> _oneByOne<T>(List<T> queue, Future<void> Function(T) send,
      String Function(T) name, String words, num between) async {
    var good = 0;
    var refused = '';
    total = queue.length;
    done = 0;
    for (final (number, job) in queue.indexed) {
      try {
        if (number > 0) await pause(between);
        await send(job);
      } on _Stopped {
        break;
      } on MarketError catch (e) {
        DebugLogger.instance.warn('market', '$words ${name(job)}: $e');
        if (e.code != 'refused' && e.code != 'cooldown') {
          // lost answer, login or limit
          return (
            good,
            refused,
            marketT('mk_sell_broke', {'n': good, 'total': queue.length, 'name': name(job), 'error': errorText(e)})
          );
        }
        refused = errorText(e);
        if (number - good >= 2) break; // three refusals: something is wrong in general
        continue;
      }
      good++;
      done = number + 1;
      say(marketT(words, {'n': good, 'total': queue.length, 'name': name(job)}));
    }
    return (good, refused, '');
  }

  void _permitMarket(int planCurrency, bool confirmed) {
    _permit('market_sell_enabled', confirmed);
    if (!wallet.known || planCurrency != wallet.currency) throw const MarketNotAllowed('wallet');
  }

  /// Lists exactly what [plan] says, piece by piece.
  bool sell(MarketPlan plan, {bool confirmed = false}) {
    _permitMarket(plan.currency, confirmed);
    final queue = [for (final line in plan.lines) for (final asset in line.assets) (line, asset)];
    return run('sell', () async {
      var confirm = 0;
      final (listed, refused, lost) = await _oneByOne(queue, (job) async {
        final (line, asset) = job;
        if (await patient(() => client.sell(asset, line.net, app: line.item.app, context: line.item.context))) confirm++;
        await log.add(client.steamId, line, plan.currency);
        DebugLogger.instance.info('market', 'listed ${line.item.hashName} for ${line.price} (net ${line.net})');
        _gone(line.item, asset);
      }, (job) => job.$1.item.name, 'mk_selling', number('market_sell_pause'));
      if (lost.isNotEmpty) return lost;
      return [
        marketT('mk_sold', {'n': listed, 'total': queue.length}),
        if (confirm > 0) marketT('mk_confirm_app', {'n': confirm}),
        if (refused.isNotEmpty) refused,
      ].join(' ');
    });
  }

  /// Gives own listings exactly the prices of [plan]. They stay on the market.
  bool reprice(MarketPricePlan plan, {bool confirmed = false}) {
    _permitMarket(plan.currency, confirmed);
    final queue = plan.lines.toList();
    return run('reprice', () async {
      var confirm = 0;
      final (good, refused, lost) = await _oneByOne(queue, (line) async {
        if (await patient(() => client.reprice(line.listing, line.net))) confirm++;
        DebugLogger.instance
            .info('market', 'new price ${line.listing.hashName}: ${line.listing.price} -> ${line.price}');
        listings = [for (final x in listings) x.id == line.listing.id ? x.withPrice(line.price, line.net) : x];
      }, (x) => x.listing.name, 'mk_repricing', number('market_sell_pause'));
      if (lost.isNotEmpty) return lost;
      return [
        marketT('mk_repriced', {'n': good, 'total': queue.length}),
        if (confirm > 0) marketT('mk_confirm_app', {'n': confirm}),
        if (refused.isNotEmpty) refused,
      ].join(' ');
    });
  }

  /// Takes one piece out of the shown inventory.
  void _gone(MarketItem item, String asset) {
    final i = items.indexWhere((o) => o.key == item.key && o.assets.contains(asset));
    if (i < 0) return;
    final rest = items[i].assets.where((a) => a != asset).toList();
    items = [
      ...items.take(i),
      if (rest.isNotEmpty) items[i].withPieces(rest, items[i].count - 1),
      ...items.skip(i + 1),
    ];
  }

  bool cancel(Iterable<MarketListing> of, {bool confirmed = false}) {
    _permit('', confirmed);
    final queue = of.toList();
    return run('cancel', () async {
      for (final (number, x) in queue.indexed) {
        if (number > 0) await pause(1.5);
        await patient(() => client.cancel(x.id));
        say(marketT('mk_cancelling', {'n': number + 1, 'total': queue.length}));
      }
      return _readListings();
    });
  }

  /// Item, pieces and gems per piece – with the same protection as a sale.
  GemPlan gemPlan(Iterable<MarketItem> of) {
    final o = sellOptions;
    final guard = protected;
    final never = marketAppIds(o['market_exclude']);
    final GemPlan out = [];
    for (final item in of) {
      final value = gemsOf(item) ?? 0;
      final spare = item.assets.length - (o['market_keep_copies']! as int);
      if (value > 0 &&
          spare > 0 &&
          !item.stacked &&
          !never.contains(item.gameAppid) &&
          !guard.contains(item.marketKey) &&
          !(item.isFoil && o['market_keep_foil'] == true)) {
        out.add((item, item.assets.sublist(0, spare), value));
      }
    }
    return out;
  }

  bool toGems(GemPlan plan, {bool confirmed = false}) {
    _permit('market_destroy_enabled', confirmed);
    final queue = [for (final (item, assets, value) in plan) for (final a in assets) (item, a, value)];
    return run('grind', () async {
      var got = 0;
      for (final (item, asset, value) in queue) {
        if (done > 0) await pause(2);
        got += await patient(() => client.toGems(item, asset, value));
        _gone(item, asset);
        done++;
        say(marketT('mk_grinding', {'n': done, 'total': queue.length}));
      }
      return marketT('mk_ground', {'n': done, 'gems': got});
    });
  }

  bool craft(MarketBadge badge, {bool confirmed = false}) {
    _permit('market_destroy_enabled', confirmed);
    return run('craft', () async {
      await patient(() => client.craft(badge));
      sets.remove(badge.key);
      await _readBadges();
      return marketT('mk_crafted', {'name': badge.name});
    });
  }

  /// The chosen booster packs without the copies that stay closed.
  UnpackPlan unpackPlan(Iterable<MarketItem> of) {
    final keep = options['market_booster_keep']! as int;
    final guard = protected;
    return [
      for (final i in of)
        if (i.kind == 'booster' && !i.stacked && !guard.contains(i.marketKey) && i.assets.length > keep)
          (i, i.assets.sublist(0, i.assets.length - keep))
    ];
  }

  bool unpack(UnpackPlan plan, {bool confirmed = false}) {
    _permit('market_destroy_enabled', confirmed);
    final queue = [for (final (item, assets) in plan) for (final a in assets) (item, a)];
    return run('unpack', () async {
      final cards = <String>[];
      final (good, refused, lost) = await _oneByOne(queue, (job) async {
        final (item, asset) = job;
        cards.addAll(await patient(() => client.openBooster(item, asset)));
        _gone(item, asset);
      }, (job) => job.$1.name, 'mk_unpacking', 2);
      if (good > 0) {
        try {
          // the new cards belong into the list; the items of games stay in it
          final found = await client.inventory(() => pause(2));
          items = [...found, for (final i in items) if (i.app != kSteamApp) i]..sort(MarketItem.byGameAndName);
        } on MarketError {
          // the list stays as it is
        } on _Stopped {
          // same
        }
      }
      return [
        marketT('mk_unpacked', {'n': good, 'total': queue.length, 'cards': cards.isEmpty ? '–' : cards.join(', ')}),
        if (lost.isNotEmpty || refused.isNotEmpty) lost.isEmpty ? refused : lost,
      ].join(' ');
    });
  }

  /// The packs that would be made, the question and the list below it.
  (List<MarketBooster>, String, String) boosterPreview(Iterable<MarketBooster> chosen) {
    final (take, skipped) = MarketBooster.plan(chosen, purse, options);
    final head = take.isEmpty
        ? marketT('mk_plan_empty')
        : marketT('mk_ask_create', {'n': take.length, 'gems': take.fold<int>(0, (s, b) => s + b.gems)});
    final rows = [
      for (final b in take) '${b.name}: ${b.gems} · ${marketT('mk_col_profit')}: ${money(boosterProfit(b))}',
      if (skipped.isNotEmpty) ...[
        '',
        marketT('mk_skipped', {'n': skipped.length}),
        for (final (b, why) in skipped) '– ${b.name}: ${marketT('mk_skip_$why')}',
      ],
    ];
    return (take, head, rows.join('\n').trim());
  }

  /// Spends gems on exactly these packs, if Steam still asks the same price for them.
  bool createBoosters(Iterable<MarketBooster> chosen, {bool confirmed = false}) {
    _permit('market_destroy_enabled', confirmed);
    final wanted = {for (final b in chosen) (b.appid, b.series): b.gems};
    return run('create', () async {
      say(marketT('mk_loading'));
      await _readBoosters();
      final (queue, _) =
          MarketBooster.plan(boosters.where((b) => wanted[(b.appid, b.series)] == b.gems), purse, options);
      final (good, refused, lost) = await _oneByOne(queue, (b) async {
        purse = await patient(() => client.createBooster(b, purse));
        DebugLogger.instance.info('market', 'booster made: ${b.appid} for ${b.gems} gems');
        boosters = [for (final x in boosters) x.appid == b.appid ? x.made() : x];
      }, (b) => b.name, 'mk_creating', 2);
      return [
        marketT('mk_created', {'n': good, 'total': wanted.length, 'gems': purse.total}),
        if (lost.isNotEmpty || refused.isNotEmpty) lost.isEmpty ? refused : lost,
      ].join(' ');
    });
  }
}
