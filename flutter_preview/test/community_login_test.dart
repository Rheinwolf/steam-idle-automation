import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/card_farming.dart';
import 'package:steam_idle_preview/core/community_login.dart';
import 'package:steam_idle_preview/core/steam_login.dart';

/// The community's own login cookie (v4.3.2), twin of tests/test_community_login.py. Every token is made up.
const int id = 76561197960265729;

String cookie(Object audience, {int ends = 3600, int steamId = id}) {
  final exp = DateTime.now().millisecondsSinceEpoch ~/ 1000 + ends;
  final body = base64Url.encode(utf8.encode(jsonEncode({'aud': audience, 'exp': exp}))).replaceAll('=', '');
  return '$steamId%7C%7Cx.$body.y';
}

/// Stands in for the Mini-Browser: its cookies, and what it was told to open.
class FakeBrowser {
  FakeBrowser(this.server, this.cookies) {
    server.listen((req) async {
      final ws = await WebSocketTransformer.upgrade(req);
      ws.listen((raw) {
        final msg = jsonDecode('$raw') as Map;
        if (msg['method'] == 'Page.navigate') opened.add('${(msg['params'] as Map)['url']}');
        ws.add(jsonEncode({
          'id': msg['id'],
          'result': {'cookies': cookies(opened.isNotEmpty)},
        }));
      });
    });
  }

  static Future<FakeBrowser> start(List<Map<String, String>> Function(bool asked) cookies) async =>
      FakeBrowser(await HttpServer.bind(InternetAddress.loopbackIPv4, 0), cookies);

  final HttpServer server;
  final List<Map<String, String>> Function(bool asked) cookies;
  final List<String> opened = [];
  String get url => 'ws://127.0.0.1:${server.port}/page';
}

void main() {
  final store = cookie(['web:store']);
  final community = cookie(['web:community']);
  var asked = 0;
  Future<String> Function() answer(String value) => () async {
        asked++;
        return value;
      };

  setUp(() {
    asked = 0;
    CommunityLogin.forget();
  });
  tearDown(CommunityLogin.forget);

  test('what a cookie opens', () {
    expect(CommunityLogin.opensCommunity(store), isFalse);
    for (final v in [community, cookie('web:community'), cookie(['web:store', 'mobile']), '$id||plain']) {
      expect(CommunityLogin.opensCommunity(v), isTrue, reason: v);
    }
    expect(CommunityLogin.usable(community, id), isTrue);
    expect(CommunityLogin.usable(community, id + 1), isFalse);
    expect(CommunityLogin.usable(cookie(['web:community'], ends: 30), id), isFalse);
    for (final broken in ['', 'x', 'deleted', '1%7C%7Ca.b.c', '%', '$id%7C%7C']) {
      expect(CommunityLogin.usable(broken, id), isFalse, reason: broken);
    }
  });

  test('the store cookie is replaced once, even when several ask', () async {
    final got = await Future.wait([
      for (var i = 0; i < 3; i++) CommunityLogin.secureFor(store, fetch: answer(community)),
    ]);
    expect(got, everyElement(community));
    expect(asked, 1);
    CommunityLogin.forget();
    expect(await CommunityLogin.secureFor(community, fetch: answer('')), community);
    expect(await CommunityLogin.secureFor('x', fetch: answer('')), 'x');
    expect(asked, 1); // good enough as they are
  });

  test('without success it waits', () async {
    final other = cookie(['web:community'], steamId: id + 1); // somebody else's login
    expect(await CommunityLogin.secureFor(store, fetch: answer(other)), store);
    expect(await CommunityLogin.secureFor(store, fetch: answer(community)), store);
    expect(asked, 1);
    CommunityLogin.forget();
    expect(await CommunityLogin.secureFor(store, fetch: () async => throw const SocketException('x')), store);
    CommunityLogin.forget();
    expect(await CommunityLogin.secureFor(store, fetch: answer(community)), community);
  });

  test('card farming sends the community cookie', () async {
    CommunityLogin.remember(community);
    final seen = <String>[];
    await CardFarming.fetch('sid', store, id, get: (uri, cookies) async {
      seen.add(cookies);
      return (200, '<html></html>', '$uri');
    });
    expect(seen.single, 'sessionid=sid; steamLoginSecure=$community');
  });

  group('Mini-Browser', () {
    Map<String, String> jar(String domain, String value) =>
        {'domain': domain, 'name': 'steamLoginSecure', 'value': value};

    Future<(String, FakeBrowser)> run(List<Map<String, String>> Function(bool) cookies) async {
      final browser = await FakeBrowser.start(cookies);
      addTearDown(() => browser.server.close(force: true));
      final got =
          await SteamMiniBrowserLogin.communityCookie(browser.url, store, wait: const Duration(milliseconds: 2600));
      return (got, browser);
    }

    test('the cookie is already there', () async {
      final (got, browser) = await run((_) => [jar('store.steampowered.com', store), jar('steamcommunity.com', community)]);
      expect(got, community);
      expect(browser.opened, isEmpty);
      expect(await CommunityLogin.secureFor(store, fetch: answer('')), community);
      expect(asked, 0);
    });

    test('its sign-in page is opened for it', () async {
      final (got, browser) = await run((asked) => [
            jar('store.steampowered.com', store),
            if (asked) jar('.steamcommunity.com', community),
          ]);
      expect(got, community);
      expect(browser.opened, [SteamMiniBrowserLogin.communityLoginUrl]);
    });

    test('none, an old one or no browser', () async {
      final old = cookie(['web:community'], ends: -5);
      expect((await run((_) => [jar('steamcommunity.com', old)])).$1, '');
      expect(await SteamMiniBrowserLogin.communityCookie('ws://127.0.0.1:1/x', store), '');
    });

    test('clearing the profile forgets it, and nobody asks while somebody signs in', () async {
      CommunityLogin.remember(community);
      final dir = Directory.systemTemp.createTempSync('sia_login_');
      await SteamMiniBrowserLogin.clearLoginProfile(dir.path);
      expect(dir.existsSync(), isFalse);
      SteamMiniBrowserLogin.windowOpen = true;
      addTearDown(() {
        SteamMiniBrowserLogin.windowOpen = false;
        CommunityLogin.profileDir = null;
      });
      CommunityLogin.profileDir = () => Directory.systemTemp.path;
      expect(await CommunityLogin.secureFor(store), store);
    });
  });
}
