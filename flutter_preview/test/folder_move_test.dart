import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/folder_move.dart';
import 'package:steam_idle_preview/folders_card.dart';
import 'package:steam_idle_preview/theme.dart';

/// v4.2.6: moving the folders of the program – no file may ever get lost. Same rules as test_folder_move.py.
void main() {
  late Directory top;
  late String old, fresh;
  final sep = Platform.pathSeparator;
  String at(String base, String rel) => '$base/$rel'.replaceAll('/', sep);

  void write(String path, String text) {
    File(path).parent.createSync(recursive: true);
    File(path).writeAsStringSync(text);
  }

  void fill(String root, [String mark = 'mine']) {
    for (final rel in const [
      'config.json', 'config.json.bak', 'done.json', 'play_history_2026.json', 'remote_tls_key.pem', 'accounts/a/config.json', //
      'steam_login_profile/Default/deep/Cookies', 'steam_idle.log', 'steam_idle.log.1', 'cache/steam_cache.db',
      'cache/cover_cache/620.jpg', 'savegames/620/name.sav', 'savegames/editor/1.bak', 'screenshots/screenshots-1.zip',
    ]) {
      write(at(root, rel), jsonEncode({'mark': mark, 'rel': rel}));
    }
  }

  Map<String, String> tree(String root) => !Directory(root).existsSync()
      ? {}
      : {
          for (final e in Directory(root).listSync(recursive: true))
            if (e is File) e.path.substring(root.length + 1).replaceAll('\\', '/'): e.readAsStringSync(),
        };

  FolderSettings settings([Map<String, Object?> more = const {}]) => FolderSettings.of(old, more);

  Future<(MovePlan, Mover)> start(Map<String, String> targets, {FolderSettings? s, String answer = ''}) async {
    s ??= settings();
    final plan = makeMovePlan(targets, s);
    if (answer.isNotEmpty) plan.answer(answer);
    final mover = await FolderMove.copyBeside(plan, s);
    if (plan.restart) FolderMove.saveJournal(plan, mover, s);
    return (plan, mover);
  }

  setUp(() async {
    top = Directory(Directory.systemTemp.createTempSync('folder_move_').resolveSymbolicLinksSync());
    old = at(top.path, 'old');
    fresh = at(top.path, 'new');
    ConfigStore.pointerFileOverride = at(top.path, 'pointer/location.json');
    Directory(at(top.path, 'pointer')).createSync();
    await ConfigStore.saveStorageChoice('custom', old);
    fill(old);
  });
  tearDown(() {
    ConfigStore.pointerFileOverride = null;
    FolderMove.finished = null;
    top.deleteSync(recursive: true);
  });

  test('everything arrives, only then the originals go', () async {
    final before = tree(old);
    final (plan, _) = await start({kData: fresh});
    expect(plan.restart, isTrue);
    expect(tree(old), before);
    expect(ConfigStore.activeDataDir(), old);
    write(at(old, 'done.json'), '{"newer":1}'); // between the copy and the restart
    final result = (await FolderMove.resumeBeside((_) {}))!;
    expect(result.error, isNull);
    expect(tree(fresh), {...before, 'done.json': '{"newer":1}'});
    expect(Directory(old).existsSync(), isFalse);
    expect(ConfigStore.activeDataDir(), fresh);
    expect(result.files, before.length);
    expect(FolderMove.resume(), isNull);
  });

  test('the bar moves all the time, also while the old files are deleted', () async {
    for (var n = 0; n < 30; n++) {
      write(at(old, 'cache/cover_cache/${n + 1000}.jpg'), 'small');
    }
    write(at(old, 'cache/steam_cache.db'), 'x' * (3 * 1024 * 1024));
    Directory(at(old, 'steam_login_profile/Default/never a file/in here')).createSync(recursive: true);
    for (final compare in ['content', 'size']) {
      final seen = <double>[];
      final mover = Mover([MoveStep(kCache, at(old, 'cache'), at(top.path, compare))], compare: compare, originals: 'keep')
        ..report = (p) => seen.add(p.share);
      mover.copy();
      expect(seen, [...seen]..sort());
      expect(seen.last, 1.0);
      expect(seen.toSet().length, greaterThan(32));
    }
    await start({kData: fresh});
    final gone = <MoveProgress>[];
    expect(FolderMove.resume(report: (p) => p.deleting ? gone.add(p) : null)!.error, isNull);
    expect([for (final p in gone) p.share].toSet(), hasLength(gone.length));
    expect(gone.last.share, 1.0);
    expect(foldProgress(gone.last), startsWith(foldT('fold_deleting').split(' ').first));
    expect(Directory(old).existsSync(), isFalse); // not even the empty folders of the browser
  });

  test('unknown files stay', () async {
    write(at(old, 'my holiday.txt'), 'x');
    await start({kData: fresh});
    FolderMove.resume();
    expect(tree(old), {'my holiday.txt': 'x'});
    expect(File(at(fresh, 'my holiday.txt')).existsSync(), isFalse);
  });

  test('a move that fails at the end keeps the old place', () async {
    final before = tree(old);
    await start({kData: fresh});
    File(ConfigStore.locationPointerFile()).deleteSync();
    await ConfigStore.saveStorageChoice('custom', old);
    Directory(at(fresh, 'cache')).deleteSync(recursive: true);
    write(at(fresh, 'cache'), 'a file where a folder must be');
    final result = FolderMove.resume()!;
    expect(result.error, isNotNull);
    expect(tree(old), before);
    expect(tree(fresh), {'cache': 'a file where a folder must be'});
    expect(ConfigStore.activeDataDir(), old);
    expect(FolderMove.pending, isFalse);
  });

  test('settings that lie there: use them or set them aside', () async {
    fill(fresh, 'from before the reinstall');
    final theirs = tree(fresh), mine = tree(old);
    final plan = makeMovePlan({kData: fresh}, settings());
    expect(plan.taken(), [kData, kCache]);
    expect(() => FolderMove.copyBeside(plan, settings()), throwsStateError);
    await start({kData: fresh}, answer: kAdopt);
    expect(FolderMove.resume()!.adopted, contains(kData));
    expect(tree(fresh), theirs);
    expect(tree(old), mine);

    await ConfigStore.saveStorageChoice('custom', old);
    await start({kData: fresh}, answer: kReplace);
    final result = FolderMove.resume()!;
    expect(result.error, isNull);
    final now = tree(fresh);
    expect({for (final e in now.entries) if (!e.key.contains('_replaced')) e.key: e.value}, mine);
    expect(now.keys.where((k) => k.contains('_replaced')), hasLength(theirs.length));
    expect(result.replaced, isNotEmpty);
  });

  test('caches alone, the setting follows, a stray write-ahead log is set aside', () async {
    write(at(old, 'config.json'), '{"language":"de"}');
    write(at(fresh, 'steam_cache.db-wal'), 'of another database');
    await start({kCache: fresh});
    expect(FolderMove.resume()!.error, isNull);
    expect(File(at(fresh, 'steam_cache.db')).existsSync(), isTrue);
    expect(File(at(fresh, 'steam_cache.db-wal')).existsSync(), isFalse);
    expect(jsonDecode(File(at(old, 'config.json')).readAsStringSync()), {'language': 'de', 'cache_dir': fresh});
    expect(Directory(at(old, 'cache')).existsSync(), isFalse);
    expect(File(at(old, 'done.json')).existsSync(), isTrue);
  });

  test('a journal of other folders is ignored', () async {
    await start({kData: fresh});
    await ConfigStore.saveStorageChoice('custom', at(top.path, 'third'));
    expect(FolderMove.resume(), isNull);
    expect(FolderMove.pending, isFalse);
    expect(File(at(old, 'config.json')).existsSync(), isTrue);
  });

  test('backups and log move at once, each to a place of its own, and back', () async {
    final targets = {kSaves: at(fresh, 's'), kShots: at(fresh, 'p'), kLogs: at(fresh, 'l')};
    final (plan, mover) = await start(targets);
    expect(plan.restart, isFalse);
    write(at(old, 'steam_idle.log'), 'one more line');
    Map<String, String> saved = {};
    final result = await FolderMove.finishNow(plan, mover, (c) async => saved = c);
    expect(saved, {'savegame_dir': at(fresh, 's'), 'shots_backup_dir': at(fresh, 'p'), 'log_dir': at(fresh, 'l')});
    expect(result.left, isEmpty);
    expect(File(at(fresh, 'l/steam_idle.log')).readAsStringSync(), 'one more line');
    expect(File(at(fresh, 's/620/name.sav')).existsSync(), isTrue);
    expect(Directory(at(old, 'savegames')).existsSync(), isFalse);

    final s = settings(saved);
    final (back, again) = await start({for (final k in targets.keys) k: kStandard}, s: s);
    await FolderMove.finishNow(back, again, (c) async => saved = c);
    expect(saved.values.toSet(), {''});
    expect(File(at(old, 'savegames/620/name.sav')).existsSync(), isTrue);
  });

  test('a backup of the same name is kept on both sides', () async {
    write(at(fresh, '620/name.sav'), 'another one');
    final (plan, mover) = await start({kSaves: fresh});
    final result = await FolderMove.finishNow(plan, mover, (_) async {});
    expect(result.both, [at(old, 'savegames/620/name.sav')]);
    expect(File(at(fresh, '620/name.sav')).readAsStringSync(), 'another one');
    expect(File(at(old, 'savegames/620/name.sav')).existsSync(), isTrue);
  });

  test('settings that cannot be saved undo the move', () async {
    final (plan, mover) = await start({kSaves: fresh});
    await expectLater(FolderMove.finishNow(plan, mover, (_) async => throw const FileSystemException('full')),
        throwsA(isA<MoveError>()));
    expect(tree(fresh), isEmpty);
    expect(File(at(old, 'savegames/620/name.sav')).existsSync(), isTrue);
  });

  test('an original that changed after the comparison is not deleted', () async {
    final mover = Mover(makeMovePlan({kSaves: fresh}, settings()).steps)..copy();
    write(at(old, 'savegames/620/name.sav'), 'newer than the copy');
    expect(mover.clean(), [at(old, 'savegames/620/name.sav')]);
  });

  test('cancel takes everything back', () async {
    final before = tree(old), stop = at(top.path, 'stop');
    write(stop, '');
    final plan = makeMovePlan({kData: fresh}, settings());
    await expectLater(FolderMove.copyBeside(plan, settings(), cancelFile: stop),
        throwsA(isA<MoveError>().having((e) => e.code, 'code', 'cancel')));
    expect(tree(old), before);
    expect(tree(fresh), isEmpty);
  });

  test('folders that are refused', () {
    String code(Map<String, String> t) {
      try {
        makeMovePlan(t, settings());
        return '';
      } on MoveError catch (e) {
        return e.code;
      }
    }

    expect(code({kData: 'relative/path'}), 'refused');
    expect(code({kData: at(old, 'accounts/x')}), 'inside');
    expect(code({kSaves: at(old, 'savegames/620')}), 'inside');
    expect(code({kCache: at(old, 'cache')}), 'same');
  });

  test('a foreign folder gets a folder of its own, a cloud is recognised', () {
    write(at(top.path, 'Games/readme.txt'), 'x');
    expect(suggestFolder(kData, at(top.path, 'Games')), at(top.path, 'Games/Steam Idle Automation'));
    expect(suggestFolder(kCache, at(top.path, 'Games')), at(top.path, 'Games/Steam Idle Automation/cache'));
    expect(suggestFolder(kData, old), old);
    expect(inCloud(r'F:\Proton Drive\My files\x'), isTrue);
    expect(inCloud(r'F:\Steam\cache'), isFalse);
  });

  test('knows the same files as the Python app', () {
    final python = File('../src/steam_idle/folder_move.py').readAsStringSync();
    final dart = File('lib/core/folder_move.dart').readAsStringSync();
    Set<String> names(String text, String from, String to) => RegExp(r'[a-z][a-z_]{4,}')
        .allMatches(text.substring(text.indexOf(from), text.indexOf(to, text.indexOf(from))))
        .map((m) => m[0]!)
        .toSet();
    final mine = names(dart, '(?:config|done', r'\\.json');
    final theirs = names(python, '_DATA_JSON = (', '# ".bak"');
    expect(mine.length, greaterThan(20));
    expect(mine, theirs);
  });

  testWidgets('card: choose, confirm, moved', (tester) async {
    tester.view.physicalSize = const Size(1000, 2400);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    var raw = <String, Object?>{};
    final said = <String>[];
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: FoldersCard(
            palette: AppPalette.of(AppStylePreset.steamNeon),
            settings: () => settings(raw),
            tiedUp: () => true,
            save: (patch) async => raw = {...raw, ...patch},
            switchOver: (changes) async => raw = {...raw, ...changes},
            hold: (_) async {},
            restart: () async => fail('no restart for backups'),
            open: (_) {},
            say: said.add,
          ),
        ),
      ),
    ));
    await tester.pump(const Duration(seconds: 1));
    ElevatedButton confirm() => tester.widget(find.byKey(const ValueKey('fold_confirm')));
    expect(confirm().onPressed, isNull);

    Future<void> choose(String place, String folder) async {
      await tester.tap(find.byKey(ValueKey('fold_new_$place')));
      await tester.pumpAndSettle();
      await tester.enterText(find.byKey(const ValueKey('fold_path')), folder);
      await tester.tap(find.byKey(const ValueKey('fold_path_ok')));
      await tester.pumpAndSettle();
    }

    // settings need a restart, and something runs: refused with a reason, nothing touched
    await choose(kData, fresh);
    expect(find.byKey(const ValueKey('fold_to_data')), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('fold_confirm')));
    await tester.pumpAndSettle();
    expect(said.single, foldT('fold_busy'));
    await tester.tap(find.byKey(const ValueKey('fold_ok')));
    await tester.pumpAndSettle();
    await tester.tap(find.byKey(const ValueKey('fold_discard')));
    await tester.pumpAndSettle();

    await choose(kSaves, fresh);
    await tester.tap(find.byKey(const ValueKey('fold_confirm')));
    await tester.pumpAndSettle();
    expect(find.textContaining(fresh), findsWidgets);
    await tester.runAsync(() async {
      await tester.tap(find.byKey(const ValueKey('fold_apply')));
      for (var i = 0; i < 100 && said.length < 2; i++) {
        await tester.pump(const Duration(milliseconds: 50));
        await Future<void>.delayed(const Duration(milliseconds: 50));
      }
    });
    await tester.pumpAndSettle();
    expect(raw['savegame_dir'], fresh);
    expect(said.last, contains(fresh));
    expect(File(at(fresh, '620/name.sav')).existsSync(), isTrue);
    expect(Directory(at(old, 'savegames')).existsSync(), isFalse);
  });
}
