import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/collections_dialog.dart';
import 'package:steam_idle_preview/core/beat_times.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/collection_extras.dart';
import 'package:steam_idle_preview/core/collection_rules.dart';
import 'package:steam_idle_preview/core/collections_tidy.dart';
import 'package:steam_idle_preview/core/game_facts.dart';
import 'package:steam_idle_preview/core/protondb.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/store_search.dart';
import 'package:steam_idle_preview/theme.dart';

void main() {
  late Directory tmp;
  late String folder;
  late bool online;
  late List<List<int>> questions;
  late Map<int, String>? proton;
  late List<String> toasts, asked;
  late Map<String, Object?> saved;
  final sep = Platform.pathSeparator;

  var halt = false;
  setUp(() {
    tmp = Directory.systemTemp.createTempSync('coll_dialog');
    folder = CollectionsTidy.cloudDir(tmp.path, 1);
    Directory(folder).createSync(recursive: true);
    const key = 'user-collections.uc-mine';
    File('$folder$sep${CollectionsTidy.nsFile}').writeAsStringSync(jsonEncode([
      [key, {'key': key, 'timestamp': 1, 'version': '1', 'value': jsonEncode({'id': 'uc-mine', 'name': 'Meine', 'added': [10]})}],
    ]));
    online = true;
    toasts = [];
    asked = [];
    saved = {};
    questions = [];
    proton = {};
  });
  tearDown(() {
    halt = false;
    CacheStore.closeAll(); // Windows does not delete an open database
    tmp.deleteSync(recursive: true);
    L10n.setLanguage('');
  });

  /// ProtonDB and IGDB of the tests: [proton] answers, null = no answer.
  Future<(GameFacts, Map<String, String>)> ask(
      Iterable<int> beat, Iterable<int> wanted, String dir, FactOptions options,
      {bool Function()? shouldStop, void Function(int, int)? onProgress}) async {
    questions.add([...wanted]);
    if (halt) {
      expect(FactRun.active.length, 1);
      FactRun.active.single.halt(); // what "Stop everything" does
      expect(shouldStop!(), isTrue);
      return (await GameFacts.load(dir, options), <String, String>{});
    }
    final all = ProtonDb.loadCache(dir);
    for (final a in wanted) {
      if (proton != null) all[a] = ProtonRating(proton![a] ?? 'none', 3, ProtonDb.now());
    }
    ProtonDb.saveCache(dir, all);
    return (await GameFacts.load(dir, options), {if (proton == null) kFactProton: 'HTTP 503'});
  }

  CollectionsHost host() {
    final tags = SsTagNames(null)
      ..tags[19] = 'Action'
      ..language = 'x'
      ..fetchedAt = DateTime.now().millisecondsSinceEpoch / 1000;
    return CollectionsHost(
      folder: folder,
      dataDir: tmp.path,
      games: [
        TidyGame(10, name: 'Alpha', playtimeMinutes: 700, achTotal: 4, achUnlocked: 4),
        TidyGame(11, name: 'Beta Demo'),
        TidyGame(12, name: 'Gamma Demo'),
        TidyGame(13, name: 'Delta', achTotal: 9),
      ],
      tagNames: tags,
      tagLanguage: 'x',
      save: saved.addAll,
      confirm: ({required title, required message, okLabel = '', danger = false}) async {
        asked.add(message);
        return true;
      },
      toast: toasts.add,
      log: (_) {},
      steamRunning: () async => false,
      facts: const FactOptions(beat: kBeatDefaults, proton: kProtonDefaults),
      played: const {10: 1000},
      fetchFacts: ask,
      mainTags: (ids, dir, lang) async => {10: 'Action'},
      loadStore: (ids, {known = const {}, shouldStop, onProgress}) async => {
        if (online)
          for (final a in ids)
            a: CatalogApp(kind: a == 11 || a == 12 ? 1 : 0, dv: kCatDetailsVersion, tags: const [19]),
      },
    );
  }

  /// Files need real time, animations need test time: [steps] rounds of both.
  Future<void> settle(WidgetTester t, [int steps = 6]) async {
    for (var i = 0; i < steps; i++) {
      await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 15)));
      await t.pump(const Duration(milliseconds: 100));
    }
  }

  Future<void> open(WidgetTester t, {List<CollRule> rules = const [], Size size = const Size(1400, 1100)}) async {
    t.view.physicalSize = size;
    t.view.devicePixelRatio = 1;
    addTearDown(t.view.reset);
    await t.pumpWidget(MaterialApp(
      home: Scaffold(
        body: CollectionsDialog(
            host: host(), palette: AppPalette.of(AppStylePreset.values.first), rules: const [], autoRules: rules, prefix: 'S · ', minSize: 2),
      ),
    ));
    await settle(t);
  }

  Finder k(String key) => find.byKey(ValueKey(key));
  bool enabled(WidgetTester t) => t.widget<TextButton>(k('coll_write')).onPressed != null;
  List<SteamCollection> own() => [
        for (final pair in jsonDecode(File('$folder$sep${CollectionsTidy.nsFile}').readAsStringSync()) as List)
          if ('${pair[0]}'.contains('uc-sia') && pair[1]['is_deleted'] != true)
            SteamCollection('${pair[0]}', '${jsonDecode(pair[1]['value'] as String)['name']}',
                (jsonDecode(pair[1]['value'] as String)['added'] as List).cast<int>())
      ];

  testWidgets('v3.9.6: writing is locked without store data, then preview, backup and write', (t) async {
    online = false;
    final before = File('$folder$sep${CollectionsTidy.nsFile}').readAsStringSync();
    await open(t, rules: [collTemplate('demos', 'Demos')]);
    expect(enabled(t), isFalse);
    expect(File('$folder$sep${CollectionsTidy.nsFile}').readAsStringSync(), before);

    online = true;
    await t.tap(k('coll_retry'));
    await settle(t);
    expect(find.text('S · Demos'), findsOneWidget);
    expect(find.textContaining('+2'), findsOneWidget);
    await t.tap(find.text('S · Demos'));
    await t.pump();
    expect(find.text('＋ Beta Demo'), findsOneWidget);

    await t.tap(k('coll_write'));
    await settle(t, 50);
    expect(asked.single, contains(crT('cr_confirm_games', {'a': 2, 'r': 0})));
    expect(own().single.added, [11, 12]);
    final backups = Directory('${tmp.path}$sep${CollectionsTidy.backupDir}').listSync();
    expect(backups.length, 1);
    expect(File('${backups.single.path}$sep${CollectionsTidy.nsFile}').readAsStringSync(), before);

    await t.tap(k('coll_write')); // nothing changed: no question, no second backup
    await settle(t, 30);
    expect(asked.length, 1);
    expect(find.text(crT('cr_nothing')), findsOneWidget);
  });

  testWidgets('v3.9.6: the rule editor counts live, names mistakes and saves', (t) async {
    await open(t);
    await t.tap(k('coll_new'));
    await settle(t);
    expect(find.text(crT('cr_fits', {'n': 2, 'c': 1})), findsOneWidget); // "is a game"
    await t.tap(k('coll_save'));
    await t.pump();
    expect(find.text(crT('cr_err_name')), findsOneWidget);
    await t.enterText(k('coll_name'), 'Fertig');
    await t.tap(k('coll_field_0'));
    await settle(t);
    await t.tap(find.text(crT('cr_f_ach_pct')).last);
    await settle(t);
    await t.tap(k('coll_save'));
    await t.pump();
    expect(find.text(crT('cr_err_cond', {'n': 1})), findsWidgets);
    await t.enterText(k('coll_value_0'), '100');
    await t.pump(const Duration(milliseconds: 500));
    await settle(t);
    expect(find.text(crT('cr_fits', {'n': 1, 'c': 1})), findsOneWidget);
    await t.tap(k('coll_save'));
    await settle(t);
    final rule = (saved['collections_auto_rules'] as List).single as Map;
    expect(rule['name'], 'Fertig');
    expect(rule['conds'], [{'f': 'ach_pct', 'op': '>=', 'v': 100}]);
    expect(find.text('S · Fertig'), findsOneWidget);
  });

  testWidgets('v4.3.3: ProtonDB is asked beside the preview, writing waits for every rating', (t) async {
    proton = null;
    final rule = {
      'name': 'Linux', 'on': true, 'match': 'all', 'split': '', 'by': 'name', 'limit': 0, 'min': 1,
      'conds': [
        {'f': 'proton', 'op': 'in', 'v': ['platinum', 'native']},
        {'f': 'kind', 'op': 'in', 'v': ['game']},
      ],
    };
    await open(t, rules: normalizeAutoRules([rule]));
    await settle(t, 10);
    expect(questions, [[10, 13]]); // the demos are out already; a failure is not repeated by itself
    expect(enabled(t), isFalse);
    expect(find.textContaining('HTTP 503'), findsOneWidget);

    proton = {10: 'platinum'};
    await t.tap(k('coll_retry'));
    await settle(t, 12);
    expect(questions.length, 2);
    expect(find.text('S · Linux'), findsOneWidget);
    expect(find.textContaining('HTTP 503'), findsNothing);
    expect(enabled(t), isTrue);
  });

  testWidgets('v4.4.0: "Stop everything" ends the questions, they come back only by hand', (t) async {
    halt = true;
    final rule = {
      'name': 'Linux', 'on': true, 'match': 'all', 'split': '', 'by': 'name', 'limit': 0, 'min': 1,
      'conds': [
        {'f': 'proton', 'op': 'in', 'v': ['platinum']},
      ],
    };
    await open(t, rules: normalizeAutoRules([rule]));
    await settle(t, 10);
    expect((questions.length, FactRun.active.length, enabled(t)), (1, 0, false));
    halt = false;
    await t.tap(k('coll_retry'));
    await settle(t, 12);
    expect(questions.length, 2);
  });

  testWidgets('v4.3.3: without an IGDB key there is a hint, no lock', (t) async {
    await open(t, rules: [collTemplate('beaten', 'Fertig')]);
    await settle(t, 6);
    expect(questions, isEmpty);
    expect(find.textContaining(crT('ss_facts_no_key')), findsOneWidget);
  });

  // every language, also in a small window: no overflow, every field and template drawn
  for (final lang in ['de', ...L10n.tables.keys]) {
    testWidgets('v3.9.6: collections window and rule editor fit in $lang', (t) async {
      L10n.setLanguage(lang);
      await open(t,
          rules: [for (final key in kCollTemplates.keys) collTemplate(key, crT('cr_tpl_$key'))], size: const Size(1000, 700));
      await t.ensureVisible(k('coll_edit'));
      await t.tap(k('coll_edit'));
      await settle(t);
      await t.ensureVisible(k('coll_advanced'));
      await t.tap(k('coll_advanced'));
      await settle(t);
      expect(k('coll_limit'), findsOneWidget);
      expect(find.textContaining('cr_'), findsNothing);
      expect(find.textContaining('ss_'), findsNothing);
      final h = host();
      for (final f in kCollFields.keys) {
        expect(h.fieldText(f), isNot(startsWith('cr_')));
      }
      for (final s in kCollSplits) {
        expect(h.splitText(s), isNot(startsWith('cr_')));
      }
      for (final v in kProtonTiers) {
        expect(h.valueName('proton', v), isNot(contains('_')));
      }
      for (final x in ['beat_5', 'beat_more', 'proton_gold', 'ach_100', 'lvl_mixed', 'kind_demo', 'kind_other', 'kind_no_store', 'deck_unknown', 'pt_never']) {
        expect(h.label(x), isNot(contains('_')));
      }
    });
  }
}
