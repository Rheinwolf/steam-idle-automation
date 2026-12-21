import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/profile_features.dart';

const _limited = '<div id="category_block"><img src="x/ico_learning_about_game.png">'
    '<div class="label">Steam is learning about this game</div></div>';
const _full = '<div class="apphub_AppName">X</div><div id="category_block">Single-player</div>';

void main() {
  test('status rules', () {
    // v3.5.6: cards are no shortcut ("Deuterium Wars" has cards and is limited)
    expect(pfStatusFromStoreItem({'success': 1, 'visible': true, 'categories': {'feature_categoryids': [22, 29]}}), isNull);
    expect(pfParseStorePage('<div class="label">Profile Features Limited&nbsp;</div>', finalUrl: '/app/5/x', appid: 5),
        kPfLimited);
    expect(pfStatusFromStoreItem({'success': 1, 'visible': true, 'categories': {'feature_categoryids': [22]}}), isNull);
    expect(pfStatusFromStoreItem({'success': 2}), kPfUnknown);
    expect(pfStatusFromStoreItem(null), kPfUnknown);
    expect(pfParseStorePage(_limited, finalUrl: '/app/5/x', appid: 5), kPfLimited);
    expect(pfParseStorePage(_full, finalUrl: 'https://store.steampowered.com/app/5/x', appid: 5), kPfFull);
    expect(pfParseStorePage(_full, finalUrl: 'https://store.steampowered.com/', appid: 5), kPfUnknown);
  });

  test('counts like the Steam profile', () {
    final c = pfSteamCounts([(1, 10, 10), (2, 5, 20), (3, 50, 50), (4, 0, -1), (5, 3, 3)],
        {1: kPfFull, 2: kPfFull, 3: kPfLimited, 5: kPfUnknown});
    expect([c.unlocked, c.total, c.perfect, c.games, c.limited, c.unknown, c.unchecked], [18, 33, 2, 3, 1, 1, 0]);
  });

  test('scan uses the cheapest source, caches, same file format as Python', () async {
    final dir = Directory.systemTemp.createTempSync('pf');
    final path = '${dir.path}/$kPfCacheFile';
    final cache = ProfileFeaturesCache.load(path);
    final pages = <int>[];
    final prog = await pfScan({9: 500, 10: 20, 11: 30, 12: 40}, cache,
        fetchItems: (ids) async => {
              10: {'success': 1, 'visible': true, 'categories': {'feature_categoryids': [29]}},
              11: {'success': 1, 'visible': true},
              12: {'success': 1, 'visible': true},
            },
        fetchPage: (id) async {
          pages.add(id);
          return id == 11 ? kPfLimited : kPfFull;
        },
        sleep: (_) async {});
    expect([prog.checked, prog.total, prog.running], [4, 4, false]);
    expect(pages, [10, 11, 12]); // 9 is not on the store; >100 achievements is no shortcut
    final again = ProfileFeaturesCache.load(path);
    expect(again.statuses(), {9: kPfUnknown, 10: kPfFull, 11: kPfLimited, 12: kPfFull});
    final (todo, needed) = pfPlan({9: 500, 10: 20, 11: 30, 12: 40}, again);
    expect(todo, isEmpty);
    expect(needed, 4);
    // Old caches (no version) forget their "counts" answers once; the rest stays.
    // v3.7.4: an old JSON file is taken over only while steam_cache.db has no such cache yet.
    CacheStore.delete(path);
    File(path).writeAsStringSync('{"apps": {"1": {"status": "full", "checked_at": 9999999999}, '
        '"2": {"status": "limited", "checked_at": 9999999999}}}');
    expect(ProfileFeaturesCache.load(path).statuses(), {2: kPfLimited});
    // Python writes checked_at as a float: still read.
    CacheStore.delete(path);
    File(path).writeAsStringSync('{"apps": {"7": {"status": "limited", "checked_at": 1797727779.5}}}');
    expect(ProfileFeaturesCache.load(path).peek(7), kPfLimited);
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    dir.deleteSync(recursive: true);
  });

  test('throttling waits and asks again', () async {
    var n = 0;
    final waits = <Duration>[];
    final cache = ProfileFeaturesCache(null);
    await pfScan({7: 12}, cache, fetchItems: (_) async => null, fetchPage: (id) async {
      n++;
      if (n == 1) throw PfThrottled();
      return kPfLimited;
    }, sleep: (d) async => waits.add(d));
    expect(cache.peek(7), kPfLimited);
    expect(waits, contains(kPfThrottlePause));
  });

  test('v3.5.6: start over deletes the cache and side files, detached cache stays quiet', () {
    final dir = Directory.systemTemp.createTempSync('pf_restart');
    try {
      final path = '${dir.path}${Platform.pathSeparator}$kPfCacheFile';
      final cache = ProfileFeaturesCache(path)..put(10, kPfLimited);
      cache.save();
      File('$path.bak').writeAsStringSync('{}');
      File('$path.123.abcd.tmp').writeAsStringSync('{}');
      File('${dir.path}${Platform.pathSeparator}config.json').writeAsStringSync('{}');
      expect(pfDeleteCache(path), greaterThanOrEqualTo(1)); // v3.7.4: the cache row + old side files
      expect(File(path).existsSync(), isFalse);
      expect(CacheStore.exists(path), isFalse);
      expect(
          dir.listSync().map((e) => e.uri.pathSegments.last).where((n) => !n.startsWith(CacheStore.dbName)).toList(),
          ['config.json']);
      expect(pfDeleteCache(path), 0);
      cache.detach();
      cache.put(11, kPfFull);
      cache.save();
      expect(CacheStore.exists(path), isFalse);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      dir.deleteSync(recursive: true);
    }
  });

  test('v3.5.6: summary and remaining time', () {
    final s = pfSummarize({1: 500, 2: 20, 3: 20, 4: 20, 5: 0, 6: null}, {1: kPfFull, 2: kPfLimited, 3: kPfUnknown});
    expect([s.full, s.limited, s.unknown, s.open], [1, 1, 1, 1]);
    expect([s.checked, s.total], [3, 4]);
    expect(pfRemainingSeconds(0), 0);
    expect(pfRemainingSeconds(120), closeTo(300, 0.001));
  });
}
