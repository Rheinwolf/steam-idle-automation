import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/morning_report.dart';
import 'package:steam_idle_preview/core/problems.dart';
import 'package:steam_idle_preview/morning_card.dart';
import 'package:steam_idle_preview/theme.dart';

// Same scenarios as the Python app (tests/test_morning_report.py).
void main() {
  late Directory box;
  late DateTime clock;
  late MrNow now;
  late bool busy;
  final log = <String>[], pc = <String>[], phone = <(String, String, String)>[];

  setUp(() {
    box = Directory.systemTemp.createTempSync('morning');
    clock = DateTime(2026, 12, 21, 22);
    busy = false;
    now = const MrNow(running: 32, waiting: 7, games: {
      1: MrGame('Portal', 600, 5),
      2: MrGame('Half-Life', 180),
      3: MrGame('Doom', 60, 0),
    });
    for (final l in [log, pc, phone]) {
      l.clear();
    }
    Problems.take();
    L10n.setLanguage('en');
  });
  tearDown(() {
    L10n.setLanguage('de');
    box.deleteSync(recursive: true);
  });

  void claimed(String json) => File('${box.path}/claimed_free.json').writeAsStringSync(json);
  MorningDesk makeDesk([Map<String, dynamic> raw = const {}]) => MorningDesk(
        diary: MrDiary(() => box.path, clock: () => clock),
        account: () => '1',
        measure: () => now,
        log: log.add,
        desktop: (_, x) => pc.add(x),
        phone: (t, x, push) => phone.add((t, x, push)),
        busy: () => busy,
        blocked: () => false,
      )..options = MrOptions.fromConfig(raw);
  Future<void> later(MorningDesk desk, Duration d) {
    clock = clock.add(d);
    return desk.tick();
  }

  void night() {
    now = const MrNow(running: 32, waiting: 7, games: {
      1: MrGame('Portal', 1080, 9),
      2: MrGame('Half-Life', 450),
      3: MrGame('Doom', 60, 0),
      4: MrGame('Freebie', 30),
    });
    claimed('{"appids": [1, 4], "subids": [11, 44, 45]}');
  }

  test('time of the day, being late, chosen days, broken options', () {
    final o = MrOptions.fromConfig({'morning_hour': 7, 'morning_minute': 30, 'morning_late_hours': 2});
    DateTime at(int h, [int m = 0]) => DateTime(2026, 12, 22, h, m);
    expect([at(7, 29), at(7, 30), at(9, 30), at(9, 31)].map(o.isDue), [false, true, true, false]);
    expect(o.isDue(at(8), '2026-12-22'), isFalse);
    final punctual = MrOptions.fromConfig({'morning_late_hours': 0});
    expect([punctual.isDue(at(8, 9)), punctual.isDue(at(8, 11))], [true, false]);
    final weekend = MrOptions.fromConfig({
      'morning_days': [5, 6],
    });
    expect(weekend.next(at(8)), DateTime(2026, 12, 26, 8));
    expect(MrOptions.fromConfig({'morning_days': []}).next(at(8)), isNull);
    expect(MrOptions.fromConfig({'morning_enabled': false}).next(at(8)), isNull);
    final broken = MrOptions.fromConfig({
      'morning_hour': '99',
      'morning_minute': 'x',
      'morning_days': 'daily',
      'morning_top': -3,
      'morning_parts': ['hours', 'nonsense'],
      'morning_enabled': 'yes',
    });
    expect([broken.number('morning_hour'), broken.number('morning_minute'), broken.number('morning_top')], [23, 0, 1]);
    expect([broken.days, broken.parts, broken.on('morning_enabled')], [kMrDays, ['hours'], true]);
  });

  test('the same night reads the same in both programs', () async {
    final data = jsonDecode(File('../tests/fixtures/shared/morning_report.json').readAsStringSync()) as Map;
    final since = clock.millisecondsSinceEpoch / 1000;
    File('${box.path}/$kMrStateFile').writeAsStringSync(jsonEncode({
      'accounts': {
        '1': {...data['page'] as Map, 'since': since},
      },
    }));
    clock = DateTime(2026, 12, 22, 12);
    final desk = makeDesk((data['options'] as Map).cast()), s = data['now'] as Map;
    Future<MrReport> report({bool library = true}) async => (await desk.diary.compare(
          '1',
          MrNow(
            games: !library
                ? null
                : {
                    for (final e in (data['games'] as Map).entries)
                      int.parse('${e.key}'): MrGame(e.value[0], (e.value[1] as num).toDouble(), e.value[2]),
                  },
            running: s['running'],
            unlocking: s['unlocking'],
            waiting: s['waiting'],
            claimed: (s['claimed'] as List).cast<String>().toSet(),
          ),
        ))!;
    final expected = data['expected'] as Map, full = await report();
    expect(desk.lines(full), expected['en']);
    expect(desk.lines(full, names: false), expected['en_without_names']);
    expect(desk.lines(await report(library: false)), expected['en_without_library']);
    for (final lang in const ['de', 'fr']) {
      L10n.setLanguage(lang);
      expect(desk.lines(full), expected[lang]);
    }
    expect(desk.lines(MrReport.from(jsonDecode(jsonEncode(full.toJson())))!), expected['fr']); // survives the file
  });

  test('a night, a restart in between, once a day', () async {
    claimed('{"appids": [1], "subids": [11]}');
    await makeDesk().tick();
    Problems.note(Problems.game, 'Doom');
    Problems.note(Problems.steam);
    final desk = makeDesk();
    await later(desk, const Duration(hours: 1));
    night();
    await later(desk, const Duration(hours: 8, minutes: 59));
    expect(phone, isEmpty);
    await later(desk, const Duration(minutes: 2));
    final (title, text, push) = phone.single;
    expect(title, 'Good morning! Since 2026-12-21 22:00:');
    for (final part in ['+12.5 h (games: 2)', 'free games: 2 (Freebie)', 'achievements: 4', 'error: 1 (Doom)', 'lost: 1×']) {
      expect(text, contains(part));
    }
    for (final name in ['Portal', 'Half-Life', 'Doom', 'Freebie']) {
      expect(push, isNot(contains(name)));
    }
    expect((pc.length, log.length), (0, 1));
    await later(desk, const Duration(hours: 1));
    expect(phone, hasLength(1));
    desk.options = MrOptions.fromConfig({'morning_push_names': true, 'morning_desktop': true});
    now = const MrNow(games: {1: MrGame('Portal', 1200)});
    await later(desk, const Duration(hours: 23));
    expect(phone.last.$3, contains('Portal (+2 h)'));
    expect(phone.last.$2, contains('No errors'));
    expect(pc, hasLength(1));
  });

  test('a new game begins with the hours it has, first start after the hour, slow library', () async {
    final desk = makeDesk();
    await desk.tick();
    now = MrNow(games: {...now.games!, 9: const MrGame('Borrowed', 30000, 80)});
    await later(desk, const Duration(hours: 1));
    now = MrNow(games: {...now.games!, 9: const MrGame('Borrowed', 30120, 81)});
    busy = true;
    await later(desk, const Duration(hours: 9, minutes: 1));
    expect(phone, isEmpty); // still loading
    busy = false;
    await later(desk, const Duration(minutes: 1));
    expect(phone.single.$2, allOf(contains('+2 h (games: 1)'), contains('achievements: 1')));
    File('${box.path}/$kMrStateFile').deleteSync();
    File('${box.path}/$kMrStateFile.bak').deleteSync();
    await later(desk, const Duration(hours: 1));
    expect(phone, hasLength(1)); // nothing to compare with: tomorrow
  });

  test('switched off or nothing to say', () async {
    final quiet = makeDesk({'morning_skip_empty': true});
    await quiet.tick();
    await later(quiet, const Duration(hours: 11));
    expect((phone.length, log.length), (0, 0));
    Problems.note(Problems.login);
    await makeDesk({'morning_enabled': false}).tick();
    expect(Problems.take(), isEmpty);
  });

  testWidgets('card: options and preview', (tester) async {
    final saved = <String, dynamic>{};
    final desk = makeDesk();
    Future<void> settle() async {
      for (var i = 0; i < 25; i++) {
        await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 15)));
        await tester.pump();
      }
    }

    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: MorningCard(
            palette: AppPalette.of(AppStylePreset.values.first),
            desk: desk,
            onOptions: (patch) {
              saved.addAll(patch);
              desk.setOptions(desk.options.patched(patch));
            },
          ),
        ),
      ),
    ));
    await settle();
    expect(find.textContaining('Next report: 2026-12-22 08:00'), findsOneWidget);
    Future<void> tap(String key) async {
      await tester.ensureVisible(find.byKey(ValueKey(key)));
      await tester.tap(find.byKey(ValueKey(key)));
      await settle();
    }

    await tap('morning_preview');
    // the preview reads real files, which can take longer on a busy Windows machine
    for (var i = 0; i < 40 && find.textContaining('Playtime: +0 h').evaluate().isEmpty; i++) {
      await settle();
    }
    expect(find.textContaining('Playtime: +0 h'), findsOneWidget);
    await tap('morning_advanced');
    await tap('morning_part_joke');
    await tap('morning_day_6');
    await tap('morning_push_names');
    expect(saved['morning_parts'], isNot(contains('joke')));
    expect(saved['morning_days'], [0, 1, 2, 3, 4, 5]);
    expect(saved['morning_push_names'], isTrue);
    final field = find.byKey(const ValueKey('morning_hour'));
    await tester.ensureVisible(field);
    await tester.enterText(field, '50');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await settle();
    expect(saved['morning_hour'], 23);
    expect(tester.takeException(), isNull);
  });
}
