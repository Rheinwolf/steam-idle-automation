import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_manager.dart';
import 'package:steam_idle_preview/core/catalog.dart';

void main() {
  test('rules are normalized like Python (auto left out, every clamped)', () {
    expect(
        normalizeCacheRules({
          'steam_catalog': {'unit': 'HOURS', 'every': '6'},
          'free_cache': {'unit': 'auto'},
          'prices_cache': {'unit': 'days', 'every': 5000},
          'unknown': {'unit': 'never'},
          'store_tags_cache': {'unit': 'weird', 'every': 3},
        }),
        {
          'steam_catalog': {'unit': 'hours', 'every': 6},
          'prices_cache': {'unit': 'days', 'every': kCacheEveryMax},
        });
    expect(normalizeCacheStorage('MEMORY'), kCacheStorageMemory);
    expect(normalizeCacheStorage('x'), kCacheStorageFile);
  });

  test('floors protect Steam, never/auto have no interval', () {
    expect(cacheIntervalSeconds('steam_catalog', const CacheRule('minutes', 1)), 3600);
    expect(cacheIntervalSeconds('prices_cache', const CacheRule('minutes', 1)), 15 * 60);
    expect(cacheIntervalSeconds('prices_cache', const CacheRule('hours', 2)), 7200);
    expect(cacheIntervalSeconds('prices_cache', const CacheRule()), isNull);
    expect(cacheIntervalSeconds('prices_cache', const CacheRule(kCacheUnitNever)), isNull);
    expect(catalogRefreshAfter(const CacheRule()), 24 * 3600.0);
    expect(catalogRefreshAfter(const CacheRule(kCacheUnitNever)), isNull);
    expect(catalogRefreshAfter(const CacheRule('days', 2)), 2 * 86400.0);
    expect(cacheMaxAge(const CacheRule(kCacheUnitNever)), double.infinity);
    expect(cacheMaxAge(const CacheRule()), isNull);
    expect(cacheMaxAge(const CacheRule('hours', 3)), 3 * 3600.0);
  });

  test('due only when complete, idle and counted', () {
    const rule = CacheRule('hours', 1);
    expect(cacheIsDue('prices_cache', rule, 1000, now: 1000 + 3600), isTrue);
    expect(cacheIsDue('prices_cache', rule, 1000, now: 1000 + 3599), isFalse);
    expect(cacheIsDue('prices_cache', rule, 0, now: 99999), isFalse); // 0 = start counting now
    expect(cacheIsDue('prices_cache', rule, 1000, busy: true, now: 99999), isFalse);
    expect(cacheIsDue('steam_catalog', rule, 1000, complete: false, now: 99999), isFalse);
    expect(
        dueCaches({'prices_cache': rule.toJson(), 'store_tags_cache': {'unit': 'never'}},
            {'prices_cache': 1000, 'store_tags_cache': 1}, now: 99999),
        ['prices_cache']);
  });

  test('sizes, ages and the catalog price list', () {
    expect(describeBytes(512), '512 B');
    expect(describeBytes(1536), '1.5 KB');
    expect(describeBytes(30 * 1024 * 1024), '30.0 MB');
    expect(cacheAgeText(0), '');
    expect(cacheAgeText(100, now: 160), '60 s');
    expect(cacheAgeText(0.5, now: 0.5 + 7200), '2 h');
    expect(cacheAgeText(1, now: 1 + 3 * 86400), '3 d');
    final apps = {
      5: CatalogApp(kind: 0, price: 999),
      3: CatalogApp(kind: 4, price: 199),
      7: CatalogApp(kind: 0, free: true),
      9: CatalogApp(kind: kCatKindNoStore, price: 500),
      11: CatalogApp(price: 100), // details not asked yet
    };
    expect(catalogPriceApps(apps, [3]), [5, 3]); // unknown prices first
  });
}
