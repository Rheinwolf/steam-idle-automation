import 'dart:convert';

import 'bundles.dart';
import 'event_helper.dart' show EvHttp, evHttp;
import 'other_device.dart' show odTokenFromLogin;

/// v4.5.4: Marked games and packs together into the Steam cart – same rules as `cart.py` in the Python app.
///
/// The app only fills the cart. Paying is not built in anywhere: the last step is always the person's
/// own click on Steam's page.
const String kCartApp = 'app';
const String kCartUrl = 'https://store.steampowered.com/cart/';
const String kCartInSteam = 'steam://openurl/$kCartUrl';

/// [kind] (login, busy, network, changed) says what to tell the person; [detail] never holds an address or the login.
class CartError implements Exception {
  const CartError(this.kind, [this.detail = '']);
  final String kind, detail;
  @override
  String toString() => 'CartError($kind $detail)';
}

class CartMark {
  const CartMark(this.kind, this.id, this.name, this.price);
  CartMark.pack(BdPack p) : this(p.kind, p.id, p.name, p.price);
  final String kind, name;
  final int id;
  final int price; // cents as the list showed them, below 0 = unknown
  String get key => '$kind:$id';
}

/// What is marked, in the order it was marked.
class CartMarks {
  final Map<String, CartMark> _marks = {};
  int get length => _marks.length;
  bool has(String key) => _marks.containsKey(key);
  List<CartMark> get all => List.of(_marks.values);
  int get total => _marks.values.fold(0, (s, m) => s + (m.price > 0 ? m.price : 0));

  void set(Iterable<CartMark> marks) {
    for (final m in marks) {
      _marks.putIfAbsent(m.key, () => m);
    }
  }

  void toggle(CartMark m) => _marks.remove(m.key) ?? _marks.putIfAbsent(m.key, () => m);
  void drop(Iterable<String> keys) => keys.toList().forEach(_marks.remove);
  void clear() => _marks.clear();
}

/// What really goes into the cart: a package or a bundle, at today's price.
class CartLine {
  const CartLine(this.mark, this.kind, this.id, this.price);
  final CartMark mark;
  final String kind;
  final int id, price;
  String get key => '$kind:$id';
  bool get dearer => mark.price >= 0 && mark.price < price;
}

class CartPlan {
  final List<CartLine> lines = [];

  /// The mark and why it stays out: owned, free, soon, gone, in_cart, in_bundle, limit.
  final List<(CartMark, String)> leftOut = [];
  int get total => lines.fold(0, (s, x) => s + x.price);
}

/// Package and cents: the cheapest way to buy only this app. Bundles and subscriptions do not count.
(int, int)? _appOption(Map item) {
  final options = item['purchase_options'];
  (int, int)? best;
  for (final o in options is List && options.isNotEmpty ? options : [item['best_purchase_option']]) {
    if (o is! Map || bdInt(o['packageid']) == 0 || o['requires_shipping'] == true) continue;
    if (!const [null, '', 'default'].contains(o['package_group'])) continue;
    final price = bdInt(o['final_price_in_cents'], -1), package = bdInt(o['packageid']);
    if (price < 0) continue;
    if (best == null || price < best.$2 || (price == best.$2 && package < best.$1)) best = (package, price);
  }
  return best;
}

/// Ask Steam for today's price of every mark.
Future<CartPlan> cartCheck(List<CartMark> marks,
    {Set<int> owned = const {},
    Set<String> inCart = const {},
    int limit = 200,
    EvHttp http = bdHttp,
    String language = 'english',
    String country = 'DE'}) async {
  const names = {kCartApp: 'appid', kSub: 'packageid', kBundle: 'bundleid'};
  final items = <String, Map>{};
  for (var i = 0; i < marks.length; i += 100) {
    final List<Map> answer;
    try {
      answer = await bdFetchItems([for (final m in marks.skip(i).take(100)) {names[m.kind]!: m.id}],
          http: http, language: language, country: country, data: const {'include_all_purchase_options': true});
    } on BdError catch (e) {
      throw CartError(e.text.contains('429') || e.text.contains('HTTP 5') ? 'busy' : 'network', e.text);
    }
    for (final item in answer) {
      final kind = const {0: kCartApp, 1: kSub, 2: kBundle}[bdInt(item['item_type'], -1)];
      items['$kind:${bdInt(item['id'] ?? item['appid'])}'] = item;
    }
  }
  final plan = CartPlan();
  final taken = {...inCart};
  final inside = {
    for (final m in marks)
      if (m.kind != kCartApp && items[m.key]?['included_appids'] is List)
        for (final a in items[m.key]!['included_appids'] as List) bdInt(a),
  };
  for (final m in marks) {
    final item = items[m.key];
    var why = '';
    CartLine? line;
    if (m.kind == kCartApp && owned.contains(m.id)) {
      why = 'owned';
    } else if (item == null || bdInt(item['success']) != 1) {
      why = 'gone';
    } else if (m.kind == kCartApp && inside.contains(m.id)) {
      why = 'in_bundle';
    } else if (m.kind == kCartApp) {
      final option = _appOption(item);
      if (item['is_free'] == true || option?.$2 == 0) {
        why = 'free';
      } else if (option == null) {
        why = item['is_coming_soon'] == true ? 'soon' : 'gone';
      } else {
        line = CartLine(m, kSub, option.$1, option.$2);
      }
    } else {
      final option = item['best_purchase_option'];
      final price = option is Map ? bdInt(option['final_price_in_cents'], -1) : -1;
      why = price > 0 ? '' : (price == 0 ? 'free' : 'gone');
      line = CartLine(m, m.kind, m.id, price);
    }
    if (why.isEmpty) why = taken.contains(line!.key) ? 'in_cart' : (plan.lines.length >= limit ? 'limit' : '');
    if (why.isNotEmpty) {
      plan.leftOut.add((m, why));
    } else {
      plan.lines.add(line!);
      taken.add(line.key);
    }
  }
  return plan;
}

/// The cart of the signed-in account; it is the same one in the browser and in Steam.
class CartClient {
  CartClient(this.loginSecure, {this.country = 'DE', this.http = evHttp});
  final String loginSecure, country;
  final EvHttp http;

  bool get signedIn => loginSecure.trim().isNotEmpty;

  Future<Map> _call(String method, Map<String, Object> message, {bool post = false}) async {
    final token = odTokenFromLogin(loginSecure);
    if (token.isEmpty) throw CartError('login', signedIn ? 'signed out' : 'no login');
    final body = {'input_json': jsonEncode(message)};
    final uri = Uri.https('api.steampowered.com', '/IAccountCartService/$method/v1/', {'access_token': token, if (!post) ...body});
    final int code, result;
    final String text;
    try {
      (code, text, result) = await http(uri, post ? Uri(queryParameters: body).query : null);
    } on Exception catch (e) {
      throw CartError('network', '${e.runtimeType}'); // never the address: it holds the login
    }
    if (code == 401 || code == 403) throw CartError('login', '$code');
    if (code >= 300) throw CartError(code == 429 || code >= 500 ? 'busy' : 'changed', '$code');
    if (result > 1) {
      throw CartError(
          const {5, 15, 21, 26, 27, 65}.contains(result)
              ? 'login'
              : const {10, 16, 20, 25, 84}.contains(result)
                  ? 'busy'
                  : 'changed',
          '$method $result');
    }
    try {
      return (jsonDecode(text) as Map)['response'] as Map;
    } catch (_) {
      throw CartError('changed', method);
    }
  }

  /// What lies in the cart now, as `sub:…` and `bundle:…`.
  Future<Set<String>> content() async {
    final cart = (await _call('GetCart', {'user_country': country}))['cart'];
    final lines = cart is Map ? cart['line_items'] : null;
    return {
      for (final x in lines is List ? lines : const [])
        if (x is Map && bdInt(x['bundleid']) > 0)
          '$kBundle:${bdInt(x['bundleid'])}'
        else if (x is Map && bdInt(x['packageid']) > 0)
          '$kSub:${bdInt(x['packageid'])}',
    };
  }

  Future<void> _put(List<CartLine> lines) => _call(
      'AddItemsToCart',
      {
        'user_country': country,
        'items': [
          for (final x in lines)
            {
              x.kind == kBundle ? 'bundleid' : 'packageid': x.id,
              'flags': {'is_gift': false, 'is_private': false},
            },
        ],
      },
      post: true);

  /// Put [lines] into the cart and look afterwards what really lies in it: (done, not accepted).
  ///
  /// One refused item must not keep the others out, so a refused batch is tried again one by one.
  /// After a lost connection nothing is sent twice: the look into the cart decides.
  Future<(List<CartLine>, List<CartLine>)> add(List<CartLine> lines,
      {int batch = 10,
      Duration wait = const Duration(seconds: 1),
      bool Function()? shouldStop,
      void Function(int done, int total)? onProgress}) async {
    final queue = [for (var i = 0; i < lines.length; i += batch) lines.skip(i).take(batch).toList()];
    final sent = <String>{}, tried = <String>{};
    CartError? error;
    while (queue.isNotEmpty && !(shouldStop?.call() ?? false)) {
      final part = queue.removeAt(0);
      tried.addAll(part.map((x) => x.key));
      try {
        await _put(part);
        sent.addAll(part.map((x) => x.key));
        error = null;
      } on CartError catch (e) {
        error = e;
        if (e.kind != 'changed') break;
        if (part.length > 1) {
          final Set<String> there; // a part of it may lie in there already
          try {
            there = await content();
          } on CartError {
            break;
          }
          queue.insertAll(0, [for (final x in part) if (!there.contains(x.key)) [x]]);
        }
      }
      onProgress?.call(sent.length, lines.length);
      if (queue.isNotEmpty) await Future<void>.delayed(wait);
    }
    Set<String> there;
    try {
      there = await content();
    } on CartError {
      if (sent.isEmpty) throw error ?? const CartError('changed', 'cart');
      there = sent; // Steam said yes to these
    }
    final done = [for (final x in lines) if (there.contains(x.key)) x];
    if (error != null && done.isEmpty) throw error;
    return (done, [for (final x in lines) if (tried.contains(x.key) && !there.contains(x.key)) x]);
  }
}
