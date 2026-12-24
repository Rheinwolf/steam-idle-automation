import 'dart:convert';
import 'dart:io';

import 'package:archive/archive.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/elevate.dart';
import 'package:steam_idle_preview/core/handoff.dart';
import 'package:steam_idle_preview/core/self_update.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

/// v3.6.8: built-in updater (swap the program files, restart, take the running workers over).
void main() {
  late Directory tmp;
  final sep = Platform.pathSeparator;

  setUp(() => tmp = Directory.systemTemp.createTempSync('sia_selfupdate_'));
  tearDown(() {
    try {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      tmp.deleteSync(recursive: true);
    } catch (_) {}
  });

  String makeZip(Map<String, String> files, {String name = 'update.zip'}) {
    final archive = Archive();
    for (final e in files.entries) {
      final bytes = utf8.encode(e.value);
      archive.addFile(ArchiveFile(e.key, bytes.length, bytes));
    }
    final path = '${tmp.path}$sep$name';
    File(path).writeAsBytesSync(ZipEncoder().encode(archive));
    return path;
  }

  test('unsafe names in the update file are refused', () {
    expect(SelfUpdate.safeMember('a/b.dll'), ['a', 'b.dll']);
    expect(SelfUpdate.safeMember('../evil.exe'), isNull);
    expect(SelfUpdate.safeMember('/abs.exe'), isNull);
    expect(SelfUpdate.safeMember('C:/x.exe'), isNull);
    expect(SelfUpdate.safeMember(r'a\..\b'), isNull);
    final zip = makeZip({'../evil.exe': 'x', SelfUpdate.appExeName: 'new'});
    expect(() => SelfUpdate.unpackZip(zip, '${tmp.path}${sep}out'), throwsA(isA<SelfUpdateError>()));
  });

  test('a single top folder in the zip is accepted, a missing exe is not', () {
    final ok = makeZip({'Steam Idle Automation (Flutter)/${SelfUpdate.appExeName}': 'new', 'Steam Idle Automation (Flutter)/data/app.so': 'so'});
    final root = SelfUpdate.unpackZip(ok, '${tmp.path}${sep}out');
    expect(File('$root$sep${SelfUpdate.appExeName}').readAsStringSync(), 'new');
    final bad = makeZip({'readme.txt': 'x'}, name: 'bad.zip');
    expect(() => SelfUpdate.unpackZip(bad, '${tmp.path}${sep}out2'), throwsA(isA<SelfUpdateError>()));
  });

  test('install swaps the files, keeps installed.flag and sweeps the old ones on the next start', () {
    final folder = Directory('${tmp.path}${sep}app')..createSync();
    File('${folder.path}$sep${SelfUpdate.appExeName}').writeAsStringSync('old exe');
    File('${folder.path}${sep}steam_worker.exe').writeAsStringSync('old worker');
    File('${folder.path}${sep}installed.flag').writeAsStringSync('flag');
    final zip = makeZip({
      SelfUpdate.appExeName: 'new exe',
      'steam_worker.exe': 'new worker',
      'data/flutter_assets/x.txt': 'asset',
      'installed.flag': 'must not overwrite',
    });
    final copy = SelfUpdateCopy(SelfUpdateCopy.kindFolder, '${folder.path}$sep${SelfUpdate.appExeName}', folder.path);
    final exe = SelfUpdate.install(zip, copy);
    expect(File(exe).readAsStringSync(), 'new exe');
    expect(File('${folder.path}${sep}steam_worker.exe').readAsStringSync(), 'new worker');
    expect(File('${folder.path}${sep}data${sep}flutter_assets${sep}x.txt').readAsStringSync(), 'asset');
    expect(File('${folder.path}${sep}installed.flag').readAsStringSync(), 'flag');
    expect(File('${folder.path}$sep${SelfUpdate.appExeName}${SelfUpdate.oldSuffix}').existsSync(), isTrue);
    expect(Directory(SelfUpdate.stageDir(folder.path)).existsSync(), isFalse);
    expect(SelfUpdate.sweepLeftovers(folder.path), 2);
    expect(folder.listSync(recursive: true).where((e) => e.path.contains(SelfUpdate.oldSuffix)), isEmpty);
  });

  group('all-users installation (v3.9.3)', () {
    late SelfUpdateCopy copy;
    late String zip, sha;

    setUp(() {
      final folder = Directory('${tmp.path}${sep}locked')..createSync();
      final exe = File('${folder.path}$sep${SelfUpdate.appExeName}')..writeAsStringSync('old');
      copy = SelfUpdateCopy(SelfUpdateCopy.kindFolder, exe.path, folder.path);
      zip = makeZip({SelfUpdate.appExeName: 'new'});
      sha = ElevatedUpdate.fileSha256(zip);
    });
    String program() => File(copy.exe!).readAsStringSync();
    int helper(List<String> args) => ElevatedUpdate.helperMain(args, copy: copy);

    test('the helper only opens files of the temp and user folders', () {
      final other = Directory.systemTemp.createTempSync('sia-other-');
      addTearDown(() => other.deleteSync(recursive: true));
      expect(() => ElevatedUpdate.downloadedZip(zip, roots: [other.path]), throwsA(isA<SelfUpdateError>()));
      expect(ElevatedUpdate.downloadedZip(zip, roots: [other.path, File(zip).parent.path]), isNotEmpty);
    });

    test('the helper swaps the files of its own folder', () {
      expect(helper([ElevatedUpdate.applyFlag, zip, sha, '3.9.4']), ElevatedUpdate.ok);
      expect(program(), 'new');
      expect(File('${copy.folder}$sep${ElevatedUpdate.stageZipName}').existsSync(), isFalse);
    });

    test('a changed file and wrong calls are refused', () {
      expect(helper([ElevatedUpdate.applyFlag, zip, '0' * 64, '3.9.4']), ElevatedUpdate.checksum);
      expect(helper([ElevatedUpdate.applyFlag]), ElevatedUpdate.badCall);
      expect(helper([ElevatedUpdate.applyFlag, zip, 'abc', '3.9.4']), ElevatedUpdate.badCall);
      expect(helper([ElevatedUpdate.applyFlag, zip, sha, '3.9.4 x']), ElevatedUpdate.badCall);
      expect(helper([ElevatedUpdate.applyFlag, '${zip}x', sha, '3.9.4']), ElevatedUpdate.failed);
      expect(program(), 'old');
      expect(File('${copy.folder}$sep${ElevatedUpdate.stageZipName}').existsSync(), isFalse);
    });

    test('the window asks once and understands the answers', () async {
      final exe = await ElevatedUpdate.install(zip, copy, '3.9.4', run: (e, a) async {
        expect(e, copy.exe);
        return helper(a);
      });
      expect(File(exe).readAsStringSync(), 'new');
      expect(ElevatedUpdate.install(zip, copy, '3.9.4', run: (e, a) async => ElevatedUpdate.declined),
          throwsA(isA<ElevationDeclined>()));
      expect(ElevatedUpdate.install(zip, copy, '3.9.4', run: (e, a) async => 99), throwsA(isA<SelfUpdateError>()));
      expect(ElevatedUpdate.needed(copy), isFalse); // a folder we may write to needs no question
    });

    test('command line quoting', () {
      expect(ElevatedUpdate.quoteArg('plain'), 'plain');
      expect(ElevatedUpdate.quoteArg(r'C:\Program Files\x.zip'), r'"C:\Program Files\x.zip"');
      expect(ElevatedUpdate.quoteArg('C:\\a b\\'), '"C:\\a b\\\\"');
      expect(ElevatedUpdate.quoteArg('a"b'), r'"a\"b"');
      expect(ElevatedUpdate.quoteArg(''), '""');
    });
  });

  test('a failed swap puts every file back', () {
    final folder = Directory('${tmp.path}${sep}app')..createSync();
    File('${folder.path}${sep}a.dll').writeAsStringSync('old a');
    File('${folder.path}${sep}b.dll').writeAsStringSync('old b');
    final fresh = Directory('${tmp.path}${sep}new')..createSync();
    File('${fresh.path}${sep}a.dll').writeAsStringSync('new a');
    File('${fresh.path}${sep}b.dll').writeAsStringSync('new b');
    var calls = 0;
    void flaky(String from, String to) {
      calls++;
      if (calls == 4) throw const FileSystemException('locked');
      File(from).renameSync(to);
    }

    expect(() => SelfUpdate.swapTree(fresh.path, folder.path, rename: flaky), throwsA(isA<SelfUpdateError>()));
    expect(File('${folder.path}${sep}a.dll').readAsStringSync(), 'old a');
    expect(File('${folder.path}${sep}b.dll').readAsStringSync(), 'old b');
  });

  test('which copy is this', () {
    final src = SelfUpdate.detectCopy(resolvedExecutable: '/usr/bin/dart', environment: const {});
    expect(src.kind, SelfUpdateCopy.kindSource);
    expect(src.canSwap, isFalse);
    final exe = '${tmp.path}$sep${SelfUpdate.appExeName}';
    final folder = SelfUpdate.detectCopy(resolvedExecutable: exe, environment: const {});
    expect(folder.kind, SelfUpdateCopy.kindFolder);
    expect(folder.folder, tmp.path);
    final portable = '${tmp.path}${sep}SteamIdleAutomation-Flutter-Portable.exe';
    final one = SelfUpdate.detectCopy(resolvedExecutable: exe, environment: {'SIA_PORTABLE_EXE': portable});
    expect(one.kind, SelfUpdateCopy.kindOnefile);
    expect(one.folder, '${tmp.path}$sep${SelfUpdate.folderName}');
    expect(SelfUpdate.dataNextTo('${tmp.path}$sep${SelfUpdate.folderName}${sep}data', one.folder!), isTrue);
    expect(SelfUpdate.dataNextTo('${tmp.path}${sep}elsewhere', one.folder!), isFalse);
  });

  test('restart arguments round trip', () {
    final args = SelfUpdate.restartArgs(4242, replacedOnefile: r'C:\x\Portable.exe');
    final (oldPid, replaced) = SelfUpdate.parseAfterUpdate(['--minimized', ...args]);
    expect(oldPid, 4242);
    expect(replaced, r'C:\x\Portable.exe');
    expect(SelfUpdate.parseAfterUpdate(const []).$1, isNull);
  });

  test('worker output file: only complete lines, from an offset', () {
    final stop = '${tmp.path}${sep}stop_10';
    File(Handoff.outPath(stop)).writeAsStringSync('STATUS running\nACH 3/10\nhalf');
    final (lines, offset) = Handoff.readOutLines(stop);
    expect(lines, ['STATUS running', 'ACH 3/10']);
    File(Handoff.outPath(stop)).writeAsStringSync(' line\nSTATUS done\n', mode: FileMode.append);
    final (more, _) = Handoff.readOutLines(stop, offset);
    expect(more, ['half line', 'STATUS done']);
    expect(Handoff.finalStatusIn([...lines, ...more]), 'finished');
    expect(Handoff.finalStatusIn(['STATUS stopped']), 'stopped');
    expect(Handoff.finalStatusIn(['ACH 1/2']), isNull);
  });

  test('worker hand-over file is written, read and claimed', () {
    final stop = '${tmp.path}${sep}stop_20';
    Handoff.writeWorkerHandoff(stop, 1000.0);
    expect(Handoff.readWorkerHandoff(stop)?['deadline'], 1000.0);
    expect(Handoff.claimWorker(stop, 777), isTrue);
    expect(Handoff.readWorkerHandoff(stop)?['parent'], 777);
    Handoff.removeWorkerFiles(stop);
    expect(Handoff.readWorkerHandoff(stop), isNull);
  });

  test('app hand-over: round trip, consumed once, wrong edition and too old are ignored', () {
    final path = Handoff.appFile(tmp.path);
    final now = Handoff.nowSeconds();
    final job = HandoffJob(
      mode: 'idle',
      appid: 440,
      name: '',
      pid: 1234,
      created: 'abc',
      stopFile: '${tmp.path}${sep}stop_440',
      seconds: 3600,
      startedWall: now - 60,
    ).withInfo(name: 'Team Fortress 2', playtimeMinutes: 125);
    Handoff.saveApp(path, HandoffData(edition: 'flutter', oldPid: 99, created: now, versionFrom: '3.6.7', jobs: [job], modes: ['playtime']));
    final raw = jsonDecode(File(path).readAsStringSync()) as Map<String, dynamic>;
    expect(raw.keys.toList(), [...raw.keys]..sort()); // readable, sorted JSON
    final back = Handoff.loadApp(path, now: now + 5);
    expect(back, isNotNull);
    expect(back!.oldPid, 99);
    expect(back.modes, ['playtime']);
    expect(back.jobsFor('idle').single.name, 'Team Fortress 2');
    expect(back.jobs.single.playtimeMinutes, 125);
    expect(back.jobs.single.seconds, 3600);
    expect(File(path).existsSync(), isFalse);
    Handoff.saveApp(path, HandoffData(edition: 'python', oldPid: 1, created: now, versionFrom: 'x'));
    expect(Handoff.loadApp(path, now: now), isNull);
    Handoff.saveApp(path, HandoffData(edition: 'flutter', oldPid: 1, created: now - 1000, versionFrom: 'x'));
    expect(Handoff.loadApp(path, now: now), isNull);
    // read in the same blink: 1000.06 is written as 1000.1
    Handoff.saveApp(path, HandoffData(edition: 'flutter', oldPid: 1, created: 1000.06, versionFrom: 'x'));
    expect(Handoff.loadApp(path, now: 990, consume: false), isNull);
    expect(Handoff.loadApp(path, now: 1000.06), isNotNull);
  });

  test('the file the Python app writes can be read (same format)', () {
    final path = Handoff.appFile(tmp.path);
    final now = Handoff.nowSeconds();
    File(path).writeAsStringSync(jsonEncode({
      'created': now,
      'edition': 'flutter',
      'jobs': [
        {'appid': 570, 'created': '1', 'mode': 'achievements', 'name': 'Dota 2', 'pid': 5, 'playtime_minutes': 9, 'seconds': 60, 'started_wall': now, 'state': 'running', 'stop_file': 's', 'unlocked_now': 2},
        {'appid': 'broken'},
      ],
      'modes': ['achievements'],
      'old_pid': 3,
      'v': 1,
      'version_from': '3.6.7',
    }));
    final back = Handoff.loadApp(path, now: now)!;
    expect(back.jobs.length, 1);
    expect(back.jobs.single.unlockedNow, 2);
  });

  test('process checks', () {
    expect(Handoff.pidAlive(pid), isTrue);
    final stamp = Handoff.pidCreated(pid);
    if (Platform.isLinux || Platform.isWindows) expect(stamp, isNotEmpty);
    expect(Handoff.sameProcess(pid, stamp), isTrue);
    expect(Handoff.sameProcess(pid, 'not-me'), stamp.isEmpty);
  });
}
