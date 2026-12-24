import 'dart:async';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_dir.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/handoff.dart';
import 'package:steam_idle_preview/core/price_target.dart';
import 'package:steam_idle_preview/core/profile_features.dart';
import 'package:steam_idle_preview/core/window_memory.dart';
import 'package:steam_idle_preview/main.dart';

// v4.1.0: after an update the window must react at once, show the games that kept running
// and open on the monitor it was on.

void main() {
  late Directory dir;
  setUp(() => dir = Directory.systemTemp.createTempSync('sia_restart'));
  tearDown(() {
    CacheStore.useIsolates = false;
    CacheStore.closeAll();
    dir.deleteSync(recursive: true);
  });
  String at(String name) => '${dir.path}/$name';
  Map<String, Object?> many(int n) => {for (var i = 1; i <= n; i++) '$i': {'n': i}};

  group('cache rows', () {
    test('single entries of a big and of a small map', () {
      for (final n in [500, 3]) {
        final f = at('big$n.json');
        CacheStore.save(f, {'version': 1, 'apps': many(n)});
        expect(CacheStore.loadEntries(f, 'apps', ['2', '3', '9999']), {'2': {'n': 2}, '3': {'n': 3}});
      }
      expect(CacheStore.loadEntries(at('none.json'), 'apps', ['1']), isNull);
    });

    test('writing single entries keeps the rest, also for the next whole save', () {
      final f = at('big.json');
      CacheStore.save(f, {'version': 1, 'apps': many(500)});
      expect(CacheStore.saveEntries(f, 'apps', {'2': {'n': 'new'}, '501': {'n': 501}}, top: {'version': 2}), isTrue);
      CacheStore.closeAll();
      final back = CacheStore.load(f)!;
      expect(back['version'], 2);
      expect((back['apps'] as Map).length, 501);
      expect((back['apps'] as Map)['2'], {'n': 'new'});
      expect(CacheStore.saveEntries(f, 'apps', {'2': {'n': 'x'}}), isTrue);
      CacheStore.save(f, {'version': 2, 'apps': many(500)}); // must notice the row changed above
      CacheStore.closeAll();
      expect((CacheStore.load(f)!['apps'] as Map)['2'], {'n': 2});
    });

    test('small or missing documents are refused, so the caller writes them whole', () {
      final f = at('small.json');
      expect(CacheStore.saveEntries(f, 'apps', {'1': 1}), isFalse);
      CacheStore.save(f, {'apps': many(3)});
      expect(CacheStore.saveEntries(f, 'apps', {'4': 1}), isFalse);
      expect((CacheStore.load(f)!['apps'] as Map).length, 3);
    });
  });

  test('catalog: a save after one change writes that app and keeps all others', () {
    final f = at('steam_catalog.json');
    final c = SteamCatalog(f)..complete = true;
    for (var i = 1; i <= 400; i++) {
      c.apps[i] = CatalogApp(name: 'Game $i', achievements: 5);
    }
    c.save(force: true);
    final again = SteamCatalog.load(f)
      ..setCount(7, 99)
      ..addFound(4711);
    again.syncedAt = 123;
    again.save();
    CacheStore.closeAll();
    final back = SteamCatalog.load(f);
    expect(back.apps.length, 401);
    expect(back.apps[7]!.achievements, 99);
    expect(back.apps[8]!.name, 'Game 8');
    expect(back.syncedAt, 123);
    expect(back.withAchievements, 400);
    // Cache deleted while the app runs: the next save writes everything again.
    CacheStore.closeAll();
    for (final e in dir.listSync()) {
      e.deleteSync();
    }
    back
      ..setCount(8, 1)
      ..save();
    CacheStore.closeAll();
    expect(SteamCatalog.load(f).apps.length, 401);
  });

  test('catalog: isDue says the same as the sorted lists', () {
    final now = DateTime.now().millisecondsSinceEpoch ~/ 1000;
    CatalogApp done() => CatalogApp(
        name: 'x', achievements: 3, kind: 0, storeAch: true, detailsAt: now.toDouble(), comingSoon: false, dv: kCatDetailsVersion);
    for (final change in <void Function(CatalogApp)>[
      (_) {},
      (a) => a.achievements = null,
      (a) => a.detailsAt = 0,
      (a) => a.detailsAt = now - kCatalogDetailsTtlSec - 10.0,
      (a) => a.dv = 0,
      (a) => a
        ..achievements = null
        ..storeAch = false,
    ]) {
      final c = SteamCatalog(null)
        ..complete = true
        ..syncedAt = now.toDouble();
      c.apps[1] = done();
      c.apps[2] = done();
      change(c.apps[2]!);
      expect(c.isDue(now: now), c.needsCounts().isNotEmpty || c.needsDetails(now: now).isNotEmpty);
    }
  });

  test('prices: only the wanted games are read, all others stay stored', () async {
    CacheStore.save(CacheDir.file(dir.path, PriceTarget.cacheFile), {
      'version': 1,
      'apps': {
        for (var i = 1; i <= 300; i++)
          '$i': {'final': i, 'regular': i, 'free': false, 'lowest': null, 'currency': 'EUR', 't': i == 5 ? 0 : 1000}
      },
    });
    expect(PriceTarget.loadCache(dir.path, [1, 2, 999]).keys, unorderedEquals([1, 2]));
    final got = await PriceTarget.refreshPrices([1, 2], dir.path, source: 'regular', now: 1001, fetch: (u, {body}) async => {});
    expect(got.keys, unorderedEquals([1, 2]));
    expect((await PriceTarget.loadWholeCache(dir.path)).length, 300);
  });

  test('profile answers: one new answer keeps the stored ones', () {
    final f = at('profile_features.json');
    final c = ProfileFeaturesCache(f);
    for (var i = 1; i <= 200; i++) {
      c.put(i, 'full');
    }
    c.save();
    ProfileFeaturesCache.load(f)
      ..put(3, 'limited')
      ..save();
    CacheStore.closeAll();
    final apps = CacheStore.load(f)!['apps'] as Map;
    expect(apps.length, 200);
    expect(apps['3']['status'], 'limited');
    expect(apps['4']['status'], 'full');
  });

  test('a big catalog loads while the window keeps running', () async {
    final f = at('steam_catalog.json');
    final c = SteamCatalog(f)..complete = true;
    for (var i = 1; i <= 30000; i++) {
      c.apps[i] = CatalogApp(name: 'Some Game Title $i', achievements: i % 40, dev: 'Dev $i', pub: 'Pub $i');
    }
    c.save(force: true);
    CacheStore.closeAll();

    CacheStore.useIsolates = true;
    var ticks = 0;
    final timer = Timer.periodic(const Duration(milliseconds: 5), (_) => ticks++);
    final cat = await SteamCatalog.loadInBackground(f);
    timer.cancel();
    expect(cat.apps.length, 30000);
    // Blocked, the timer would not fire even once before the catalog is there.
    expect(ticks, greaterThan(5));
    cat
      ..setCount(1, 77)
      ..save();
    CacheStore.closeAll();
    expect(SteamCatalog.load(f).apps[1]!.achievements, 77);
  });

  group('games that kept running', () {
    test('only living ones count, "idle" is playtime', () {
      HandoffJob job(String mode, int pid, {double seconds = 60}) =>
          HandoffJob(mode: mode, appid: pid, name: 'Game $pid', startedWall: 0, pid: pid, created: 'c$pid', stopFile: 's$pid', seconds: seconds);
      final data = HandoffData(
          edition: 'flutter',
          versionFrom: '4.0.9',
          oldPid: 1,
          created: 0,
          jobs: [job('idle', 1), job('idle', 2), job('idle', 3), job('idle', 4, seconds: 0), job('achievements', 5)],
          modes: const []);
      expect(data.takeoverCounts(alive: (pid, _) => pid != 3), {'playtime': 2, 'achievements': 1});
      expect(data.takeoverCounts(alive: (_, _) => false), isEmpty);
    });

    testWidgets('the window says so and starts nothing twice', (tester) async {
      tester.view.physicalSize = const Size(1600, 1000);
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      PreviewShell.debugTakeover = const {'playtime': 4};
      addTearDown(() => PreviewShell.debugTakeover = const {});
      await tester.pumpWidget(const SteamIdlePreviewApp());
      await tester.pump(const Duration(milliseconds: 300));
      final button = find.byKey(const ValueKey('takeover_playtime'));
      expect(button, findsOneWidget);
      expect(find.textContaining('4'), findsWidgets);
      await tester.tap(button, warnIfMissed: false);
      await tester.pump(const Duration(milliseconds: 300));
      expect(button, findsOneWidget); // still waiting, nothing was started
      await tester.pump(const Duration(seconds: 5));
    });
  });

  group('window on the right monitor', () {
    // 100 % main monitor, a second one at 150 % to its right.
    final main = MonitorBox(0, 0, 1920, 1080, work: [0, 0, 1920, 1040], primary: true, name: 'D1');
    final second = MonitorBox(1920, 0, 3840, 2160, name: 'D2', scale: 1.5);
    final monitors = [main, second];

    test('a maximized window moved to the other monitor is remembered there', () {
      expect(followMonitor([100, 80, 1200, 800], [1920, 0, 3840, 2160], monitors), [2020, 80, 1200, 800]);
      expect(followMonitor([100, 80, 1200, 800], [0, 0, 1920, 1040], monitors), [100, 80, 1200, 800]);
      // Left on a monitor that is gone now: goes to where the window is.
      final r = followMonitor([-3000, 0, 1200, 800], [1920, 0, 3840, 2160], monitors);
      expect(monitorOf(r[0], r[1], r[2], r[3], monitors)!.name, 'D2');
    });

    test('a file of an older version is converted once', () {
      const old = WindowState(x: 1400, y: 100, w: 1000, h: 700, monitor: 'D2', monitorRect: [1280, 0, 2560, 1440]);
      final px = old.toPixels(monitors);
      expect([px.x, px.y, px.w, px.h], [2100, 150, 1500, 1050]);
      expect(px.monitorRect, [1920, 0, 3840, 2160]);
      expect(restoreRect(px, monitors, minW: 900, minH: 600).$2.name, 'D2');
      final back = WindowState.fromJson(px.toJson())!;
      expect(back, px);
      expect(identical(back.toPixels(monitors), back), isTrue);
    });

    test('the smallest size grows with the scaling', () {
      const s = WindowState(x: 2000, y: 100, w: 400, h: 300, monitor: 'D2', monitorRect: [1920, 0, 3840, 2160], pixels: true);
      expect(restoreRect(s, monitors, minW: 900, minH: 600).$1.sublist(2), [1350, 900]);
    });

    test('Windows resizes the window on the way: placed again until it fits', () async {
      final w = _FakeWindow(monitors);
      expect(await placeWindow(w, [2100, 150, 1500, 1050], second, monitors), isTrue);
      expect(w.normal, [2100, 150, 1500, 1050]);
      expect(w.sets, 2);
    });

    test('maximized on the second monitor, even when the first picture undoes it', () async {
      final w = _FakeWindow(monitors, undoMaximize: 1);
      expect(await placeWindow(w, [2100, 150, 1500, 1050], second, monitors, maximized: true), isTrue);
      expect(w.maximized, isTrue);
      expect(await w.bounds(), [1920, 0, 3840, 2160]);
    });

    test('maximized on the wrong monitor at the start is taken off it first', () async {
      final w = _FakeWindow(monitors)..maximized = true;
      expect(await placeWindow(w, [2100, 150, 1500, 1050], second, monitors, maximized: true), isTrue);
      expect(await w.bounds(), [1920, 0, 3840, 2160]);
    });

    test('a minimized window is remembered the way it comes back (v4.2.9)', () {
      expect(stateToRemember('normal', minimized: true, shown: 'zoomed'), 'zoomed');
      expect(stateToRemember('normal', minimized: true, shown: 'normal'), 'normal');
      expect(stateToRemember('normal', minimized: false, shown: 'zoomed'), 'normal');
      expect(stateToRemember('fullscreen', minimized: true, shown: 'zoomed'), 'fullscreen');
    });

    test('gives up after a few tries instead of looping', () async {
      final w = _FakeWindow(monitors, undoMaximize: 99);
      expect(await placeWindow(w, [2100, 150, 1500, 1050], second, monitors, maximized: true), isFalse);
      expect(w.sets, lessThan(10));
    });
  });
}

/// Behaves like Windows with one scaling per monitor: crossing to another monitor resizes the
/// window by the ratio of both, and maximizing fills the monitor the window is on.
class _FakeWindow implements WindowPort {
  _FakeWindow(this.monitors, {this.undoMaximize = 0});
  final List<MonitorBox> monitors;
  int undoMaximize;
  List<int> normal = [10, 10, 1280, 720];
  bool maximized = false;
  int sets = 0;

  MonitorBox get on => monitorOf(normal[0], normal[1], normal[2], normal[3], monitors)!;

  @override
  Future<List<int>> bounds() async => maximized ? on.work : normal;
  @override
  Future<void> setBounds(List<int> rect) async {
    sets++;
    final before = on.scale;
    normal = [...rect];
    final f = on.scale / before;
    normal = [rect[0], rect[1], (rect[2] * f).round(), (rect[3] * f).round()];
  }

  @override
  Future<bool> isMaximized() async => maximized;
  @override
  Future<void> maximize() async => maximized = true;
  @override
  Future<void> unmaximize() async => maximized = false;
  @override
  Future<void> settle() async {
    if (maximized && undoMaximize > 0) {
      undoMaximize--;
      maximized = false;
    }
  }
}
