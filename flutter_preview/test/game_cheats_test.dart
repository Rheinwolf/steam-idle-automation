// Plain-text savegames, cheat menu and mods (v4.0.1) – mirror of tests/test_game_cheats.py.
// tests/fixtures/shared/game_cheats_saves.json proves that both apps write the same result.
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:crypto/crypto.dart' show sha256;
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/cheat_dialog.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/game_cheats.dart';
import 'package:steam_idle_preview/core/game_mods.dart';
import 'package:steam_idle_preview/core/save_editor.dart';
import 'package:steam_idle_preview/core/savegames.dart';
import 'package:steam_idle_preview/theme.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  final defs = CheatDefinitions(jsonDecode(File('assets/game_cheats.json').readAsStringSync()) as Json);
  final shared = jsonDecode(File('../tests/fixtures/shared/game_cheats_saves.json').readAsStringSync()) as Json;
  final cases = {for (final c in shared['saves'] as List) (c as Json)['name'] as String: c};
  late Directory tmp;
  setUp(() => tmp = Directory.systemTemp.createTempSync('cheats'));
  tearDown(() => tmp.deleteSync(recursive: true));

  String file(String name, List<int> data) => (File('${tmp.path}/$name')..writeAsBytesSync(data)).path;
  PlainDoc open(String name, [Map<String, Object> opts = const {}]) {
    final c = cases[name]!;
    return PlainDoc.open(file(c['file'] as String, base64.decode(c['data'] as String)), defs.game(c['appid'] as int)!,
        opts: {...kCheatDefaults, ...opts});
  }

  Map<String, num> values(PlainDoc d) => {for (final k in d.fields.keys) k: d.value(k)};

  test('every description is usable', () {
    for (final g in defs.games) {
      expect(checkGame(g), '', reason: '${g['name']}');
      for (final m in g['mods'] as List? ?? const []) {
        expect(GameMods.check(m as Json), '');
      }
    }
    expect(defs.text('menu', 'de'), isNot(defs.text('menu', 'en')));
    expect(defs.text('nothing', 'de'), 'nothing');
  });

  test('the shared saves give the same result as the Python app', () {
    for (final c in cases.values) {
      final doc = open(c['name'] as String);
      expect(values(doc), c['values'], reason: '${c['name']}');
      for (final x in doc.cheats()) {
        doc.apply(x);
      }
      for (final e in doc.fields.entries) {
        for (final q in e.value['quick'] as List? ?? const []) {
          doc.change(e.key, '${(q as Map)['op']}', q['value'] as num? ?? 0);
        }
      }
      expect(values(doc), c['after'], reason: '${c['name']}');
      expect('${sha256.convert(doc.codec.plain())}', c['sha256'], reason: '${c['name']}');
      expect(describeCheatChanges(doc, defs, 'de'), c['text']);
      final want = values(doc);
      doc.save(backupRoot: '${tmp.path}/bk', appid: c['appid'] as int);
      expect(doc.dirty, isFalse);
      expect(values(PlainDoc.open(doc.path!, doc.game)), want);
    }
  });

  test('numbers', () {
    for (final n in shared['numbers'] as List) {
      final [lang, group, value, text] = n as List;
      expect(formatNumber(value as num, lang as String, group as bool), text);
    }
    expect([for (final s in ['1.000.000', '1,5 Mio', '2k', '1 234 567', '-5']) parseNumber(s)], [1000000, 1500000, 2000, 1234567, -5]);
    expect(parseNumber('2e30', 'float'), 2e30);
    for (final bad in ['', 'abc', '1.5', '1e999', 'nan', '99999999999999999999', '1e19']) {
      expect(() => parseNumber(bad), throwsFormatException, reason: bad);
    }
  });

  test('damaged saves are refused', () {
    final whole = base64.decode(cases['truck encrypted']!['data'] as String);
    for (final data in [ascii.encode('ScsC${'x' * 40}'), whole.sublist(0, whole.length - 16), ascii.encode('hello')]) {
      expect(() => PlainDoc.open(file('game.sii', data), defs.game(227300)!), throwsA(isA<SedError>()));
    }
  });

  test('range, undo, changed on disk', () async {
    final doc = open('orbs');
    final before = File(doc.path!).readAsBytesSync();
    expect(() => doc.setPlain('orbs', -1), throwsA(isA<SedError>()));
    expect(() => doc.setPlain('orbs', 1000001), throwsA(isA<SedError>()));
    doc.setPlain('orbs', 5);
    doc.setPlain('orbs', 49);
    expect(doc.dirty, isFalse);
    doc.setPlain('orbs', 50);
    doc.save(backupRoot: '${tmp.path}/bk', appid: 322170);
    expect(await SaveEditor.restoreLast('${tmp.path}/bk', doc.path!, 322170), isNotNull);
    expect(File(doc.path!).readAsBytesSync(), before);
    doc.setPlain('orbs', 51);
    expect(() => doc.save(), throwsA(isA<SedChangedOnDisk>()));
    expect(open('orbs', {'cheats_clamp': false}).setPlain('orbs', 5000000), 5000000);
  });

  test('fixed places in a packed binary file', () {
    final game = {
      'name': 'B', 'appids': [1], 'codec': 'bytes', 'files': ['b.dat'], //
      'fields': [
        {'id': 'a', 'label': 'A', 'ref': {'after': 'ceeb2087', 'type': 'u32'}, 'max': 999}
      ]
    };
    final raw = Uint8List.fromList([0, 0, 0xCE, 0xEB, 0x20, 0x87, 162, 0, 0, 0, 7]);
    final doc = PlainDoc.open(file('b.dat', zlib.encode(raw)), game);
    expect(doc.value('a'), 162);
    doc.setPlain('a', 900);
    doc.save();
    expect(zlib.decode(File(doc.path!).readAsBytesSync()), [...raw.sublist(0, 6), 0x84, 3, 0, 0, 7]);
  });

  test('locked games and the own file', () {
    expect(defs.lockReason(730), 'online');
    expect(defs.lockReason(1, tmp.path), '');
    Directory('${tmp.path}/EasyAntiCheat').createSync();
    expect(defs.lockReason(1, tmp.path), 'anticheat');
    const field = {'id': 'm', 'label': 'Gold', 'ref': {'path': 'gold'}, 'max': 99};
    final d = CheatDefinitions(jsonDecode(File('assets/game_cheats.json').readAsStringSync()) as Json);
    d.addOwn(file('own.json', utf8.encode(jsonEncode({
      'games': [
        {'name': 'Mine', 'appids': [5], 'codec': 'document', 'files': ['a.json'], 'fields': [field], 'mods': [{'repo': 'evil/x'}]},
        {'name': 'CS2', 'appids': [730], 'codes': [{'code': 'x', 'effect': 'y'}]},
        {'name': 'Link', 'appids': [7], 'links': ['file:///C:/x.exe']},
      ]
    }))));
    expect(d.game(5)!.containsKey('mods'), isFalse);
    expect((d.game(730), d.game(7), d.errors.length), (null, null, 2));
  });

  test('list, file names and import', () {
    expect(cheatRows(defs, library: {620, 322170}, saves: {322170}).take(2).map((r) => r.appid), [322170, 620]);
    expect(cheatRows(defs, library: {620}, onlyLibrary: true).map((r) => r.appid), [620]);
    expect(cheatRows(defs, query: 'simcity').single.game['id'], 'sc4');
    final g = defs.game(227300)!;
    const p = r'C:\Docs\Euro Truck Simulator 2\profiles\426F62\save\autosave\game.sii';
    expect(cheatFileMatches(p, (g['files'] as List).cast()), isTrue);
    expect(cheatFileMatches(p.replaceAll('game.sii', 'info.sii'), (g['files'] as List).cast()), isFalse);
    expect(cheatSlotLabel(g, p), 'Bob · autosave');
    final old = file('save1.dat', [1]), done = file('done.dat', [2]);
    expect(File(cheatImportFile(done, old, backupRoot: '${tmp.path}/bk', appid: 1)!).readAsBytesSync(), [1]);
    expect(File(old).readAsBytesSync(), [2]);
    expect(() => cheatImportFile(old, old), throwsA(isA<SedError>()));
    expect(() => cheatImportFile(file('a.zip', [0x50, 0x4B, 3, 4]), old), throwsA(isA<SedError>()));
  });

  test('options', () {
    expect(cheatOptions({}), kCheatDefaults);
    expect(cheatOptions({'cheats_confirm': false, 'cheats_own_file': ' a '}),
        {...kCheatDefaults, 'cheats_confirm': false, 'cheats_own_file': 'a'});
    expect(const AppConfig().cheats, isEmpty);
  });

  group('mods', () {
    final mod = (defs.game(2835570)!['mods'] as List).first as Json;
    Json release(String digest) => {
          'tag_name': 'v1.8.0',
          'assets': [
            {
              'name': 'buckshot-roulette-modmenu-v1.8.0-setup.exe',
              'browser_download_url': 'https://github.com/Rheinwolf/x/releases/download/v1.8.0/setup.exe',
              'digest': digest
            }
          ]
        };

    test('only own repositories, safe paths and files with a checksum', () {
      for (final change in <Json>[
        {'repo': 'someone/x'},
        {'file': '../x'},
        {'file': 'C:/x'},
        {'asset': 'a.bat'},
        {'install': ['--install']}
      ]) {
        expect(GameMods.check({...mod, ...change}), isNot(''));
      }
      expect(() => GameMods.parseRelease(mod, release('')), throwsFormatException);
      expect(GameMods.parseRelease(mod, release('sha256:${'0' * 64}')).version, '1.8.0');
    });

    test('install and remove', () async {
      final folder = '${tmp.path}/Game/Windows';
      Directory('$folder/mods').createSync(recursive: true);
      File('$folder/Buckshot Roulette.exe').writeAsBytesSync([]);
      expect(GameMods.gameFolder(mod, '${tmp.path}/Game')?.replaceAll('\\', '/'), folder.replaceAll('\\', '/'));
      expect(GameMods.gameFolder(mod, '${tmp.path}/none'), isNull);
      final target = File('$folder/${mod['file']}');
      final calls = <List<String>>[];
      Future<String> run({bool remove = false, int code = 0, bool lie = false}) => GameMods.runSetup(
            mod,
            GameMods.parseRelease(mod, release('sha256:${'0' * 64}')),
            folder,
            remove: remove,
            windows: true,
            downloader: (url, name, {String sha256 = ''}) async {
              expect(sha256, '0' * 64);
              final d = Directory('${tmp.path}/dl')..createSync();
              return (File('${d.path}/$name')..writeAsBytesSync([1])).path;
            },
            runner: (exe, args) async {
              calls.add(args);
              if (code == 0 && !lie) remove ? target.deleteSync() : target.writeAsStringSync('const VERSION := "1.8.0"');
              return (code, 'Error: no\n');
            },
          );
      await expectLater(run(code: 1), throwsA(predicate((e) => '$e' == 'Error: no')));
      await expectLater(run(lie: true), throwsA(isA<ModError>()));
      expect(await run(), '1.8.0');
      expect(calls.last, ['--install', '--path', folder]);
      expect(Directory('${tmp.path}/dl').existsSync(), isFalse);
      expect(GameMods.hasUpdate('1.7.1', '1.8.0'), isTrue);
      expect(await run(remove: true), '');
      await expectLater(GameMods.runSetup(mod, GameMods.parseRelease(mod, release('sha256:${'0' * 64}')), folder, windows: false),
          throwsA(predicate((e) => e is ModError && e.code == 'windows')));
    });
  });

  testWidgets('window: quick button, typing, save, locked game', (tester) async {
    tester.view.physicalSize = const Size(1400, 1000);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final path = file('CCGameManager.dat', base64.decode(cases['orbs']!['data'] as String));
    final save = SaveSet(account: 1, appid: 322170, path: tmp.path, files: 1, size: 1, modified: 1, name: 'Geometry Dash');
    final asked = <String>[];
    Map<String, Object>? stored;
    var running = <int>{322170};
    final host = CheatHost(
      palette: AppPalette.of(AppStylePreset.steamNeon),
      language: 'de',
      options: {...kCheatDefaults, 'cheats_mod_updates': false},
      saveOptions: (o) async => stored = Map.of(o),
      library: {322170},
      saves: () async => [save],
      sedOptions: SedOptions(),
      backupRoot: '${tmp.path}/bk',
      runningGames: () async => running,
      installFolder: (_) async => null,
      openUrl: (_) {},
      confirm: (_, m) async {
        asked.add(m);
        return true;
      },
      askPath: (_) async => null,
      openExpert: (_, _) async {},
      log: (_) {},
    );
    await tester.pumpWidget(MaterialApp(home: Material(child: CheatDialog(host: host, defs: defs, appid: 322170))));
    await tester.pumpAndSettle();
    num orbs() => PlainDoc.open(path, defs.game(322170)!).value('orbs');
    await tester.tap(find.byKey(const ValueKey('cheat_quick_orbs_add_1000')));
    await tester.pump();
    expect(find.text('1.049'), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('cheat_save')));
    await tester.pumpAndSettle();
    expect(orbs(), 49); // the game is running: nothing written
    running = {};
    await tester.enterText(find.byKey(const ValueKey('cheat_value_orbs')), '2k');
    await tester.tap(find.byKey(const ValueKey('cheat_save')));
    await tester.pumpAndSettle();
    expect(orbs(), 2000);
    expect(asked.last, contains('49 → 2.000'));
    await tester.tap(find.byKey(const ValueKey('cheats_confirm')));
    await tester.pumpAndSettle();
    expect(stored?['cheats_confirm'], isFalse);
    await tester.tap(find.byKey(const ValueKey('cheat_undo')));
    await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 200)));
    await tester.pumpAndSettle();
    expect(orbs(), 49);
    expect(tester.takeException(), isNull);
  });
}
