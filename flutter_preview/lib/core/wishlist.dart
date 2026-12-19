import 'dart:convert';
import 'dart:io';

/// Wishlist and deal alarm (checklist item E). Same rules and file as the Python
/// app's `wishlist.py`: the wishlist comes from `IWishlistService/GetWishlist`
/// (public wishlist, or with the Web API key), names and prices from
/// `IStoreBrowseService/GetItems` (50 apps per request). A deal is reported once
/// per price; `wishlist_alerts.json` keeps the last reported price per app.
class WishItem {
  WishItem(
    this.appid, {
    this.name = '',
    this.finalCents,
    this.originalCents,
    this.discountPct = 0,
    this.finalText = '',
    this.originalText = '',
    this.isFree = false,
    this.discountEnd = 0,
    this.priority = 0,
    this.dateAdded = 0,
  });

  final int appid;
  final String name;
  int? finalCents;
  int? originalCents;
  int discountPct;
  final String finalText;
  final String originalText;
  final bool isFree;
  final int discountEnd;
  int priority;
  int dateAdded;

  String get displayName => name.isNotEmpty ? name : 'App $appid';
  bool get onSale => discountPct > 0;
  String get priceText => isFree ? 'Free' : (finalText.isNotEmpty ? finalText : '–');
  String get url => 'https://store.steampowered.com/app/$appid/';
}

class Wishlist {
  Wishlist._();

  static const String wishlistUrl = 'https://api.steampowered.com/IWishlistService/GetWishlist/v1/';
  static const String itemsUrl = 'https://api.steampowered.com/IStoreBrowseService/GetItems/v1/';
  static const int batch = 50;
  static const int hoursMax = 168;
  static const String alertsFile = 'wishlist_alerts.json';

  static int _int(Object? v, [int d = 0]) => v is int ? v : (int.tryParse('${v ?? ''}') ?? d);

  static String countryFromLocale(String loc) {
    for (final sep in ['_', '-']) {
      final i = loc.indexOf(sep);
      if (i >= 0 && loc.length >= i + 3) {
        final cc = loc.substring(i + 1, i + 3).toUpperCase();
        if (RegExp(r'^[A-Z]{2}$').hasMatch(cc)) return cc;
      }
    }
    return 'US';
  }

  static String defaultCountry() => countryFromLocale(Platform.localeName);

  static String normalizeCountry(Object? v) {
    final t = '${v ?? ''}'.trim().toUpperCase();
    return RegExp(r'^[A-Z]{2}$').hasMatch(t) ? t : '';
  }

  static int normalizeHours(Object? v) => (double.tryParse('${v ?? ''}'.trim()) ?? 0).toInt().clamp(0, hoursMax);
  static int normalizeDiscount(Object? v) => (double.tryParse('${v ?? ''}'.trim()) ?? 0).toInt().clamp(0, 100);
  static double normalizePrice(Object? v) {
    final d = double.tryParse('${v ?? ''}'.replaceAll(',', '.').trim()) ?? 0;
    return d < 0 ? 0 : (d * 100).round() / 100;
  }

  static List<WishItem> parseWishlist(Object? data) {
    final resp = data is Map ? data['response'] : null;
    final rows = resp is Map ? resp['items'] : null;
    final out = <WishItem>[];
    final seen = <int>{};
    if (rows is List) {
      for (final r in rows) {
        if (r is! Map) continue;
        final id = _int(r['appid']);
        if (id <= 0 || !seen.add(id)) continue;
        out.add(WishItem(id, priority: _int(r['priority']), dateAdded: _int(r['date_added'])));
      }
    }
    return out;
  }

  static Map<int, WishItem> parseItems(Object? data) {
    final resp = data is Map ? data['response'] : null;
    final rows = resp is Map ? resp['store_items'] : null;
    final out = <int, WishItem>{};
    if (rows is! List) return out;
    for (final r in rows) {
      if (r is! Map) continue;
      final id = _int(r['appid'] ?? r['id']);
      if (id <= 0) continue;
      final opt = r['best_purchase_option'];
      int? fin;
      int? orig;
      var pct = 0;
      var ft = '';
      var ot = '';
      var end = 0;
      if (opt is Map) {
        if (opt['final_price_in_cents'] != null) {
          fin = _int(opt['final_price_in_cents']);
          orig = _int(opt['original_price_in_cents'], fin);
        }
        ft = '${opt['formatted_final_price'] ?? ''}';
        ot = '${opt['formatted_original_price'] ?? ft}';
        pct = _int(opt['discount_pct']).clamp(0, 100);
        final ad = opt['active_discounts'];
        if (ad is List) {
          for (final d in ad) {
            if (d is Map && _int(d['discount_end_date']) > end) end = _int(d['discount_end_date']);
          }
        }
      }
      out[id] = WishItem(id,
          name: '${r['name'] ?? ''}',
          isFree: r['is_free'] == true,
          finalCents: fin,
          originalCents: orig,
          discountPct: pct,
          finalText: ft,
          originalText: ot,
          discountEnd: end);
    }
    return out;
  }

  static Uri itemsUri(Iterable<int> appids, String country, [String language = 'english']) {
    final payload = jsonEncode({
      'ids': [for (final a in appids) {'appid': a}],
      'context': {'language': language, 'country_code': country.isEmpty ? 'US' : country},
      'data_request': {'include_basic_info': false},
    });
    return Uri.parse('$itemsUrl?input_json=${Uri.encodeQueryComponent(payload)}');
  }

  static Future<List<WishItem>?> fetchWishlist(String steamId, String apiKey,
      {Future<Object?> Function(Uri uri)? get}) async {
    final params = {'steamid': steamId.trim(), if (apiKey.trim().length == 32) 'key': apiKey.trim()};
    try {
      final data = await (get ?? _getJson)(Uri.parse(wishlistUrl).replace(queryParameters: params));
      return parseWishlist(data);
    } catch (_) {
      return null;
    }
  }

  static Future<Map<int, WishItem>> fetchPrices(List<int> appids, String country,
      {String language = 'english', Future<Object?> Function(Uri uri)? get, Duration pause = const Duration(milliseconds: 500)}) async {
    final out = <int, WishItem>{};
    for (var i = 0; i < appids.length; i += batch) {
      final chunk = appids.sublist(i, (i + batch).clamp(0, appids.length));
      try {
        out.addAll(parseItems(await (get ?? _getJson)(itemsUri(chunk, country, language))));
      } catch (_) {}
      if (i + batch < appids.length && pause > Duration.zero) await Future<void>.delayed(pause);
    }
    return out;
  }

  static List<WishItem> merge(List<WishItem> wish, Map<int, WishItem> prices) => [
        for (final w in wish)
          if (prices[w.appid] case final p?) (p..priority = w.priority..dateAdded = w.dateAdded) else w
      ];

  static bool isDeal(WishItem i, int minDiscount, double maxPrice) {
    if (!i.onSale || i.finalCents == null) return false;
    if (minDiscount > 0 && i.discountPct >= minDiscount) return true;
    return maxPrice > 0 && i.finalCents! <= (maxPrice * 100).round();
  }

  static List<WishItem> sortItems(List<WishItem> items) => List.of(items)
    ..sort((a, b) {
      final c = b.discountPct.compareTo(a.discountPct);
      if (c != 0) return c;
      final pa = a.finalCents ?? 1 << 40;
      final pb = b.finalCents ?? 1 << 40;
      if (pa != pb) return pa.compareTo(pb);
      return a.displayName.toLowerCase().compareTo(b.displayName.toLowerCase());
    });

  /// New deals (not yet reported at this price) and the updated "reported" map.
  static (List<WishItem>, Map<int, int>) newDeals(
      List<WishItem> items, Map<int, int> reported, int minDiscount, double maxPrice) {
    final deals = items.where((i) => isDeal(i, minDiscount, maxPrice)).toList();
    final fresh = deals.where((i) => reported[i.appid] != i.finalCents).toList();
    return (sortItems(fresh), {for (final i in deals) i.appid: i.finalCents ?? 0});
  }

  static bool isDue(double lastCheck, int hours, {double? now}) {
    if (hours <= 0) return false;
    final n = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    return n - lastCheck >= hours * 3600;
  }

  static File _file(String dataDir) => File('$dataDir${Platform.pathSeparator}$alertsFile');

  static Future<(Map<int, int>, double)> loadAlerts(String dataDir) async {
    try {
      final data = jsonDecode(await _file(dataDir).readAsString());
      if (data is Map) {
        final rep = <int, int>{};
        final r = data['reported'];
        if (r is Map) {
          r.forEach((k, v) {
            if (_int(k) > 0) rep[_int(k)] = _int(v);
          });
        }
        return (rep, (data['last_check'] is num) ? (data['last_check'] as num).toDouble() : 0.0);
      }
    } catch (_) {}
    return (<int, int>{}, 0.0);
  }

  static Future<void> saveAlerts(String dataDir, Map<int, int> reported, double lastCheck) async {
    if (dataDir.isEmpty) return;
    final f = _file(dataDir);
    await f.parent.create(recursive: true);
    final keys = reported.keys.toList()..sort();
    await f.writeAsString(const JsonEncoder.withIndent(' ').convert({
      'last_check': lastCheck,
      'reported': {for (final k in keys) '$k': reported[k]},
    }));
  }

  static Future<Object?> _getJson(Uri uri) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await client.getUrl(uri);
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 SteamIdleAutomation');
      req.headers.set(HttpHeaders.acceptHeader, 'application/json');
      final resp = await req.close().timeout(const Duration(seconds: 25));
      final body = await resp.transform(const Utf8Decoder(allowMalformed: true)).join();
      if (resp.statusCode != 200) throw HttpException('HTTP ${resp.statusCode}');
      return jsonDecode(body);
    } finally {
      client.close(force: true);
    }
  }
}
