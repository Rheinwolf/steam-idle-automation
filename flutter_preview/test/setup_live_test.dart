import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/handoff.dart';
import 'package:steam_idle_preview/core/self_update.dart';
import 'package:steam_idle_preview/core/setup_live.dart';

/// v4.1.6: a Setup updates the running program (the Windows side runs for real in preview-setup.yml).
void main() {
  late Directory tmp;
  late String app;
  late FileSigns signs;
  late SelfUpdateCopy copy;
  const token = 'abc12345';

  setUp(() {
    tmp = Directory.systemTemp.createTempSync('sia_live_');
    app = '${tmp.path}/app';
    Directory(app).createSync();
    signs = FileSigns(app);
    copy = SelfUpdateCopy(SelfUpdateCopy.kindFolder, '$app/program', app);
  });
  tearDown(() => tmp.deleteSync(recursive: true));

  void ask({int? by, String token = token}) => File(signs.requestFile)
    ..parent.createSync(recursive: true)
    ..writeAsStringSync(jsonEncode({'pid': by ?? pid, 'token': token, 'v': 1, 'version': '9.9.9'}));
  bool shown(String name) => File('${signs.dir}/$name').existsSync();
  SetupLive live({bool gone = false}) => SetupLive(copy: copy, signs: signs, gone: (_) => gone);

  test('only a program folder shows the sign, and only while the setting is on', () {
    expect(SetupSigns.of(const SelfUpdateCopy(SelfUpdateCopy.kindSource, null, null)), isNull);
    expect(SetupSigns.of(SelfUpdateCopy(SelfUpdateCopy.kindOnefile, '$app/x.exe', app)), isNull);
    final l = live();
    expect(l.tick(true), isNull);
    expect(shown('Live-$pid'), isTrue);
    expect(l.tick(false), isNull);
    expect(Directory(signs.dir).existsSync(), isFalse);
  });

  test('a broken, old or orphaned request is ignored', () {
    final l = live()..tick(true);
    File(signs.requestFile).writeAsStringSync('{"pid": 1');
    expect(l.tick(true), isNull);
    ask(token: '../../etc');
    expect(l.tick(true), isNull);
    ask();
    expect(live(gone: true).tick(true), isNull);
    expect(l.tick(true)?.version, '9.9.9');
    l.refuse();
    expect(shown('Heard-$pid-$token'), isFalse);
    expect(l.tick(true), isNull, reason: 'the same request is not answered twice');
  });

  test('heard, ready, and back as soon as the request is gone', () async {
    final l = live()..tick(true);
    ask();
    expect(l.tick(true)?.token, token);
    expect(shown('Heard-$pid-$token'), isTrue);
    final wait = l.standBy('${tmp.path}/none.json', step: const Duration(milliseconds: 5));
    await Future<void>.delayed(const Duration(milliseconds: 40));
    expect(shown('Ready-$pid-$token'), isTrue);
    Directory(app).deleteSync(); // the Linux Setup replaces the whole folder
    File(signs.requestFile).deleteSync();
    expect(await wait, 'the Setup is done');
    expect(Directory(signs.dir).existsSync(), isFalse, reason: 'nothing is left behind');
    final started = <List<String>>[];
    await l.startAgain(launch: (exe, args) async => started.add([exe, ...args]));
    expect(started.single, ['$app/program', '--after-update', '$pid']);
  });

  test('a Setup that crashed does not keep the program waiting', () async {
    var gone = false;
    final l = SetupLive(copy: copy, signs: signs, gone: (_) => gone)..tick(true);
    ask();
    l.tick(true);
    gone = true;
    expect(await l.standBy('${tmp.path}/none.json'), 'the Setup ended early');
  });

  test('waiting keeps the hand-over young', () {
    final stop = '${tmp.path}/stop_1';
    final baton = '${tmp.path}/baton.json';
    HandoffData data(double created) => HandoffData(edition: 'flutter', oldPid: 1, created: created, versionFrom: '1', jobs: [
          HandoffJob(
              mode: 'idle', appid: 480, name: 'Spacewar', pid: pid, created: Handoff.pidCreated(pid), stopFile: stop, seconds: 60, startedWall: created)
        ], modes: [
          'playtime'
        ]);
    final then = Handoff.nowSeconds() - Handoff.maxAgeSeconds + 20;
    Handoff.saveApp(baton, data(then));
    Handoff.writeWorkerHandoff(stop, then);
    SetupLive.renew(baton);
    final fresh = Handoff.loadApp(baton)!;
    expect(fresh.created, greaterThan(then + 500));
    expect(fresh.jobs.single.appid, 480);
    expect(fresh.modes, ['playtime']);
    expect(Handoff.readWorkerHandoff(stop)!['deadline'], greaterThan(Handoff.nowSeconds() + 200));
  }, skip: Platform.isMacOS ? 'the hand-over exists on Windows and Linux' : false);

  test('the settings are on by default and stay in range', () {
    const c = AppConfig();
    expect((c.setupLiveUpdate, c.setupLiveWaitMinutes), (true, 10));
    expect([null, 'x', 0, 7, '9', 999].map(SetupLive.clampWait), [10, 10, 1, 7, 9, 60]);
  });
}
