import 'dart:async';

import 'package:flutter/material.dart';

import 'core/card_farming.dart';
import 'core/debug_log.dart';
import 'core/free_watch.dart';
import 'core/game_cheats.dart' show formatNumber;
import 'core/l10n.dart';
import 'core/morning_report.dart';
import 'core/morning_texts.dart';
import 'core/problems.dart';
import 'theme.dart';

/// Text of the good-morning report (same texts as the Python app); fills named placeholders.
String mrT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kMorningDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// v4.3.9: knows when it is time, compares and passes the report on. Twin of `morning_desk.py`.
class MorningDesk extends ChangeNotifier {
  MorningDesk({
    required this.diary,
    required this.account,
    required this.measure,
    required this.log,
    required this.desktop,
    required this.phone,
    required this.busy,
    required this.blocked,
  });

  static const Duration followEvery = Duration(minutes: 10); // how often to learn new games
  static const Duration waitMost = Duration(minutes: 15); // a library that is loading may delay the report

  final MrDiary diary;
  final String Function() account;
  final MrNow Function() measure; // without the claimed packages
  final void Function(String text) log;
  final void Function(String title, String text) desktop;

  /// `push` is for foreign servers: without game names, unless "morning_push_names" allows them.
  final void Function(String title, String text, String push) phone;
  final bool Function() busy;
  final bool Function() blocked;

  MrOptions options = MrOptions.defaults;
  List<String> overview = const [];
  bool _closed = false;
  bool _working = false;
  DateTime? _followAt;
  DateTime? _waitingSince;

  /// Whose page of the diary: the same rule as in Python.
  static String accountOf(String loginSecure, String steamId) => steamId.trim().isNotEmpty
      ? steamId.trim()
      : '${CardFarming.steamIdFromLoginSecure(loginSecure) ?? 'local'}';

  static String format(num v) {
    final whole = v == v.roundToDouble();
    final text = formatNumber(whole ? v.toInt() : v, L10n.language);
    return whole ? text : text.substring(0, text.length - 1); // one digit: the second one is always 0
  }

  List<String> lines(MrReport r, {bool names = true}) => mrLines(mrT, r, options, format, names: names);
  String title(MrReport r) => mrT('mr_msg_title', {'since': _when(r.since)});
  static String _when(double stamp) => mrStamp(DateTime.fromMillisecondsSinceEpoch((stamp * 1000).round()));

  void setOptions(MrOptions value) {
    options = value;
    unawaited(refresh());
  }

  /// For the settings: when the next one comes and what the last one said.
  Future<void> refresh() async {
    final page = await diary.page(account());
    if (_closed) return;
    final at = options.next(diary.clock(), '${page['sent'] ?? ''}'), last = MrReport.from(page['report']);
    overview = [
      at == null ? mrT('mr_next_never') : mrT('mr_next', {'when': mrStamp(at)}),
      if (last != null) ...[
        mrT('mr_last', {'when': _when(last.until)}),
        ...lines(last),
      ],
    ];
    notifyListeners();
  }

  Future<Set<String>> _claimed() async {
    final c = await FreeWatch.loadClaimed(diary.dataDir());
    return {for (final a in c.apps) 'a$a', for (final s in c.subs) 's$s'};
  }

  /// Called regularly by the window.
  Future<void> tick() async {
    if (_working || _closed || blocked()) return;
    if (!options.on('morning_enabled')) {
      Problems.take();
      _waitingSince = null;
      return;
    }
    _working = true;
    try {
      await _work();
    } catch (e) {
      DebugLogger.instance.warn('morning', '${e.runtimeType}'); // a report must never disturb the running games
    } finally {
      _working = false;
    }
  }

  Future<void> _work() async {
    final me = account(), now = diary.clock();
    if (!options.isDue(now) || !options.isDue(now, '${(await diary.page(me))['sent'] ?? ''}')) {
      _waitingSince = null;
      final found = Problems.take();
      final next = _followAt;
      if (found.isNotEmpty || next == null || !now.isBefore(next)) await _follow(me, found);
      return;
    }
    final since = _waitingSince ??= now;
    final state = measure();
    if ((state.games == null || busy()) && now.difference(since) < waitMost) return;
    _waitingSince = null;
    final started = (await diary.page(me)).containsKey('since');
    await _follow(me, Problems.take(), state);
    if (started) {
      await _send(me, state);
    } else {
      await diary.skipToday(me); // nothing to compare with: the first report comes tomorrow
    }
    await refresh();
  }

  Future<void> _follow(String me, List<(String, String)> found, [MrNow? known]) async {
    _followAt = diary.clock().add(followEvery);
    var state = known ?? measure();
    if (!(await diary.page(me)).containsKey('claimed')) state = state.withClaimed(await _claimed());
    await diary.follow(me, state, found);
  }

  Future<void> _send(String me, MrNow known) async {
    final state = known.withClaimed(await _claimed());
    final report = await diary.compare(me, state);
    if (report == null) return;
    await diary.close(me, state, report); // first: a crash later must not send it twice
    if (_closed || options.on('morning_skip_empty') && report.empty) return;
    final head = title(report), text = lines(report).join('\n');
    log('$head\n$text');
    if (options.on('morning_desktop')) desktop(head, text);
    if (options.on('morning_phone')) {
      phone(head, text, lines(report, names: options.on('morning_push_names')).join('\n'));
    }
  }

  /// The report as it would look right now; the next real one is not touched by it.
  Future<String> preview() async {
    final me = account();
    await _follow(me, Problems.take());
    final report = await diary.compare(me, measure().withClaimed(await _claimed()));
    return report == null ? mrT('mr_next_never') : [title(report), ...lines(report)].join('\n');
  }

  @override
  void dispose() {
    _closed = true;
    super.dispose();
  }
}

/// v4.3.9, settings card 19: when the report comes, what is in it and a look at it.
class MorningCard extends StatefulWidget {
  const MorningCard({super.key, required this.palette, required this.desk, required this.onOptions});

  final AppPalette palette;
  final MorningDesk desk;
  final ValueChanged<Map<String, dynamic>> onOptions;

  @override
  State<MorningCard> createState() => _MorningCardState();
}

class _MorningCardState extends State<MorningCard> {
  bool _advanced = false;
  String _sample = '';
  late final Map<String, TextEditingController> _numbers = {
    for (final k in kMrLimits.keys) k: TextEditingController(text: '${widget.desk.options.number(k)}'),
  };

  @override
  void initState() {
    super.initState();
    unawaited(widget.desk.refresh());
  }

  @override
  void dispose() {
    for (final c in _numbers.values) {
      c.dispose();
    }
    super.dispose();
  }

  void _saveNumbers() {
    FocusManager.instance.primaryFocus?.unfocus();
    final next = widget.desk.options.patched({for (final e in _numbers.entries) e.key: e.value.text});
    widget.onOptions({for (final k in kMrLimits.keys) k: next.number(k)});
    _numbers.forEach((k, c) => c.text = '${next.number(k)}');
  }

  Future<void> _preview() async {
    final text = await widget.desk.preview();
    if (mounted) setState(() => _sample = text);
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(listenable: widget.desk, builder: (_, _) => _content());

  Widget _content() {
    final p = widget.palette, o = widget.desk.options;
    final text = TextStyle(color: p.text, fontSize: 12.5), small = TextStyle(color: p.muted, fontSize: 11.5);
    final lines = text.copyWith(height: 1.4);

    Widget check(String key, String label, bool value, void Function(bool) onChanged) => Row(children: [
          Checkbox(key: ValueKey(key), value: value, onChanged: (v) => onChanged(v ?? false)),
          Flexible(child: Text(label, style: text)),
        ]);
    Widget option(String key) =>
        check(key, mrT(key.replaceFirst('morning_', 'mr_')), o.on(key), (v) => widget.onOptions({key: v}));
    Widget number(String key) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 3),
          child: Row(children: [
            SizedBox(
              width: 76,
              child: TextField(
                key: ValueKey(key),
                controller: _numbers[key],
                keyboardType: TextInputType.number,
                style: text,
                decoration: const InputDecoration(isDense: true),
                onSubmitted: (_) => _saveNumbers(),
                onTapOutside: (_) => _saveNumbers(),
              ),
            ),
            const SizedBox(width: 10),
            Flexible(child: Text(mrT(key.replaceFirst('morning_', 'mr_')), style: text)),
          ]),
        );
    List<T> toggled<T>(List<T> all, List<T> chosen, T item, bool on) => [
          for (final x in all)
            if (x == item ? on : chosen.contains(x)) x,
        ];
    final days = tr('Mo,Di,Mi,Do,Fr,Sa,So').split(',');

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(mrT('mr_hint'), style: small),
      const SizedBox(height: 6),
      option('morning_enabled'),
      number('morning_hour'),
      number('morning_minute'),
      const SizedBox(height: 8),
      Text(widget.desk.overview.join('\n'), key: const ValueKey('morning_state'), style: lines),
      const SizedBox(height: 8),
      FilledButton(
        key: const ValueKey('morning_preview'),
        onPressed: _preview,
        child: Text(mrT('mr_preview'), style: const TextStyle(fontSize: 12)),
      ),
      if (_sample.isNotEmpty)
        Padding(
          padding: const EdgeInsets.only(top: 8),
          child: Text(_sample, key: const ValueKey('morning_sample'), style: lines),
        ),
      TextButton.icon(
        key: const ValueKey('morning_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(tr('Erweitert'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        Text(mrT('mr_parts'), style: text),
        for (final part in kMrParts)
          check('morning_part_$part', mrT('mr_part_$part'), o.parts.contains(part),
              (v) => widget.onOptions({'morning_parts': toggled(kMrParts, o.parts, part, v)})),
        number('morning_top'),
        const SizedBox(height: 6),
        Text(mrT('mr_days'), style: text),
        Wrap(spacing: 6, runSpacing: 6, children: [
          for (final d in kMrDays)
            FilterChip(
              key: ValueKey('morning_day_$d'),
              label: Text(days[d].trim(), style: text),
              selected: o.days.contains(d),
              onSelected: (v) => widget.onOptions({'morning_days': toggled(kMrDays, o.days, d, v)}),
            ),
        ]),
        const SizedBox(height: 6),
        number('morning_late_hours'),
        option('morning_skip_empty'),
        option('morning_phone'),
        option('morning_push_names'),
        option('morning_desktop'),
      ],
    ]);
  }
}
