import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/main.dart';
import 'package:steam_idle_preview/core/price_target.dart';
import 'package:steam_idle_preview/core/stats_dashboard.dart';
import 'package:steam_idle_preview/models.dart';

PreviewGame g(int appid, double minutes, {bool free = false, int unlocked = 0, int total = -1}) => PreviewGame(
      appid: appid,
      name: 'Game $appid',
      playtimeMinutes: minutes,
      targetMinutes: 0,
      achUnlocked: unlocked,
      achTotal: total,
      isFree: free,
    );

void main() {
  final games = [
    g(1, 0, total: 10),
    g(2, 30, unlocked: 5, total: 10),
    g(3, 600, unlocked: 20, total: 20),
    g(4, 7200),
    g(5, 120, free: true),
  ];
  final store = {
    1: StorePrice(finalCents: 999, regularCents: 1999),
    2: StorePrice(finalCents: 499, regularCents: 499, lowestCents: 199),
    3: StorePrice(finalCents: 1000, regularCents: 1000),
    4: StorePrice(finalCents: 50, regularCents: 50),
    5: StorePrice(free: true),
  };

  test('counts, hours and buckets match the Python app', () {
    final st = StatsDashboard.compute(games, {}, {});
    expect(st.total, 5);
    expect(st.played, 4);
    expect(st.unplayed, 1);
    expect(st.totalHours, closeTo(132.5, 1e-9));
    expect({for (final b in st.buckets) b.$1: b.$2},
        {'never': 1, 'lt1': 1, 'h1_5': 1, 'h5_20': 1, 'h20_100': 0, 'h100': 1});
    expect(st.topPlayed.first.$1, 4);
    expect(st.medianHours, closeTo(6, 1e-9));
  });

  test('achievement totals', () {
    final st = StatsDashboard.compute(games, {}, {});
    expect(st.achGames, 3);
    expect(st.achUnlocked, 25);
    expect(st.achTotal, 40);
    expect(st.achPerfect, 1);
    expect(st.achStarted, 2);
    expect(st.achAvgPercent, closeTo(50, 1e-9));
  });

  test('account value and price per hour', () {
    final st = StatsDashboard.compute(games, store, {}, PriceTarget.sourceRegular);
    expect(st.priced, 4);
    expect(st.valueRegular, closeTo(35.48, 1e-9));
    expect(st.valueCurrent, closeTo(25.48, 1e-9));
    expect(st.saved, closeTo(10, 1e-9));
    expect(st.lowestKnown, 1);
    expect(st.valueLowest, closeTo(32.48, 1e-9));
    expect(st.valueUnplayed, closeTo(19.99, 1e-9));
    expect(st.perHour, closeTo(15.49 / 130.5, 1e-9));
    expect(st.atGoal, 1);
    expect(st.worstValue.first.appid, 2);
    expect([for (final v in st.closest) v.appid], [3, 2]);
    final own = StatsDashboard.compute(games, store, {3: 2.0}, PriceTarget.sourceLowest);
    expect(own.valueChosen, closeTo(19.99 + 1.99 + 2.0 + 0.5, 1e-9));
  });

  test('formatting in German and English', () {
    expect(StatsDashboard.money(1234.5), '1.234,50 €');
    expect(StatsDashboard.money(1234.5, 'EUR', false), '1,234.50 €');
    expect(StatsDashboard.money(3, 'USD', false), '3.00 USD');
    expect(StatsDashboard.hoursText(1234, false), '1,234 h');
    expect(StatsDashboard.hoursText(2.5), '2,5 h');
    expect(StatsDashboard.count(1988), '1.988');
    expect(StatsDashboard.bucketKey(0), 'never');
    expect(StatsDashboard.bucketKey(100), 'h100');
  });

  testWidgets('statistics page opens from the sidebar without overflow', (tester) async {
    L10n.setLanguage('de');
    tester.view.physicalSize = const Size(1440, 900);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.resetPhysicalSize);
    addTearDown(tester.view.resetDevicePixelRatio);
    await tester.pumpWidget(const SteamIdlePreviewApp(autoLoadRealLibrary: false));
    await tester.pump(const Duration(milliseconds: 100));
    await tester.tap(find.text('Statistik').first);
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.byKey(const ValueKey('stat_value')), findsOneWidget);
    expect(find.byKey(const ValueKey('stat_hours')), findsOneWidget);
    expect(find.text('Meistgespielt'), findsOneWidget);
    await tester.pump(const Duration(seconds: 5));
  });
}
