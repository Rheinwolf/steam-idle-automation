import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:sqlite3/sqlite3.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/folder_merge.dart';
import 'package:steam_idle_preview/core/folder_move.dart';
import 'package:steam_idle_preview/core/safe_store.dart';
import 'package:steam_idle_preview/core/secret_box.dart';
import 'package:steam_idle_preview/folders_card.dart';
import 'package:steam_idle_preview/theme.dart';

const String me = '76561198000000001', other = '76561198000000002';
final String strange = 'sia1:${'A' * 80}'; // sealed with the key of another Windows

/// v4.5.8: connecting a folder the program used before. Same rules as test_folder_merge.py.
/// `fresh` is the old folder on the external drive, `old` the one of the program that was just installed.
void main() {
  late Directory top;
  late String old, fresh;
  String at(String base, String rel) => '$base/$rel'.replaceAll('/', Platform.pathSeparator);

  void write(String path, String text) {
    File(path).parent.createSync(recursive: true);
    File(path).writeAsStringSync(text);
  }

  void json(String root, String rel, Object? data) => write(at(root, rel), jsonEncode(data));
  Object? read(String rel, [String? root]) => jsonDecode(File(at(root ?? fresh, rel)).readAsStringSync());
  Map<String, Object?> map(String rel) => (read(rel)! as Map).cast<String, Object?>();

  void both([Map<String, Object?> theirs = const {}, Map<String, Object?> ours = const {}]) {
    json(fresh, 'config.json', {'steam_id': me, 'language': 'de', 'hours_per_game': 3.0, 'max_parallel': 20, ...theirs});
    json(old, 'config.json', {'steam_id': me, 'language': 'en', 'hours_per_game': 26.1, ...ours});
  }

  FolderSettings settings([String prefer = 'old']) => FolderSettings.of(old, {'connect_settings': prefer});

  Future<FoundFolder> prepare({String? chosen, String prefer = 'old'}) async {
    final s = settings(prefer);
    final (plan, found) = await connectPlan(chosen ?? fresh, s);
    final mover = await FolderMove.copyBeside(plan, s);
    FolderMove.saveJournal(plan, mover, s);
    return found;
  }

  Future<(MoveResult, FoundFolder)> connect({String? chosen, String prefer = 'old'}) async {
    final found = await prepare(chosen: chosen, prefer: prefer);
    final result = FolderMove.resume()!;
    expect(result.error, isNull);
    return (result, found);
  }

  Map<String, List<int>> tree(String root) => {
        if (Directory(root).existsSync())
          for (final e in Directory(root).listSync(recursive: true))
            if (e is File && !e.path.contains('.db')) e.path.substring(root.length + 1).replaceAll('\\', '/'): e.readAsBytesSync(),
      };

  String cacheFile(String root, String doc) => at(root, 'cache/$doc.json');
  void cache(String root, String doc, Map<String, dynamic> data, int when) {
    Directory(at(root, 'cache')).createSync(recursive: true);
    CacheStore.save(cacheFile(root, doc), data);
    CacheStore.closeAll();
    final db = sqlite3.open(at(root, 'cache/steam_cache.db'));
    db.execute('UPDATE doc_info SET updated_at=? WHERE doc=?', [when, doc]);
    db.close();
  }

  Map<String, dynamic>? load(String doc) {
    final data = CacheStore.load(cacheFile(fresh, doc));
    CacheStore.closeAll();
    return data;
  }

  Future<void> begin() async {
    ConfigStore.pointerFileOverride = at(top.path, 'pointer/location.json');
    Directory(at(top.path, 'pointer')).createSync();
    Directory(old).createSync();
    await ConfigStore.saveStorageChoice('custom', old);
  }

  setUp(() async {
    top = Directory(Directory.systemTemp.createTempSync('folder_merge_').resolveSymbolicLinksSync());
    old = at(top.path, 'old');
    fresh = at(top.path, 'new');
    await begin();
  });
  tearDown(() {
    CacheStore.closeAll();
    ConfigStore.pointerFileOverride = null;
    FolderMove.finished = null;
    top.deleteSync(recursive: true);
  });

  group('the same table as in the Python app', () {
    final table = jsonDecode(File('../tests/fixtures/shared/folder_merge_vectors.json').readAsStringSync()) as Map;
    for (final raw in table['json'] as List) {
      final c = (raw as Map).cast<String, Object?>();
      test('${c['why']}', () {
        final name = '${c['file']}', newer = c['newer']! as bool;
        final got = mergeJson(name, c['theirs'], c['ours'], newer);
        expect(SafeStore.valuesEqual(got, c['both']), isTrue, reason: '$got');
        final twice = mergeJson(name, got, c['ours'], newer);
        expect(SafeStore.valuesEqual(twice, got), isTrue, reason: 'twice: $twice');
      });
    }
    for (final raw in table['settings'] as List) {
      final c = (raw as Map).cast<String, Object?>();
      test('settings: ${c['why']}', () {
        Map<String, Object?> part(String key) => (c[key]! as Map).cast<String, Object?>();
        final (got, lost) = mergeConfig(part('theirs'), part('ours'), '${c['prefer']}',
            defaults: part('defaults'), opens: (v) => !'$v'.startsWith('sealed'));
        expect(SafeStore.valuesEqual(got, c['both']), isTrue, reason: '$got');
        expect(lost, c['lost']);
      });
    }
  });

  test('everything of both sides is there, and the old version is kept', () async {
    both();
    json(fresh, 'done.json', [10, 20]);
    json(old, 'done.json', [20, 30]);
    json(fresh, 'resume.json', {'apps': [1]});
    write(at(fresh, 'steam_login_profile/Local State'), 'old key');
    write(at(fresh, 'steam_login_profile/Default/Cookies'), 'old cookies');
    write(at(old, 'steam_login_profile/Local State'), 'new key');
    write(at(fresh, 'steam_idle.log'), 'old line\n');
    write(at(old, 'steam_idle.log'), 'new line\n');
    write(at(fresh, 'savegames/620/2025.sav'), 'old save');
    write(at(old, 'savegames/620/2026.sav'), 'new save');
    final (result, found) = await connect();
    expect((found.root, found.account, found.games), (fresh, '', 2));
    expect(read('done.json'), [10, 20, 30]);
    expect(File(at(fresh, 'steam_idle.log')).readAsStringSync(), 'old line\nnew line\n');
    expect(File(at(fresh, 'savegames/620/2025.sav')).existsSync() && File(at(fresh, 'savegames/620/2026.sav')).existsSync(), isTrue);
    expect(File(at(fresh, 'resume.json')).existsSync(), isFalse);
    expect(File(at(fresh, 'steam_login_profile/Local State')).readAsStringSync(), 'new key');
    expect(File(at(fresh, 'steam_login_profile/Default/Cookies')).existsSync(), isFalse); // never two logins mixed
    final config = map('config.json');
    expect((config['language'], config['hours_per_game'], config['max_parallel']), ('de', 3.0, 20));
    expect(ConfigStore.activeDataDir(), fresh);
    expect(Directory(old).existsSync(), isFalse);
    expect(result.left, isEmpty);
    expect(result.merged, contains(kData));
    expect(read('done.json', result.replaced.first), [10, 20]);
  });

  test('the settings of this PC can count instead', () async {
    both();
    await connect(prefer: 'new');
    expect((map('config.json')['hours_per_game'], map('config.json')['max_parallel']), (26.1, 20));
  });

  test('secrets of the other Windows are named, one typed in today counts', () async {
    final mine = SecretBox.seal('typed in today');
    both({'api_key': strange, 'itad_key': strange}, {'api_key': mine});
    final found = await prepare();
    final result = (await FolderMove.resumeBeside((_) {}))!; // the way the program does it
    expect([...found.lost, ...result.lost], ['itad_key', 'itad_key']);
    expect(SecretBox.open(map('config.json')['api_key']), ('typed in today', true));
    expect(map('config.json')['itad_key'], strange);
    expect(foldResult(result), contains('IsThereAnyDeal'));
  });

  test("another account's lists go into its drawer", () async {
    both({'steam_id': other, 'api_key': strange});
    json(fresh, 'done.json', [10]);
    json(fresh, 'claimed_free.json', {'subids': [1]});
    json(fresh, 'accounts/$me/done.json', [99]); // we were a guest over there once
    json(old, 'done.json', [30]);
    cache(fresh, 'library_cache', {'steam_id': other, 'games': {'1': 1}}, 900);
    cache(old, 'library_cache', {'steam_id': me, 'games': {'2': 2}}, 200);
    final (_, found) = await connect();
    expect(found.account, other);
    expect(read('done.json'), [30, 99]);
    expect(read('claimed_free.json'), <String, Object?>{});
    expect(read('accounts/$other/done.json'), [10]);
    expect(read('accounts/$other/claimed_free.json'), {'subids': [1]});
    expect((map('accounts/$other/settings.json')['settings']! as Map)['api_key'], strange);
    expect((map('config.json')['steam_id'], map('config.json')['api_key']), (me, ''));
    expect(read('accounts/index.json'), {'active': me});
    expect(load('library_cache'), {'steam_id': me, 'games': {'2': 2}});
  });

  test('cached answers are united, the newer one counts', () async {
    both();
    final big = {for (var n = 0; n < 100; n++) '$n': n};
    cache(fresh, 'prices_cache', {'version': 1, 'prices': big}, 100);
    cache(old, 'prices_cache', {'version': 1, 'prices': {'5': 'new', '500': 1}}, 200);
    cache(fresh, 'beat_times', {'times': {'1': 1}}, 300);
    cache(old, 'beat_times', {'times': {'1': 9, '2': 2}}, 200);
    json(fresh, 'cache/store_tags_cache.json', {'tags': {'1': 1}}); // from before the database
    await connect();
    expect(load('prices_cache')!['prices'], {...big, '5': 'new', '500': 1});
    expect(load('beat_times'), {'times': {'1': 1, '2': 2}});
    expect(load('store_tags_cache'), {'tags': {'1': 1}});
  });

  test('the larger picture counts, a damaged database gives way', () async {
    void pictures(String root, List<(int, int, int, int, String)> rows, [bool notes = false]) {
      Directory(at(root, 'cache')).createSync(recursive: true);
      final db = sqlite3.open(at(root, 'cache/store_pictures.db'))
        ..execute('CREATE TABLE pics(appid INTEGER PRIMARY KEY, state INTEGER NOT NULL, size INTEGER NOT NULL, '
            'ver TEXT NOT NULL, at INTEGER NOT NULL, q INTEGER NOT NULL)')
        ..execute('CREATE TABLE data(appid INTEGER PRIMARY KEY, body BLOB NOT NULL)');
      for (final (appid, state, time, q, body) in rows) {
        db.execute("INSERT INTO pics VALUES(?,?,?,'',?,?)", [appid, state, body.length, time, q]);
        if (body.isNotEmpty) db.execute('INSERT INTO data VALUES(?,?)', [appid, utf8.encode(body)]);
      }
      if (notes) {
        db.execute('CREATE TABLE notes(appid INTEGER PRIMARY KEY, src TEXT NOT NULL, t INTEGER NOT NULL, '
            'places TEXT NOT NULL, author TEXT NOT NULL)');
        db.execute("INSERT INTO notes VALUES(4,'sgdb',5,'','someone')");
      }
      db.close();
    }

    both();
    pictures(fresh, [(1, 1, 10, 100, 'theirs'), (2, 1, 10, 600, 'big'), (3, 0, 10, 0, '')]);
    pictures(old, [(1, 1, 20, 100, 'ours'), (2, 1, 20, 100, 'small'), (3, 1, 5, 1, 'found'), (4, 1, 5, 1, 'new')], true);
    write(at(fresh, 'cache/steam_cache.db'), 'no database at all, but long enough to look like one' * 9);
    cache(old, 'beat_times', {'times': {'2': 2}}, 200);
    await connect();
    final db = sqlite3.open(at(fresh, 'cache/store_pictures.db'));
    expect([for (final r in db.select('SELECT body FROM data ORDER BY appid')) utf8.decode(r['body'] as List<int>)],
        ['ours', 'big', 'found', 'new']);
    expect(db.select('SELECT author FROM notes').single['author'], 'someone');
    db.close();
    expect(load('beat_times'), {'times': {'2': 2}});
  });

  test('what cannot be connected says why, caches alone can', () async {
    both();
    Matcher error(String code) => throwsA(isA<MoveError>().having((e) => e.code, 'code', code));
    json(top.path, 'strange/config.json', {'steam_id': 1, 'foo': 2});
    await expectLater(connectPlan(at(top.path, 'strange'), settings()), error('nothing'));
    await expectLater(connectPlan(old, settings()), error('same'));
    cache(fresh, 'beat_times', {'times': {'1': 1}}, 100);
    expect(findDataFolder(at(fresh, 'cache'), old), fresh);
    final file = at(fresh, 'cache/steam_cache.db');
    void schema(int n) => (sqlite3.open(file)..execute("UPDATE meta SET value='$n' WHERE key='schema'")).close();
    schema(99);
    await expectLater(connectPlan(fresh, settings()), error('newer'));
    schema(CacheStore.schemaVersion);
    File(at(fresh, 'config.json')).deleteSync();
    cache(old, 'beat_times', {'times': {'2': 2}}, 200);
    final (_, found) = await connect();
    expect(found.places, [kCache]);
    expect(ConfigStore.activeDataDir(), old);
    expect((read('config.json', old)! as Map)['cache_dir'], at(fresh, 'cache'));
    expect(load('beat_times'), {'times': {'1': 1, '2': 2}});
  });

  test('a power cut or a failure at every step', () async {
    Future<void> fill() async {
      for (final folder in [old, fresh, at(top.path, 'pointer')]) {
        if (Directory(folder).existsSync()) Directory(folder).deleteSync(recursive: true);
      }
      await begin();
      both({'steam_id': other});
      json(fresh, 'done.json', [10]);
      json(old, 'done.json', [30]);
      json(fresh, 'eta_stats.json', {'ach_games_done': 5, 'ach_overhead_sec': 50});
      json(old, 'eta_stats.json', {'ach_games_done': 2, 'ach_overhead_sec': 10});
      write(at(fresh, 'steam_idle.log'), 'old line\n');
      write(at(old, 'steam_idle.log'), 'new line\n');
      cache(fresh, 'beat_times', {'times': {'1': 1}}, 1);
      cache(old, 'beat_times', {'times': {'2': 2}}, 2);
    }

    Map<String, List<int>> outcome() => {
          for (final e in tree(fresh).entries) if (!e.key.contains(kBeforeMerge)) e.key: e.value,
        };
    await fill();
    await connect();
    final wanted = outcome();
    expect(read('done.json'), [30]);
    expect((map('eta_stats.json')['ach_games_done'], map('eta_stats.json')['ach_overhead_sec']), (5, 50));

    var died = true, n = 0;
    while (died) {
      n++;
      died = false;
      var count = 0;
      void power(MoveProgress p) {
        if (p.merging && ++count == n) {
          died = true;
          throw StateError('no power');
        }
      }

      // the power goes: nothing is tidied up, the next start does it again
      await fill();
      await prepare();
      final journal = jsonDecode(File(at(top.path, 'pointer/${FolderMove.journalName}')).readAsStringSync()) as Map;
      final mover = Mover.fromJson(journal.cast<String, Object?>())..report = power;
      mover.copy();
      try {
        mergeFolders(mover, (journal['changes'] as Map).cast<String, String>(), fresh);
      } on StateError {
        // out
      }
      CacheStore.closeAll();
      expect(FolderMove.resume()!.error, isNull);
      expect(outcome(), wanted, reason: 'power cut $n');
      expect(load('beat_times'), {'times': {'1': 1, '2': 2}});

      // a failure: everything as before
      await fill();
      final (theirs, mine) = (tree(fresh), tree(old));
      await prepare();
      count = 0;
      final result = FolderMove.resume(report: power)!;
      if (died) {
        expect(result.error, isNotNull);
        expect(tree(fresh), theirs, reason: 'failure $n');
        expect(tree(old), mine);
        expect(ConfigStore.activeDataDir(), old);
      }
    }
    expect(n, greaterThan(4));
  }, timeout: const Timeout(Duration(minutes: 3)));     // many folders on a busy Windows computer

  testWidgets('card: connect, what was found, merged after the restart', (tester) async {
    tester.view.physicalSize = const Size(1000, 2600);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    both({'itad_key': strange});
    json(fresh, 'done.json', [10, 20]);
    var restarts = 0;
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: FoldersCard(
            palette: AppPalette.of(AppStylePreset.steamNeon),
            settings: settings,
            tiedUp: () => false,
            save: (_) async {},
            switchOver: (_) async {},
            hold: (_) async {},
            restart: () async {
              restarts++;
              expect(FolderMove.resume()!.error, isNull); // stands for the next start
            },
            open: (_) {},
            say: (_) {},
          ),
        ),
      ),
    ));
    await tester.pump(const Duration(seconds: 1));
    await tester.tap(find.byKey(const ValueKey('fold_connect')));
    await tester.pumpAndSettle();
    await tester.enterText(find.byKey(const ValueKey('fold_path')), fresh);
    await tester.runAsync(() async {
      await tester.tap(find.byKey(const ValueKey('fold_path_ok')));
      for (var i = 0; i < 40 && find.textContaining('IsThereAnyDeal').evaluate().isEmpty; i++) {
        await tester.pump(const Duration(milliseconds: 100));
        await Future<void>.delayed(const Duration(milliseconds: 20));
      }
    });
    await tester.pumpAndSettle();
    expect(find.textContaining(fresh), findsWidgets);
    expect(find.textContaining('IsThereAnyDeal'), findsOneWidget); // has to be typed in again
    await tester.runAsync(() async {
      await tester.tap(find.byKey(const ValueKey('fold_apply')));
      for (var i = 0; i < 100 && restarts == 0; i++) {
        await tester.pump(const Duration(milliseconds: 50));
        await Future<void>.delayed(const Duration(milliseconds: 50));
      }
    });
    await tester.pumpAndSettle();
    expect(restarts, 1);
    expect(read('done.json'), [10, 20]);
    expect(ConfigStore.activeDataDir(), fresh);
  });
}
