import 'dart:async';
import 'dart:math';

import 'package:flutter/foundation.dart';

import '../l10n/l10n.dart';

/// A numbered piece of the PC's log, oldest line first (docs/REMOTE_API.md, "GET /api/v1/log?page=1").
class LogPage {
  const LogPage(this.lines, {this.to = 0, this.start = 0, this.end = 0, this.run = ''});
  final List<String> lines;
  final int to, start, end;

  /// Changes when the PC program starts again; '' = a PC before v4.8.6, which sends the whole log at once.
  final String run;

  factory LogPage.fromJson(Map<String, dynamic> j) {
    int number(String key) => j[key] is num ? (j[key] as num).toInt() : 0;
    return LogPage([for (final line in (j['lines'] is List ? j['lines'] as List : const []).reversed) '$line'],
        to: number('to'), start: number('start'), end: number('end'), run: j['run'] is String ? j['run'] as String : '');
  }
}

enum TermPhase { idle, loading, live, failed }

enum TermKind { command, ok, failed, log }

typedef TermRow = ({int id, TermKind kind, String text});

/// `after` null = the newest lines.
typedef LogFetch = Future<LogPage> Function(int n, int? after);

/// The log as a terminal (v4.8.6). It loads the real log piece by piece and lets it rush through; every status
/// line says something measured, and the percentage counts lines. iPhone: `mobile/ios-native/SIARemote/Core/Terminal.swift`.
class LogTerminal extends ChangeNotifier {
  static const keep = 2000, _ticks = 30;

  final List<TermRow> rows = [];
  TermPhase phase = TermPhase.idle;

  /// Lines on the screen and lines wanted; 0 wanted = not known yet.
  int printed = 0, goal = 0;

  int? get percent => phase == TermPhase.live ? 100 : (goal > 0 ? min(100, printed * 100 ~/ goal) : null);
  Iterable<String> get _lines => rows.where((r) => r.kind == TermKind.log).map((r) => r.text);
  String get text => _lines.join('\n');

  final List<TermRow> _waiting = [];
  Timer? _pump;
  Completer<void>? _printed;
  int _speed = 0, _visit = 0, _count = 0, _next = 0;
  String _run = '';
  bool _asking = false;

  /// Forgets everything, also a load that is still running.
  void reset() {
    _visit++;
    _stopPump();
    rows.clear();
    _waiting.clear();
    printed = goal = _next = 0;
    _run = '';
    phase = TermPhase.idle;
    _asking = false;
    notifyListeners();
  }

  /// [speed]: lines per second, 0 = at once. [facts] is asked after the first answer, when the way is known.
  Future<void> load({
    required int lines,
    required int speed,
    required List<String> Function() facts,
    required String Function(Object) reason,
    required LogFetch fetch,
  }) async {
    reset();
    final mine = _visit, clock = Stopwatch()..start();
    _speed = speed;
    phase = TermPhase.loading;
    _put(TermKind.command, 'load last protocol');
    try {
      final head = await fetch(1, null);
      if (mine != _visit) return;
      final ms = clock.elapsedMilliseconds;
      for (final line in facts()) {
        _put(TermKind.ok, line);
      }
      _put(TermKind.ok, t('term_answer', ['$ms']));
      if (head.run.isEmpty) {
        final all = (await fetch(lines, null)).lines;
        if (mine != _visit) return;
        goal = all.length;
        _put(TermKind.ok, t('term_found', ['$goal', '$goal']));
        for (final line in all) {
          _put(TermKind.log, line);
        }
      } else {
        goal = min(lines, head.end - head.start);
        _put(TermKind.ok, t('term_found', ['${head.end - head.start}', '$goal']));
        _run = head.run;
        _next = head.end - goal;
        final step = max(25, (goal + 9) ~/ 10);
        while (_next < head.end) {
          final piece = await fetch(min(step, head.end - _next), _next);
          if (mine != _visit) return;
          if (piece.run != _run || piece.to <= _next) break; // started again meanwhile: follow() notices
          for (final line in piece.lines) {
            _put(TermKind.log, line);
          }
          _next = piece.to;
        }
      }
      await _printed?.future;
      if (mine != _visit) return;
      goal = printed;
      _put(TermKind.ok, t('term_done', ['$printed', (clock.elapsedMilliseconds / 1000).toStringAsFixed(1)]));
      phase = TermPhase.live;
    } on Object catch (e) {
      if (mine != _visit) return;
      _put(TermKind.failed, t('term_failed', [reason(e)]));
      phase = TermPhase.failed;
    }
    notifyListeners();
  }

  /// Adds what is new. false = the PC program was started again, load anew.
  Future<bool> follow({required int lines, required LogFetch fetch}) async {
    if (phase != TermPhase.live || _asking) return true;
    _asking = true;
    final mine = _visit;
    try {
      final got = await fetch(_run.isEmpty ? lines : 200, _run.isEmpty ? null : _next);
      if (mine != _visit) return true;
      if (got.run != _run) return false;
      final known = _run.isEmpty ? [..._lines, ..._waiting.where((r) => r.kind == TermKind.log).map((r) => r.text)] : const <String>[];
      for (final line in news(known, got.lines)) {
        _put(TermKind.log, line);
      }
      _next = got.to;
      return true;
    } on Exception {
      return true; // the footer shows that the PC is away
    } finally {
      if (mine == _visit) _asking = false;
    }
  }

  /// For a PC without numbers: what [now] has after the end of [known].
  static List<String> news(List<String> known, List<String> now) {
    var n = min(known.length, now.length);
    while (n > 0 && !listEquals(known.sublist(known.length - n), now.sublist(0, n))) {
      n--;
    }
    return now.sublist(n);
  }

  void _put(TermKind kind, String text) {
    _waiting.add((id: ++_count, kind: kind, text: text));
    if (_speed <= 0) return _show(_waiting.length);
    if (_pump != null) return;
    _printed = Completer<void>();
    _show(1);
    _pump = Timer.periodic(const Duration(microseconds: 1000000 ~/ _ticks), (_) {
      if (_waiting.isEmpty) return _stopPump();
      _show(max(1, _speed ~/ _ticks));
    });
  }

  void _stopPump() {
    _pump?.cancel();
    _pump = null;
    _printed?.complete();
    _printed = null;
  }

  void _show(int n) {
    final out = _waiting.take(n).toList();
    _waiting.removeRange(0, out.length);
    rows.addAll(out);
    printed += out.where((r) => r.kind == TermKind.log).length;
    if (rows.length > keep) rows.removeRange(0, rows.length - keep);
    notifyListeners();
  }

  @override
  void dispose() {
    _visit++;
    _stopPump();
    super.dispose();
  }
}
