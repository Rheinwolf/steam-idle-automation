import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_dir.dart';
import 'package:steam_idle_preview/core/cover_cache.dart';
import 'package:steam_idle_preview/core/picture_finder.dart';
import 'package:steam_idle_preview/core/store_picture_texts.dart';
import 'package:steam_idle_preview/core/store_pictures.dart';
import 'package:steam_idle_preview/store_pictures_card.dart';
import 'package:steam_idle_preview/theme.dart';

/// An archive that needs no file: says what it is told to say.
class _Pictures extends StorePictures {
  _Pictures(super.src);
  PicEstimate answer = const PicEstimate(count: 288900, average: 41700, seconds: 5.0 * 3600, sample: 300, free: 100 * kGb);
  int deleted = 0;

  @override
  String get folder => '/pictures';
  @override
  Future<void> count() async {}
  @override
  Future<PicEstimate> estimate() async => answer;
  @override
  Future<void> delete() async => deleted++;
}

class _Stock implements PictureStock {
  _Stock(this.answer);
  final Uint8List? Function(int appid) answer;
  @override
  Future<Uint8List?> read(int appid) async => answer(appid);
  @override
  dynamic noSuchMethod(Invocation i) => throw StateError('${i.memberName}: nothing is kept with the mode "off"');
  @override
  int get notesVersion => 0;
  @override
  Future<Map<int, Map<String, Object>>> notes() async => {};
}

void main() {
  late Directory dir;
  setUp(() {
    dir = Directory.systemTemp.createTempSync('spic_card_');
    CacheDir.custom = '';
    CacheDir.setDataDir(dir.path);
  });
  tearDown(() => dir.deleteSync(recursive: true));

  testWidgets('card: asks with the size, starts, pauses, goes on, deletes', (tester) async {
    tester.view.physicalSize = const Size(1000, 2400);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    var options = Map.of(kStorePictureDefaults);
    final changed = ValueNotifier(0), asked = <String>[], said = <String>[];
    var yes = false, catalog = 0;
    final pictures = _Pictures(PictureSources(
      options: () => options,
      catalogOn: () => true,
      catalog: () => null,
      library: () => const [],
      wishes: () async => const [],
      needCatalog: () {},
      busy: () => false,
      playing: () async => false,
      place: () => '',
      savePlace: (_) {},
      changed: () => changed.value++,
    ));
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: StatefulBuilder(
            builder: (_, set) => StorePicturesCard(
              palette: AppPalette.of(AppStylePreset.values.first),
              options: options,
              pictures: pictures,
              changed: changed,
              confirm: (title, text, {bool danger = false}) async {
                asked.add(text);
                return yes;
              },
              say: said.add,
              catalogOn: () async {
                catalog++;
                return true;
              },
              onChanged: (o) => set(() => options = o),
            ),
          ),
        ),
      ),
    ));
    Future<void> tap(String key) async {
      await tester.tap(find.byKey(ValueKey(key)));
      await tester.pumpAndSettle();
    }

    await tap('spic_start');
    expect(asked.single, allOf(contains('288\u202f900'), contains('GB'), contains('300')));
    expect(options['spic_on'], false, reason: 'no was the answer');

    yes = true;
    pictures.answer = const PicEstimate(count: 5, average: 20 * kGb, seconds: 9, sample: 5, free: 100 * kGb);
    await tap('spic_start');
    expect(asked.last, contains(storePictureT('spic_tight', {'free': 5})));
    expect(options['spic_on'], true);

    pictures.status = const PicStatus(state: PicState.running, done: 50, total: 200, files: 50, size: 5000000, rate: 10);
    changed.value++;
    await tester.pumpAndSettle();
    expect(tester.widget<LinearProgressIndicator>(find.byType(LinearProgressIndicator)).value, 0.25);
    expect(tester.widget<Text>(find.byKey(const ValueKey('spic_line'))).data, contains('25'));

    await tap('spic_pause');
    expect(options['spic_paused'], true);
    await tap('spic_resume');
    expect(options['spic_paused'], false);
    await tap('spic_delete');
    expect((options['spic_on'], pictures.deleted), (false, 1));
    expect(said.removeLast(), storePictureT('spic_deleted'));

    pictures.answer = const PicEstimate(error: PicState.catalogOff);
    await tap('spic_start');
    expect((options['spic_on'], catalog), (true, 1));
    await tap('spic_stop');

    await tap('spic_advanced');
    await tester.enterText(find.byKey(const ValueKey('spic_per_second')), '9999');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await tester.pumpAndSettle();
    expect(options['spic_per_second'], 200, reason: 'kept within the limits');
    expect(find.byKey(const ValueKey('spic_folder')), findsNothing, reason: 'v4.2.6: moved by the card "folders"');
    expect(tester.takeException(), isNull);
  });

  test('covers: from the archive without a download; memory limit by size', () async {
    final covers = CoverCache.instance;
    final picture = Uint8List(1000);
    var loads = 0, online = true;
    covers
      ..configure(mode: CoverCache.modeOff)
      ..fetchOverride = (uri, headers) async {
        loads++;
        if (!online) throw const SocketException('offline');
        return (status: 200, body: Uint8List(2000));
      }
      ..stock = _Stock((appid) => appid < 1000 ? picture : null);
    addTearDown(() => covers
      ..fetchOverride = null
      ..stock = null
      ..setMemory(256));
    TestWidgetsFlutterBinding.ensureInitialized();

    expect((await covers.fetch(7, isOwned: false)), picture);
    expect(loads, 0);
    expect((await covers.fetch(5000, isOwned: false))!.length, 2000);
    expect(loads, 1);
    expect((await covers.fetch(7, isOwned: false, forceRefresh: true))!.length, 2000, reason: 'asked for a new one');
    online = false;
    expect((await covers.fetch(8, isOwned: false, forceRefresh: true)), picture, reason: 'offline: what is there');

    covers.setMemory(8); // two of them for files
    for (var i = 10; i < 900; i++) {
      covers.stock = _Stock((_) => Uint8List(10000));
      await covers.fetch(i, isOwned: false);
    }
    expect(covers.getCachedBytesSync(899), isNotNull);
    expect(covers.getCachedBytesSync(10), isNull);
  });
}
