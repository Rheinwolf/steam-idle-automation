import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/license_cleanup.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

const _page = '''
<script>g_sessionID = "abcdef0123456789abcdef01";</script>
<table class="account_table">
<tr><th>Date</th><th>Item</th><th>Acquisition method</th></tr>
<tr>
  <td class="license_date_col">17 Dec, 2026</td>
  <td>
    <div class="free_license_remove_link"><a href="javascript:RemoveFreeLicense( 12345, 'Alpha &amp; Co' );">Remove</a></div>
    Alpha &amp; Co
  </td>
  <td class="license_acquisition_col">Complimentary</td>
</tr>
<tr><td class="license_date_col">1 Jan, 2020</td><td>Paid Game</td><td>Steam Store</td></tr>
<tr>
  <td class="license_date_col">2 Feb, 2021</td>
  <td><div class="free_license_remove_link"><a href="javascript:RemoveFreeLicense( 777, 'It\\'s Free' );">Remove</a></div></td>
  <td class="license_acquisition_col">Complimentary</td>
</tr>
</table>
''';

void main() {
  test('parses only removable licenses (same as Python)', () {
    final l = LicenseCleanup.parsePage(_page);
    expect(l.map((e) => e.packageId), [12345, 777]);
    expect(l.first.name, 'Alpha & Co');
    expect(l.first.acquired, '17 Dec, 2026');
    expect(l.last.name, "It's Free");
  });

  test('mark claimed and filter', () {
    final l = LicenseCleanup.markClaimed(LicenseCleanup.parsePage(_page), {777});
    expect(LicenseCleanup.filter(l, onlyClaimed: true).map((e) => e.packageId), [777]);
    expect(LicenseCleanup.filter(l, text: 'alpha').map((e) => e.packageId), [12345]);
    expect(LicenseCleanup.filter(l, text: '777').map((e) => e.packageId), [777]);
  });

  test('fetch detects a missing login, remove posts the right fields', () async {
    const cfg = AppConfig(freeSessionId: 'sess123', freeSteamLoginSecure: 'secure');
    final got = await LicenseCleanup.fetch(cfg, get: (uri, cookies) async {
      expect(cookies, contains('steamLoginSecure=secure'));
      return (200, _page, uri.toString());
    });
    expect(got, hasLength(2));
    final none = await LicenseCleanup.fetch(cfg,
        get: (uri, cookies) async => (200, '<html>login</html>', 'https://store.steampowered.com/login/'));
    expect(none, isNull);

    String? sent;
    final res = await LicenseCleanup.remove(cfg, 55, post: (uri, cookies, body) async {
      expect(uri.toString(), LicenseCleanup.removeUrl);
      sent = body;
      return (200, '{"success":true}');
    });
    expect(res.$1, RemoveResult.removed);
    expect(Uri.splitQueryString(sent!), {'sessionid': 'sess123', 'packageid': '55'});
  });

  test('interprets Steam answers', () {
    expect(LicenseCleanup.interpretRemove(200, '{"success":1}').$1, RemoveResult.removed);
    expect(LicenseCleanup.interpretRemove(200, '{"success":false}').$1, RemoveResult.failed);
    expect(LicenseCleanup.interpretRemove(403, '').$1, RemoveResult.authError);
    expect(LicenseCleanup.interpretRemove(500, '').$1, RemoveResult.failed);
    expect(LicenseCleanup.interpretRemove(200, '<html>please login</html>').$1, RemoveResult.authError);
  });

  test('package kinds: demos are told apart, games with achievements protected', () async {
    final game = {'id': 12345, 'success': 1, 'included_items': {'included_apps': [
      {'appid': 220, 'type': 0, 'categories': {'feature_categoryids': [22, 29]}},
      {'appid': 219, 'type': 1},
    ]}};
    final demo = {'id': 777, 'success': 1, 'included_items': {'included_apps': [
      {'appid': 219, 'type': 1, 'related_items': {'parent_appid': 220}},
    ]}};
    List<Object?> flat((String, bool?, List<int>) r) => [r.$1, r.$2, ...r.$3];
    expect(flat(LicenseCleanup.classifyItem(game)), ['game', true, 220, 219]);
    expect(flat(LicenseCleanup.classifyItem(demo)), ['demo', false, 219]);
    expect(flat(LicenseCleanup.classifyItem({'id': 4, 'included_types': [4], 'included_appids': [9]})), ['dlc', null, 9]);
    final tmp = await Directory.systemTemp.createTemp('lk');
    try {
      var calls = 0;
      Future<Object?> get(Uri u) async {
        calls++;
        return {'response': {'store_items': [game, demo]}};
      }

      final lics = await LicenseCleanup.applyKinds(LicenseCleanup.parsePage(_page), tmp.path, get: get, now: 1000);
      final by = {for (final l in lics) l.packageId: l};
      expect(by[12345]!.kind, 'game');
      expect(by[777]!.kind, 'demo');
      expect(LicenseCleanup.filter(lics, kind: 'demo').map((l) => l.packageId), [777]);
      expect(LicenseCleanup.removable(lics, true).map((l) => l.packageId), [777]);
      expect(LicenseCleanup.removable(lics, false).length, 2);
      await LicenseCleanup.applyKinds(LicenseCleanup.parsePage(_page), tmp.path, get: get, now: 2000);
      expect(calls, 1);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });
}
