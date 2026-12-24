import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/eta.dart';
import 'package:steam_idle_preview/core/price_target.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

PreviewGame _g(int id, double hours) => PreviewGame(
    appid: id, name: 'G$id', playtimeMinutes: hours * 60, targetMinutes: 0, achUnlocked: 0, achTotal: -1);

void main() {
  tearDown(PriceTarget.clear);

  test('target hours match the Python app', () {
    expect(PriceTarget.targetHours(0.49), closeTo(98.0167, 0.001));
    expect(PriceTarget.targetHours(1.79), closeTo(358.0167, 0.001));
    expect(PriceTarget.targetHours(1.50, 0.01), closeTo(100.0167, 0.001));
    expect(PriceTarget.targetHours(59.99, 0, 500), 500);
    expect(PriceTarget.targetHours(0), isNull);
  });

  test('price sources and own prices', () {
    final s = StorePrice(finalCents: 179, regularCents: 299, lowestCents: 89);
    expect(PriceTarget.choosePrice(1, s, {}, 'regular'), 2.99);
    expect(PriceTarget.choosePrice(1, s, {}, 'current'), 1.79);
    expect(PriceTarget.choosePrice(1, s, {}, 'lowest'), 0.89);
    expect(PriceTarget.choosePrice(1, s, {}, 'own'), isNull);
    expect(PriceTarget.choosePrice(1, s, {1: 0.5}, 'current'), 0.5);
    expect(PriceTarget.choosePrice(1, StorePrice(free: true), {}, 'regular'), isNull);
  });

  test('parse price and csv', () {
    expect(PriceTarget.parsePrice('1,79 €'), 1.79);
    expect(PriceTarget.parsePrice(r'$0.49'), 0.49);
    expect(PriceTarget.parsePrice('1.234,50'), 1234.5);
    final (found, bad) = PriceTarget.parseCsv('appid;price\n2835570;1,79\nThe Village;0,49\nnonsense\n', {'The Village': 7});
    expect(found, {2835570: 1.79, 7: 0.49});
    expect(bad.length, 1);
  });

  test('refresh uses Steam and IsThereAnyDeal, then the cache', () async {
    final dir = await Directory.systemTemp.createTemp('pt');
    var calls = 0;
    Future<Object?> fetch(Uri url, {String? body}) async {
      calls++;
      if (url.path.contains('GetItems')) {
        return {
          'response': {
            'store_items': [
              {'appid': 10, 'best_purchase_option': {'final_price_in_cents': '179', 'original_price_in_cents': '299'}},
              {'appid': 11, 'is_free': true},
            ]
          }
        };
      }
      if (url.path.contains('lookup')) return {'app/10': 'gid-10', 'app/11': null};
      expect(url.queryParameters['shops'], '61');
      expect(jsonDecode(body!), ['gid-10']);
      return [
        {
          'id': 'gid-10',
          'lows': [
            {'shop': {'id': 61}, 'price': {'amountInt': 89}}
          ]
        }
      ];
    }

    final cache = await PriceTarget.refreshPrices([10, 11], dir.path,
        source: 'lowest', itadKey: 'k', fetch: fetch, now: 1000);
    expect(cache[10]!.regularCents, 299);
    expect(cache[10]!.lowestCents, 89);
    expect(cache[11]!.free, isTrue);
    final n = calls;
    final again = await PriceTarget.refreshPrices([10, 11], dir.path, source: 'regular', fetch: fetch, now: 2000);
    expect(calls, n);
    expect(again[10]!.lowestCents, 89);
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    await dir.delete(recursive: true);
  });

  test('price mode gives every game its own target', () {
    const cfg = AppConfig(targetMode: 'price', hoursPerGame: 0);
    PriceTarget.setTargets({1: 98.0, 2: 358.0, 3: null});
    expect(RunControl.isPlaytimeDone({}, 1, 98.5 * 60, cfg), isTrue);
    expect(RunControl.isPlaytimeDone({}, 2, 10 * 60, cfg), isFalse);
    expect(EtaEngine.runSecondsForGame(_g(2, 10), cfg), closeTo((358 - 10 + 0.1) * 3600, 1));
    expect(EtaEngine.runSecondsForGame(_g(3, 0), cfg), 0);
    expect(EtaEngine.isEndlessPlaytime(cfg), isFalse);
    final next = RunControl.nextPlaytimeGames([_g(2, 10), _g(3, 0)], 5, (_) => false, cfg: cfg);
    expect(next.map((g) => g.appid), [2]);
    expect(PriceTarget.targetMinutesFor(2, cfg), 358 * 60);
    const hours = AppConfig(skipAboveHours: 26);
    expect(PriceTarget.targetHoursFor(2, hours), 26);
  });

  test('combo mode: priced games by price, the rest by the fixed target', () {
    const cfg = AppConfig(targetMode: 'combo', hoursPerGame: 0, skipAboveHours: 2);
    expect(PriceTarget.normalizeMode('combo'), PriceTarget.modeCombo);
    expect(PriceTarget.usesPrices(cfg.targetMode), isTrue);
    // prices not loaded yet: nothing has a target
    expect(PriceTarget.lacksPrice(3, cfg), isTrue);
    PriceTarget.setTargets({1: 98.0, 3: null});
    expect(PriceTarget.targetHoursFor(1, cfg), 98.0);
    expect(PriceTarget.targetHoursFor(3, cfg), 2.0);
    expect(PriceTarget.lacksPrice(3, cfg), isFalse);
    expect(RunControl.isPlaytimeDone({}, 3, 2.5 * 60, cfg), isTrue);
    expect(RunControl.isPlaytimeDone({}, 1, 10 * 60, cfg), isFalse);
    expect(EtaEngine.runSecondsForGame(_g(3, 0.5), cfg), closeTo((2 - 0.5 + 0.1) * 3600, 1));
    expect(EtaEngine.isEndlessPlaytime(cfg), isFalse);
    // fixed target 0: only games with a price are idled
    const noFree = AppConfig(targetMode: 'combo', hoursPerGame: 0, skipAboveHours: 0);
    expect(PriceTarget.lacksPrice(3, noFree), isTrue);
    expect(PriceTarget.lacksPrice(1, noFree), isFalse);
  });
}
