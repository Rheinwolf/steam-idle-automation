import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/other_device.dart';
import 'package:steam_idle_preview/core/other_device_texts.dart';

// v3.9.5: same cases as tests/test_other_device.py of the Python app.
const _sid = '76561198000000001';
final _key = 'A' * 32;

String _jwt([num exp = 4e9]) => 'h.${base64Url.encode(utf8.encode(jsonEncode({'exp': exp}))).replaceAll('=', '')}.s';
final _login = '$_sid%7C%7C${_jwt()}';

/// Answers the two Steam APIs. A client with `null` games does not answer.
class _FakeSteam {
  _FakeSteam({this.gameid, this.name = '', this.visible = 3, this.clients = const {}, this.goodToken});
  final Object? gameid;
  final String name;
  final int visible;
  final Map<String, List<(int, String)>?> clients;
  final String? goodToken; // set: only this token works, the community site hands it out
  bool profileDown = false;
  int calls = 0;

  Future<(int, String)> get(Uri uri, String cookies) async {
    calls++;
    final q = uri.queryParameters;
    if (uri.path.contains('GetPlayerSummaries')) {
      if (profileDown) throw const FormatException('down');
      return (
        200,
        jsonEncode({
          'response': {
            'players': [
              {
                'steamid': _sid,
                'communityvisibilitystate': visible,
                if (gameid != null) 'gameid': '$gameid',
                if (gameid != null) 'gameextrainfo': name,
              },
            ],
          },
        }),
      );
    }
    if (uri.path.contains('ajaxgetasyncconfig')) {
      expect(cookies, contains('steamLoginSecure='));
      if (goodToken == null) return (200, '<!DOCTYPE html>');
      return (200, jsonEncode({'success': 1, 'data': {'webapi_token': goodToken}}));
    }
    if (q['access_token'] != (goodToken ?? _jwt())) return (401, '');
    final names = clients.keys.toList();
    if (uri.path.contains('GetAllClientLogonInfo')) {
      return (
        200,
        jsonEncode({
          'response': {
            'sessions': [
              for (var i = 0; i < names.length; i++) {'client_instanceid': '${i + 1}', 'machine_name': names[i]},
            ],
          },
        }),
      );
    }
    final games = clients[names[int.parse(q['client_instanceid']!) - 1]];
    return (
      200,
      jsonEncode({
        'response': games == null
            ? {}
            : {
                'client_info': {
                  'package_version': 1,
                  'running_games': [for (final (id, n) in games) {'appid': id, 'extra_info': n}],
                },
              },
      }),
    );
  }
}

Future<OdResult> _probe(
  _FakeSteam steam, {
  Map<String, dynamic> opts = const {},
  Set<int> ours = const {},
  Set<int> local = const {},
  Set<int> ignored = const {},
  String? key,
  String? login,
}) =>
    OdProber(get: steam.get, local: () async => local, host: 'TOBI-PC').probe(
      OdOptions.fromConfig(opts),
      apiKey: key ?? _key,
      steamId: _sid,
      sessionId: 's',
      loginSecure: login ?? _login,
      ours: ours,
      ignored: ignored,
    );

List<(int, String)> _ids(OdResult r) => [for (final h in r.hits) (h.appid, h.device)];

void main() {
  group('profile', () {
    test('own idle games never count, another game does', () async {
      final own = await _probe(_FakeSteam(gameid: 620), ours: {620, 400}, login: '');
      expect(own.hits, isEmpty);
      expect(own.states, {'profile': OdState.ok, 'devices': OdState.noLogin});
      expect(_ids(await _probe(_FakeSteam(gameid: 1145360, name: 'Hades'), ours: {620}, login: '')), [(1145360, '')]);
      expect((await _probe(_FakeSteam(gameid: 1145360), local: {1145360}, login: '')).hits, isEmpty);
    });

    test('a just stopped idle game is remembered for five minutes', () async {
      var now = DateTime(2026);
      final prober = OdProber(get: _FakeSteam(gameid: 620).get, local: () async => {}, host: 'x', clock: () => now);
      Future<int> ask(Set<int> ours) async =>
          (await prober.probe(const OdOptions(), apiKey: _key, steamId: _sid, ours: ours)).hits.length;
      expect(await ask({620}), 0);
      now = now.add(kOdOwnGrace - const Duration(seconds: 1));
      expect(await ask({}), 0);
      now = now.add(const Duration(seconds: 2));
      expect(await ask({}), 1);
    });

    test('the next program knows what the previous one ran (update, restart)', () async {
      final dir = Directory.systemTemp.createTempSync('sia_own');
      addTearDown(() => dir.deleteSync(recursive: true));
      final file = '${dir.path}${Platform.pathSeparator}$kOdOwnFile';
      var now = DateTime(2026);
      OdProber program() =>
          OdProber(get: _FakeSteam(gameid: 620).get, local: () async => {}, host: 'x', clock: () => now, ownFile: () => file);
      Future<int> ask(OdProber p) async => (await p.probe(const OdOptions(), apiKey: _key, steamId: _sid)).hits.length;
      final before = program()..remember([620]);
      await before.syncOwn();
      now = now.add(const Duration(seconds: 15));
      expect(await ask(program()), 0);
      now = now.add(kOdOwnGrace);
      expect(await ask(program()), 1);
      File(file).writeAsStringSync('{broken');
      expect(await ask(program()), 1);
    });

    test('private profile, missing key and errors are no answer', () async {
      final hidden = await _probe(_FakeSteam(visible: 1), login: '');
      expect(hidden.states['profile'], OdState.hidden);
      expect(hidden.answered, isEmpty);
      expect((await _probe(_FakeSteam(gameid: 5), key: '', login: '')).states['profile'], OdState.noKey);
      expect((await _probe(_FakeSteam(gameid: 5)..profileDown = true, login: '')).states['profile'], OdState.error);
    });

    test('non-Steam games (64-bit ids) and ignored apps do not count', () async {
      final shortcut = (BigInt.from(3000000000) << 32) | BigInt.from(0x02000000);
      expect(odSplitGameId('$shortcut'), 0);
      expect((await _probe(_FakeSteam(gameid: shortcut), opts: {'other_device_nonsteam': true}, login: '')).hits, isEmpty);
      expect((await _probe(_FakeSteam(gameid: 431960), login: '')).hits, isEmpty);
      expect((await _probe(_FakeSteam(gameid: 777), ignored: {777}, login: '')).hits, isEmpty);
    });
  });

  group('device list', () {
    test('the same game as idled here counts on the Deck', () async {
      final r = await _probe(
        _FakeSteam(gameid: 620, clients: {
          'TOBI-PC': [(620, ''), (400, '')],
          'steamdeck': [(620, 'Portal 2')],
        }),
        ours: {620, 400},
      );
      expect(_ids(r), [(620, 'steamdeck')]);
      expect(r.devices.first.here, isTrue);
    });

    test('only this PC idles: nothing found, both sources answered', () async {
      final r = await _probe(_FakeSteam(gameid: 620, clients: {'tobi-pc': [(620, '')], 'steamdeck': []}), ours: {620});
      expect(r.hits, isEmpty);
      expect(r.answered, {'profile', 'devices'});
    });

    test('a game both sources know is named once, skipped devices never count', () async {
      final clients = {'TOBI-PC': <(int, String)>[], 'IdlePC2': [(10, 'CS')]};
      expect(_ids(await _probe(_FakeSteam(gameid: 10, clients: clients))), [(10, 'IdlePC2')]);
      expect((await _probe(_FakeSteam(gameid: 10, clients: clients), opts: {'other_device_skip_devices': 'idlepc2'})).hits, isEmpty);
    });

    test('non-Steam games are an option', () async {
      final steam = _FakeSteam(clients: {'TOBI-PC': [], 'steamdeck': [(3000000000, 'Emu')]});
      expect((await _probe(steam)).hits, isEmpty);
      expect(_ids(await _probe(steam, opts: {'other_device_nonsteam': true})), [(0, 'steamdeck')]);
    });

    test('a renamed PC is found by its idle games, a silent device makes the list incomplete', () async {
      final renamed = await _probe(_FakeSteam(clients: {'old': [(1, ''), (2, '')], 'steamdeck': []}), ours: {1, 2});
      expect(renamed.hits, isEmpty);
      expect(renamed.devices.first.here, isTrue);
      final silent = await _probe(_FakeSteam(clients: {'TOBI-PC': [], 'steamdeck': null}));
      expect(silent.states['devices'], OdState.ok);
      expect(silent.answered, {'profile'});
    });

    test('an expired login uses a fresh token or says so', () async {
      final clients = {'TOBI-PC': <(int, String)>[], 'steamdeck': [(5, 'Five')]};
      final old = '$_sid||${_jwt(1)}';
      expect(odTokenFromLogin(old), '');
      expect(odTokenFromLogin(_login), _jwt());
      expect(_ids(await _probe(_FakeSteam(clients: clients, goodToken: 'fresh'), login: old)), [(5, 'steamdeck')]);
      expect(_ids(await _probe(_FakeSteam(clients: clients, goodToken: 'fresh'))), [(5, 'steamdeck')]);
      expect((await _probe(_FakeSteam(clients: clients), login: old)).states['devices'], OdState.denied);
    });

    test('switched off sources ask nothing', () async {
      final steam = _FakeSteam(gameid: 5);
      final r = await _probe(steam, opts: {'other_device_profile': false, 'other_device_devices': false});
      expect(steam.calls, 0);
      expect(r.states.values.toSet(), {OdState.off});
    });

    test('computer names', () {
      expect(odIsThisPc('DESKTOP-ABCDEFG', 'desktop-abcdefg'), isTrue);
      expect(odIsThisPc('VERYLONGCOMPUTE', 'VeryLongComputerName'), isTrue);
      expect(odIsThisPc('mac', 'mac.local'), isTrue);
      expect(odIsThisPc('steamdeck', 'TOBI-PC'), isFalse);
      expect(odIsThisPc('', ''), isFalse);
    });
  });

  group('watcher', () {
    late DateTime now;
    late OdWatcher watch;
    setUp(() {
      now = DateTime(2026);
      watch = OdWatcher(clock: () => now);
    });
    OdAction step(num minute, {String? hit, OdState profile = OdState.ok, OdState? devices, int resume = 2, int error = 15}) {
      now = DateTime(2026).add(Duration(seconds: (minute * 60).round()));
      return watch.update(
        OdResult(hits: [if (hit != null) OdHit(1, source: hit)], states: {'profile': profile, 'devices': ?devices}),
        resumeMinutes: resume,
        errorMinutes: error,
      );
    }

    test('pauses once, resumes after the wait, a restarted game begins it again', () {
      expect(step(0, hit: 'profile'), OdAction.pause);
      expect(step(1), OdAction.none);
      expect(step(2, hit: 'profile'), OdAction.none);
      expect(step(3), OdAction.none);
      expect(step(4.5), OdAction.none);
      expect(step(5), OdAction.resume);
      expect(watch.active, isFalse);
    });

    test('an error is not the end of the game; 0 waits forever', () {
      step(0, hit: 'profile');
      for (var m = 1; m < 15; m++) {
        expect(step(m, profile: OdState.error), OdAction.none);
      }
      expect(step(16, profile: OdState.error), OdAction.giveUp);
      step(20, hit: 'profile');
      step(21, profile: OdState.error, error: 0);
      expect(step(9999, profile: OdState.error, error: 0), OdAction.none);
    });

    test('the source that saw the game must answer', () {
      step(0, hit: 'devices', devices: OdState.ok);
      expect(step(1, devices: OdState.error, resume: 0), OdAction.none);
      expect(step(2, devices: OdState.ok, resume: 0), OdAction.resume);
    });
  });

  test('config keys: defaults, limits and round trip', () async {
    final dir = await Directory.systemTemp.createTemp('od');
    addTearDown(() => dir.delete(recursive: true));
    await File('${dir.path}/config.json').writeAsString(jsonEncode({'other_device_check_seconds': 90}));
    final d = (await ConfigStore.loadReadOnly(overrideDir: dir.path)).config.otherDevice;
    expect(d.checkSeconds, 90);
    expect(d.enabled, isTrue);
    expect(d.modes, kOdModes);
    final o = OdOptions.fromConfig(const {
      'other_device_check_seconds': '5',
      'other_device_resume_minutes': 'x',
      'other_device_error_minutes': 99999,
      'other_device_action': 'explode',
      'other_device_modes': ['cards', 'nonsense'],
      'other_device_skip_devices': 'PC2, pc2; Deck',
    });
    expect((o.checkSeconds, o.resumeMinutes, o.errorMinutes, o.action), (kOdCheckMin, 2, 1440, 'pause'));
    expect(o.modes, ['cards']);
    expect(o.skipDevices, ['PC2', 'Deck']);
    expect(OdOptions.fromConfig(jsonDecode(jsonEncode(o.toConfig())) as Map<String, dynamic>).toConfig(), o.toConfig());
    expect(o.patched({'other_device_modes': []}).modes, isEmpty);
  });

  test('every text is in the tables and every state has a text', () {
    for (final t in kOdDe.values) {
      expect(enTexts.containsKey(t), isTrue, reason: t);
    }
    for (final s in OdState.values) {
      expect(kOdDe.containsKey(kOdStateKey[s]), isTrue, reason: '$s');
    }
  });
}
