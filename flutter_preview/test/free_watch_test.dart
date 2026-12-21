import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/free_watch.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

String _row(int appid, String name) =>
    '<a href="https://store.steampowered.com/app/$appid/" class="search_result_row ds_collapse_flag" '
    'data-ds-appid="$appid"><span class="title">$name</span></a>';

PreviewFreePackage _pkg(int appid, {int subid = 0}) =>
    PreviewFreePackage(appid: appid, subid: subid, name: 'App $appid', achievements: -1, isDemo: false);

void main() {
  test('search asks only for discounted free items', () {
    final q = FreeWatch.queryParams();
    expect(q['maxprice'], 'free');
    expect(q['specials'], '1');
  });

  test('findGiveaways parses rows and stops after the last page', () async {
    final uris = <Uri>[];
    final items = await FreeWatch.findGiveaways(fetch: (uri) async {
      uris.add(uri);
      return jsonEncode({'total_count': 2, 'results_html': _row(10, 'Alpha &amp; Co') + _row(20, 'Beta')});
    });
    expect(items.map((e) => e.appid), [10, 20]);
    expect(items.first.name, 'Alpha & Co');
    expect(uris, hasLength(1));
    expect(uris.single.queryParameters['specials'], '1');
  });

  test('selectNew leaves out owned, claimed and skipped', () {
    final fresh = FreeWatch.selectNew(
      [_pkg(1), _pkg(2), _pkg(3, subid: 33), _pkg(4), _pkg(5)],
      claimedAppIds: {2},
      claimedSubIds: {33},
      skippedKeys: {'app:4'},
      ownedAppIds: {5},
    );
    expect(fresh.map((e) => e.appid), [1]);
  });

  test('state: due, remember, round trip (same file format as Python)', () async {
    final st = FreeWatchState();
    expect(st.isDue(0, now: 1000), isFalse);
    expect(st.isDue(6, now: 100000), isTrue);
    final fresh = st.remember([_pkg(1), _pkg(2)], {'app:1': 'ok'}, now: 50000);
    expect(fresh, hasLength(2));
    expect(st.isDue(6, now: 50000 + 3600), isFalse);
    expect(st.isDue(6, now: 50000 + 6 * 3600), isTrue);
    expect(st.remember([_pkg(1)], {}, now: 60000), isEmpty);
    expect(st.history.last['result'], 'ok');

    final dir = await Directory.systemTemp.createTemp('fw');
    try {
      await st.save(dir.path);
      final raw = jsonDecode(await File('${dir.path}/free_watch.json').readAsString()) as Map;
      expect(raw.keys, containsAll(['last_check', 'seen', 'history']));
      final back = await FreeWatchState.load(dir.path);
      expect(back.lastCheck, 60000);
      expect(back.seen, ['app:1', 'app:2']);
      await File('${dir.path}/claimed_free.json').writeAsString(
          jsonEncode({'appids': [7], 'subids': [8], 'skipped': {'app:9': {}}}));
      final c = await FreeWatch.loadClaimed(dir.path);
      expect(c.apps, {7});
      expect(c.subs, {8});
      expect(c.skipped, {'app:9'});
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await dir.delete(recursive: true);
    }
  });

  test('hours are clamped', () {
    expect(FreeWatch.normalizeHours('6'), 6);
    expect(FreeWatch.normalizeHours('-1'), 0);
    expect(FreeWatch.normalizeHours('999'), FreeWatch.hoursMax);
    expect(FreeWatch.normalizeHours('x'), 0);
  });
}
