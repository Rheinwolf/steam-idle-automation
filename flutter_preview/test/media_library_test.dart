import 'dart:convert';
import 'dart:io';

import 'package:archive/archive_io.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:image/image.dart' as img;
import 'package:steam_idle_preview/core/media_library.dart';

/// v4.0.6: screenshots and Workshop files. Same made-up data as tests/test_media_library.py.
void main() {
  final shared = jsonDecode(File('../tests/fixtures/shared/media_library.json').readAsStringSync()) as Map;
  final text = shared['index'] as String;
  final sep = Platform.pathSeparator;
  late Directory tmp;
  late String steam, zips;
  Future<bool> closed() async => false;

  File write(String rel, List<int> bytes) => File([tmp.path, ...rel.split('/')].join(sep))
    ..createSync(recursive: true)
    ..writeAsBytesSync(bytes);

  setUp(() {
    tmp = Directory.systemTemp.createTempSync('media_lib');
    steam = '${tmp.path}${sep}steam';
    zips = '${tmp.path}${sep}zips';
    for (final (name, size) in [('20260102030405_1.jpg', 100), ('20260102030406_1.jpg', 300), ('20250101000000_1.png', 50)]) {
      write('steam/userdata/7/760/remote/220/screenshots/$name', List.filled(size, 7));
      write('steam/userdata/7/760/remote/220/screenshots/thumbnails/$name', [1]);
    }
    write('steam/userdata/7/760/screenshots.vdf', utf8.encode(text));
    write('steam/steamapps/appmanifest_100.acf', utf8.encode('"AppState" { "appid" "100" "name" "Alpha" }'));
    for (final (app, item) in [(100, 1), (100, 2), (100, 9), (555, 5)]) {
      write('steam/steamapps/workshop/content/$app/$item/mod.bin', List.filled(10, 1));
    }
    write('steam/steamapps/workshop/appworkshop_100.acf', utf8.encode('"AppWorkshop" { "WorkshopItemsInstalled" { '
        '${[1, 2, 3].map((i) => '"$i" { "size" "${i}000" "timeupdated" "500" }').join(' ')} } }'));
  });
  tearDown(() => tmp.deleteSync(recursive: true));

  Future<List<Shot>> shots() async => (await MediaLibrary.scanShots(steam, account: 7)).shots;
  Map<String, String> files() => {
        for (final f in Directory('$steam${sep}userdata').listSync(recursive: true).whereType<File>())
          f.path: base64Encode(f.readAsBytesSync()),
      };
  Matcher fails(String key) => throwsA(isA<MediaException>().having((e) => e.key, 'key', key));

  test('Steam\'s text format survives unchanged, broken files are refused', () {
    expect(dumpVdf(parseVdf(text)), text);
    for (final bad in shared['broken'] as List) {
      expect(() => parseVdf('$bad'), throwsFormatException, reason: '$bad');
    }
  });

  test('options: same defaults and limits as the Python app', () {
    expect(MediaOptions.defaults.toConfig(), shared['defaults']);
    for (final c in shared['options'] as List) {
      final out = MediaOptions.fromConfig(((c as Map)['raw'] as Map).cast());
      (c['want'] as Map).forEach((k, v) => expect(out.toConfig()[k], v, reason: '$k'));
    }
  });

  test('scan, filter, order', () async {
    final all = await shots();
    expect(all.length, 3);
    final first = all.firstWhere((s) => s.name == '20260102030405_1.jpg');
    expect((first.width, first.height, first.listed, first.uploaded, first.taken), (1920, 1080, true, false, 1767323045.0));
    expect([for (final s in kMediaChoices['shots_show']!) MediaLibrary.pick(all, show: s).length], [3, 2, 1, 1]);
    expect([for (final s in MediaLibrary.pick(all, sort: 'largest')) s.size], [300, 100, 50]);
    expect(MediaLibrary.byGame(all, (g) => g).single.size, 450);
    expect((await MediaLibrary.scanShots(steam)).shortcuts.values, ['My Emulator']);
  });

  test('delete goes through a backup and can be undone completely', () async {
    final before = files();
    final out = await MediaLibrary.delete(await shots(), steam, zips, running: closed);
    expect((out.done, out.size, out.problems.length), (3, 450, 0));
    expect(await shots(), isEmpty);
    final backup = (await MediaLibrary.listBackups(zips)).single;
    expect((backup.files, backup.size, backup.games.join()), (3, 450, '220'));
    final back = await MediaLibrary.restore(backup.path, steam, zips, running: closed);
    expect((back.done, back.skipped), (3, 0));
    expect(files(), before);
    expect((await MediaLibrary.restore(backup.path, steam, zips, running: closed)).skipped, 3);
    expect(files(), before);
  });

  test('nothing is touched while Steam runs, starts meanwhile, or outside the folder', () async {
    final before = files();
    final all = await shots();
    await expectLater(MediaLibrary.delete(all, steam, zips, running: () async => true), fails('med_err_steam_runs'));
    var asked = 0;
    await expectLater(MediaLibrary.delete(all, steam, zips, running: () async => asked++ > 0), fails('med_err_steam_runs'));
    final other = write('steam/userdata/7/220/remote/save.jpg', [1]);
    await expectLater(MediaLibrary.delete([Shot(7, '220', other.path, 1, 0)], steam, zips, running: closed), fails('med_err_place'));
    other.parent.parent.deleteSync(recursive: true);
    File(MediaLibrary.indexPath(steam, 7)).writeAsStringSync('"screenshots" {');
    await expectLater(MediaLibrary.delete(all, steam, zips, running: closed), fails('med_err_index'));
    File(MediaLibrary.indexPath(steam, 7)).writeAsStringSync(text);
    expect(files(), before);
  });

  test('a backup of the Python app can be read; bad names are ignored', () async {
    File(zips).parent.createSync(recursive: true);
    Directory(zips).createSync();
    final path = '$zips${sep}screenshots-x.zip';
    final zip = Archive()
      ..addFile(ArchiveFile.string(kMediaManifest, jsonEncode(shared['manifest'])))
      ..addFile(ArchiveFile.string('7/300/screenshots/20260101000000_1.jpg', 'x'));
    for (final n in shared['bad_members'] as List) {
      zip.addFile(ArchiveFile.string('$n', 'x'));
    }
    File(path).writeAsBytesSync(ZipEncoder().encode(zip));
    final n = files().length;
    expect((await MediaLibrary.restore(path, steam, zips, running: closed)).done, 1);
    expect(files().length, n + 1);
    expect((await shots()).firstWhere((s) => s.game == '300').caption, 'from Python');
    for (final n in shared['bad_members'] as List) {
      expect(MediaLibrary.member('$n'), isNull, reason: '$n');
    }
  });

  test('old backups are pruned', () async {
    for (final (i, s) in (await shots()).indexed) {
      await MediaLibrary.delete([s], steam, zips, running: closed, keep: 2, now: 1700000000.0 + i * 60);
    }
    expect([for (final b in await MediaLibrary.listBackups(zips)) b.created], [1700000120.0, 1700000060.0]);
  });

  test('own pictures become JPGs that Steam knows', () async {
    final picture = write('in.png', img.encodePng(img.Image(width: 800, height: 400, numChannels: 4)));
    final bad = write('bad.png', utf8.encode('no picture'));
    expect(await MediaLibrary.picturesOf('"${picture.path}"; ${tmp.path}${sep}nope.png\n${bad.path}'), [picture.path, bad.path]);
    final out = await MediaLibrary.addPictures([picture.path, bad.path, 'gone.png'], steam, 7, '300', zips,
        running: closed, maxSide: 400);
    expect((out.done, out.problems.length), (1, 2));
    final shot = (await shots()).firstWhere((s) => s.game == '300');
    expect((shot.width, shot.height, shot.listed, shot.uploaded), (400, 200, true, false));
    expect(img.decodeJpg(File(shot.path).readAsBytesSync())!.getPixel(5, 5).r, greaterThan(250), reason: 'transparent became white');
    expect(img.decodeJpg(File(shot.thumb!).readAsBytesSync())!.width, kThumbWidth);
    expect(Directory(File(shot.path).parent.path).listSync().whereType<File>().length, 1, reason: 'no rest of the bad one');
    await expectLater(MediaLibrary.addPictures([picture.path], steam, 0, '300', zips, running: closed), fails('med_err_target'));
  });

  test('export as ZIP and folder never overwrites', () async {
    final all = await shots();
    final target = '${tmp.path}${sep}out${sep}x.zip';
    for (var i = 0; i < 2; i++) {
      expect((await MediaLibrary.export(all, target, (_) => 'Half: Life?')).done, 3);
      await MediaLibrary.export(all, '${tmp.path}${sep}plain', (g) => g, kind: 'folder', readable: false, folders: false);
    }
    expect(Directory('${tmp.path}${sep}out').listSync().length, 2);
    expect(Directory('${tmp.path}${sep}plain').listSync().length, 6);
    final names = ZipDecoder().decodeBytes(File(target).readAsBytesSync()).files.map((f) => f.name);
    expect(names.every((n) => n.startsWith('Half Life/Half Life 20')), isTrue, reason: '$names');
    expect(MediaLibrary.safeName('CON'), 'CON_');
  });

  test('Workshop: states, names, versions, leftovers', () async {
    final items = await MediaLibrary.scanWorkshop(steam);
    expect({for (final i in items) i.item: i.state}, {'1': 'ok', '2': 'ok', '3': 'missing', '9': 'unlisted', '5': 'orphan'});
    final cache = <String, dynamic>{};
    var asked = 0;
    Future<Object?> post(String url, Map<String, String> form) async {
      asked = int.parse(form['itemcount']!);
      return shared['details'];
    }

    expect(await MediaLibrary.fetchDetails(items.map((i) => i.item), cache, post: post, now: 1000), 5);
    MediaLibrary.applyDetails(items, cache);
    expect({for (final i in items) i.item: i.state}, {'1': 'ok', '2': 'outdated', '3': 'missing', '9': 'unlisted', '5': 'orphan'});
    expect((items.first.title, items.first.subscribers), ('Fresh', 12));
    await MediaLibrary.fetchDetails(items.map((i) => i.item), cache, post: post, now: 2000);
    expect(asked, 2, reason: 'only what Steam said nothing about');
    expect([for (final s in kMediaChoices['workshop_show']!) MediaLibrary.pickItems(items, s).length], [5, 1, 3, 1]);

    final gone = <String>[];
    Future<(bool, String)> trash(String p) async {
      gone.add(p);
      return (true, '');
    }

    final lib = '${tmp.path}${sep}lib';
    write('lib/steamapps/appmanifest_555.acf', utf8.encode('x'));
    expect((await MediaLibrary.scanWorkshop(steam, libraries: [steam, lib])).any((i) => i.state == 'orphan'), isFalse);
    expect((await MediaLibrary.clean(items, steam, libraries: [steam, lib], trash: trash)).done, 0);
    final out = await MediaLibrary.clean(items, steam, trash: trash);
    expect((out.done, out.size, gone.single.endsWith('555')), (1, 10, true));
  });
}
