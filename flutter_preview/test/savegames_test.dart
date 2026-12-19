import 'dart:convert';
import 'dart:io';

import 'package:archive/archive.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/savegames.dart';

const acc = 12345678;

Future<String> makeSteam(Directory root) async {
  final sep = Platform.pathSeparator;
  final steam = '${root.path}${sep}Steam';
  final remote = Directory([steam, 'userdata', '$acc', '620', 'remote', 'sub'].join(sep));
  await remote.create(recursive: true);
  await File('${remote.parent.path}${sep}save1.dat').writeAsString('level 3');
  await File('${remote.path}${sep}slot.bin').writeAsBytes([0, 1]);
  final shots = Directory([steam, 'userdata', '$acc', '760', 'remote'].join(sep));
  await shots.create(recursive: true);
  await File('${shots.path}${sep}x.jpg').writeAsString('x');
  await Directory([steam, 'userdata', '$acc', '440', 'remote'].join(sep)).create(recursive: true);
  return steam;
}

void main() {
  late Directory tmp;
  setUp(() async => tmp = await Directory.systemTemp.createTemp('sg_test'));
  tearDown(() async => tmp.delete(recursive: true));

  test('account id and keep normalisation', () {
    expect(Savegames.accountId('${kSteamId64Base + acc}'), acc);
    expect(Savegames.accountId('$acc'), acc);
    expect(Savegames.accountId('x'), 0);
    expect(Savegames.normalizeKeep('-3'), 0);
    expect(Savegames.normalizeKeep('abc'), Savegames.defaultKeep);
  });

  test('scan lists only games with files', () async {
    final steam = await makeSteam(tmp);
    final saves = await Savegames.scan(steam, names: (a) => a == 620 ? 'Portal 2' : 'App $a');
    expect(saves.map((s) => (s.appid, s.files, s.name)).toList(), [(620, 2, 'Portal 2')]);
    expect(await Savegames.scan(steam, account: 999), isEmpty);
  });

  test('backup writes the same ZIP layout as the Python app', () async {
    final steam = await makeSteam(tmp);
    final dest = '${tmp.path}${Platform.pathSeparator}backups';
    final save = (await Savegames.scan(steam)).single;
    final b = await Savegames.backup(save, dest, now: 1700000000);
    final archive = ZipDecoder().decodeBytes(await File(b.path).readAsBytes());
    expect(archive.files.map((f) => f.name).toSet(), {'remote/save1.dat', 'remote/sub/slot.bin', Savegames.manifest});
    final meta = jsonDecode(utf8.decode(archive.findFile(Savegames.manifest)!.content));
    expect(meta['appid'], 620);
    final listed = await Savegames.listBackups(dest);
    expect(listed.single.files, 2);
  });

  test('prune keeps newest manual backups and every safety backup', () async {
    final steam = await makeSteam(tmp);
    final dest = '${tmp.path}${Platform.pathSeparator}backups';
    final save = (await Savegames.scan(steam)).single;
    await Savegames.backup(save, dest, tag: Savegames.tagBeforeRestore, keep: 0, now: 1600000000);
    for (var i = 0; i < 4; i++) {
      await Savegames.backup(save, dest, keep: 2, now: 1700000000.0 + i * 60);
    }
    final left = await Savegames.listBackups(dest, appid: 620);
    expect(left.where((b) => b.tag == Savegames.tagManual).length, 2);
    expect(left.where((b) => b.tag == Savegames.tagBeforeRestore).length, 1);
    expect(left.first.created, 1700000180.0);
  });

  test('restore backs up first and refuses unsafe paths', () async {
    final steam = await makeSteam(tmp);
    final sep = Platform.pathSeparator;
    final dest = '${tmp.path}${sep}backups';
    final save = (await Savegames.scan(steam)).single;
    final old = await Savegames.backup(save, dest, now: 1700000000);
    await File('${save.path}${sep}save1.dat').writeAsString('level 9');
    final res = await Savegames.restore(old, save.path, dest, account: acc, now: 1700000500);
    expect(res.ok, isTrue);
    expect(res.files, 2);
    expect(await File('${save.path}${sep}save1.dat').readAsString(), 'level 3');
    final safety = await Savegames.readBackup(res.safetyBackup!);
    expect(safety!.tag, Savegames.tagBeforeRestore);

    final evil = Archive()
      ..addFile(ArchiveFile.string('remote/../../escape.txt', 'x'))
      ..addFile(ArchiveFile.string(Savegames.manifest, '{"appid": 620, "created": 1}'));
    final evilPath = '${tmp.path}${sep}evil.zip';
    await File(evilPath).writeAsBytes(ZipEncoder().encodeBytes(evil));
    final item = await Savegames.readBackup(evilPath);
    final bad = await Savegames.restore(item!, '${tmp.path}${sep}t${sep}remote', dest);
    expect(bad.ok, isFalse);
    expect(File('${tmp.path}${sep}escape.txt').existsSync(), isFalse);
    expect(Savegames.safeMember('remote/a/b.sav'), ['a', 'b.sav']);
    expect(Savegames.safeMember('other/x'), isNull);
  });
}
