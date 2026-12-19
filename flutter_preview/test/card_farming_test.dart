import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/card_farming.dart';

const _page1 = r'''
<script>g_steamID = "76561198000000001";</script>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/400/"></a>
  <div class="badge_title">Team &amp; Fortress&nbsp;<span class="badge_view_details">View details</span></div>
  <div class="badge_title_stats_playtime">&nbsp;12.5 hrs on record</div>
  <span class="progress_info_bold">3 card drops remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/570/?border=1"></a>
  <div class="badge_title">Foil Row&nbsp;</div>
  <span class="progress_info_bold">1 card drop remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/730/"></a>
  <div class="badge_title">Done Game&nbsp;</div>
  <span class="progress_info_bold">No card drops remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/badges/1/"></a>
  <div class="badge_title">Years of Service</div>
</div>
<div class="pageLinks"><a class="pagelink" href="?p=2">2</a></div>
''';
const _page2 = r'''
<script>g_steamID = "76561198000000001";</script>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/10/"></a>
  <div class="badge_title">Counter&nbsp;</div>
  <div class="badge_title_stats_playtime">&nbsp;1,234.5 hrs on record</div>
  <span class="progress_info_bold">1 card drop remaining</span>
</div>
''';

class _Fake {
  final Set<int> live = {};
}

void main() {
  test('steam id from steamLoginSecure', () {
    expect(CardFarming.steamIdFromLoginSecure('76561198000000001%7C%7Ceyabc'), 76561198000000001);
    expect(CardFarming.steamIdFromLoginSecure('76561198000000001||x'), 76561198000000001);
    expect(CardFarming.steamIdFromLoginSecure('nope'), isNull);
  });

  test('parses badge rows, skips foil and non-game badges', () {
    final g = CardFarming.parsePage(_page1);
    expect(g.map((e) => [e.appid, e.name, e.drops, e.hours]).toList(), [
      [400, 'Team & Fortress', 3, 12.5],
      [730, 'Done Game', 0, 0.0],
    ]);
    expect(CardFarming.pageCount(_page1), 2);
    expect(CardFarming.parsePage(_page2).single.hours, 1234.5);
    final left = CardFarming.withDrops([...g, ...CardFarming.parsePage(_page2)]);
    expect(left.map((e) => e.appid).toList(), [10, 400]);
    expect(CardFarming.withDrops(left, excluded: [10]).map((e) => e.appid).toList(), [400]);
    expect(CardFarming.normalizeCheckMinutes('1'), CardFarming.minCheckMinutes);
    expect(CardFarming.normalizeCheckMinutes('x'), CardFarming.defaultCheckMinutes);
  });

  test('fetch reads every page and spots a missing login', () async {
    final urls = <String>[];
    final got = await CardFarming.fetch('s', '76561198000000001%7C%7Cx', 76561198000000001, get: (uri, cookies) async {
      urls.add(uri.toString());
      expect(cookies, contains('steamLoginSecure='));
      return (200, uri.query.contains('p=2') ? _page2 : _page1, uri.toString());
    });
    expect(got!.map((e) => e.appid).toList()..sort(), [10, 400, 730]);
    expect(urls.length, 2);
    final none = await CardFarming.fetch('s', 'x', 76561198000000001,
        get: (uri, cookies) async => (200, '<html/>', 'https://steamcommunity.com/login/home/'));
    expect(none, isNull);
  });

  test('farmer runs until all drops are gone', () async {
    final rounds = [
      [const CardGame(appid: 1, name: 'A', drops: 1), const CardGame(appid: 2, name: 'B', drops: 2), const CardGame(appid: 3, name: 'C', drops: 5)],
      [const CardGame(appid: 1, name: 'A', drops: 0), const CardGame(appid: 2, name: 'B', drops: 1), const CardGame(appid: 3, name: 'C', drops: 5)],
      [const CardGame(appid: 1, name: 'A', drops: 0), const CardGame(appid: 2, name: 'B', drops: 0), const CardGame(appid: 3, name: 'C', drops: 0)],
    ];
    final fake = _Fake();
    final started = <int>[];
    final events = <CardEvent>[];
    final farmer = CardFarmer(
      fetch: () async => rounds.removeAt(0),
      startGame: (g) async {
        started.add(g.appid);
        fake.live.add(g.appid);
        return true;
      },
      stopGame: (id) async => fake.live.remove(id),
      isRunning: fake.live.contains,
      onEvent: (e, [d]) => events.add(e),
      maxParallel: 2,
      wait: (_) async {},
    );
    await farmer.run();
    expect(started, [1, 2, 3]);
    expect(fake.live, isEmpty);
    expect(events.where((e) => e == CardEvent.finished).length, 3);
    expect(events.sublist(events.length - 2), [CardEvent.done, CardEvent.ended]);
  });

  test('farmer stops on a missing login without "done"', () async {
    final events = <CardEvent>[];
    final farmer = CardFarmer(
      fetch: () async => null,
      startGame: (g) async => true,
      stopGame: (id) async {},
      isRunning: (id) => false,
      onEvent: (e, [d]) => events.add(e),
    );
    await farmer.run();
    expect(events, [CardEvent.auth, CardEvent.ended]);
  });
}
