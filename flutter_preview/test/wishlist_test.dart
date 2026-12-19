import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/wishlist.dart';

const items = {
  'response': {
    'store_items': [
      {'appid': 440, 'name': 'Team Fortress 2', 'is_free': true},
      {
        'appid': 1091500,
        'name': 'Cyberpunk 2077',
        'best_purchase_option': {
          'final_price_in_cents': '1799',
          'original_price_in_cents': '5999',
          'formatted_final_price': '17,99€',
          'formatted_original_price': '59,99€',
          'discount_pct': 70,
          'active_discounts': [
            {'discount_end_date': 1799085600}
          ],
        },
      },
      {
        'appid': 620,
        'name': 'Portal 2',
        'best_purchase_option': {'final_price_in_cents': '969', 'formatted_final_price': '9,69€', 'discount_pct': 0},
      },
      {
        'appid': 10,
        'name': 'Counter-Strike',
        'best_purchase_option': {
          'final_price_in_cents': '409',
          'original_price_in_cents': '819',
          'formatted_final_price': '4,09€',
          'discount_pct': 50,
        },
      },
    ],
  },
};

void main() {
  test('parses wishlist and store prices', () {
    final w = Wishlist.parseWishlist({
      'response': {
        'items': [
          {'appid': 10, 'priority': 1},
          {'appid': 10},
          {'appid': 620}
        ]
      }
    });
    expect(w.map((i) => i.appid), [10, 620]);
    final p = Wishlist.parseItems(items);
    expect(p[1091500]!.finalCents, 1799);
    expect(p[1091500]!.discountEnd, 1799085600);
    expect(p[440]!.priceText, 'Free');
    expect(p[620]!.onSale, isFalse);
  });

  test('deal rules and once-per-price reporting', () {
    final p = Wishlist.parseItems(items);
    expect(Wishlist.isDeal(p[1091500]!, 80, 0), isFalse);
    expect(Wishlist.isDeal(p[1091500]!, 80, 18), isTrue);
    expect(Wishlist.isDeal(p[620]!, 0, 20), isFalse);
    final (fresh, rep) = Wishlist.newDeals(p.values.toList(), {}, 50, 0);
    expect(fresh.map((i) => i.appid), [1091500, 10]);
    final (again, _) = Wishlist.newDeals(p.values.toList(), rep, 50, 0);
    expect(again, isEmpty);
  });

  test('prices are fetched in batches of 50', () async {
    final urls = <Uri>[];
    final got = await Wishlist.fetchPrices(List.generate(60, (i) => i + 1), 'DE', get: (u) async {
      urls.add(u);
      return items;
    }, pause: Duration.zero);
    expect(urls.length, 2);
    expect(Uri.decodeQueryComponent(urls.first.query), contains('"country_code":"DE"'));
    expect(got.containsKey(10), isTrue);
  });

  test('alerts file roundtrip (same format as Python)', () async {
    final dir = await Directory.systemTemp.createTemp('wish');
    addTearDown(() => dir.delete(recursive: true));
    await Wishlist.saveAlerts(dir.path, {10: 409}, 1000);
    final (rep, last) = await Wishlist.loadAlerts(dir.path);
    expect(rep, {10: 409});
    expect(last, 1000);
    expect(Wishlist.isDue(0, 6, now: 6 * 3600), isTrue);
    expect(Wishlist.isDue(0, 0), isFalse);
  });

  test('normalizers', () {
    expect(Wishlist.countryFromLocale('de_DE'), 'DE');
    expect(Wishlist.countryFromLocale('C'), 'US');
    expect(Wishlist.normalizeCountry(' de '), 'DE');
    expect(Wishlist.normalizePrice('4,99'), 4.99);
    expect(Wishlist.normalizeDiscount('150'), 100);
  });
}
