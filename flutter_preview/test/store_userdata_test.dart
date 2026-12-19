import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/free_packages.dart';
import 'package:steam_idle_preview/core/store_userdata.dart';

void main() {
  const userdata = {
    'rgWishlist': [10, 20],
    'rgOwnedPackages': [500, '501'],
    'rgOwnedApps': [1, 2, 3],
    'rgIgnoredApps': {'30': 0, '31': 0},
    'rgIgnoredPackages': {'777': 0},
  };

  test('userdata is parsed into sets', () {
    final ud = parseStoreUserData(userdata)!;
    expect(ud.ownedApps, {1, 2, 3});
    expect(ud.ownedSubs, {500, 501});
    expect(ud.wishlist, {10, 20});
    expect(ud.ignoredApps, {30, 31});
    expect(ud.ignoredSubs, {777});
    expect(parseStoreUserData({'success': 1}), isNull);
    expect(parseStoreUserData({'rgOwnedApps': [], 'rgOwnedPackages': [], 'rgWishlist': []})!.isEmpty, isTrue);
  });

  test('ignore list and wishlist filters', () {
    final ud = parseStoreUserData(userdata)!;
    expect(listFilterReason(30, 0, ud, skipIgnored: true, onlyWishlist: false)!.$1, kFilterIgnored);
    expect(listFilterReason(0, 777, ud, skipIgnored: true, onlyWishlist: false)!.$1, kFilterIgnored);
    expect(listFilterReason(30, 0, ud, skipIgnored: false, onlyWishlist: false), isNull);
    expect(listFilterReason(40, 0, ud, skipIgnored: true, onlyWishlist: true)!.$1, kFilterNotWishlist);
    expect(listFilterReason(10, 0, ud, skipIgnored: true, onlyWishlist: true), isNull);
    expect(listFilterReason(30, 0, null, skipIgnored: true, onlyWishlist: true), isNull);
  });

  test('appdetails and pre-check', () async {
    final info = parseAppDetails(55, {
      '55': {
        'success': true,
        'data': {'type': 'dlc', 'fullgame': {'appid': '50', 'name': 'Base'}}
      }
    })!;
    expect([info.ok, info.type, info.parent, info.parentName], [true, 'dlc', 50, 'Base']);
    expect(parseAppDetails(56, {'56': {'success': false}})!.ok, isFalse);

    final cache = AppDetailsCache(null);
    var calls = 0;
    Future<StoreAppInfo?> fetch(int a) async {
      calls++;
      return StoreAppInfo(ok: true, type: 'dlc', parent: 50, parentName: 'Base',
          checkedAt: DateTime.now().millisecondsSinceEpoch ~/ 1000);
    }

    final hit = await precheckReason(55, <int>{}, cache, fetch);
    expect(hit!.$1, kPreBaseGame);
    expect(FreePackagesService.skipCategory(hit.$2), 'base_game');
    expect(await precheckReason(55, {50}, cache, fetch), isNull);
    expect(calls, 1); // second call came from the cache
    final gone = await precheckReason(60, <int>{}, cache,
        (a) async => StoreAppInfo(ok: false, checkedAt: DateTime.now().millisecondsSinceEpoch ~/ 1000));
    expect(gone!.$1, kPreUnavailable);
    expect(FreePackagesService.skipCategory(gone.$2), 'rejected');
    expect(await precheckReason(61, <int>{}, cache, (a) async => null), isNull);
  });

  test('appdetails cache survives a restart', () async {
    final tmp = await Directory.systemTemp.createTemp('sia_appdet');
    try {
      final path = '${tmp.path}${Platform.pathSeparator}appdetails_cache.json';
      final c = AppDetailsCache.load(path);
      c.put(70, StoreAppInfo(ok: true, type: 'game', checkedAt: DateTime.now().millisecondsSinceEpoch ~/ 1000));
      c.save();
      expect(AppDetailsCache.load(path).get(70)!.type, 'game');
    } finally {
      await tmp.delete(recursive: true);
    }
  });
}
