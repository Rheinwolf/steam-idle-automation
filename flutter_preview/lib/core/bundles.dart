import 'dart:convert';
import 'dart:io';

import 'cache_store.dart';
import 'event_helper.dart' show EvHttp;

/// v4.5.4: Every bundle and package of the Steam store with its price per game – same rules, same cache
/// (`store_bundles` in `steam_cache.db`) and same options as `bundles.py` in the Python app.
const String kBdCacheFile = 'store_bundles.json';
const String kBundle = 'bundle', kSub = 'sub';
const int kBdBatch = 200; // numbers per question, more is refused
const int kBdPage = 100; // packages per page of the store list
const int kBdEmptyStop = 25; // this many empty questions in a row: past the newest bundle
const int kBdLastId = 1000000;
const int kBdSaveEvery = 60;
const int kBdMaxFailures = 6;
const List<String> kBdOwned = ['any', 'new', 'none'];
const List<String> kBdKinds = ['any', kBundle, kSub];
const List<String> kBdSorts = [
  'per_new', 'per_game', 'price', 'games', 'new', 'discount', 'reviews', 'votes', 'ends', 'name', //
];
const List<String> kBdColumns = [
  'name', 'games', 'new', 'price', 'per_new', 'discount', 'reviews', 'votes', 'per_game', 'kind', 'ends', //
];
const Set<String> kBdHighFirst = {'games', 'new', 'discount', 'reviews', 'votes'};
const List<String> kBdDouble = ['store', 'content', 'mark', 'steamdb'];
const List<String> kCartOpen = ['browser', 'steam', 'none'];

/// default, lowest, highest
const Map<String, (int, int, int)> kPackLimits = {
  'bundles_cache_hours': (24, 1, 720),
  'bundles_full_days': (14, 1, 365),
  'bundles_pause_ms': (500, 250, 10000),
  'bundles_limit': (5000, 0, 1000000),
  'cart_max_items': (50, 1, 200),
  'cart_batch': (10, 1, 50),
  'cart_pause_ms': (1000, 250, 10000),
};

/// The `bundles_*` and `cart_*` options; whatever makes no sense becomes the recommended value.
Map<String, Object?> packOptions(Map raw) {
  final out = <String, Object?>{};
  kPackLimits.forEach((key, limit) {
    final v = raw[key];
    final n = v is num ? v : num.tryParse('${v ?? ''}');
    out[key] = n == null || !n.isFinite ? limit.$1 : n.toInt().clamp(limit.$2, limit.$3);
  });
  for (final key in const ['bundles_auto', 'cart_confirm', 'cart_unmark']) {
    out[key] = raw[key] is bool ? raw[key] : true;
  }
  out['bundles_double'] = kBdDouble.contains(raw['bundles_double']) ? raw['bundles_double'] : kBdDouble.first;
  out['cart_open'] = kCartOpen.contains(raw['cart_open']) ? raw['cart_open'] : kCartOpen.first;
  final warn = raw['cart_warn_total'];
  final w = warn is num ? warn.toDouble() : double.tryParse('${warn ?? ''}');
  out['cart_warn_total'] = w == null || !w.isFinite ? 50.0 : w.clamp(0.0, 10000.0);
  out['bundles_query'] = BdQuery.fromJson(raw['bundles_query']).toJson();
  return out;
}

int bdInt(Object? v, [int fallback = 0]) => v is num
    ? (v.isFinite ? v.toInt() : fallback)
    : v is bool
        ? (v ? 1 : 0)
        : int.tryParse('${v ?? ''}'.trim()) ?? fallback;

class BdError implements Exception {
  const BdError(this.text);
  final String text;
  @override
  String toString() => text;
}

/// A bundle or package. Prices in cents.
class BdPack {
  BdPack(this.kind, this.id, this.name, this.price, this.orig, this.discount, this.games, this.appids, this.whole, this.ends,
      this.rvPct, this.rvCount, this.adult)
      : low = name.toLowerCase();

  final String kind, name, low;
  final int id, price, orig, discount, games, ends, rvPct, rvCount;
  final List<int> appids;
  final bool whole; // only sold as a set: owned games do not make it cheaper
  final bool adult;

  String get key => '$kind:$id';
  String get url => 'https://store.steampowered.com/$kind/$id/';
  double get perGame => price / games;

  List<Object> toRow() =>
      [name, price, orig, discount, games, appids, whole ? 1 : 0, ends, rvPct, rvCount, adult ? 1 : 0];

  static BdPack? fromRow(String key, Object? row) {
    try {
      final [kind, number] = key.split(':');
      final r = row as List;
      if ((kind != kBundle && kind != kSub) || r.length != 11 || (r[4] as num) < 1) return null;
      int at(int i) => (r[i] as num).toInt();
      return BdPack(kind, int.parse(number), r[0] as String, at(1), at(2), at(3), at(4),
          [for (final a in r[5] as List) (a as num).toInt()], at(6) != 0, at(7), at(8), at(9), at(10) != 0);
    } catch (_) {
      return null;
    }
  }

  /// One store item; null for everything that cannot be bought or holds no game.
  static BdPack? parse(Object? item) {
    if (item is! Map || bdInt(item['success']) != 1 || item['visible'] == false) return null;
    final option = item['best_purchase_option'];
    final kind = const {1: kSub, 2: kBundle}[bdInt(item['item_type'], -1)];
    if (kind == null || option is! Map || option['requires_shipping'] == true) return null;
    final price = bdInt(option['final_price_in_cents'], -1);
    final games = bdInt(option['included_game_count']);
    final name = '${item['name'] ?? ''}'.trim();
    final id = bdInt(item['id']);
    if (price <= 0 || games < 1 || name.isEmpty || id <= 0) return null;
    var before = price;
    for (final k in const ['price_before_bundle_discount', 'original_price_in_cents']) {
      if (bdInt(option[k]) > before) before = bdInt(option[k]);
    }
    var ends = 0;
    for (final d in option['active_discounts'] is List ? option['active_discounts'] as List : const []) {
      final e = d is Map ? bdInt(d['discount_end_date']) : 0;
      if (e > 0 && (ends == 0 || e < ends)) ends = e;
    }
    final reviews = item['reviews'];
    final summary = reviews is Map ? reviews['summary_filtered'] : null;
    final count = summary is Map ? bdInt(summary['review_count']) : 0;
    final pct = (100 * (before - price) / before).round();
    final apps = {
      for (final a in item['included_appids'] is List ? item['included_appids'] as List : const [])
        if (bdInt(a) > 0) bdInt(a),
    }.toList()
      ..sort();
    final marks = item['content_descriptorids'];
    return BdPack(kind, id, name.length > 200 ? name.substring(0, 200) : name, price, before, pct > 99 ? 99 : pct, games, apps,
        option['must_purchase_as_set'] == true, ends, count > 0 ? bdInt((summary as Map)['percent_positive'], -1) : -1, count,
        marks is List && marks.any((d) => const {3, 4}.contains(bdInt(d))));
  }
}

/// A pack as the list shows it: with what the person has of it.
class BdHit {
  BdHit(this.pack, this.owned);
  final BdPack pack;
  final int owned;
  int get fresh => pack.games - owned;

  /// Cents for each game that is new; null = none is. Only loose bundles get cheaper by owned games.
  late final double? perNew = fresh <= 0
      ? null
      : pack.kind == kSub || pack.whole
          ? pack.price / fresh
          : pack.perGame;
}

class BdQuery {
  BdQuery({
    this.text = '',
    this.kind = 'any',
    this.owned = 'new',
    this.adult = false,
    this.minGames = 2,
    this.maxPrice,
    this.maxPerGame,
    this.minDiscount,
    this.minReviews,
    this.minVotes,
    this.sort = 'per_new',
    this.desc = false,
  });

  String text, kind, owned, sort;
  bool adult, desc;
  int? minGames, minDiscount, minReviews, minVotes;
  double? maxPrice, maxPerGame; // euros

  factory BdQuery.fromJson(Object? raw) {
    final q = BdQuery();
    if (raw is! Map) return q;
    double? number(String key, double? old) {
      if (!raw.containsKey(key)) return old;
      final v = raw[key];
      if (v == null) return null;
      return v is num && v >= 0 && v < 1e9 ? v.toDouble() : old;
    }

    q.minGames = number('min_games', 2)?.toInt();
    q.minDiscount = number('min_discount', null)?.toInt();
    q.minReviews = number('min_reviews', null)?.toInt();
    q.minVotes = number('min_votes', null)?.toInt();
    q.maxPrice = number('max_price', null);
    q.maxPerGame = number('max_per_game', null);
    if (raw['text'] is String) q.text = raw['text'] as String;
    if (q.text.length > 300) q.text = q.text.substring(0, 300);
    if (kBdKinds.contains(raw['kind'])) q.kind = raw['kind'] as String;
    if (kBdOwned.contains(raw['owned'])) q.owned = raw['owned'] as String;
    if (kBdSorts.contains(raw['sort'])) q.sort = raw['sort'] as String;
    if (raw['adult'] is bool) q.adult = raw['adult'] as bool;
    if (raw['desc'] is bool) q.desc = raw['desc'] as bool;
    return q;
  }

  Map<String, Object?> toJson() => {
        'text': text,
        'kind': kind,
        'owned': owned,
        'adult': adult,
        'min_games': minGames,
        'max_price': maxPrice,
        'max_per_game': maxPerGame,
        'min_discount': minDiscount,
        'min_reviews': minReviews,
        'min_votes': minVotes,
        'sort': sort,
        'desc': desc,
      };
}

const Map<String, Map<String, Object?>> kBdPresets = {
  'per_game': {},
  'most': {'min_games': 5, 'max_price': 10.0, 'sort': 'new', 'desc': true},
  'under1': {'max_price': 1.0, 'sort': 'new', 'desc': true},
  'under5': {'max_price': 5.0, 'min_games': 3, 'sort': 'new', 'desc': true},
  'good': {'min_reviews': 80, 'min_votes': 100, 'max_per_game': 2.0},
  'deals': {'min_discount': 90, 'sort': 'discount', 'desc': true},
  'ending': {'min_discount': 50, 'sort': 'ends'},
};

bool _fitsText(List<String> words, BdPack p) {
  for (final word in words) {
    final no = word.startsWith('-') && word.length > 1;
    final w = no ? word.substring(1) : word;
    final app = w.startsWith('app:') ? int.tryParse(w.substring(4)) : null;
    if ((app != null ? p.appids.contains(app) : p.low.contains(w)) == no) return false;
  }
  return true;
}

Comparable? _sortValue(String key, BdHit h) {
  final p = h.pack;
  return switch (key) {
    'per_new' => h.perNew,
    'per_game' => p.perGame,
    'price' => p.price,
    'games' => p.games,
    'new' => h.fresh,
    'discount' => p.discount,
    'reviews' => p.rvPct >= 0 ? p.rvPct : null,
    'votes' => p.rvCount > 0 ? p.rvCount : null,
    'ends' => p.ends > 0 ? p.ends : null,
    _ => p.low,
  };
}

/// Sorted; what has no value stands last either way, equal ones by price per new game and name.
List<BdHit> bdSort(Iterable<BdHit> hits, String key, bool desc) {
  final rows = [for (final h in hits) (h, _sortValue(key, h))];
  rows.sort((a, b) {
    final (ha, va) = a;
    final (hb, vb) = b;
    if ((va == null) != (vb == null)) return va == null ? 1 : -1;
    if (va != null) {
      final c = desc ? Comparable.compare(vb!, va) : Comparable.compare(va, vb!);
      if (c != 0) return c;
    }
    final pa = ha.perNew, pb = hb.perNew;
    if ((pa == null) != (pb == null)) return pa == null ? 1 : -1;
    var c = pa == null ? 0 : pa.compareTo(pb!);
    if (c == 0) c = ha.pack.low.compareTo(hb.pack.low);
    return c != 0 ? c : ha.pack.key.compareTo(hb.pack.key);
  });
  return [for (final (h, _) in rows) h];
}

/// Packs that fit. [owned] = AppIDs of the library.
List<BdHit> bdSearch(Map<String, BdPack> packs, BdQuery q, {Set<int> owned = const {}, int? now}) {
  final t = now ?? DateTime.now().millisecondsSinceEpoch ~/ 1000;
  final words = q.text.toLowerCase().split(RegExp(r'\s+')).where((w) => w.isNotEmpty).toList();
  final out = <BdHit>[];
  for (final p in packs.values) {
    if ((q.kind != 'any' && p.kind != q.kind) ||
        (p.adult && !q.adult) ||
        p.games < (q.minGames ?? 0) ||
        (q.maxPrice != null && p.price > (q.maxPrice! * 100).round()) ||
        p.discount < (q.minDiscount ?? 0) ||
        ((q.minReviews ?? 0) > 0 && p.rvPct < q.minReviews!) ||
        p.rvCount < (q.minVotes ?? 0) ||
        (q.sort == 'ends' && p.ends > 0 && p.ends < t) ||
        !_fitsText(words, p)) {
      continue;
    }
    final mine = p.appids.where(owned.contains).length;
    final h = BdHit(p, mine > p.games ? p.games : mine);
    if ((q.owned == 'new' && h.fresh == 0) || (q.owned == 'none' && h.owned > 0)) continue;
    if (q.maxPerGame != null && (h.perNew == null || h.perNew! > q.maxPerGame! * 100 + 1e-9)) continue;
    out.add(h);
  }
  return bdSort(out, q.sort, q.desc);
}

// -- asking Steam -------------------------------------------------------------------------
Future<(int, String, int)> bdHttp(Uri uri, String? body) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 20);
  try {
    final req = await client.getUrl(uri);
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) SteamIdleAutomation');
    final res = await req.close().timeout(const Duration(seconds: 60));
    final text = await res.transform(const Utf8Decoder(allowMalformed: true)).join().timeout(const Duration(seconds: 60));
    return (res.statusCode, text, 0);
  } finally {
    client.close(force: true);
  }
}

Future<Map> _ask(String method, Map<String, Object?> query, EvHttp http) async {
  final int code;
  final String text;
  try {
    (code, text, _) = await http(Uri.https('api.steampowered.com', '/$method/v1/', {'input_json': jsonEncode(query)}), null);
  } on Exception catch (e) {
    throw BdError('${e.runtimeType}');
  }
  if (code != 200) throw BdError('HTTP $code');
  try {
    return (jsonDecode(text) as Map)['response'] as Map;
  } catch (_) {
    throw const BdError('unexpected answer');
  }
}

Map<String, Object> _context(String language, String country) => {'language': language, 'country_code': country};

List<Map> _items(Map answer) => [
      for (final i in answer['store_items'] is List ? answer['store_items'] as List : const [])
        if (i is Map) i,
    ];

/// Store items as Steam sends them, e.g. `[{"bundleid": 232}, {"appid": 400}]`.
Future<List<Map>> bdFetchItems(List<Map<String, int>> ids,
        {EvHttp http = bdHttp,
        String language = 'english',
        String country = 'DE',
        Map<String, Object> data = const {'include_reviews': true}}) async =>
    _items(await _ask('IStoreBrowseService/GetItems',
        {'ids': ids, 'context': _context(language, country), 'data_request': data}, http));

/// One page of the packages the store lists, and how many there are.
Future<(List<Map>, int)> bdFetchPackages(int start,
    {EvHttp http = bdHttp, String language = 'english', String country = 'DE'}) async {
  final page = await _ask(
      'IStoreQueryService/Query',
      {
        'query': {
          'start': start,
          'count': kBdPage,
          'filters': {
            'released_only': true,
            'type_filters': {'include_packages': true},
          },
        },
        'context': _context(language, country),
        'data_request': {'include_reviews': true},
      },
      http);
  final meta = page['metadata'];
  return (_items(page), meta is Map ? bdInt(meta['total_matching_records']) : 0);
}

/// What is inside: AppID, name, is it a game; games first.
Future<List<(int, String, bool)>> bdContents(BdPack pack, {EvHttp http = bdHttp, String language = 'english'}) async {
  final out = <(int, String, bool)>[];
  for (var i = 0; i < pack.appids.length; i += kBdBatch) {
    final part = pack.appids.skip(i).take(kBdBatch);
    for (final item in await bdFetchItems([for (final a in part) {'appid': a}], http: http, language: language, data: const {})) {
      final appid = bdInt(item['appid'] ?? item['id']);
      if (appid > 0) out.add((appid, '${item['name'] ?? 'App $appid'}', bdInt(item['type'], -1) == 0));
    }
  }
  return out
    ..sort((a, b) => a.$3 != b.$3 ? (a.$3 ? -1 : 1) : a.$2.toLowerCase().compareTo(b.$2.toLowerCase()));
}

/// All packs known so far, and how far the last walk through the store came.
class BdShelf {
  Map<String, BdPack> packs = {};
  double fetched = 0; // when the last complete walk ended
  double full = 0; // when the last one through every number ended
  int pending = 0; // an interrupted walk goes on at this step
  String walk = ''; // "full" | "quick" while one is unfinished
  bool kept = false; // v4.6.2: comes from the package catalog, which looks after its age itself
  int _born = _wiped;
  static int _wiped = 0;

  /// The cache was emptied or marked old in the settings.
  static void forget() => _wiped++;

  /// False after [forget]: read the cache again, do not write this one back.
  bool get current => _born == _wiped;

  bool due(int hours, [double? now]) =>
      !kept && (walk.isNotEmpty || (now ?? DateTime.now().millisecondsSinceEpoch / 1000) - fetched >= hours * 3600);

  static BdShelf load(String path) {
    final shelf = BdShelf();
    final Map<String, dynamic>? raw;
    try {
      raw = CacheStore.load(path);
    } catch (_) {
      return shelf;
    }
    if (raw == null) return shelf;
    double number(String key) => raw![key] is num ? (raw[key] as num).toDouble() : 0;
    final rows = raw['packs'];
    if (rows is Map) {
      rows.forEach((k, v) {
        final p = BdPack.fromRow('$k', v);
        if (p != null) shelf.packs[p.key] = p;
      });
    }
    shelf
      ..fetched = number('t')
      ..full = number('full')
      ..walk = const {'full', 'quick'}.contains(raw['walk']) ? raw['walk'] as String : '';
    if (shelf.walk.isNotEmpty && number('pending') > 0) shelf.pending = number('pending').toInt();
    return shelf;
  }

  /// Reads the cache beside the window.
  static Future<BdShelf> open(String path) => born(() => CacheStore.inBackground(_reader(path)));
  static BdShelf Function() _reader(String path) => () => load(path);

  /// v4.6.2: the isolate that reads does not know how often the cache was emptied in this one.
  static Future<BdShelf> born(Future<BdShelf> Function() read) async {
    final now = _wiped;
    return (await read()).._born = now;
  }

  Map<String, Object> toJson() => {
        'version': 1,
        't': fetched,
        'full': full,
        'pending': pending,
        'walk': walk,
        'packs': {for (final e in packs.entries) e.key: e.value.toRow()},
      };

  Future<void> save(String path) => _save(path, toJson());
  static Future<void> _save(String path, Map<String, Object> data) =>
      CacheStore.inBackground(() => CacheStore.save(path, data));

  /// The known numbers to ask for, 200 at a time, and the first number after them.
  (List<List<int>>, int) steps(String walk) {
    final known = [for (final p in packs.values) if (p.kind == kBundle) p.id]..sort();
    var after = (known.isEmpty ? 0 : known.last) + 1;
    if (walk == 'full') {
      after = (after + kBdBatch - 1) ~/ kBdBatch * kBdBatch + 1;
      return ([for (var a = 1; a < after; a += kBdBatch) [for (var i = a; i < a + kBdBatch; i++) i]], after);
    }
    return ([for (var i = 0; i < known.length; i += kBdBatch) known.skip(i).take(kBdBatch).toList()], after);
  }

  /// Bring everything up to date and store it. Returns what went wrong ('' = nothing).
  ///
  /// Every few weeks the walk goes through all numbers, in between only through the bundles that
  /// exist and the newest ones. Packs found so far count at once, so searching works meanwhile.
  Future<String> refresh(String path, Map<String, Object?> options,
      {String language = 'english',
      String country = 'DE',
      bool force = false,
      EvHttp http = bdHttp,
      Future<void> Function(Duration)? pause,
      bool Function()? shouldStop,
      double Function()? clock,
      void Function(int done, int total, int found)? onProgress}) async {
    final opts = packOptions(options);
    final wait = Duration(milliseconds: opts['bundles_pause_ms'] as int);
    final rest = pause ?? (d) => Future<void>.delayed(d);
    bool stopped() => (shouldStop?.call() ?? false) || !current;
    final now = clock ?? () => DateTime.now().millisecondsSinceEpoch / 1000;
    if (walk.isEmpty) {
      final whole = force || packs.isEmpty || now() - full >= (opts['bundles_full_days'] as int) * 86400;
      walk = whole ? 'full' : 'quick';
      pending = 0;
    }
    final (known, after) = steps(walk);
    var step = pending < known.length ? pending : known.length;
    var empty = 0, failures = 0;
    var error = '';
    final guess = [known.length + kBdEmptyStop, walk == 'full' ? 620 : 0].reduce((a, b) => a > b ? a : b);

    Future<void> store() async {
      try {
        if (current) await save(path);
      } catch (_) {} // the packs still count for this session
    }

    int take(Iterable<Map> items, Iterable<String> asked) {
      final found = {for (final p in items.map(BdPack.parse)) if (p != null) p.key: p};
      for (final key in asked) {
        if (!found.containsKey(key)) packs.remove(key); // gone from the store
      }
      packs.addAll(found);
      return found.length;
    }

    Future<T?> attempt<T>(Future<T> Function() work) async {
      while (!stopped()) {
        try {
          final answer = await work();
          failures = 0;
          error = '';
          return answer;
        } on BdError catch (e) {
          failures++;
          error = e.text;
          if (failures >= kBdMaxFailures) return null;
          await rest(Duration(seconds: error.contains('429') ? (60 * failures > 300 ? 300 : 60 * failures) : 5 * failures));
        }
      }
      return null;
    }

    // packages first: only a few pages, and there is something to see right away
    final listed = <String>{};
    for (var start = 0; step == 0;) {
      final page = await attempt(() => bdFetchPackages(start, http: http, language: language, country: country));
      if (page == null) break;
      final (items, matching) = page;
      take(items, const []);
      listed.addAll([for (final i in items) '$kSub:${bdInt(i['id'])}']);
      start += kBdPage;
      if (items.isEmpty || start >= matching) {
        packs.removeWhere((k, p) => p.kind == kSub && !listed.contains(k));
        break;
      }
      await rest(wait);
    }
    var finished = false;
    while (error.isEmpty && !stopped()) {
      final List<int> ids;
      if (step < known.length) {
        ids = known[step];
      } else {
        final first = after + (step - known.length) * kBdBatch;
        if (empty >= kBdEmptyStop || first > kBdLastId) {
          finished = true;
          break;
        }
        ids = [for (var i = first; i < first + kBdBatch; i++) i];
      }
      final items = await attempt(
          () => bdFetchItems([for (final i in ids) {'bundleid': i}], http: http, language: language, country: country));
      if (items == null) break;
      final found = take(items, [for (final i in ids) '$kBundle:$i']);
      empty = step >= known.length && found == 0 ? empty + 1 : 0;
      step++;
      pending = step < known.length ? step : known.length; // the newest numbers are asked again after a stop
      final total = step + kBdEmptyStop - empty;
      onProgress?.call(step, total > guess ? total : guess, packs.length);
      if (step % kBdSaveEvery == 0) await store();
      await rest(wait);
    }
    if (finished) {
      fetched = now();
      if (walk == 'full') full = fetched;
      walk = '';
      pending = 0;
    }
    await store();
    return error;
  }
}
