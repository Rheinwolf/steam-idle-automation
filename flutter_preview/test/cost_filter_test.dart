import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/store_userdata.dart';

Map<String, Object> _d(int appid, Map<String, Object> data) => {
      '$appid': {'success': true, 'data': data}
    };

void main() {
  test('free to play vs. giveaway', () {
    final f2p = parseAppDetails(10, _d(10, {'type': 'game', 'is_free': true}), now: 1)!;
    final promo = parseAppDetails(20, _d(20, {
      'type': 'game',
      'is_free': false,
      'price_overview': {'discount_percent': 100}
    }), now: 1)!;
    expect(f2p.isFree, isTrue);
    expect(promo.discount, 100);
    expect(costFilterReason(f2p, onlyPromos: true, includeDemos: true)!.$1, kFilterPermanentFree);
    expect(costFilterReason(promo, onlyPromos: true, includeDemos: true), isNull);
    expect(costFilterReason(f2p, onlyPromos: false, includeDemos: true), isNull);
  });

  test('demos off, unknown never filters, cache round trip', () {
    final demo = parseAppDetails(30, _d(30, {'type': 'demo', 'is_free': true}), now: 1)!;
    expect(costFilterReason(demo, onlyPromos: false, includeDemos: false)!.$1, kFilterDemo);
    expect(costFilterReason(null, onlyPromos: true, includeDemos: false), isNull);
    final back = StoreAppInfo.fromJson(demo.toJson());
    expect(back.isFree, isTrue);
    expect(back.type, 'demo');
  });
}
