import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_manager.dart';

void main() {
  test('v3.8.9: profile answers stay fresh at least 7 days, whatever the rule says', () {
    const sixHours = CacheRule('hours', 6);
    expect(cacheMaxAge(sixHours), 6 * 3600.0, reason: 'without a cache name the rule counts as it is');
    expect(cacheMaxAge(sixHours, 'profile_features_cache'), kProfileMinAgeSeconds.toDouble());
    expect(cacheMaxAge(const CacheRule('days', 30), 'profile_features_cache'), 30 * 86400.0);
    expect(cacheMaxAge(sixHours, 'prices_cache'), 6 * 3600.0, reason: 'other caches keep their rule');
    expect(cacheMaxAge(const CacheRule('never'), 'profile_features_cache'), double.infinity);
    expect(cacheMaxAge(const CacheRule(), 'profile_features_cache'), isNull, reason: 'auto = the cache decides');
  });

  test('v3.8.9: scope and page delay are normalized like Python', () {
    expect(normalizeProfileScope('library'), 'library');
    expect(normalizeProfileScope(' CATALOG '), 'catalog');
    expect(normalizeProfileScope('everything'), 'catalog');
    expect(normalizeProfileScope(null), 'catalog');
    expect(normalizeProfilePageDelay(3), 3.0);
    expect(normalizeProfilePageDelay('2,5'), 2.5);
    expect(normalizeProfilePageDelay(0.1), kProfilePageDelayMin);
    expect(normalizeProfilePageDelay(999), kProfilePageDelayMax);
    expect(normalizeProfilePageDelay('nan'), 2.0);
    expect(normalizeProfilePageDelay('abc'), 2.0);
  });

  test('v3.8.9: on-demand caches are the ones without a scan of their own', () {
    expect(kCacheOnDemand, containsAll(['appdetails_cache', 'store_tags_cache', 'license_kinds_cache']));
    expect(kCacheOnDemand.contains('profile_features_cache'), isFalse);
  });
}
