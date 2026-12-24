// v3.8.4: savegame editor (pure logic) – same cases as tests/test_save_editor.py.
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:sqlite3/sqlite3.dart';
import 'package:steam_idle_preview/core/save_editor.dart';

SedEntry _e(SedDocument d, String key) => d.entries().firstWhere((e) => e.key == key);

class _FakeReg implements RegBackend {
  final data = <String, RegValue>{};
  @override
  List<RegValue> values(String key) => data.values.where((v) => v.key.startsWith(key)).toList();
  @override
  void set(RegValue v) => data['${v.key}|${v.name}'] = v;
}

void main() {
  late Directory dir;
  late String bk;
  setUp(() {
    dir = Directory.systemTemp.createTempSync('sed');
    bk = '${dir.path}/bk';
  });
  tearDown(() => dir.deleteSync(recursive: true));

  test('JSON: only the edited value changes, layout kept', () {
    const text = '{\n  "player": {"hp": 10, "name": "B\\u00f6b", "pos":[1.5,2]},\n\t"gold": 99,\n  "tags": []\n}\n';
    final f = File('${dir.path}/save.json')..writeAsStringSync(text);
    final doc = SaveEditor.openFile(f.path);
    expect(doc.fmt, 'json');
    expect({for (final e in doc.entries().where((e) => e.editable)) e.path: e.kind},
        {'player.hp': 'int', 'player.name': 'str', 'player.pos[0]': 'float', 'player.pos[1]': 'int', 'gold': 'int'});
    doc.set(_e(doc, 'gold'), '5000');
    doc.set(_e(doc, 'hp'), '250');
    doc.save();
    expect(f.readAsStringSync(), text.replaceAll('99', '5000').replaceAll('10,', '250,'));
  });

  test('JSON: keep types, and allow other types when off', () {
    final f = File('${dir.path}/s.json')..writeAsStringSync('{"hp": 10, "alive": true}');
    final doc = SaveEditor.openFile(f.path);
    expect(() => doc.set(_e(doc, 'hp'), 'lots'), throwsA(isA<SedTypeMismatch>()));
    expect(() => doc.set(_e(doc, 'alive'), '1', 'int'), throwsA(isA<SedTypeMismatch>()));
    doc.set(_e(doc, 'alive'), 'no');
    doc.options.keepTypes = false;
    doc.set(_e(doc, 'hp'), 'lots');
    doc.save();
    expect(jsonDecode(f.readAsStringSync()), {'hp': 'lots', 'alive': false});
  });

  test('JSON: re-indent option like Python', () {
    final f = File('${dir.path}/s.json')..writeAsStringSync('{"a": {"b": 1}}');
    final doc = SaveEditor.openFile(f.path, SedOptions(jsonIndent: '2'));
    doc.set(_e(doc, 'b'), '2');
    doc.save();
    expect(f.readAsStringSync(), '{\n  "a": {\n    "b": 2\n  }\n}');
  });

  test('INI keeps comments, spacing, quotes, CRLF and bool spelling', () {
    final f = File('${dir.path}/settings.cfg')
      ..writeAsStringSync('; comment\r\n[Graphics]\r\nWidth = 1920\r\nFullscreen=True\r\n\r\n[Player]\r\nName: "Hans"\r\n');
    final doc = SaveEditor.openFile(f.path);
    expect(doc.fmt, 'ini');
    expect([for (final e in doc.entries()) (e.path, e.kind)],
        [('[Graphics] Width', 'int'), ('[Graphics] Fullscreen', 'bool'), ('[Player] Name', 'str')]);
    doc.set(_e(doc, 'Width'), '2560');
    doc.set(_e(doc, 'Fullscreen'), 'false');
    doc.set(_e(doc, 'Name'), 'Tobi');
    doc.save();
    expect(f.readAsStringSync(), '; comment\r\n[Graphics]\r\nWidth = 2560\r\nFullscreen=False\r\n\r\n[Player]\r\nName: "Tobi"\r\n');
  });

  test('XML (Unity prefs on Linux): values spliced, rest byte for byte', () {
    const text = '<?xml version="1.0" encoding="UTF-8"?>\n<unity_prefs version_major="1">\n  <!-- keep -->\n'
        '  <pref name="score" type="int">42</pref>\n  <pref name="vol" type="float">0.5</pref>\n  <empty/>\n</unity_prefs>\n';
    final f = File('${dir.path}/prefs')..writeAsStringSync(text);
    final doc = SaveEditor.openFile(f.path);
    expect(doc.fmt, 'xml');
    final score = doc.entries().firstWhere((e) => e.path == 'unity_prefs/pref[score]');
    expect((score.kind, score.value), ('int', 42));
    doc.set(score, '1000');
    doc.set(doc.entries().firstWhere((e) => e.path == 'unity_prefs@version_major'), '2');
    doc.save();
    expect(f.readAsStringSync(), text.replaceFirst('>42<', '>1000<').replaceFirst('version_major="1"', 'version_major="2"'));
  });

  test('XML plist values', () {
    const text = '<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0">\n<dict>\n\t<key>lvl</key>\n\t<integer>3</integer>\n'
        '\t<key>god</key>\n\t<false/>\n\t<key>name</key>\n\t<string>Hero</string>\n</dict>\n</plist>\n';
    final f = File('${dir.path}/x.plist')..writeAsStringSync(text);
    final doc = SaveEditor.openFile(f.path);
    expect(doc.fmt, 'plist');
    expect([for (final e in doc.entries()) (e.path, e.kind, e.value)], [('lvl', 'int', 3), ('god', 'bool', false), ('name', 'str', 'Hero')]);
    doc.set(_e(doc, 'lvl'), '7');
    doc.set(_e(doc, 'god'), 'true');
    doc.set(_e(doc, 'name'), 'A&B');
    doc.save();
    expect(f.readAsStringSync(),
        text.replaceFirst('<integer>3', '<integer>7').replaceFirst('<false/>', '<true/>').replaceFirst('Hero', 'A&amp;B'));
  });

  test('text lines', () {
    final f = File('${dir.path}/notes.txt')..writeAsStringSync('level=3 hero\nsecond\n');
    final doc = SaveEditor.openFile(f.path);
    expect(doc.fmt, 'text');
    doc.set(doc.entries()[1], 'changed');
    doc.save();
    expect(f.readAsStringSync(), 'level=3 hero\nchanged\n');
  });

  test('SQLite: UPDATE in place with backup', () {
    final path = '${dir.path}/save.db';
    final db = sqlite3.open(path);
    db.execute('create table inv(item text, n int)');
    db.execute("insert into inv values('sword', 1), ('potion', 5)");
    db.close();
    final doc = SaveEditor.openFile(path);
    expect(doc.fmt, 'sqlite');
    doc.set(doc.entries().firstWhere((e) => e.path == 'inv[2].n'), '99');
    final made = doc.save(backupRoot: bk, appid: 10);
    expect(File(made!).existsSync(), isTrue);
    final check = sqlite3.open(path);
    expect(check.select('select item, n from inv order by rowid').map((r) => [r['item'], r['n']]).toList(), [
      ['sword', 1],
      ['potion', 99],
    ]);
    check.close();
  });

  test('gzip and zlib are packed again', () {
    for (final (name, pack, unpack) in [
      ('g.sav', gzip.encode, gzip.decode),
      ('z.sav', zlib.encode, zlib.decode),
    ]) {
      final f = File('${dir.path}/$name')..writeAsBytesSync(pack(utf8.encode('{"coins": 1}')));
      final doc = SaveEditor.openFile(f.path);
      expect((doc.fmt, doc.wrap), ('json', name.startsWith('g') ? 'gzip' : 'zlib'));
      doc.set(doc.entries().first, '2');
      doc.save();
      expect(jsonDecode(utf8.decode(unpack(f.readAsBytesSync()))), {'coins': 2});
    }
  });

  test('hex: typed search, patch, bounds, big endian', () {
    final f = File('${dir.path}/b.bin')
      ..writeAsBytesSync([0, 1, 0xE8, 0x03, 0, 0, ...ascii.encode('HERO'), 0, 0xFF]);
    final doc = SaveEditor.openFile(f.path) as HexDoc;
    expect(doc.fmt, 'hex');
    final hits = SaveEditor.hexSearch(doc, '1000');
    expect(hits.any((h) => h.$1 == 2 && h.$2 == 'int32'), isTrue);
    expect([for (final h in SaveEditor.hexSearch(doc, 'HERO', 'utf8')) (h.$1, h.$2)], [(6, 'utf8')]);
    SaveEditor.hexReplace(doc, 2, 'int32', '9999');
    expect(() => doc.patch(doc.data.length, [0]), throwsA(isA<SedError>()));
    doc.save();
    expect(f.readAsBytesSync().sublist(2, 6), [0x0F, 0x27, 0, 0]);
    expect(SaveEditor.encodeNeedle('1.5', 'float', 'big').single.$2, [0x3F, 0xC0, 0, 0]);
    expect(SaveEditor.compareSnapshots([0, 5, 7], [0, 6, 7]), [(1, 5, 6)]);
  });

  test('format detection and own rules', () {
    final cases = {
      'a.dat': ('{"x": 1}', 'json'),
      'b': ('[S]\nk=v\n', 'ini'),
      'd.sav': ('<root><a>1</a></root>', 'xml'),
      'e.txt': ('hello', 'text'),
    };
    cases.forEach((name, v) => expect(SaveEditor.detectFormat(name, utf8.encode(v.$1)), v.$2, reason: name));
    expect(SaveEditor.detectFormat('c.bin', [0, 1, 2]), 'hex');
    expect(SaveEditor.detectFormat('x.sav', utf8.encode('anything'), SedOptions(formatMap: 'sav=hex')), 'hex');
    expect(SaveEditor.parseFormatMap('sav=json; .DAT = hex; bad=nope'), {'.sav': 'json', '.dat': 'hex'});
  });

  test('registry: Unity PlayerPrefs strings and DWORDs', () {
    const key = r'HKEY_CURRENT_USER\Software\Studio\Game';
    final reg = _FakeReg()
      ..set(RegValue(key, 'score_h123', RegValue.dword, 5))
      ..set(RegValue(key, 'name_h9', RegValue.binary, Uint8List.fromList([...utf8.encode('Hero'), 0])))
      ..set(RegValue(key, 'blob', RegValue.binary, Uint8List.fromList([1, 2])));
    final doc = SaveEditor.openRegistry(key, SedOptions(), reg);
    final kinds = {for (final e in doc.entries()) e.key: (e.kind, e.text())};
    expect(kinds['name_h9'], ('str', 'Hero'));
    expect(kinds['blob'], ('bytes', '01 02'));
    doc.set(_e(doc, 'name_h9'), 'Legend');
    doc.set(_e(doc, 'score_h123'), '-1');
    final made = doc.save(backupRoot: bk, appid: 3);
    expect(reg.data['$key|name_h9']!.data, [...utf8.encode('Legend'), 0]);
    expect(reg.data['$key|score_h123']!.data, 0xFFFFFFFF);
    expect(utf8.decode(File(made!).readAsBytesSync().where((b) => b != 0).toList(), allowMalformed: true),
        contains('Windows Registry Editor'));
    expect(RegExeBackend.parseQuery('\r\nHKEY_CURRENT_USER\\Software\\G\r\n    hp_h1    REG_DWORD    0x64\r\n'
            '    n_h2    REG_BINARY    48690000\r\n')
        .map((v) => (v.name, v.type, v.data is List ? (v.data as List).length : v.data)),
        [('hp_h1', RegValue.dword, 100), ('n_h2', RegValue.binary, 4)]);
  });

  test('backups: undo and prune', () async {
    final f = File('${dir.path}/s.json')..writeAsStringSync('{"v": 0}');
    for (var i = 1; i < 5; i++) {
      final doc = SaveEditor.openFile(f.path, SedOptions(backupKeep: 3));
      doc.set(doc.entries().first, '$i');
      doc.save(backupRoot: bk, appid: 7, now: DateTime(2027, 1, 1, 0, 0, i));
    }
    expect(SaveEditor.listBackups(bk, 7).length, 3);
    expect(jsonDecode(f.readAsStringSync()), {'v': 4});
    await SaveEditor.restoreLast(bk, f.path, 7);
    expect(jsonDecode(f.readAsStringSync()), {'v': 3});
  });

  test('changed on disk stops saving; big files read-only', () {
    final f = File('${dir.path}/s.json')..writeAsStringSync('{"v": 0}');
    final doc = SaveEditor.openFile(f.path);
    doc.set(doc.entries().first, '1');
    f.writeAsStringSync('{"v": 5}');
    expect(() => doc.save(backupRoot: bk), throwsA(isA<SedChangedOnDisk>()));
    expect(jsonDecode(f.readAsStringSync()), {'v': 5});
    final big = File('${dir.path}/big.json')..writeAsStringSync('{"v": "${'x' * (1024 * 1024 + 10)}"}');
    final ro = SaveEditor.openFile(big.path, SedOptions(maxMb: 1));
    expect(ro.readonly, isTrue);
    expect(() => ro.set(ro.entries().first, 'y'), throwsA(isA<SedError>()));
  });

  test('search and replace all', () {
    final f = File('${dir.path}/s.json')..writeAsStringSync('{"name": "Bob", "friend": "bobby", "hp": 10}');
    final doc = SaveEditor.openFile(f.path);
    expect(SaveEditor.search(doc.entries(), 'bob').length, 2);
    expect(SaveEditor.search(doc.entries(), 'bob', SedOptions(matchCase: true)).length, 1);
    expect(SaveEditor.search(doc.entries(), 'Bob', SedOptions(whole: true, matchCase: true)).length, 1);
    expect(SaveEditor.search(doc.entries(), '^h', SedOptions(regex: true, values: false)).length, 1);
    final (n, errors) = SaveEditor.replaceAll(doc, 'bob', 'Ann');
    expect(n, 2);
    expect(errors, isEmpty);
    expect(jsonDecode(utf8.decode(doc.dumps())), {'name': 'Ann', 'friend': 'Annby', 'hp': 10});
    final (n2, err2) = SaveEditor.replaceAll(doc, '10', 'x');
    expect((n2, err2.length), (0, 1));
  });

  test('options: defaults, clamping and config round trip use the Python names', () {
    final o = SedOptions.fromConfig({});
    expect((o.backup, o.confirm, o.keepTypes, o.checkChanged, o.backupKeep, o.maxMb, o.jsonIndent, o.endian),
        (true, true, true, true, 20, 64, 'auto', 'little'));
    final o2 = SedOptions.fromConfig({'save_editor_json_indent': '7', 'save_editor_hex_width': 999, 'save_editor_format_map': 'sav = json'});
    expect((o2.jsonIndent, o2.hexWidth, o2.formatMap), ('auto', 64, 'sav=json'));
    expect(o.toConfig().length, 22);
    expect(SedOptions.fromConfig(o2.toConfig()).toConfig(), o2.toConfig());
  });

  test('files of a game: cloud folder + Ludusavi places', () {
    final cloud = Directory('${dir.path}/remote/sub')..createSync(recursive: true);
    File('${dir.path}/remote/slot1.json').writeAsStringSync('{}');
    File('${cloud.path}/opts.ini').writeAsStringSync('[a]\nb=1\n');
    final extra = Directory('${dir.path}/AppData/Game')..createSync(recursive: true);
    File('${extra.path}/data.sav').writeAsBytesSync([0, 1]);
    final files = SaveEditor.listFiles(cloud: '${dir.path}/remote', places: [('<winAppData>/Game', extra.path, 'dir')]);
    expect([for (final f in files) (f.root, f.rel, f.fmt)], [
      ('Steam Cloud', 'slot1.json', 'json'),
      ('Steam Cloud', 'sub/opts.ini', 'ini'),
      ('<winAppData>/Game', 'data.sav', 'hex'),
    ]);
  });

  test('base64 hint', () {
    expect(SaveEditor.b64View(base64.encode(utf8.encode('{"gold": 5}'))), '{"gold": 5}');
    expect(SaveEditor.b64View('hello'), isNull);
  });
}
