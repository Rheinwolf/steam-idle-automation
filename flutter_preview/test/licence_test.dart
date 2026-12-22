import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/family.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/licence.dart';
import 'package:steam_idle_preview/core/licence_texts.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/core/vdf_reader.dart';
import 'package:steam_idle_preview/models.dart';

// The same file is checked by tests/test_licence.py.
final Map<String, dynamic> fx =
    jsonDecode(File('../tests/fixtures/shared/licence.json').readAsStringSync()) as Map<String, dynamic>;
final double now = (fx['now'] as num).toDouble();
final String me = fx['account'] as String;
final Set<int> licensed = {...(fx['licensed'] as List).cast<int>()};
final Map<int, double> weekends = {
  for (final e in (fx['weekends'] as Map).entries) int.parse('${e.key}'): (e.value as num).toDouble(),
};

PreviewGame game(int appid, {int unlocked = 0, int total = 10}) => PreviewGame(
      appid: appid,
      name: 'Game $appid',
      playtimeMinutes: 0,
      targetMinutes: 600,
      achUnlocked: unlocked,
      achTotal: total,
      isFamily: (fx['borrowed'] as List).contains(appid),
    );

final List<PreviewGame> games = [for (final a in fx['games'] as List) game(a as int)];

Map<String, String> reasons(double at) => {
      for (final g in games)
        if (Licence.hold(g, now: at) case final h?) '${g.appid}': h.weekend ? 'weekend' : 'refused',
    };

List<int> _kv(Map<dynamic, dynamic> map) {
  final out = <int>[];
  map.forEach((key, value) {
    out.add(value is Map ? 0 : (value is String ? 1 : 2));
    out.addAll([...utf8.encode('$key'), 0]);
    if (value is Map) {
      out.addAll(_kv(value));
    } else if (value is String) {
      out.addAll([...utf8.encode(value), 0]);
    } else {
      out.addAll((ByteData(4)..setInt32(0, value as int, Endian.little)).buffer.asUint8List());
    }
  });
  return out..add(8);
}

List<int> _u32(int v) => (ByteData(4)..setUint32(0, v, Endian.little)).buffer.asUint8List();

void main() {
  late Directory dir;
  setUp(() {
    dir = Directory.systemTemp.createTempSync('licence_');
    Licence.reset();
  });
  tearDown(() async {
    await Licence.flush();
    Licence.reset();
    dir.deleteSync(recursive: true);
  });

  File file() => File('${dir.path}/${Licence.fileName}');
  Map<String, dynamic> onDisk() => jsonDecode(file().readAsStringSync()) as Map<String, dynamic>;
  Future<void> load({String? account, Set<int>? owned, Map<int, double>? ends}) =>
      Licence.setLibrary(dir.path, account ?? me, owned ?? licensed, ends ?? weekends);

  test('packages: only a free weekend without another package is told apart', () async {
    final steam = Directory('${dir.path}/steam/appcache')..createSync(recursive: true);
    final data = [..._u32(0x06565528), ..._u32(1)];
    for (final p in [
      {'id': 0, 'appids': [200], 'extended': <String, Object>{}},
      ...fx['packages'] as List,
    ]) {
      final m = p as Map;
      data
        ..addAll(_u32(m['id'] as int))
        ..addAll(List.filled(32, 0))
        ..addAll(_kv({
          '${m['id']}': {'extended': m['extended'], 'appids': {for (final (i, a) in (m['appids'] as List).indexed) '$i': a}},
        }));
    }
    File('${steam.path}/packageinfo.vdf').writeAsBytesSync([...data, ..._u32(0xFFFFFFFF)]);
    final ends = <int, double>{}, owned = <int>{};
    final pkg = await SteamVdfReader.readPackageInfo(steam.parent, weekends: ends, licensed: owned);
    expect(pkg.appIds, containsAll([100, 200, 300, 400, 500]));
    expect(ends, weekends);
    expect(owned, licensed);
  });

  test('same games are left out as in the Python app, with the same file', () async {
    file().writeAsStringSync(jsonEncode(fx['file']));
    await load();
    expect(reasons(now), fx['held']);
    expect(reasons((fx['held_later']['at'] as num).toDouble()), fx['held_later']['held']);
    final account = (onDisk()['accounts'] as Map)[me] as Map;
    for (final id in fx['gone_after_load'] as List) {
      expect(account.containsKey('$id'), isFalse); // bought since then
    }
    Licence.configure({'licence_retry_days': fx['held_two_days']['licence_retry_days'] as int});
    expect(reasons(now), fx['held_two_days']['held']);
    Licence.configure({'licence_check': false});
    expect(reasons(now), isEmpty);
  });

  test('a refused game counts as checked until it is tried again by hand or bought', () async {
    await load(owned: {}, ends: {});
    final g = game(600), done = game(601, unlocked: 10), none = game(602, total: 0);
    expect(RunControl.achievementTabOf(g), 'open');
    expect(Licence.noteRefused(g), isTrue);
    for (final other in [done, none]) {
      Licence.noteRefused(other);
    }
    Family.updateHeld([g, done, none], const {});
    expect([g, done, none].map(RunControl.achievementTabOf), ['checked', 'done', 'skipped']);
    expect(g.isOpen, isFalse);
    expect(Family.holdTag(g.ptHold), 'Keine Lizenz');
    expect(Licence.tip(g), contains('Steam hat dieses Spiel'));
    await Licence.flush();
    expect((onDisk()['accounts'][me] as Map).keys, ['600', '601', '602']);

    Licence.retry([g]);
    Family.updateHeld([g], const {});
    expect(RunControl.achievementTabOf(g), 'open');
    expect(Licence.noteRefused(g), isTrue); // Steam still says no
    expect(RunControl.achievementTabOf(g), 'checked');

    await load(owned: {600}, ends: {}); // bought
    Family.updateHeld([g], const {});
    expect(RunControl.achievementTabOf(g), 'open');
    await load(account: 'other', owned: {}, ends: {});
    expect(Licence.held(done), '');
  });

  test('borrowed games and a switched off check stay ordinary errors', () async {
    await load();
    expect(Licence.noteRefused(games.firstWhere((g) => g.isFamily)), isFalse);
    Licence.configure({'licence_check': false});
    expect(Licence.noteRefused(game(600)), isFalse);
    await Licence.flush();
    expect(file().existsSync(), isFalse);
  });

  test('what the other app wrote meanwhile stays; a damaged file is no problem', () async {
    await load(owned: {}, ends: {});
    file().writeAsStringSync(jsonEncode({'version': 1, 'accounts': {me: {'5': {'at': 1.0, 'licensed': false}}}}));
    Licence.noteRefused(game(600));
    await Licence.flush();
    expect((onDisk()['accounts'][me] as Map).keys, ['5', '600']);
    file().writeAsStringSync('{"version": 1, "acc');
    await load();
    expect(Licence.held(game(600)), '');
  });

  test('options are cleaned and every text exists in every language', () {
    expect(normalizeLicence({}), kLicenceDefaults);
    expect(normalizeLicence({'licence_check': 'x', 'licence_retry_days': '900'}),
        {'licence_check': true, 'licence_retry_days': 365});
    expect(normalizeLicence({'licence_check': false, 'licence_retry_days': 0}),
        {'licence_check': false, 'licence_retry_days': 1});
    addTearDown(() => L10n.setLanguage('de'));
    for (final lang in L10n.languageNames.keys.where((l) => l != 'de')) {
      L10n.setLanguage(lang);
      kLicenceDe.forEach((key, german) {
        final text = licT(key);
        expect(text, isNot(german), reason: '$lang $key');
        for (final m in RegExp(r'\{\w+\}').allMatches(german)) {
          expect(text, contains(m[0]), reason: '$lang $key');
        }
      });
    }
  });

  final cc = Platform.isWindows ? '' : ['gcc', 'cc'].firstWhere((c) => Process.runSync('which', [c]).exitCode == 0, orElse: () => '');
  test('worker: Steam refuses one game, or is not there at all', () async {
    final lib = '${dir.path}/steamclient.so';
    expect(
        Process.runSync(cc, ['-shared', '-fPIC', '-o', lib, File('../tests/fake_steam/fake_steamclient.c').absolute.path]).exitCode, 0);
    final dart = '${File(Platform.resolvedExecutable).parent.path}/dart';
    final cache = Platform.environment['FLUTTER_ROOT'];
    final exe = cache != null ? '$cache/bin/cache/dart-sdk/bin/dart' : dart;
    Future<ProcessResult> run(int appid, Map<String, String> env) => Process.run(
        exe, ['bin/steam_worker.dart', '--appid', '$appid', '--dll', lib, '--seconds', '1'],
        environment: {'SteamAppId': '$appid', ...env});
    final all = await Future.wait([
      run(220, {'FAKE_NO_LICENCE': ',220,'}),
      run(400, {'FAKE_NO_LICENCE': ',220,'}),
      run(220, {'FAKE_NOT_LOGGED_IN': '1'}),
    ]);
    expect(all[0].exitCode, 6, reason: '${all[0].stdout}${all[0].stderr}');
    expect(all[0].stdout, contains('STATUS no_licence'));
    expect(all[1].exitCode, 0, reason: '${all[1].stdout}${all[1].stderr}');
    expect(all[2].exitCode, 4); // nobody signed in: an ordinary error
    expect(all[2].stdout, contains('ERROR'));
  }, skip: cc.isEmpty ? 'needs gcc on Linux/macOS' : false, timeout: const Timeout(Duration(minutes: 2)));
}
