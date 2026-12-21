// Savegame tab (v3.9.0): rows, search, filters, sorting, options – mirror of tests/test_save_browser.py.
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/save_browser.dart';
import 'package:steam_idle_preview/core/savegames.dart';

void main() {
  final games = [(620, 'Portal 2'), (440, 'Team Fortress 2'), (70, 'Half-Life')];
  final saves = [
    SaveSet(account: 1, appid: 620, path: '/x', files: 3, size: 300, modified: 200, name: 'Portal 2'),
    SaveSet(account: 2, appid: 620, path: '/y', files: 9, size: 900, modified: 100, name: 'Portal 2'),
    SaveSet(account: 1, appid: 999, path: '/z', files: 1, size: 10, modified: 300),
  ];
  final backups = [
    SaveBackup(path: 'a.zip', appid: 620, created: 10),
    SaveBackup(path: 'b.zip', appid: 620, created: 50),
  ];

  test('rows join library, saves and backups', () {
    final rows = SaveBrowser.buildRows(games, saves, backups: backups, names: (a) => 'Name $a');
    final by = {for (final r in rows) r.appid: r};
    expect(by.keys.toSet(), {620, 440, 70, 999});
    expect(by[620]!.files, 9);
    expect((by[620]!.backups, by[620]!.lastBackup), (2, 50.0));
    expect(by[440]!.hasSave, isFalse);
    expect(by[999]!.inLibrary, isFalse);
    expect(by[999]!.name, 'Name 999');
    expect(SaveBrowser.buildRows(games, saves, extra: false).map((r) => r.appid), isNot(contains(999)));
  });

  test('show filter, search and sort', () {
    expect(SaveBrowser.buildRows(games, saves, show: 'with', sort: 'appid').map((r) => r.appid), [620, 999]);
    expect(SaveBrowser.buildRows(games, saves, show: 'without', sort: 'appid').map((r) => r.appid), [70, 440]);
    expect(SaveBrowser.buildRows(games, [], query: 'team  2').map((r) => r.appid), [440]);
    expect(SaveBrowser.buildRows(games, [], query: '62').map((r) => r.appid), [620]);
    expect(SaveBrowser.buildRows(games, [], query: 'zelda'), isEmpty);
    expect(SaveBrowser.buildRows(games, []).map((r) => r.name), ['Half-Life', 'Portal 2', 'Team Fortress 2']);
    expect(SaveBrowser.buildRows(games, saves, sort: 'modified').take(2).map((r) => r.appid), [999, 620]);
    expect(SaveBrowser.buildRows(games, saves, sort: 'size').first.appid, 620);
    expect(SaveBrowser.summary(SaveBrowser.buildRows(games, saves)), (4, 2, 910));
  });

  test('options round trip and fall back to the defaults', () {
    final o = SaveTabOptions.fromConfig({'savetab_show': 'x', 'savetab_sort': 'size', 'savetab_autoscan': false});
    expect(o.show, 'all');
    expect(o.sort, 'size');
    expect(o.autoscan, isFalse);
    expect(o.doubleClick, 'edit');
    expect(SaveTabOptions.fromConfig(o.toConfig()).toConfig(), o.toConfig());
    expect(SaveTabOptions().toConfig(), kSaveTabDefaults);
  });

  test('Savegames.findIndex picks the set with the most files', () {
    expect(Savegames.findIndex(saves, 620), 1);
    expect(Savegames.findIndex(saves, 1), isNull);
  });
}
