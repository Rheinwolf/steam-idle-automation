// The log as a terminal (v4.8.6). The same cases as in mobile/ios-native/SIARemoteTests/CoreTests.swift.
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/api/api.dart';
import 'package:steam_idle_remote/api/app_prefs.dart';
import 'package:steam_idle_remote/api/log_terminal.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/ui/log_terminal_view.dart';

/// Answers like `LogFeed.page` in src/steam_idle/log_feed.py; run '' = a PC before v4.8.6.
class _LogPc {
  List<String> lines = [for (var i = 0; i < 250; i++) 'l$i'];
  String run = 'a';
  int asked = 0;
  Future<LogPage> fetch(int n, int? after) async {
    asked++;
    if (run.isEmpty) return LogPage(lines.sublist(max(0, lines.length - n)));
    final from = after ?? max(0, lines.length - n), to = min(lines.length, from + n);
    return LogPage(lines.sublist(from, to), to: to, end: lines.length, run: run);
  }
}

Future<void> _load(LogTerminal term, LogFetch fetch, {int speed = 0}) =>
    term.load(lines: 100, speed: speed, facts: () => ['way'], reason: (_) => 'why', fetch: fetch);

void main() {
  setUp(() => L10n.init(const Locale('de')));

  test('the log rushes through and stays live', () async {
    for (final run in ['a', '']) {
      final pc = _LogPc()..run = run, term = LogTerminal();
      await _load(term, pc.fetch);
      expect((term.phase, term.percent), (TermPhase.live, 100));
      expect(term.text.split('\n'), [for (var i = 150; i < 250; i++) 'l$i']);
      expect((term.rows.first.kind, term.rows.last.kind), (TermKind.command, TermKind.ok));
      pc.lines.addAll(['new', 'new']);
      expect(await term.follow(lines: 100, fetch: pc.fetch), isTrue);
      expect(term.text, endsWith('l249\nnew\nnew'));
      expect(await term.follow(lines: 100, fetch: pc.fetch), isTrue);
      expect(term.printed, 102);
      expect(term.rows.map((r) => r.id).toSet().length, term.rows.length);
    }
    final pc = _LogPc(), term = LogTerminal(), percents = <int>[];
    term.addListener(() => percents.add(term.percent ?? 0));
    await _load(term, pc.fetch, speed: 3000);
    expect((term.printed, pc.asked), (100, 5)); // four pieces after the first question
    expect(percents, [...percents]..sort());
    expect(percents.toSet().length, greaterThan(1));
    pc.run = 'b'; // the PC program was started again
    expect(await term.follow(lines: 100, fetch: pc.fetch), isFalse);
  });

  test('the log says why it is missing', () async {
    final term = LogTerminal();
    await _load(term, (_, _) async => throw const OfflineError());
    expect((term.phase, term.rows.last.kind, term.percent), (TermPhase.failed, TermKind.failed, null));
    expect(term.rows.last.text, contains('why'));
    expect(LogTerminal.news(['a', 'b', 'b'], ['b', 'b', 'c']), ['c']);
    expect(LogTerminal.news(['a'], ['x', 'y']), ['x', 'y']);
    final p = AppPrefs.fromJson(const {'termSpeed': 7, 'termColor': 'pink', 'termReplay': 'always', 'logLines': 5000});
    expect((p.termSpeed, p.termColor, p.termReplay, p.termWrap, p.logLines), (150, 'green', 'always', true, 1000));
    expect(AppPrefs.fromJson(p.copyWith(termWrap: false, termSpeed: 0).toJson()).termSpeed, 0);
  });

  test('another PC while it loads', () async {
    final pc = _LogPc(), term = LogTerminal();
    final first = _load(term, pc.fetch, speed: 60);
    await Future<void>.delayed(const Duration(milliseconds: 100));
    term.reset();
    await first;
    expect((term.phase, term.rows.length), (TermPhase.idle, 0));
  });

  for (final wrap in [true, false]) {
    testWidgets('the window shows the percentage and follows the newest line, wrap $wrap', (tester) async {
      final s = AppState()..prefs = AppPrefs(termWrap: wrap);
      final pc = _LogPc();
      await tester.pumpWidget(MaterialApp(home: Scaffold(body: LogTerminalView(s))));
      final loading = _load(s.terminal, pc.fetch, speed: 60);
      await tester.pump(const Duration(milliseconds: 1100));
      final percent = s.terminal.percent!;
      expect(percent, inExclusiveRange(0, 100));
      expect(find.text('$percent %'), findsOneWidget);
      await tester.pump(const Duration(seconds: 3));
      await loading;
      await tester.pump();
      await tester.pump();
      expect(find.text('l249', findRichText: true), findsOneWidget);
      await tester.drag(find.byType(ListView), const Offset(0, 600)); // reading older lines stops following
      await tester.pump(const Duration(milliseconds: 400));
      expect(find.byTooltip(t('term_resume')), findsOneWidget);
      await tester.tap(find.byTooltip(t('term_resume')));
      await tester.pump();
      await tester.pump();
      expect(find.text('l249', findRichText: true), findsOneWidget);
      await tester.pumpWidget(const SizedBox());
      s.terminal.dispose();
    });
  }
}
