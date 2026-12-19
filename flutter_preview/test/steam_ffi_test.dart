import 'dart:ffi';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/steam_ffi.dart';

typedef _StateNative = Int32 Function(Int32 which);
typedef _StateDart = int Function(int which);

String? _buildFake() {
  if (Platform.isWindows) return null;
  final cc = ['gcc', 'cc'].firstWhere(
      (c) => Process.runSync('which', [c]).exitCode == 0,
      orElse: () => '');
  if (cc.isEmpty) return null;
  final src = File('../tests/fake_steam/fake_steamclient.c');
  if (!src.existsSync()) return null;
  final dir = Directory.systemTemp.createTempSync('fake_steamclient_');
  final out = '${dir.path}/steamclient.so';
  final r = Process.runSync(cc, ['-shared', '-fPIC', '-o', out, src.absolute.path]);
  return r.exitCode == 0 ? out : null;
}

void main() {
  test('recognises the Steam client library by name', () {
    expect(isSteamClientLibrary(r'C:\Program Files (x86)\Steam\steamclient64.dll'), isTrue);
    expect(isSteamClientLibrary('/home/x/.steam/sdk64/steamclient.so'), isTrue);
    expect(isSteamClientLibrary(r'D:\Games\X\steam_api64.dll'), isFalse);
  });

  final fake = _buildFake();
  test('steamclient session: pipe, user, vtable stats, release', () {
    final session = SteamSession.open(fake!);
    expect(session, isA<SteamClientSession>());
    expect(session.init(), 'steamclient');
    final state = (session as SteamClientSession).lib.lookupFunction<_StateNative, _StateDart>('fake_state');
    expect(state(0), 1); // pipe
    expect(state(1), 1); // user

    final stats = session.stats()!;
    stats.request!(stats.self);
    expect(stats.getNum(stats.self), 3);
    final flag = NativeMem.alloc(4);
    final times = NativeMem.alloc(4).cast<Uint32>();
    var unlocked = 0;
    for (var i = 0; i < 3; i++) {
      final name = stats.getName(stats.self, i);
      flag[0] = 0;
      expect(stats.getAch(stats.self, name, flag), 1);
      if (flag[0] == 0 && stats.setAch(stats.self, name) == 1) unlocked++;
    }
    expect(unlocked, 2);
    expect(stats.storeStats(stats.self), 1);
    final two = NativeMem.cString('ACH_TWO');
    expect(stats.clearAch(stats.self, two), 1);
    expect(stats.getTime!(stats.self, two, flag, times), 1);
    expect(flag[0], 0);
    expect(state(7), 2); // ONE + THREE unlocked, TWO locked again
    expect(state(4), 1); // StoreStats once
    NativeMem.free(two);
    NativeMem.free(flag);
    NativeMem.free(times.cast());

    session.runCallbacks();
    expect(state(6), 3); // callback queue drained
    session.shutdown();
    expect(state(2), 1); // pipe released
    expect(state(3), 1); // user released
  }, skip: fake == null ? 'needs gcc on Linux/macOS' : false);
}
