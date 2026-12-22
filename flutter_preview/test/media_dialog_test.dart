import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:image/image.dart' as img;
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/media_library.dart';
import 'package:steam_idle_preview/media_dialog.dart';
import 'package:steam_idle_preview/theme.dart';

/// v4.0.6: window "Screenshots & Workshop", on a made-up Steam folder.
void main() {
  final sep = Platform.pathSeparator;
  late Directory tmp;
  late String steam, data;
  late bool running, yes, online;
  late List<String> toasts, asked, opened, trashed;
  late Map<String, Object?> saved;

  File write(String rel, List<int> bytes) => File([tmp.path, ...rel.split('/')].join(sep))
    ..createSync(recursive: true)
    ..writeAsBytesSync(bytes);

  setUp(() {
    tmp = Directory.systemTemp.createTempSync('media_dialog');
    steam = '${tmp.path}${sep}steam';
    data = '${tmp.path}${sep}data';
    Directory(data).createSync();
    final picture = img.encodeJpg(img.Image(width: 32, height: 18));
    for (final (game, name) in [('220', '20260102030405_1.jpg'), ('220', '20260102030406_1.jpg'), ('300', '20250101000000_1.jpg')]) {
      write('steam/userdata/7/760/remote/$game/screenshots/$name', picture);
      write('steam/userdata/7/760/remote/$game/screenshots/thumbnails/$name', picture);
    }
    write('steam/steamapps/appmanifest_100.acf', utf8.encode('"AppState" { "appid" "100" "name" "Alpha" }'));
    write('steam/steamapps/workshop/content/100/1/mod.bin', [1]);
    write('steam/steamapps/workshop/content/555/5/mod.bin', [1, 2, 3]);
    write('steam/steamapps/workshop/appworkshop_100.acf',
        utf8.encode('"AppWorkshop" { "WorkshopItemsInstalled" { "1" { "size" "1000" "timeupdated" "500" } } }'));
    running = false;
    yes = online = true;
    toasts = [];
    asked = [];
    opened = [];
    trashed = [];
    saved = {};
  });
  tearDown(() {
    CacheStore.closeAll();
    tmp.deleteSync(recursive: true);
    L10n.setLanguage('');
  });

  MediaHost host() => MediaHost(
        steam: steam,
        account: 7,
        dataDir: data,
        cacheFile: '$data${sep}workshop_details.json',
        names: const {220: 'Half-Life 2', 300: 'Day of Defeat', 100: 'Alpha'},
        save: saved.addAll,
        confirm: ({required title, required message, okLabel = '', danger = false}) async {
          asked.add(message);
          return yes;
        },
        toast: toasts.add,
        log: (_) {},
        openPath: opened.add,
        openUrl: opened.add,
        steamRunning: () async => running,
        post: (url, form) async {
          if (!online) throw const SocketException('offline');
          return {
            'response': {
              'publishedfiledetails': [
                {'publishedfileid': '1', 'result': 1, 'title': 'Nice Mod', 'time_updated': 900, 'consumer_app_id': 100},
              ],
            },
          };
        },
        trash: (path) async {
          trashed.add(path);
          Directory(path).deleteSync(recursive: true);
          return (true, '');
        },
      );

  /// Files need real time, animations need test time: until the window has been idle for a moment.
  Future<void> settle(WidgetTester t) async {
    final loading = find.textContaining(medT('med_loading'));
    for (var i = 0, idle = 0; i < 400 && idle < 6; i++) {
      await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 4)));
      await t.pump(const Duration(milliseconds: 60));
      idle = loading.evaluate().isEmpty ? idle + 1 : 0;
    }
  }

  Finder key(String k) => find.byKey(ValueKey(k));
  Future<void> tap(WidgetTester t, String k) async {
    await t.ensureVisible(key(k));
    await t.tap(key(k));
    await settle(t);
  }

  Future<void> open(WidgetTester t, {MediaOptions? options, Size size = const Size(1400, 1000)}) async {
    t.view.physicalSize = size;
    t.view.devicePixelRatio = 1;
    addTearDown(t.view.reset);
    await t.pumpWidget(MaterialApp(
      home: Scaffold(
        body: MediaDialog(
            host: host(), palette: AppPalette.of(AppStylePreset.values.first), options: options ?? MediaOptions.defaults),
      ),
    ));
    await settle(t);
  }

  int pictures() => Directory('$steam${sep}userdata')
      .listSync(recursive: true)
      .whereType<File>()
      .where((f) => f.path.endsWith('.jpg') && !f.path.contains('thumbnails'))
      .length;

  testWidgets('shows games and pictures, search and a game narrow them down', (t) async {
    await open(t);
    expect(find.text('Half-Life 2'), findsOneWidget);
    expect(key('med_shot_20260102030405_1.jpg'), findsOneWidget);
    expect(key('med_shot_20250101000000_1.jpg'), findsOneWidget);
    await tap(t, 'med_row_220');
    expect(key('med_shot_20250101000000_1.jpg'), findsNothing);
    await t.enterText(key('med_search'), 'defeat');
    await settle(t);
    expect(find.text('Half-Life 2'), findsNothing);
  });

  testWidgets('deletes only after a yes, never while Steam runs, and brings everything back', (t) async {
    await open(t);
    await tap(t, 'med_delete');
    expect(asked, isEmpty, reason: 'nothing chosen');
    await tap(t, 'med_row_220');
    yes = false;
    await tap(t, 'med_delete');
    expect((asked.length, pictures()), (1, 3));
    yes = true;
    running = true;
    await tap(t, 'med_delete');
    expect(pictures(), 3);
    expect(toasts.last, medT('med_err_steam_runs'));
    running = false;
    await tap(t, 'med_delete');
    expect(pictures(), 1);
    await tap(t, 'med_backups');
    await tap(t, 'med_restore_0');
    expect(pictures(), 3);
  });

  testWidgets('exports and adds pictures', (t) async {
    await open(t);
    await tap(t, 'med_row_300');
    await tap(t, 'med_export');
    final target = '$data${sep}out.zip';
    await t.enterText(key('med_ask'), target);
    await tap(t, 'med_ask_ok');
    expect(File(target).existsSync(), isTrue);
    final own = write('own/bild.png', img.encodePng(img.Image(width: 40, height: 30)));
    await tap(t, 'med_add');
    await t.enterText(key('med_ask'), own.path);
    await tap(t, 'med_ask_ok');
    await settle(t);
    expect(pictures(), 4);
    expect(toasts.last, medT('med_added', {'n': 1}));
  });

  testWidgets('Workshop: names, newer versions, cleaning only after a yes', (t) async {
    await open(t);
    await tap(t, 'med_tab_1');
    expect(find.text('Nice Mod'), findsOneWidget);
    expect(find.text(medT('med_state_outdated')), findsWidgets);
    await tap(t, 'med_item_1');
    await tap(t, 'med_subs');
    expect(opened.single, MediaLibrary.subscriptionsUrl(100));
    await tap(t, 'med_item_1');
    yes = false;
    await tap(t, 'med_clean');
    expect((asked.length, trashed.length), (1, 0));
    yes = true;
    await tap(t, 'med_clean');
    expect(trashed.single, endsWith('${sep}555'));
    expect(key('med_item_5'), findsNothing);
    expect(key('med_item_1'), findsOneWidget);
  });

  testWidgets('Workshop without internet still lists everything', (t) async {
    online = false;
    await open(t);
    await tap(t, 'med_tab_1');
    expect(key('med_item_1'), findsOneWidget);
    expect(toasts, isNotEmpty);
  });

  testWidgets('options are saved, numbers stay inside their limits', (t) async {
    await open(t);
    await tap(t, 'med_tab_2');
    await tap(t, 'opt_shots_autoscan');
    expect(saved['shots_autoscan'], false);
    await t.enterText(key('opt_shots_thumb_size'), '99999');
    await t.testTextInput.receiveAction(TextInputAction.done);
    await settle(t);
    expect(saved['shots_thumb_size'], kMediaLimits['shots_thumb_size']!.$2);
  });

  testWidgets('every language and a small window show every tab without overflow', (t) async {
    for (final code in L10n.languageNames.keys) {
      L10n.setLanguage(code);
      await open(t, size: const Size(1000, 760));
      for (final tab in ['med_tab_1', 'med_tab_2', 'med_tab_0']) {
        await tap(t, tab);
        expect(t.takeException(), isNull, reason: '$code $tab');
      }
      await t.pumpWidget(const SizedBox());
    }
  });
}
