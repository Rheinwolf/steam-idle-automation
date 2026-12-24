// The overview can be switched off (v4.6.7): the app then always shows a PC, without the arrow.
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/api/app_prefs.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/api/pc_store.dart';
import 'package:steam_idle_remote/api/reach.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/main.dart';
import 'package:steam_idle_remote/ui/pcs_page.dart';

class _Store extends PcStore {
  List<Pc> pcs = const [
    Pc(id: 'a', host: '127.0.0.1', port: 1, token: 't', name: 'EINS'),
    Pc(id: 'b', host: '127.0.0.2', port: 1, token: 't', name: 'ZWEI'),
  ];
  AppPrefs prefs = const AppPrefs();
  @override
  Future<List<Pc>> load() async => pcs;
  @override
  Future<void> save(List<Pc> list) async => pcs = list;
  @override
  Future<AppPrefs> loadPrefs() async => prefs;
  @override
  Future<void> savePrefs(AppPrefs p) async => prefs = p;
}

void main() {
  setUp(() => L10n.init(const Locale('de')));

  test('without the overview there is always a PC', () {
    final p = const AppPrefs().withOverview(false, ['a', 'b'], open: 'b');
    expect((p.start, p.startPc(['a', 'b'])), ('b', 'b'));
    expect(p.startPc(['a']), 'a'); // the main PC was removed
    expect(p.startPc([]), isNull);
    expect(p.copyWith(lastOpen: 'a').startPc(['a', 'b']), 'b');
    final last = p.copyWith(start: 'last', lastOpen: 'a');
    expect(last.startPc(['a', 'b']), 'a');
    expect(last.withOverview(false, ['a', 'b'], open: 'b').start, 'last');
    expect(AppPrefs.fromJson(p.toJson()).overview, isFalse);
    expect(AppPrefs.fromJson(const {}).overview, isTrue);
  });

  test('the way to the PC', () {
    // the same cases as testReach in mobile/ios-native/SIARemoteTests/CoreTests.swift
    const cases = {
      '192.168.1.20': Reach.home, '10.0.0.2': Reach.home, '172.31.0.1': Reach.home, '172.32.0.1': Reach.direct,
      '100.101.102.103': Reach.tailscale, '100.128.0.1': Reach.direct, '8.8.8.8': Reach.direct, 'gaming-pc': Reach.home,
      'PC.local': Reach.home, 'pc.tail1234.ts.net': Reach.tailscale, 'pc.example.com': Reach.direct,
      'fd7a:115c:a1e0::1': Reach.tailscale, '[fe80::1]': Reach.home, '2a02::1': Reach.direct,
    };
    cases.forEach((host, way) {
      expect(Reach.of(host, far: false), way, reason: host);
      expect(Reach.of(host, far: true), Reach.cloudflare);
    });
  });

  testWidgets('switch it off, change the PC, remove the main PC', (tester) async {
    await tester.binding.setSurfaceSize(const Size(500, 2400));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    final store = _Store(), s = AppState(store: store);
    Future<void> settle() async {
      for (var i = 0; i < 12; i++) {
        await tester.pump(const Duration(milliseconds: 100));
      }
    }

    await tester.pumpWidget(RemoteApp(state: s));
    await s.init();
    await settle();
    expect(find.byType(PcsPage), findsOneWidget); // two PCs: the overview, as before
    await tester.tap(find.byTooltip(t('settings_title')));
    await settle();
    await tester.tap(find.byKey(const ValueKey('overview')));
    await settle();
    expect(find.text(t('shown_title')), findsNothing);
    await tester.tap(find.widgetWithText(RadioListTile<String>, 'ZWEI'));
    await settle();
    expect((store.prefs.overview, store.prefs.start), (false, 'b'));
    await tester.pageBack();
    await settle();
    expect(s.openId, 'b'); // straight to the main PC
    expect(find.byIcon(Icons.arrow_back), findsNothing);

    await tester.tap(find.text(t('tab_settings')));
    await settle();
    expect(find.text(t('add_pc')), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('pc_a')));
    await settle();
    expect(s.openId, 'a');
    expect(find.byIcon(Icons.arrow_back), findsNothing);
    await tester.binding.handlePopRoute(); // the back key leads to the main PC, not to the overview
    await settle();
    expect(s.openId, 'b');

    await s.forget('b');
    await settle();
    expect(s.openId, 'a');
    await s.forget('a');
    await settle();
    expect(find.byType(PcsPage), findsOneWidget); // nothing left: pair a PC
    expect(tester.takeException(), isNull);

    await tester.pumpWidget(const SizedBox());
    s.dispose();
  });
}
