import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/api/models.dart' hide GamePage;
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/ui/detail_page.dart';
import 'package:steam_idle_remote/ui/remote_page.dart';

/// The pages behind the cards (v4.4.8), without a PC.
class _State extends AppState {
  _State({bool modern = true}) {
    pcs = [const Pc(id: 'a', host: 'h', port: 1, token: 't', name: 'Desk')];
    openId = 'a';
    ping = Ping(capabilities: {'status', 'action:game_toggle', if (modern) 'details'});
    status = Status.fromJson({
      'version': '4.4.8',
      'playtime': {'running': true, 'progress': 0.5, 'done': 5, 'total': 10, 'paused': 'own_play'},
      'tripwire': {'state': 'ok', 'games': 32, 'checked': 1798014000},
      'steam_events': {'mode': 'sale', 'items_total': 14, 'items_earned': 6, 'events': []},
      'active': [
        {'appid': 440, 'name': 'Team Fortress 2', 'mode': 'playtime', 'state': 'running', 'hours': 25.4, 'target_hours': 26, 'progress': 0.97},
      ],
    });
  }
  final asked = <String>[];

  @override
  Future<void> refresh() async {}
  @override
  Future<void> action(String name, [Map<String, Object> extra = const {}]) async => asked.add('$name $extra');
  @override
  Future<void> loadDetails() async {
    await Future<void>.value(); // the real one always waits for the network
    if (!ping!.canDetails) return;
    details = {
      'stats': {
        'games': 1510, 'played': 700, 'unplayed': 810, 'hours': 48213.5, 'avg_hours': 68.9, 'recent_hours': 900.0,
        'buckets': [
          {'key': 'never', 'from': 0, 'to': 0, 'count': 810},
          {'key': 'b1', 'from': 0, 'to': 1, 'count': 90},
          {'key': 'b9', 'from': 100, 'to': null, 'count': 12},
        ],
        'top': [{'appid': 730, 'name': 'Counter-Strike 2', 'hours': 1200.0}],
        'achievements': {'games': 300, 'perfect': 12, 'started': 80, 'percent': 41.2},
        'value': {'currency': 'EUR', 'priced': 900, 'regular': 9000, 'current': 5000, 'chosen': 5000, 'lowest': null, 'per_hour': 0.11, 'at_goal': 44, 'unplayed': 700},
      },
      'rank': {'total_hours': 48213.5, 'per_day': 760, 'steps': [{'hours': 50000, 'missing': 1786.5, 'days': 2.4}]},
      'schedule': {'modes': {'playtime': {'allowed': true, 'next': 1798050000}}},
    };
    notifyListeners();
  }

  @override
  Future<Map<String, dynamic>?> gameDetails(int appid) async => !ping!.canDetails ? null : {
        'appid': appid, 'recent_hours': 11.4,
        'price': {'currency': 'EUR', 'regular': 29.99, 'current': 8.99, 'chosen': 8.99, 'per_hour': 0.72, 'target_hours': 18.0},
        'beat': {'main': 24.5}, 'proton': {'tier': 'gold', 'reports': 7},
      };
  @override
  Future<List<Map<String, dynamic>>?> achievementList(int appid) async => !ping!.canDetails ? null : [
        {'name': 'A', 'display': 'First blood', 'desc': 'Win once', 'unlocked': true, 'percent': 3.21},
        {'name': 'B', 'display': 'The butler did it', 'desc': 'Spoiler', 'hidden': true, 'unlocked': false},
      ];
}

void main() {
  Future<void> show(WidgetTester tester, Widget page) async {
    L10n.init(const Locale('en'));
    tester.view.physicalSize = const Size(400, 2600);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(MaterialApp(home: page));
    await tester.pumpAndSettle();
  }

  testWidgets('every card of the overview opens its page', (tester) async {
    final s = _State();
    await show(tester, RemotePage(state: s));
    for (final (card, seen) in [
      ('sec_playtime', t('d_wait_own')), ('sec_achievements', t('d_perfect')), ('sec_free', t('k_waiting')),
      ('sec_library', 'Counter-Strike 2'), ('d_hours', t('d_goals')), ('d_tripwire', t('d_tw_hint')), ('d_events', t('d_ev_items', [6, 14])),
    ]) {
      await tester.tap(find.text(t(card)).first);
      await tester.pumpAndSettle();
      expect(find.byType(DetailPage), findsOneWidget, reason: card);
      expect(find.text(seen), findsWidgets, reason: card);
      await tester.pageBack();
      await tester.pumpAndSettle();
    }
    expect(tester.takeException(), isNull);
    await tester.pumpWidget(const SizedBox());
  });

  testWidgets('a game: price, length, achievements, the secret stays covered until tapped', (tester) async {
    final s = _State();
    await show(tester, GamePage(s: s, game: s.status!.active.single));
    expect(find.text('8.99 EUR'), findsOneWidget);
    expect(find.text(t('d_beat_main')), findsOneWidget);
    expect(find.text(t('d_proton_gold')), findsOneWidget);
    expect(find.text('The butler did it'), findsNothing);
    await tester.tap(find.text(t('d_ach_hidden')));
    await tester.pumpAndSettle();
    expect(find.text('The butler did it'), findsOneWidget);
    await tester.tap(find.text(t('stop')));
    await tester.pumpAndSettle();
    expect(s.asked, ['game_toggle {appid: 440}']);
  });

  testWidgets('an older PC: the page still works and says why it is short', (tester) async {
    final s = _State(modern: false);
    await show(tester, GamePage(s: s, game: s.status!.active.single));
    expect(find.text(t('d_old_pc', ['4.4.8'])), findsOneWidget);
    expect(find.text(t('stop')), findsOneWidget);
  });
}
