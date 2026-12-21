import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/free_packages.dart';
import 'package:steam_idle_preview/core/store_userdata.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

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
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });

  // v3.3.5: DLC / mods without their base game (Steam answers a bare HTTP 500).
  test('store page names the base game of DLC and community mods', () {
    const dlc = '<p>This content requires the base game <a href="https://store.steampowered.com/app/201310/">'
        'X3: Albion Prelude</a> on Steam in order to play.</p>';
    const mod = '<div class="game_area_mod_bubble game_area_bubble">\n<p>This community-made mod requires that you own '
        '<a href="https://steamcommunity.com/linkfilter/?u=https%3A%2F%2Fstore.steampowered.com%2Fapp%2F405830%20%2F" '
        'target="_blank">Turok 2: Seeds of Evil</a>.</p></div>';
    expect(parseStoreParent(dlc), (201310, 'X3: Albion Prelude'));
    expect(parseStoreParent(mod), (405830, 'Turok 2: Seeds of Evil'));
    expect(parseStoreParent('<h1>Portal</h1>'), (0, ''));
  });

  test('mod without fullgame and rate-limited appdetails still find the base game', () async {
    final cache = AppDetailsCache(null);
    var pages = 0;
    Future<StoreAppInfo?> mod(int a) async => StoreAppInfo(ok: true, type: 'mod', checkedAt: 9999999999);
    Future<(int, String)?> parent(int a) async {
      pages++;
      return (405830, 'Turok 2: Seeds of Evil');
    }

    final hit = await precheckReason(3753120, <int>{}, cache, mod, fetchParent: parent);
    expect(hit!.$1, kPreBaseGame);
    expect(FreePackagesService.skipCategory(hit.$2), 'base_game');
    expect(await precheckReason(3753120, {405830}, cache, mod, fetchParent: parent), isNull);
    expect(pages, 1); // cached after the first look

    final busy = await precheckReason(483330, <int>{}, AppDetailsCache(null), (a) async => null,
        fetchParent: (a) async => (201310, 'X3: Albion Prelude'), after: true);
    expect(busy!.$1, kPreBaseGame);
    expect(busy.$2, contains('nach Steam-Fehler'));
    expect(FreePackagesService.skipCategory(busy.$2), 'base_game');
  });

  test('a 5xx page with Steam\'s own sentence shows that sentence', () {
    const page = '<div id="error_box">Für dieses Produkt wird das Basisspiel benötigt.</div>';
    final out = FreePackagesService.interpretClaimResponse(500, page);
    expect(out.status, 'skipped');
    expect(out.detail, contains('Basisspiel'));
    expect(FreePackagesService.interpretClaimResponse(500, '').status, 'rate_limited');
  });

  test('3.3.6: free weekend games cost money, free base games are recognised', () {
    final bf = parseAppDetails(5, {
      '5': {'success': true, 'data': {'type': 'game', 'is_free': false,
        'price_overview': {'final': 1749, 'final_formatted': '17,49€', 'discount_percent': 75}}}
    })!;
    expect(bf.priceFinal, 1749);
    expect(paidReason(bf), contains('17,49€'));
    expect(FreePackagesService.skipCategory(paidReason(bf)!), 'paid');
    expect(StoreAppInfo.fromJson(bf.toJson()).priceText, '17,49€');
    expect(paidReason(const StoreAppInfo(ok: true, checkedAt: 0, isFree: true)), isNull);
    expect(paidReason(const StoreAppInfo(ok: true, checkedAt: 0, isFree: false, discount: 100, priceFinal: 0)), isNull);
    expect(paidReason(const StoreAppInfo(ok: true, checkedAt: 0, isFree: false)), isNull);
    expect(baseGameIsFree(const StoreAppInfo(ok: true, checkedAt: 0, isFree: true)), isTrue);
    expect(baseGameIsFree(const StoreAppInfo(ok: true, checkedAt: 0, isFree: false, priceFinal: 999)), isFalse);
    expect(baseAppIdFromReason('Braucht das Basisspiel Simutrans (AppID 434520) – vorab geprüft'), 434520);
    expect(baseAppIdFromReason('Kein kostenloser SubID'), isNull);
  });
}
