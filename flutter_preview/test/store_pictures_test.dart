import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:sqlite3/sqlite3.dart';
import 'package:steam_idle_preview/core/cache_dir.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/store_pictures.dart';

final _jpeg = Uint8List.fromList([0xff, 0xd8, 0xff, ...List.filled(997, 1)]);

/// Store details and pictures without a network.
class _Steam {
  String version = 'v1';
  final none = <int>{};
  final asked = <List<int>>[];
  final loaded = <Uri>[];
  final errors = <PicAnswer>[], assetErrors = <PicAnswer>[];
  Future<void>? wait;

  static PicAnswer no(int status, [int after = 0]) => (status: status, body: Uint8List(0), after: after);

  Future<PicAnswer> call(Uri uri) async {
    if (uri.host == 'api.steampowered.com') {
      if (errors.isNotEmpty) return errors.removeAt(0);
      final ids = [for (final i in (jsonDecode(uri.queryParameters['input_json']!) as Map)['ids'] as List) i['appid'] as int];
      asked.add(ids);
      final body = {
        'response': {
          'store_items': [
            for (final a in ids)
              if (!none.contains(a))
                {
                  'appid': a,
                  'assets': {
                    'asset_url_format': 'steam/apps/$a/\${FILENAME}?t=1',
                    'header': '$version/header.jpg',
                    'small_capsule': '$version/small.jpg',
                    'header_2x': '$version/header_2x.jpg',
                  },
                },
          ],
        },
      };
      return (status: 200, body: Uint8List.fromList(utf8.encode(jsonEncode(body))), after: 0);
    }
    expect(uri.host, 'shared.steamstatic.com');
    await wait;
    if (assetErrors.isNotEmpty) return assetErrors.removeAt(0);
    loaded.add(uri);
    return (status: 200, body: _jpeg, after: 0);
  }

  List<int> get apps => [for (final u in loaded) int.parse(RegExp(r'/apps/(\d+)/').firstMatch(u.path)![1]!)];
}

void main() {
  late Directory dir;
  late _Steam steam;
  late Map<String, Object> options;
  late SteamCatalog? catalog;
  var library = <int>[], wishes = <int>[], place = '', busy = false, playing = false, catalogOn = true, needed = 0;
  var free = 500 * kGb;
  var now = DateTime.now();

  setUp(() {
    dir = Directory.systemTemp.createTempSync('spic_');
    CacheDir.custom = '';
    CacheDir.setDataDir(dir.path);
    steam = _Steam();
    options = {...kStorePictureDefaults, 'spic_on': true, 'spic_per_second': 1000000, 'spic_min_free_gb': 1};
    catalog = SteamCatalog(null)..complete = true;
    for (var i = 1; i <= 250; i++) {
      catalog!.apps[i] = CatalogApp(name: '$i', kind: 0, rvCount: i, comingSoon: false);
    }
    (library, wishes, place, busy, playing, catalogOn, needed) = ([], [], '', false, false, true, 0);
    free = 500 * kGb;
    now = DateTime.now();
  });
  tearDown(() => dir.deleteSync(recursive: true));

  StorePictures make() {
    final o = StorePictures(
      PictureSources(
        options: () => options,
        catalogOn: () => catalogOn,
        catalog: () => catalog,
        library: () => library,
        wishes: () async => wishes,
        needCatalog: () => needed++,
        busy: () => busy,
        playing: () async => playing,
        place: () => place,
        savePlace: (f) => place = f,
        changed: () {},
      ),
      isolate: false,
      engine: (path, onStatus) => PictureEngine(path,
          onStatus: onStatus,
          fetch: steam.call,
          clock: () => now,
          free: (_) async => free,
          firstWait: const Duration(milliseconds: 20)),
    );
    addTearDown(o.close);
    return o;
  }

  Future<void> until(StorePictures o, bool Function() done, {int seconds = 10}) async {
    final end = DateTime.now().add(Duration(seconds: seconds));
    while (!done()) {
      if (DateTime.now().isAfter(end)) fail('still ${o.status.state} ${o.status.done}/${o.status.total} ${o.status.detail}');
      await o.tick();
      await Future<void>.delayed(const Duration(milliseconds: 5));
    }
  }

  Future<void> state(StorePictures o, String s) => until(o, () => o.status.state == s);

  test('v4.1.7: loads everything once, own games first, then wishes, then the best known', () async {
    library = [7, 9999];
    wishes = [30];
    final o = make();
    await state(o, PicState.done);
    expect(steam.asked.first.take(3), [7, 9999, 30]);
    expect(steam.asked.first[3], greaterThanOrEqualTo(128));
    expect(steam.apps.toSet().length, 251);
    expect(steam.apps.length, 251);
    expect((o.status.files, o.status.size, o.status.done), (251, 251 * 1000, 251));
    expect(await o.read(250), _jpeg);
    expect(await o.read(12345), isNull);
    await o.close();
    steam.loaded.clear();
    steam.asked.clear();
    final again = make();
    await state(again, PicState.done);
    expect(steam.asked, isEmpty);
  });

  test('pause, go on, other options', () async {
    final o = make();
    steam.wait = Future<void>.delayed(const Duration(milliseconds: 30));
    await state(o, PicState.running);
    options = {...options, 'spic_paused': true};
    await state(o, PicState.paused);
    final had = steam.loaded.length;
    expect(had, lessThan(250));
    options = {...options, 'spic_paused': false};
    await state(o, PicState.done);
    expect(o.status.files, 250);
    steam.loaded.clear();
    options = {...options, 'spic_size': 'large'};
    await until(o, () => steam.loaded.length == 250 && o.status.state == PicState.done);
    expect(steam.loaded.every((u) => u.path.endsWith('header_2x.jpg')), isTrue);
    steam.loaded.clear();
    options = {...options, 'spic_size': 'small'}; // the bigger ones do as well
    final asked = steam.asked.length;
    for (var i = 0; i < 20; i++) {
      await o.tick();
      await Future<void>.delayed(const Duration(milliseconds: 5));
    }
    await state(o, PicState.done);
    expect((steam.loaded.length, steam.asked.length), (0, asked));
  });

  test('switched off: no file, no question', () async {
    options = {...options, 'spic_on': false};
    final o = make();
    await o.tick();
    expect(o.status.state, PicState.off);
    expect(await o.read(5), isNull);
    expect(File(o.path).existsSync(), isFalse);
    expect(steam.asked, isEmpty);
  });

  test('only changed pictures travel again, apps without one wait two weeks', () async {
    steam.none.add(3);
    options = {...options, 'spic_refresh_days': 10};
    final o = make();
    await state(o, PicState.done);
    expect(steam.apps.length, 249);
    now = now.add(const Duration(days: 11));
    steam.loaded.clear();
    steam.asked.clear();
    o.refresh();
    await until(o, () => steam.asked.length == 3 && o.status.state == PicState.done);
    expect(steam.loaded, isEmpty);
    expect(steam.asked.expand((e) => e), isNot(contains(3)));
    now = now.add(const Duration(days: 11));
    steam.version = 'v2';
    steam.asked.clear();
    o.refresh();
    await until(o, () => steam.asked.length == 3 && o.status.state == PicState.done);
    expect(steam.loaded.length, 249);
  });

  test('Steam says too much, no network, unreadable: waits and loses nothing', () async {
    steam.errors.addAll([_Steam.no(429), _Steam.no(500), (status: 200, body: Uint8List(3), after: 0)]);
    steam.assetErrors.addAll([_Steam.no(429), _Steam.no(500)]);
    final o = make();
    final seen = <String>{};
    await until(o, () => (seen..add(o.status.state)).contains(PicState.done));
    expect(seen, containsAll([PicState.steam, PicState.offline]));
    expect(o.status.files, 250);
  });

  test('one forbidden picture means that there is none, not a break', () async {
    steam.assetErrors.add(_Steam.no(403));
    final o = make();
    final seen = <String>{};
    await until(o, () => (seen..add(o.status.state)).contains(PicState.done));
    expect(seen, isNot(contains(PicState.steam)));
    expect(o.status.files, 249);
  });

  test('limits: cap, room on the drive, hours, busy, playing, catalog', () async {
    free = kGb ~/ 2;
    var o = make();
    await state(o, PicState.disk);
    await o.close();
    free = 500 * kGb;
    options = {...options, 'spic_when': 'idle'};
    busy = true;
    o = make();
    await state(o, PicState.busy);
    options = {...options, 'spic_when': 'always'};
    playing = true;
    await state(o, PicState.playing);
    options = {...options, 'spic_pause_playing': false};
    final cat = catalog;
    catalog = null;
    await state(o, PicState.catalog);
    expect(needed, greaterThan(0));
    catalogOn = false;
    await state(o, PicState.catalogOff);
    options = {...options, 'spic_scope': 'library'};
    library = [5];
    await state(o, PicState.done);
    expect(steam.apps, [5]);
    catalog = cat;
    expect(inPictureHours(22, 7, 23), isTrue);
    expect(inPictureHours(22, 7, 12), isFalse);
    expect(inPictureHours(5, 5, 12), isTrue);
  });

  test('only one app at a time; a job left behind runs out', () async {
    final o = make();
    final other = PictureArchive(o.path, () => now)..open();
    expect(other.lease('python'), isTrue);
    await state(o, PicState.other);
    expect(steam.asked, isEmpty);
    now = now.add(const Duration(minutes: 3));
    other.close();
    options = {...options, 'spic_parallel': 4};
    await state(o, PicState.done);
    expect(o.status.files, 250);
  });

  test('the file has the format of the Python app', () async {
    final o = make();
    await state(o, PicState.done);
    await o.close();
    final db = sqlite3.open(o.path);
    expect(db.select('PRAGMA page_size').first.values.first, 8192);
    expect(db.select('PRAGMA auto_vacuum').first.values.first, 2);
    final row = db.select('SELECT * FROM pics WHERE appid=250').first;
    expect((row['state'], row['size'], row['ver'], row['q']), (1, 1000, 'v1/header.jpg', 1));
    expect(db.select('SELECT * FROM meta'), isEmpty);
    db.close();
  });

  test('estimate measures real pictures, asks for the catalog, knows no network', () async {
    final o = make();
    final e = await o.estimate();
    expect((e.count, e.sample, e.average, e.size), (250, 40, 1000, 250000));
    expect(e.seconds, greaterThan(0));
    expect(File(o.path).existsSync(), isFalse, reason: 'measuring keeps nothing');
    steam.errors.add(_Steam.no(500));
    final off = await o.estimate();
    expect((off.error, off.detail), (PicState.offline, 'HTTP 500'));
    steam.assetErrors.add(_Steam.no(500)); // one lost picture of forty
    final most = await o.estimate();
    expect((most.error, most.sample), ('', 39));
    steam.assetErrors.addAll([for (var i = 0; i < 40; i++) _Steam.no(500)]);
    expect((await o.estimate()).detail, 'HTTP 500');
    steam.assetErrors.clear();
    catalog = null;
    catalogOn = false;
    expect((await o.estimate()).error, PicState.catalogOff);
  });

  test('delete, folder change, damaged file', () async {
    var o = make();
    await state(o, PicState.done);
    final other = '${dir.path}${Platform.pathSeparator}big';
    options = {...options, 'spic_folder': other};
    await until(o, () => o.path.startsWith(other) && o.status.state == PicState.done);
    expect(File('$other${Platform.pathSeparator}$kStorePictureFile').existsSync(), isTrue);
    expect(steam.apps.length, 250, reason: 'moved, not loaded again');
    await o.tick();
    expect(place, other);
    options = {...options, 'spic_on': false};
    await o.tick();
    await o.delete();
    expect(File(o.path).existsSync(), isFalse);
    expect(await o.read(5), isNull);
    await o.close();
    File(o.path)
      ..createSync(recursive: true)
      ..writeAsStringSync('not a database' * 100);
    o = make();
    expect(await o.read(5), isNull);
    await o.count();
    options = {...options, 'spic_on': true};
    await state(o, PicState.error);
  });

  test('v4.5.7: single files come into the one stock, and only then they go', () async {
    options['spic_on'] = false;
    final old = Directory('${CacheDir.of()}/cover_cache')..createSync(recursive: true);
    final other = Uint8List.fromList([..._jpeg, 9]);
    for (var i = 1; i <= 120; i++) {
      File('${old.path}/$i.jpg').writeAsBytesSync(_jpeg);
    }
    File('${old.path}/5.jpg').writeAsBytesSync(other);
    File('${old.path}/300.jpg').writeAsStringSync('torn');
    File('${old.path}/7.jpg.abc.tmp').writeAsStringSync('half');
    File('${old.path}/mine.txt').writeAsStringSync('of the user');
    File('${old.path}/pictures.json').writeAsStringSync(jsonEncode({
      '5': {'src': 'sgdb', 'by': 'Ada'},
      '6': {'src': 'none', 't': 1, 'at': 's'},
      '400': {'src': 'none', 't': 77, 'at': 'sg:any:00'},
    }));
    final o = make();
    expect(await o.read(5), other, reason: 'shown before it is taken over');
    await until(o, () => !File('${old.path}/pictures.json').existsSync());
    await pumpEventQueue();
    expect([for (final f in old.listSync()) f.uri.pathSegments.last], ['mine.txt']);
    expect(await o.overview(), containsPair('rows', 120));
    expect(await o.read(5), other);
    expect(await o.notes(), {
      5: {'src': 'sgdb', 'by': 'Ada'},
      400: {'src': 'none', 't': 77, 'at': 'sg:any:00'},
    });
    expect(steam.asked, isEmpty);

    options = {...options, 'spic_on': true, 'spic_scope': 'library'};
    library = [5, 6, 500];
    await state(o, PicState.done);
    expect(steam.apps, [500], reason: 'what the lists have is not loaded again');
    await o.lookAgain();
    expect(await o.notes(), {5: {'src': 'sgdb', 'by': 'Ada'}});
    await o.keep(5, _jpeg);
    expect(await o.notes(), isEmpty, reason: 'another picture, another author');
    var told = 0;
    o.onEmptied = () => told++;
    await o.delete();
    expect((await o.read(5), told), (null, 1));
    expect(await o.overview(), isEmpty);
  });

  test('settings: nonsense is repaired', () {
    final o = normalizeStorePictures({
      'spic_on': 'yes', 'spic_size': 'giant', 'spic_parallel': 99, 'spic_cap_gb': '-3', 'spic_folder': ' x ',
      'qt_pic_memory_mb': 1024,
    });
    expect((o['spic_on'], o['spic_size'], o['spic_parallel'], o['spic_cap_gb'], o['spic_folder'], o['qt_pic_memory_mb']),
        (false, 'normal', 16, 0, 'x', 1024));
  });

  test('works in an isolate of its own, too', () async {
    options = {...options, 'spic_on': false};
    final o = StorePictures(
      PictureSources(
        options: () => options,
        catalogOn: () => true,
        catalog: () => catalog,
        library: () => library,
        wishes: () async => wishes,
        needCatalog: () {},
        busy: () => false,
        playing: () async => false,
        place: () => '',
        savePlace: (_) {},
        changed: () {},
      ),
      isolate: true,
    );
    PictureArchive(o.path, DateTime.now)
      ..put([(4711, _jpeg, 'v')], const [], const [], 1)
      ..close();
    expect(await o.read(4711), _jpeg);
    await o.count();
    expect((o.status.files, o.status.size), (1, 1000));
    await o.delete();
    expect(File(o.path).existsSync(), isFalse);
    await o.close();
  });

  test('room on the drive', () async {
    expect(await PictureEngine.freeBytes('${dir.path}/not/there/yet'), greaterThan(0));
  });
}
