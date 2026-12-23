import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'market.dart';
import 'market_desk.dart';

/// The Inventory tab (v4.3.6): every Steam inventory in one place, and a sale of everything shown.
///
/// Twin of the Python app's `inventory.py`; both are checked with `tests/fixtures/shared/inventory.json`.
/// It adds to the market the inventories of games such as CS2 or Dota 2, filters, totals, own rules for
/// clearing out and a protection for single items that holds for every way of selling or destroying them.
const List<String> kInventoryStates = ['all', 'sellable', 'locked', 'protected'];
const List<String> kInventoryDouble = ['market', 'protect', 'sell'];
const List<String> kInventoryColumns = ['name', 'game', 'kind', 'count', 'price', 'order', 'net', 'total', 'gems', 'state'];

/// config.json, same keys and defaults as Python.
const Map<String, Object> kInventoryDefaults = {
  'inventory_filter': <String, Object>{}, // see [InventoryFilter]
  'inventory_protect': <String>[], // items (marketKey) that are never sold or destroyed
  'inventory_kinds': 'card,foil,booster,background,emoticon,other', // what "sell everything" takes
  // clearing out has its own rules, so that the careful ones of the market window can stay as they are
  'inventory_keep_copies': 0,
  'inventory_keep_foil': false,
  'inventory_min_price': 0.03,
  'inventory_review_above': 2.0, // dearer items are only listed one at a time, 0 = no limit
  'inventory_daily_items': 0, // 0 = no limit
  'inventory_daily_value': 0.0,
  'inventory_fresh_hours': 6, // before a sale older prices are asked for again
  'inventory_autoload': true,
  'inventory_autoprice': false,
  'inventory_skip_games': '', // AppIDs whose inventory is not loaded
  'inventory_load_pause': 3.0, // seconds between two inventories
  'inventory_double': 'market', // double-click: market | protect | sell
  'inventory_columns': ['name', 'game', 'kind', 'count', 'net', 'total', 'state'],
};

/// Which rule of the market takes its value from here.
const Map<String, String> kInventoryRules = {
  'market_keep_copies': 'inventory_keep_copies',
  'market_keep_foil': 'inventory_keep_foil',
  'market_min_price': 'inventory_min_price',
  'market_review_above': 'inventory_review_above',
  'market_daily_items': 'inventory_daily_items',
  'market_daily_value': 'inventory_daily_value',
};

/// Options of the panel: key and kind of control. `market_…` are shared with the market window.
const List<(String, String)> kInventorySellOptions = [
  ('market_sell_enabled', 'check'),
  ('market_strategy', 'choice'),
  ('inventory_min_price', 'money'),
  ('inventory_review_above', 'money'),
  ('inventory_keep_copies', 'int'),
  ('inventory_keep_foil', 'check'),
  ('inventory_kinds', 'kinds'),
];
const List<(String, String)> kInventoryMoreOptions = [
  ('market_undercut', 'int'),
  ('market_adjust_percent', 'int'),
  ('inventory_daily_items', 'int'),
  ('inventory_daily_value', 'money'),
  ('market_exclude', 'text'),
  ('inventory_fresh_hours', 'int'),
  ('market_price_pause', 'seconds'),
  ('market_sell_pause', 'seconds'),
  ('market_backoff_minutes', 'int'),
  ('market_destroy_enabled', 'check'),
  ('inventory_autoload', 'check'),
  ('inventory_autoprice', 'check'),
  ('inventory_double', 'choice'),
  ('inventory_skip_games', 'text'),
  ('inventory_load_pause', 'seconds'),
  ('inventory_columns', 'columns'),
];

(num, num)? _range(String key) {
  for (final MapEntry(key: rule, value: own) in kInventoryRules.entries) {
    if (own == key) return kMarketRanges[rule];
  }
  return switch (key) { 'inventory_fresh_hours' => (1, 72), 'inventory_load_pause' => (1.0, 60.0), _ => null };
}

/// Every `inventory_*` option of [raw], cleaned up.
Map<String, Object> inventoryOptions(Map<dynamic, dynamic> raw) {
  final out = <String, Object>{};
  kInventoryDefaults.forEach((key, standard) {
    final value = raw[key] ?? standard;
    final range = _range(key);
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
  final wanted = {for (final m in RegExp('[a-z]+').allMatches('${out['inventory_kinds']}')) m[0]!};
  out['inventory_kinds'] = kMarketKinds.where(wanted.contains).join(',');
  out['inventory_skip_games'] = (marketAppIds(out['inventory_skip_games']).toList()..sort()).join(', ');
  if (!kInventoryDouble.contains(out['inventory_double'])) out['inventory_double'] = 'market';
  final guard = out['inventory_protect'];
  out['inventory_protect'] = {
    if (guard is Iterable) for (final k in guard) if (k is String && k.isNotEmpty) k,
  }.toList()
    ..sort();
  final columns = out['inventory_columns'] is Iterable ? out['inventory_columns']! as Iterable : null;
  final shown = columns ?? kInventoryDefaults['inventory_columns']! as List;
  out['inventory_columns'] = [for (final c in kInventoryColumns) if (c == 'name' || shown.contains(c)) c];
  out['inventory_filter'] = InventoryFilter.from(out['inventory_filter']).toMap();
  return out;
}

/// The text key of an option; rules that also exist in the market window share its words.
String inventoryOptionKey(String key) {
  final shared = kInventoryRules.entries.where((e) => e.value == key).firstOrNull?.key ?? key;
  return shared.startsWith('market_') ? 'mk_opt_${shared.substring(7)}' : 'inv_opt_${key.substring(10)}';
}

/// [value] as config.json may keep it.
Object cleanInventoryOption(String key, Object value) =>
    (kInventoryDefaults.containsKey(key) ? inventoryOptions : marketOptions)({key: value})[key]!;

// -- filter --------------------------------------------------------------------------------------
class InventoryFilter {
  const InventoryFilter(
      {this.game = '', this.kind = '', this.state = 'all', this.low = 0, this.high = 0, this.twice = false});

  final String game; // name as shown, '' = all: Steam's own items name a game, too
  final String kind; // one of kMarketKinds
  final String state;
  final double low; // what one piece brings after the fees, 0 = no limit
  final double high;
  final bool twice; // only things that are there more than once

  static InventoryFilter from(Object? data) {
    final d = data is Map ? data : const {};
    final kind = '${d['kind'] ?? ''}';
    final state = '${d['state'] ?? ''}';
    return InventoryFilter(
        game: '${d['game'] ?? ''}',
        kind: kMarketKinds.contains(kind) ? kind : '',
        state: kInventoryStates.contains(state) ? state : 'all',
        low: math.max(0, marketDouble(d['low'], 0)),
        high: math.max(0, marketDouble(d['high'], 0)),
        twice: d['twice'] == true);
  }

  /// Only what differs from "show everything".
  Map<String, Object> toMap() => {
        if (game.isNotEmpty) 'game': game,
        if (kind.isNotEmpty) 'kind': kind,
        if (state != 'all') 'state': state,
        if (low > 0) 'low': low,
        if (high > 0) 'high': high,
        if (twice) 'twice': true,
      };

  bool matches(MarketItem item, int? net, bool protected) {
    if (game.isNotEmpty && item.game != game || kind.isNotEmpty && item.kind != kind) return false;
    if (twice && item.count < 2) return false;
    if (state != 'all' && state != inventoryState(item, protected)) return false;
    // without a price nobody knows whether it fits, so a price limit leaves it out
    if (low > 0 && (net == null || net < (low * 100).round())) return false;
    return !(high > 0 && (net == null || net > (high * 100).round()));
  }
}

String inventoryState(MarketItem item, bool protected) =>
    protected ? 'protected' : (item.marketable ? 'sellable' : 'locked');

/// What "sell everything shown" takes; the plan then applies prices and limits.
/// [o] holds the market rules and `inventory_kinds`.
List<MarketItem> inventoryForSale(Iterable<MarketItem> items, Map<String, Object> o, Set<String> protect) {
  final kinds = '${o['inventory_kinds']}'.split(',').toSet();
  final never = marketAppIds(o['market_exclude']);
  return [
    for (final i in items)
      if (i.marketable &&
          !i.stacked &&
          kinds.contains(i.kind) &&
          !never.contains(i.gameAppid) &&
          !protect.contains(i.marketKey) &&
          !(i.isFoil && o['market_keep_foil'] == true))
        i
  ];
}

/// The new protection list: all of [items] protected, or none if they already are.
List<String> toggledProtection(Iterable<String> protect, Iterable<MarketItem> items) {
  final old = protect.toSet();
  final keys = {for (final i in items) i.marketKey};
  return (old.containsAll(keys) ? old.difference(keys) : old.union(keys)).toList()..sort();
}

// -- totals --------------------------------------------------------------------------------------
class InventoryTotals {
  const InventoryTotals(this.name, this.lines, this.pieces, this.sellable, this.value, this.unpriced);

  final String name;
  final int lines; // different items
  final int pieces;
  final int sellable; // pieces the market takes now
  final int value; // after the fees, as far as prices are known
  final int unpriced; // sellable lines without a price

  static InventoryTotals of(Iterable<MarketItem> items, int? Function(MarketItem) netOf, [String name = '']) {
    var lines = 0, pieces = 0, sellable = 0, value = 0, unpriced = 0;
    for (final i in items) {
      lines++;
      pieces += i.count;
      if (!i.marketable) continue;
      final net = netOf(i);
      sellable += i.count;
      value += (net ?? 0) * i.count;
      if (net == null) unpriced++;
    }
    return InventoryTotals(name, lines, pieces, sellable, value, unpriced);
  }

  /// One line per game, the most valuable first.
  static List<InventoryTotals> byGame(Iterable<MarketItem> items, int? Function(MarketItem) netOf) {
    final games = <String, List<MarketItem>>{};
    for (final i in items) {
      (games[i.game] ??= []).add(i);
    }
    return [for (final e in games.entries) of(e.value, netOf, e.key)]..sort((a, b) {
        if (a.value != b.value) return b.value - a.value;
        if (a.pieces != b.pieces) return b.pieces - a.pieces;
        return a.name.toLowerCase().compareTo(b.name.toLowerCase());
      });
  }
}

/// How long [steps] requests with a pause between them take, in full minutes.
int inventoryMinutes(int steps, num pause) => (math.max(0, steps - 1) * pause / 60).ceil();

// -- which inventories there are -----------------------------------------------------------------
class InventorySource {
  const InventorySource(this.app, this.context, this.name, [this.count = 0]);

  final int app;
  final int context;
  final String name;
  final int count;

  static const steam = InventorySource(kSteamApp, kSteamContext, 'Steam');

  /// The inventories Steam's inventory page names, Steam's own first. Always has at least that one.
  static List<InventorySource> parse(String page) {
    final out = <InventorySource>[];
    final start = RegExp(r'g_rgAppContextData\s*=\s*(?=\{)').firstMatch(page)?.end;
    final data = start == null ? null : _firstObject(page, start);
    data?.forEach((app, about) {
      final contexts = about is Map ? about['rgContexts'] : null;
      if (contexts is! Map) return;
      contexts.forEach((number, context) {
        final appId = int.tryParse('$app');
        final contextId = int.tryParse('$number');
        if (appId == null || contextId == null || context is! Map) return;
        final count = marketInt(context['asset_count'], 0);
        // Steam also keeps gifts and coupons; they have no market
        if (count <= 0 || appId == kSteamApp && contextId != kSteamContext) return;
        final name = '${(about as Map)['name'] ?? ''}';
        out.add(InventorySource(appId, contextId, name.isEmpty ? 'App $appId' : name, count));
      });
    });
    if (!out.any((s) => s.app == kSteamApp)) out.add(steam);
    return out
      ..sort((a, b) {
        final own = (a.app == kSteamApp ? 0 : 1) - (b.app == kSteamApp ? 0 : 1);
        if (own != 0) return own;
        final name = a.name.toLowerCase().compareTo(b.name.toLowerCase());
        return name != 0 ? name : a.context - b.context;
      });
  }

  /// The JSON object that begins at [start], whatever follows it.
  static Map<dynamic, dynamic>? _firstObject(String text, int start) {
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
      } else if (c == '{') {
        depth++;
      } else if (c == '}' && --depth == 0) {
        try {
          return jsonDecode(text.substring(start, i + 1)) as Map;
        } on FormatException {
          return null;
        }
      }
    }
    return null;
  }
}

class InventoryClient extends MarketClient {
  InventoryClient(super.sessionId, super.loginSecure, super.steamId, {super.send});

  Future<List<InventorySource>> sources() async =>
      InventorySource.parse(await pageText('/profiles/$steamId/inventory/', {'l': 'english'}));
}

// -- the desk ------------------------------------------------------------------------------------
/// The market desk with every inventory and the rules of this tab.
class InventoryDesk extends MarketDesk {
  InventoryDesk(super.source, InventoryClient super.client,
      {required super.pricesPath, required super.logPath, super.allowed, super.sleep, super.rules}) {
    loaded = young('items'); // the list of the last time (v4.5.7)
  }

  @override
  String get itemsOnShelf => 'items';

  List<InventorySource> sources = [];
  List<String> failed = []; // games whose inventory Steam did not hand out
  List<Map<dynamic, dynamic>> sales = []; // what was listed with this account, newest first
  bool loaded = false;
  bool careful = false; // the market window is open on this desk: its rules count

  Map<String, Object> get own => inventoryOptions(source());

  @override
  Map<String, Object> get sellOptions {
    if (careful) return options;
    final mine = own;
    return {
      ...options,
      for (final e in kInventoryRules.entries) e.key: mine[e.value]!,
      'inventory_kinds': mine['inventory_kinds']!,
    };
  }

  @override
  num get freshHours => careful ? super.freshHours : own['inventory_fresh_hours']! as int;

  String state(MarketItem item) => inventoryState(item, protected.contains(item.marketKey));

  List<MarketItem> shown(InventoryFilter wanted) {
    final guard = protected;
    return [
      for (final i in items)
        if (wanted.matches(i, i.marketable ? netOf(i) : null, guard.contains(i.marketKey))) i
    ];
  }

  List<MarketItem> forSale(Iterable<MarketItem> of) => inventoryForSale(of, sellOptions, protected);

  @override
  bool load() => run('load', () async {
        say(marketT('mk_loading'));
        await readItems();
        if (own['inventory_autoprice'] == true) {
          await askPrices([for (final i in items) if (i.marketable) i.marketKey]);
        }
        return summary();
      });

  @override
  Future<void> readItems() async {
    final mine = own;
    Future<void> rest() => pause(mine['inventory_load_pause']! as num);
    wallet = await patient(client.wallet);
    final skip = marketAppIds(mine['inventory_skip_games']);
    final all = await patient((client as InventoryClient).sources);
    final wanted = [for (final s in all) if (!skip.contains(s.app)) s];
    final closed = <String>[];
    final found = <MarketItem>[];
    total = wanted.length;
    for (final (number, s) in wanted.indexed) {
      if (number > 0) await rest();
      say(marketT('inv_loading_game', {'name': s.name, 'n': number + 1, 'total': wanted.length}));
      try {
        found.addAll(await patient(() => client.inventory(rest, app: s.app, context: s.context, owner: s.name)));
      } on MarketError catch (e) {
        // one closed inventory must not hide the others; without a login or a line nothing works
        if (const {'login', 'limit', 'offline'}.contains(e.code) || wanted.length == 1) rethrow;
        closed.add(s.name);
      }
      done = number + 1;
    }
    // only now: a stopped or broken run leaves the old list as it was
    sources = wanted;
    failed = closed;
    items = found..sort(MarketItem.byGameAndName);
    loaded = true;
    keep(const ['items']);
  }

  @override
  String summary() =>
      failed.isEmpty ? super.summary() : '${super.summary()} ${marketT('inv_failed', {'names': failed.join(', ')})}';

  /// How long the running work still takes, '' when nobody knows.
  String progress() {
    final key = const {
      'prices': 'market_price_pause',
      'orders': 'market_price_pause',
      'prepare': 'market_price_pause',
      'sell': 'market_sell_pause',
      'reprice': 'market_sell_pause',
    }[busy];
    final left = key == null || total <= done ? 0 : inventoryMinutes(total - done + 1, number(key));
    return left > 0 ? marketT('inv_left', {'minutes': left}) : '';
  }

  @override
  (String, String) preview(MarketPlan plan) {
    final (head, rows) = super.preview(plan);
    if (plan.lines.isEmpty || careful) return (head, rows);
    final needed = math.max(1, inventoryMinutes(plan.pieces, number('market_sell_pause')));
    return ('$head\n\n${marketT('inv_plan_phone', {'minutes': needed})}', rows);
  }

  Future<void> readSales() async {
    sales = [for (final e in await log.entries()) if ('${e['account']}' == '${client.steamId}') e].reversed.toList();
  }

  /// Only the sales in today's currency can be added up.
  String salesText() => marketT('inv_sold_summary', {
        'n': sales.length,
        'value': money(sales
            .where((e) => marketInt(e['currency'], 0) == currency)
            .fold<int>(0, (s, e) => s + marketInt(e['net'], 0))),
      });
}

// -- file ----------------------------------------------------------------------------------------
String inventoryCsv(Iterable<List<String>> rows, List<String> heads) {
  String cell(String c) => c.contains(RegExp('[;"\r\n]')) ? '"${c.replaceAll('"', '""')}"' : c;
  // a leading = + - @ would be a formula for Excel, and item names come from strangers
  String safe(String c) => c.startsWith(RegExp('[=+\\-@\t\r]')) ? "'$c" : c;
  return [
    heads.map(cell).join(';'),
    for (final r in rows) r.map((c) => cell(safe(c))).join(';'),
  ].map((line) => '$line\r\n').join();
}

Future<void> exportInventoryCsv(String path, List<List<String>> rows, List<String> heads) =>
    File(path).writeAsBytes([0xEF, 0xBB, 0xBF, ...utf8.encode(inventoryCsv(rows, heads))]);

String inventoryWhen(Map<dynamic, dynamic> entry) {
  final t = DateTime.fromMillisecondsSinceEpoch(marketInt(entry['time'], 0) * 1000);
  String two(int n) => '$n'.padLeft(2, '0');
  return '${t.year}-${two(t.month)}-${two(t.day)} ${two(t.hour)}:${two(t.minute)}';
}
