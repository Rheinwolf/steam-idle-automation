import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/storage.dart';

const manifest = '''"AppState"
{
	"appid"		"620"
	"name"		"Portal 2"
	"StateFlags"		"4"
	"installdir"		"Portal 2"
	"LastPlayed"		"1710000000"
	"SizeOnDisk"		"13000000000"
}
''';

Future<void> write(String path, int size) async {
  final f = File(path);
  await f.parent.create(recursive: true);
  await f.writeAsBytes(List.filled(size, 1));
}

void main() {
  test('parses an app manifest', () {
    final a = StorageScan.parseManifest(manifest, '/lib')!;
    expect(a.appid, 620);
    expect(a.size, 13000000000);
    expect(a.updating, isFalse);
    expect(StorageScan.parseManifest('"AppState" {}', '/lib'), isNull);
  });

  test('scan lists apps and only orphaned leftovers', () async {
    final tmp = await Directory.systemTemp.createTemp('stor');
    addTearDown(() => tmp.delete(recursive: true));
    final steam = '${tmp.path}/Steam';
    final sa = '$steam/steamapps';
    await write('$sa/appmanifest_620.acf', 0);
    await File('$sa/appmanifest_620.acf').writeAsString(manifest);
    await File('$sa/appmanifest_10.acf')
        .writeAsString(manifest.replaceAll('"620"', '"10"').replaceAll('"4"', '"6"'));
    await write('$sa/shadercache/620/a', 100);
    await write('$sa/shadercache/999/b', 300);
    await write('$sa/workshop/content/888/x', 50);
    await write('$sa/downloading/10/p', 70);
    await write('$sa/downloading/777/p', 20);
    final r = await StorageScan.scan(steam, disk: (_) async => (1000, 600));
    expect(r.folders.single.free, 600);
    expect(r.apps.map((a) => a.appid).toSet(), {620, 10});
    expect({for (final l in r.leftovers) (l.kind, l.appid, l.size)},
        {(LeftoverKind.shadercache, 999, 300), (LeftoverKind.workshop, 888, 50), (LeftoverKind.downloading, 777, 20)});
    expect(r.leftovers.first.appid, 999);
  });

  test('only leftover folders are safe to remove', () {
    expect(StorageScan.isSafeLeftover('/g/Steam/steamapps/shadercache/1', '/g/Steam'), isTrue);
    expect(StorageScan.isSafeLeftover(r'D:\SteamLibrary\steamapps\workshop\content\2', r'D:\SteamLibrary'), isTrue);
    expect(StorageScan.isSafeLeftover('/g/Steam/steamapps/common/Portal 2', '/g/Steam'), isFalse);
    expect(StorageScan.isSafeLeftover('/g/Steam/steamapps/shadercache/../common/1', '/g/Steam'), isFalse);
  });

  test('windows trash goes through the recycle bin', () async {
    final tmp = await Directory.systemTemp.createTemp("it's");
    addTearDown(() async {
      if (await tmp.exists()) await tmp.delete(recursive: true);
    });
    final calls = <List<String>>[];
    final (ok, _) = await StorageScan.moveToTrash(tmp.path, platform: 'windows', run: (exe, args) async {
      calls.add(args);
      return ProcessResult(0, 0, '', '');
    });
    expect(ok, isTrue);
    expect(calls.single.last, contains('SendToRecycleBin'));
    expect(calls.single.last, contains("it''s"));
  });

  test('human size', () {
    expect(StorageScan.humanSize(512), '512 B');
    expect(StorageScan.humanSize(13000000000), '12.1 GB');
  });
}
