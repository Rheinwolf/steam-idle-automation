// v3.8.2: Ludusavi manifest support – same cases as tests/test_ludusavi.py.
import 'dart:convert';
import 'dart:io';

import 'package:archive/archive.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/ludusavi.dart';
import 'package:steam_idle_preview/core/savegames.dart';

const String sample = r'''---
"! Quoted: Game !":
  files:
    "<home>/.quoted/save.dat":
      tags:
        - save
  installDir:
    "Quoted Game": {}
  steam:
    id: 111
Plain Game:
  cloud:
    steam: true
  files:
    <base>/saves:
      tags:
        - save
      when:
        - os: linux
          store: steam
        - os: windows
    <base>/settings.ini:
      tags:
        - config
    <xdgConfig>/PlainGame/prefs.json:
      when:
        - os: linux
    <winAppData>/PlainGame:
      tags:
        - save
      when:
        - os: windows
    "<root>/userdata/<storeUserId>/222/remote/cloud.sav":
      tags:
        - save
  id:
    steamExtra:
      - 223
  installDir:
    PlainGame: {}
  launch:
    "<base>/game.exe":
      - when:
          - bit: 64
            os: windows
            store: steam
  registry:
    HKEY_CURRENT_USER/Software/Plain Game:
      tags:
        - config
  steam:
    id: 222
No Files Game:
  installDir:
    Nothing: {}
  steam:
    id: 333
Alias Game:
  alias: Plain Game
Not On Steam:
  files:
    <home>/x:
      tags:
        - save
''';

void main() {
  final sep = Platform.pathSeparator;
  late Directory tmp;
  late String steam, home;
  setUp(() {
    tmp = Directory.systemTemp.createTempSync('lud_test');
    steam = '${tmp.path}${sep}Steam';
    home = '${tmp.path}${sep}home';
    final game = [steam, 'steamapps', 'common', 'PlainGame'].join(sep);
    Directory('$game${sep}saves').createSync(recursive: true);
    File('$game${sep}saves${sep}slot1.sav').writeAsStringSync('one');
    File('$game${sep}settings.ini').writeAsStringSync('[x]');
    Directory([home, '.config', 'PlainGame'].join(sep)).createSync(recursive: true);
    File([home, '.config', 'PlainGame', 'prefs.json'].join(sep)).writeAsStringSync('{}');
    Directory([home, '.config', 'Empty'].join(sep)).createSync(recursive: true);
    final cloud = [steam, 'userdata', '42', '222', 'remote'].join(sep);
    Directory(cloud).createSync(recursive: true);
    File('$cloud${sep}cloud.sav').writeAsStringSync('c');
  });
  tearDown(() {
    CacheStore.closeAll();
    tmp.deleteSync(recursive: true);
  });

  LudContext ctx() => Ludusavi.systemContext([steam], [], account: 42, os: 'linux', env: {}, home: home);

  test('parser keeps Steam games with files, quoted keys, steamExtra', () {
    final games = Ludusavi.parseManifest(sample);
    expect(games.keys.toList()..sort(), [111, 222, 223]);
    final plain = games[222]!;
    expect(identical(games[223], plain), isTrue);
    expect(plain['dirs'], ['PlainGame']);
    expect(plain['cloud'], isTrue);
    expect((plain['files'] as List).first[0], '<base>/saves');
    expect((plain['files'] as List).first[2], [
      ['linux', 'steam'],
      ['windows', '']
    ]);
    expect(plain['registry'], [
      ['HKEY_CURRENT_USER/Software/Plain Game', ['config'], []]
    ]);
    expect(games[111]!['name'], '! Quoted: Game !');
    expect(Ludusavi.splitKey(r'"a \"b\": c": 5'), ('a "b": c', '5'));
  }, skip: Platform.isWindows ? 'paths are Linux-style' : null);

  test('same result as the Python parser (JSON shape)', () {
    final games = Ludusavi.parseManifest(sample);
    final json = jsonEncode({for (final e in games.entries) '${e.key}': e.value});
    expect(json.contains('"<xdgConfig>/PlainGame/prefs.json",[],[["linux",""]]'), isTrue);
  });

  test('locate finds places and makes them portable', () {
    final games = Ludusavi.parseManifest(sample);
    final f = Ludusavi.locate(222, games[222]!, ctx(), LudOptions());
    final portable = f.locations.map((l) => l.portable).toList()..sort();
    expect(portable, containsAll(['<base>/saves', '<base>/settings.ini', '<xdgConfig>/PlainGame/prefs.json',
        '<root>/userdata/42/222/remote/cloud.sav']));
    expect(portable.contains('<winAppData>/PlainGame'), isFalse);
    expect(f.registry, isEmpty);
    final filtered = Ludusavi.locate(222, games[222]!, ctx(), LudOptions(tagConfig: false, untagged: false),
        skip: [[steam, 'userdata', '42', '222', 'remote'].join(sep)]);
    expect(filtered.locations.map((l) => l.portable).toList(), ['<base>/saves']);
  }, skip: Platform.isWindows ? 'paths are Linux-style' : null);

  test('whole folders like home are never taken', () {
    final entry = {
      'name': 'Bad',
      'dirs': [],
      'files': [
        ['<home>', ['save'], []],
        ['<xdgConfig>/*', ['save'], []]
      ],
      'registry': []
    };
    final f = Ludusavi.locate(9, entry, ctx(), LudOptions());
    final paths = f.locations.map((l) => l.path).toList();
    expect(paths.contains(home), isFalse);
    expect(paths.any((p) => p.endsWith('PlainGame')), isTrue);
    expect(paths.any((p) => p.endsWith('Empty')), isFalse);
  }, skip: Platform.isWindows ? 'paths are Linux-style' : null);

  test('glob supports *, ? and [...]', () {
    final d = Directory('${tmp.path}${sep}g')..createSync();
    for (final n in ['profile0.ojs', 'profile1.ojs', 'profile2.ojs', 'x.txt']) {
      File('${d.path}$sep$n').writeAsStringSync('1');
    }
    final base = d.path.replaceAll(r'\', '/');
    expect(Ludusavi.glob('$base/profile[0,1].ojs').length, 2);
    expect(Ludusavi.glob('$base/profile?.ojs').length, 3);
    expect(Ludusavi.glob('$base/*.txt').length, 1);
    expect(Ludusavi.glob('$base/**/x.txt').length, 1);
  });

  test('backup and restore with Ludusavi places; safety brake', () async {
    final games = Ludusavi.parseManifest(sample);
    final f = Ludusavi.locate(222, games[222]!, ctx(), LudOptions(),
        skip: [[steam, 'userdata', '42', '222', 'remote'].join(sep)]);
    final saves = Savegames.merge(await Savegames.scan(steam, account: 42), [f], account: 42);
    expect(saves.length, 1);
    expect(saves.first.source, 'both');
    final dest = '${tmp.path}${sep}backups';
    expect(() => Savegames.backup(saves.first, dest, maxFiles: 1), throwsA(isA<SaveTooBig>()));
    final b = await Savegames.backup(saves.first, dest, now: 1700000000);
    final zip = ZipDecoder().decodeBytes(File(b.path).readAsBytesSync());
    final names = zip.files.map((x) => x.name).toSet();
    expect(names.contains('remote/cloud.sav'), isTrue);
    expect(names.any((n) => n.startsWith('files/') && n.endsWith('/slot1.sav')), isTrue);
    final item = (await Savegames.readBackup(b.path))!;
    expect(item.locations.length, 3);
    final slot = File([steam, 'steamapps', 'common', 'PlainGame', 'saves', 'slot1.sav'].join(sep));
    slot.writeAsStringSync('changed');
    final res = await Savegames.restore(item, Savegames.targetFor(steam, 42, 222), dest,
        account: 42,
        now: 1700000100,
        resolve: Ludusavi.resolver(222, null, steamRoots: [steam], account: 42, os: 'linux', env: {}, home: home));
    expect(res.ok, isTrue, reason: res.detail);
    expect(slot.readAsStringSync(), 'one');
    expect(res.safetyBackup, isNotNull);
    expect(res.skipped, 0);
  }, skip: Platform.isWindows ? 'paths are Linux-style' : null);

  test('a Windows place has no meaning on Linux', () {
    final res = Ludusavi.resolver(222, null, steamRoots: [steam], os: 'linux', env: {}, home: home);
    expect(res({'portable': '<winAppData>/X', 'original': r'C:\Users\a\AppData\Roaming\X', 'kind': 'dir'}), isNull);
    expect(res({'portable': '<xdgConfig>/PlainGame/prefs.json', 'original': '/old/prefs.json', 'kind': 'file'}),
        '$home/.config/PlainGame/prefs.json'.replaceAll('/', sep));
  }, skip: Platform.isWindows ? 'paths are Linux-style' : null);

  test('restore refuses unsafe names', () async {
    final a = Archive()
      ..addFile(ArchiveFile.string('backup.json', jsonEncode({
        'appid': 222,
        'locations': [
          {'n': 0, 'portable': '/tmp/x', 'original': '/tmp/x', 'kind': 'dir'}
        ]
      })))
      ..addFile(ArchiveFile.string('files/0/../../escape.txt', 'x'));
    final bad = File('${tmp.path}${sep}bad.zip')..writeAsBytesSync(ZipEncoder().encode(a));
    final res = await Savegames.restore((await Savegames.readBackup(bad.path))!, null, '${tmp.path}${sep}d');
    expect(res.ok, isFalse);
  });

  test('manifest cache: ETag, 304, never emptied on errors', () async {
    final m = LudManifest(tmp.path);
    expect(m.due(now: 0), isTrue);
    final tags = <String>[];
    var r = await m.update(kLudManifestUrl, now: 1000, fetcher: (u, e) async {
      tags.add(e);
      return (200, '"v1"', sample);
    });
    expect(r.changed, isTrue);
    expect(r.games, 3);
    final m2 = LudManifest(tmp.path);
    r = await m2.update(kLudManifestUrl, now: 2000, fetcher: (u, e) async {
      tags.add(e);
      return (304, e, '');
    });
    expect(r.changed, isFalse);
    expect(tags, ['', '"v1"']);
    expect(LudManifest(tmp.path).checked, 2000);
    r = await m2.update(kLudManifestUrl, now: 3000, fetcher: (u, e) async => throw const SocketException('offline'));
    expect(r.error, isTrue);
    expect(LudManifest(tmp.path).count, 3);
  });

  test('options from config.json keys', () {
    final o = LudOptions.fromConfig({
      'savegame_ludusavi': false,
      'savegame_ludusavi_scope': 'nonsense',
      'savegame_ludusavi_max_files': '-5',
      'savegame_ludusavi_extra_roots': 'D:/Games; E:/More',
      'savegame_ludusavi_url': 'http://insecure',
    });
    expect(o.enabled, isFalse);
    expect(o.scope, kLudScopeLibrary);
    expect(o.maxFiles, 1);
    expect(o.extraRoots, ['D:/Games', 'E:/More']);
    expect(o.url, kLudManifestUrl);
    expect(o.toConfig()['savegame_ludusavi_url'], '');
  });
}
