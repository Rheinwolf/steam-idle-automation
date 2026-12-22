import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'config_store.dart';
import 'cache_store.dart';
import 'safe_store.dart';
import 'cache_dir.dart';

/// Fetches JSON: GET when [body] is null, otherwise POST with a JSON body.
typedef PriceJsonFetch = Future<Object?> Function(Uri url, {String? body});

/// Prices of one app in cents (`null` when Steam does not sell it).
class StorePrice {
  StorePrice({this.finalCents, this.regularCents, this.free = false, this.lowestCents, this.currency = 'EUR', this.fetched = 0});

  int? finalCents;
  int? regularCents;
  bool free;
  int? lowestCents;
  String currency;
  double fetched;
}

/// Price-per-hour target: idle each game until its price per hour reaches a
/// goal (default: rounds to 0.00 €). Same rules and files as
/// `price_target.py` (`prices_cache.json`, `own_prices.json`).
///
/// Price sources: `regular` (normal Steam price), `current` (sale included),
/// `lowest` (lowest Steam price ever, IsThereAnyDeal with the user's own key;
/// without a key the normal price is used) and `own` (only own prices). A
/// price the user entered always wins. Free games and games without a price
/// are left out of this mode.
class PriceTarget {
  PriceTarget._();

  static const modeHours = 'hours';
  static const modePrice = 'price';
  /// Combined: games with a price idle until the price per hour goal, everything
  /// without a price (free games, apps, tools) until the fixed target playtime.
  static const modeCombo = 'combo';
  /// v4.0.7: as long as people need to finish the game (see `beat_times.dart`).
  static const modeBeat = 'beat';
  static const modes = [modeHours, modePrice, modeCombo, modeBeat];
  static const sourceRegular = 'regular';
  static const sourceCurrent = 'current';
  static const sourceLowest = 'lowest';
  static const sourceOwn = 'own';
  static const sources = [sourceRegular, sourceCurrent, sourceLowest, sourceOwn];

  static const cacheFile = 'prices_cache.json';
  static const ownFile = 'own_prices.json';
  static const cacheMaxAge = 24 * 3600.0;
  static const rounding = 0.005;
  static const itadSteamShop = 61;

  static final Map<int, double?> _targets = {};
  static bool _active = false;

  static String normalizeMode(Object? v) => modes.contains(v) ? v as String : modeHours;
  static String normalizeSource(Object? v) => sources.contains(v) ? v as String : sourceRegular;

  // -- math -------------------------------------------------------------------

  /// Hours needed until `price / hours` rounds to [goal] (or less); [cap] > 0 limits it.
  static double? targetHours(double? price, [double goal = 0.0, double cap = 0.0]) {
    if (price == null || price <= 0) return null;
    final g = math.max(0.0, goal) + rounding;
    var hours = price / g;
    hours = (hours * 60 + 1e-9).floorToDouble() / 60 + 1 / 60;
    if (cap > 0) hours = math.min(hours, cap);
    return (hours * 10000).roundToDouble() / 10000;
  }

  static double? choosePrice(int appid, StorePrice? store, Map<int, double> own, String source) {
    final o = own[appid];
    if (o != null && o > 0) return o;
    final src = normalizeSource(source);
    if (src == sourceOwn || store == null || store.free) return null;
    int? cents;
    if (src == sourceCurrent) {
      cents = store.finalCents;
    } else if (src == sourceLowest) {
      cents = store.lowestCents ?? (store.regularCents ?? store.finalCents);
    } else {
      cents = store.regularCents ?? store.finalCents;
    }
    if (cents == null || cents <= 0) return null;
    return cents / 100.0;
  }

  static Map<int, double?> computeTargets(Iterable<int> appids, Map<int, StorePrice> store, Map<int, double> own,
      String source, double goal, double cap) {
    return {
      for (final a in appids)
        a: (() {
          final p = choosePrice(a, store[a], own, source);
          return p == null ? null : targetHours(p, goal, cap);
        })(),
    };
  }

  // -- registry ---------------------------------------------------------------

  static void setTargets(Map<int, double?> targets, {bool active = true}) {
    _targets
      ..clear()
      ..addAll(targets);
    _active = active;
  }

  static void clear() => setTargets(const {}, active: false);
  static bool get isActive => _active;
  static double? targetFor(int appid) => _targets[appid];

  /// True for the modes that need store prices (price and combo).
  static bool usesPrices(Object? mode) => const [modePrice, modeCombo].contains(normalizeMode(mode));

  /// True when every game has its own target (all modes but the fixed target playtime).
  static bool perGame(AppConfig cfg) => normalizeMode(cfg.targetMode) != modeHours;
  static bool isBeatMode(AppConfig cfg) => normalizeMode(cfg.targetMode) == modeBeat;
  static bool isPurePriceMode(AppConfig cfg) => normalizeMode(cfg.targetMode) == modePrice;
  static bool isComboMode(AppConfig cfg) => normalizeMode(cfg.targetMode) == modeCombo;

  /// Target hours of one game; 0 = no target (not idled in the price modes).
  /// Combo: a game with a price uses its price target, all others the fixed
  /// target playtime; while prices are still loading nothing has a target.
  static double targetHoursFor(int appid, AppConfig cfg) {
    final fixed = cfg.skipAboveHours > 0 ? cfg.skipAboveHours : 0.0;
    if (isPurePriceMode(cfg)) return _targets[appid] ?? 0.0;
    // times of the playthrough mode: `beat_missing` decides about games without one
    if (isBeatMode(cfg) && cfg.beatOptions['beat_missing'] != 'fixed') return _targets[appid] ?? 0.0;
    if (isComboMode(cfg) || isBeatMode(cfg)) {
      if (!_active) return 0.0;
      final t = _targets[appid] ?? 0.0;
      return t > 0 ? t : fixed;
    }
    return fixed;
  }

  static bool lacksPrice(int appid, AppConfig cfg) => perGame(cfg) && targetHoursFor(appid, cfg) <= 0;

  /// Target minutes shown/used for a game row (falls back like `AppConfig.targetMinutes`).
  static double targetMinutesFor(int appid, AppConfig cfg) {
    if (perGame(cfg)) return targetHoursFor(appid, cfg) * 60.0;
    return cfg.targetMinutes;
  }

  // -- parsing ----------------------------------------------------------------

  /// `"1,79 €"` / `"$0.49"` / `"1.234,50"` -> number; invalid or 0 -> null.
  static double? parsePrice(String text) {
    var c = text.replaceAll(RegExp(r'[^0-9,.\-]'), '');
    if (c.isEmpty) return null;
    if (c.contains(',') && c.contains('.')) {
      c = c.lastIndexOf(',') > c.lastIndexOf('.') ? c.replaceAll('.', '').replaceAll(',', '.') : c.replaceAll(',', '');
    } else {
      c = c.replaceAll(',', '.');
    }
    final v = double.tryParse(c);
    return v != null && v > 0 ? v : null;
  }

  /// `appid;price` or `name;price` lines (`;`, tab or `,`). Returns found prices and unusable lines.
  static (Map<int, double>, List<String>) parseCsv(String text,
      [Map<String, int> names = const {}, double? Function(String) parse = parsePrice]) {
    final byName = {for (final e in names.entries) e.key.toLowerCase(): e.value};
    final lines = const LineSplitter().convert(text);
    String delim = ';';
    final sample = lines.take(20).join('\n');
    if (!sample.contains(';')) delim = sample.contains('\t') ? '\t' : ',';
    final found = <int, double>{};
    final bad = <String>[];
    for (var i = 0; i < lines.length; i++) {
      final line = lines[i];
      final cells = line.split(delim).map((c) => c.trim().replaceAll('"', '')).where((c) => c.isNotEmpty).toList();
      if (cells.isEmpty) continue;
      if (cells.length < 2) {
        bad.add(line);
        continue;
      }
      final key = cells.first;
      final price = parse(cells.last);
      int? appid = int.tryParse(key) ?? byName[key.toLowerCase()];
      if (appid == null && cells.length > 2) appid = int.tryParse(cells[1]);
      if (appid == null || price == null) {
        if (i > 0) bad.add(line);
        continue;
      }
      found[appid] = price;
    }
    return (found, bad);
  }

  // -- files ------------------------------------------------------------------

  static int? _int(Object? v) => v == null || v == '' ? null : (v is num ? v.toInt() : int.tryParse('$v'));

  static Map<int, StorePrice> decodeCache(String? text) {
    final out = <int, StorePrice>{};
    try {
      final raw = jsonDecode(text ?? '');
      final apps = raw is Map ? raw['apps'] : null;
      if (apps is Map) {
        apps.forEach((k, v) {
          final id = int.tryParse('$k');
          if (id == null || v is! Map) return;
          out[id] = _entryFrom(v);
        });
      }
    } catch (_) {}
    return out;
  }

  static String encodeCache(Map<int, StorePrice> cache) {
    final keys = cache.keys.toList()..sort();
    return const JsonEncoder.withIndent(' ').convert({
      'version': 1,
      'apps': {for (final k in keys) '$k': _entryJson(cache[k]!)},
    });
  }

  static Map<String, Object?> _entryJson(StorePrice p) => {
        'final': p.finalCents,
        'regular': p.regularCents,
        'free': p.free,
        'lowest': p.lowestCents,
        'currency': p.currency,
        't': (p.fetched * 10).roundToDouble() / 10,
      };

  static StorePrice _entryFrom(Map v) => StorePrice(
        finalCents: _int(v['final']),
        regularCents: _int(v['regular']),
        free: v['free'] == true,
        lowestCents: _int(v['lowest']),
        currency: '${v['currency'] ?? 'EUR'}',
        fetched: v['t'] is num ? (v['t'] as num).toDouble() : 0,
      );

  /// v4.1.0: the stored prices of [appids] only. The file can hold every paid app on Steam;
  /// reading all of it for a few hundred own games stopped the window.
  static Map<int, StorePrice> loadCache(String dataDir, Iterable<int> appids) {
    final rows = CacheStore.loadEntries(CacheDir.file(dataDir, cacheFile), 'apps', [for (final a in appids.toSet()) '$a']);
    return {
      for (final e in (rows ?? const <String, dynamic>{}).entries)
        if (int.tryParse(e.key) != null && e.value is Map) int.parse(e.key): _entryFrom(e.value as Map),
    };
  }

  /// v4.1.0: every stored price, read in the background.
  static Future<Map<int, StorePrice>> loadWholeCache(String dataDir) => _loadWhole(CacheDir.file(dataDir, cacheFile));

  static Future<Map<int, StorePrice>> _loadWhole(String path) => CacheStore.inBackground(() {
        final apps = CacheStore.load(path)?['apps'];
        return <int, StorePrice>{
          if (apps is Map)
            for (final e in apps.entries)
              if (int.tryParse('${e.key}') != null && e.value is Map) int.parse('${e.key}'): _entryFrom(e.value as Map),
        };
      });

  static Map<int, double> decodeOwn(String? text) {
    final out = <int, double>{};
    try {
      final raw = jsonDecode(text ?? '');
      final apps = raw is Map ? raw['apps'] : null;
      if (apps is Map) {
        apps.forEach((k, v) {
          final id = int.tryParse('$k');
          final p = v is num ? v.toDouble() : double.tryParse('$v');
          if (id != null && p != null && p > 0) out[id] = p;
        });
      }
    } catch (_) {}
    return out;
  }

  static String encodeOwn(Map<int, double> own) {
    final keys = own.keys.where((k) => own[k]! > 0).toList()..sort();
    return const JsonEncoder.withIndent(' ').convert({
      'version': 1,
      'apps': {for (final k in keys) '$k': (own[k]! * 100).roundToDouble() / 100},
    });
  }

  static File _file(String dataDir, String name) => File('$dataDir${Platform.pathSeparator}$name');

  static Future<Map<int, double>> loadOwn(String dataDir) async {
    try {
      return decodeOwn(await _file(dataDir, ownFile).readAsString());
    } catch (_) {
      return {};
    }
  }

  static Future<void> saveOwn(String dataDir, Map<int, double> own) async {
    final f = _file(dataDir, ownFile);
    await SafeStore.atomicWriteJson(f.path, null, text: encodeOwn(own));
  }

  // -- network ----------------------------------------------------------------

  static Future<Object?> _fetch(Uri url, {String? body}) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = body == null ? await client.getUrl(url) : await client.postUrl(url);
      req.headers.set('User-Agent', 'SteamIdleAutomation');
      if (body != null) {
        req.headers.contentType = ContentType.json;
        req.write(body);
      }
      final resp = await req.close().timeout(const Duration(seconds: 30));
      return jsonDecode(await resp.transform(utf8.decoder).join());
    } finally {
      client.close(force: true);
    }
  }

  static StorePrice? parseStoreItem(Map item, double now) {
    if (item['success'] != null && item['success'] != 1) return StorePrice(fetched: now);
    if (item['is_free'] == true) return StorePrice(free: true, fetched: now);
    final best = item['best_purchase_option'] is Map ? item['best_purchase_option'] as Map : const {};
    final fin = _int(best['final_price_in_cents']);
    final reg = _int(best['original_price_in_cents']) ?? fin;
    final fmt = '${best['formatted_final_price'] ?? ''}';
    final cur = fmt.contains(r'$') ? 'USD' : (fmt.contains('£') ? 'GBP' : 'EUR');
    return StorePrice(finalCents: fin, regularCents: reg, currency: cur, fetched: now);
  }

  static Future<Map<int, StorePrice>> fetchStorePrices(List<int> appids,
      {String country = 'DE', PriceJsonFetch? fetch, void Function(String)? log}) async {
    final out = <int, StorePrice>{};
    final now = DateTime.now().millisecondsSinceEpoch / 1000;
    for (var i = 0; i < appids.length; i += 100) {
      final chunk = appids.sublist(i, math.min(i + 100, appids.length));
      final req = {
        'ids': [for (final a in chunk) {'appid': a}],
        'context': {'language': 'english', 'country_code': country.toUpperCase()},
        'data_request': {'include_all_purchase_options': true},
      };
      try {
        final data = await (fetch ?? _fetch)(
            Uri.https('api.steampowered.com', '/IStoreBrowseService/GetItems/v1/', {'input_json': jsonEncode(req)}));
        final items = data is Map && data['response'] is Map ? (data['response'] as Map)['store_items'] : null;
        for (final it in (items is List ? items : const [])) {
          if (it is! Map) continue;
          final id = _int(it['appid'] ?? it['id']);
          final p = parseStoreItem(it, now);
          if (id != null && p != null) out[id] = p;
        }
      } catch (e) {
        log?.call('[price] store prices failed: $e');
      }
    }
    return out;
  }

  static Future<Map<int, int>> fetchLowestPrices(List<int> appids, String key,
      {String country = 'DE', PriceJsonFetch? fetch, void Function(String)? log}) async {
    final k = key.trim();
    if (k.isEmpty || appids.isEmpty) return {};
    final f = fetch ?? _fetch;
    final ids = <String, int>{};
    for (var i = 0; i < appids.length; i += 200) {
      final chunk = [for (final a in appids.sublist(i, math.min(i + 200, appids.length))) 'app/$a'];
      try {
        final data = await f(Uri.https('api.isthereanydeal.com', '/lookup/id/shop/$itadSteamShop/v1', {'key': k}),
            body: jsonEncode(chunk));
        if (data is Map) {
          data.forEach((shopId, gid) {
            final s = '$shopId';
            if (gid != null && s.startsWith('app/')) {
              final a = int.tryParse(s.substring(4));
              if (a != null) ids['$gid'] = a;
            }
          });
        }
      } catch (e) {
        log?.call('[price] IsThereAnyDeal lookup failed: $e');
        return {};
      }
    }
    final out = <int, int>{};
    final gids = ids.keys.toList();
    for (var i = 0; i < gids.length; i += 200) {
      final chunk = gids.sublist(i, math.min(i + 200, gids.length));
      try {
        final data = await f(
            Uri.https('api.isthereanydeal.com', '/games/storelow/v2',
                {'key': k, 'country': country.toUpperCase(), 'shops': '$itadSteamShop'}),
            body: jsonEncode(chunk));
        for (final e in (data is List ? data : const [])) {
          if (e is! Map) continue;
          final a = ids['${e['id']}'];
          if (a == null) continue;
          for (final low in (e['lows'] is List ? e['lows'] as List : const [])) {
            if (low is Map && low['shop'] is Map && (low['shop'] as Map)['id'] == itadSteamShop) {
              final c = _int(low['price'] is Map ? (low['price'] as Map)['amountInt'] : null);
              if (c != null) out[a] = c;
            }
          }
        }
      } catch (e) {
        log?.call('[price] IsThereAnyDeal store low failed: $e');
        break;
      }
    }
    return out;
  }

  /// Loads the stored prices of [appids], fetches missing or old ones, saves and returns them.
  static Future<Map<int, StorePrice>> refreshPrices(Iterable<int> appids, String dataDir,
      {required String source,
      String country = 'DE',
      String itadKey = '',
      PriceJsonFetch? fetch,
      void Function(String)? log,
      double? now,
      double maxAge = cacheMaxAge}) async {
    final t = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    final file = File(CacheDir.file(dataDir, cacheFile));
    final wanted = appids.toSet().toList()..sort();
    final cache = loadCache(dataDir, wanted);
    final written = <int>{};
    final stale = [for (final a in wanted) if (!cache.containsKey(a) || t - cache[a]!.fetched > maxAge) a];
    final src = normalizeSource(source);
    if (stale.isNotEmpty && src != sourceOwn) {
      final fresh = await fetchStorePrices(stale, country: country, fetch: fetch, log: log);
      fresh.forEach((a, p) {
        p.lowestCents ??= cache[a]?.lowestCents;
        if (now != null) p.fetched = t;
        cache[a] = p;
        written.add(a);
      });
    }
    if (src == sourceLowest && itadKey.trim().isNotEmpty) {
      final staleSet = stale.toSet();
      final need = [
        for (final a in wanted)
          if (cache[a] != null && !cache[a]!.free && (cache[a]!.lowestCents == null || staleSet.contains(a))) a
      ];
      final lows = await fetchLowestPrices(need, itadKey, country: country, fetch: fetch, log: log);
      lows.forEach((a, c) => cache[a]!.lowestCents = c);
      written.addAll(lows.keys);
    }
    if (written.isNotEmpty) {
      try {
        final rows = {for (final a in written) '$a': _entryJson(cache[a]!)};
        if (!CacheStore.saveEntries(file.path, 'apps', rows, top: const {'version': 1})) {
          // still a small document (or none yet): add to what is there and write it whole
          final old = CacheStore.load(file.path)?['apps'];
          CacheStore.save(file.path, {'version': 1, 'apps': {if (old is Map) ...old, ...rows}});
        }
      } catch (e) {
        log?.call('[price] cache not saved: $e');
      }
    }
    return cache;
  }
}
