import 'dart:async';

import 'package:flutter/material.dart';

import 'core/l10n.dart';
import 'core/rank_hunter.dart';
import 'core/rank_hunter_texts.dart';
import 'core/run_control.dart';
import 'core/stats_dashboard.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

/// Text of the rank hunter (same texts as the Python app); fills named placeholders.
String rankT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kRankDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// What the card needs from the app.
class RankHost {
  const RankHost({
    required this.report,
    required this.running,
    required this.options,
    required this.hasKey,
    required this.keeper,
    required this.ask,
    required this.openSettings,
    required this.openUrl,
  });

  final Future<RankReport?> Function() report;
  final int Function() running; // games that add to the total right now
  final Map<String, Object> Function() options;
  final bool Function() hasKey;
  final RankKeeper keeper;
  final Future<void> Function() ask;
  final VoidCallback openSettings;
  final void Function(String url) openUrl;
}

String _hours(double v, [int? digits]) {
  if (digits == null) return StatsDashboard.hoursText(v, L10n.decimalComma);
  final whole = StatsDashboard.count(v.truncate(), L10n.decimalComma);
  final rest = ((v - v.truncate()) * 100).truncate().toString().padLeft(2, '0');
  return '$whole${L10n.decimalComma ? ',' : '.'}$rest h';
}

String _goal(RankGoal g) {
  final name = g.place > 0 ? '#${g.place} ${g.name}' : g.name;
  return name.isEmpty ? _hours(g.hours) : '$name (${_hours(g.hours)})';
}

String _date(DateTime d) {
  String two(int n) => n.toString().padLeft(2, '0');
  return L10n.decimalComma ? '${two(d.day)}.${two(d.month)}.${d.year}' : '${d.year}-${two(d.month)}-${two(d.day)}';
}

/// v4.3.8, top of the statistics page: countdown to the next goal, places and goals.
/// Reads once a minute, counts every second.
class RankHunterCard extends StatefulWidget {
  const RankHunterCard({super.key, required this.host, required this.palette});
  final RankHost host;
  final AppPalette palette;

  @override
  State<RankHunterCard> createState() => _RankHunterCardState();
}

class _RankHunterCardState extends State<RankHunterCard> {
  static const _refresh = Duration(minutes: 1);
  static const _far = 365 * 500; // no calendar date beyond this, it would only be a joke
  final Stopwatch _since = Stopwatch();
  Timer? _timer;
  RankReport? _report;
  int _running = 0;
  bool _loading = false;

  @override
  void initState() {
    super.initState();
    unawaited(_read());
    _timer = Timer.periodic(const Duration(seconds: 1), (_) {
      if (_since.elapsed >= _refresh) unawaited(_read());
      if (_report != null) setState(() {});
    });
  }

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  Future<void> _read() async {
    if (_loading) return;
    _loading = true;
    try {
      final running = widget.host.running();
      final report = await widget.host.report();
      if (!mounted) return;
      setState(() {
        _report = report;
        _running = running;
        _since
          ..reset()
          ..start();
      });
    } finally {
      _loading = false;
    }
  }

  Future<void> _ask() async {
    final done = widget.host.ask();
    setState(() {});
    await done;
    if (mounted) await _read();
  }

  Widget _clock(AppPalette p, double? seconds, int shown) {
    const keys = ['rk_days', 'rk_hours', 'rk_minutes', 'rk_seconds'];
    final parts = seconds == null ? null : rankClock(seconds);
    return Row(mainAxisAlignment: MainAxisAlignment.center, children: [
      for (var i = 0; i < shown; i++)
        Flexible(
          child: Container(
            key: ValueKey(keys[i]),
            width: 130,
            margin: const EdgeInsets.symmetric(horizontal: 4),
            padding: const EdgeInsets.symmetric(vertical: 8, horizontal: 4),
            decoration: BoxDecoration(color: p.accent.withValues(alpha: 0.16), borderRadius: BorderRadius.circular(10)),
            child: Column(children: [
              FittedBox(
                child: Text(parts == null ? '–' : (i == 0 ? '${parts[0]}' : parts[i].toString().padLeft(2, '0')),
                    style: TextStyle(
                        color: p.text,
                        fontSize: 34,
                        fontWeight: FontWeight.w700,
                        fontFeatures: const [FontFeature.tabularFigures()])),
              ),
              Text(rankT(keys[i]),
                  maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(color: p.muted, fontSize: 11.5)),
            ]),
          ),
        ),
    ]);
  }

  Widget _tile(AppPalette p, String key, String heading, String value, [String sub = '']) => Container(
        key: ValueKey(key),
        constraints: const BoxConstraints(minWidth: 150, maxWidth: 280),
        padding: const EdgeInsets.fromLTRB(12, 8, 12, 8),
        decoration: BoxDecoration(
          color: p.surface,
          borderRadius: BorderRadius.circular(8),
          border: Border.all(color: p.accent.withValues(alpha: 0.45)),
        ),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(heading, style: TextStyle(color: p.muted, fontSize: 11)),
          Text(value, style: TextStyle(color: p.text, fontSize: 17, fontWeight: FontWeight.w800)),
          if (sub.isNotEmpty) Text(sub, style: TextStyle(color: p.muted, fontSize: 11)),
        ]),
      );

  @override
  Widget build(BuildContext context) {
    final p = widget.palette, h = widget.host, r = _report;
    if (r == null) return const SizedBox.shrink();
    final o = h.options();
    final small = TextStyle(color: p.muted, fontSize: 12, height: 1.4);
    final total = r.total + _running * _since.elapsedMilliseconds / 3600000;
    final next = r.next;
    final span = next == null ? 0.0 : next.goal.hours - r.reached;
    final share = span > 0 ? ((total - r.reached) / span).clamp(0.0, 1.0) : 1.0;
    final percent = ((share * 1000).truncate() / 10).toStringAsFixed(1);
    final beyond = r.steps.where((s) => s.beyond).firstOrNull;
    final title = rankTitleOf(r.total);
    final ladder = r.ladder, on = o['rank_ladder'] == true;
    final source = rankT('rk_src_${r.pace.source}', {
      'span': RunControl.formatDuration(r.pace.spanHours * 3600),
      'n': (r.pace.perDay / 24).round(),
    });
    final ladderNote = !on
        ? rankT('rk_ladder_off')
        : !h.hasKey()
            ? rankT('rk_ladder_no_key')
            : h.keeper.error.isNotEmpty
                ? rankT('rk_err_${h.keeper.error}')
                : ladder != null
                    ? rankT('rk_ladder_state', {
                        'when': _date(DateTime.fromMillisecondsSinceEpoch((ladder.at * 1000).toInt())),
                        'hours': _hours(ladder.hours),
                      })
                    : '';
    String place(int n) => '#${StatsDashboard.count(n, L10n.decimalComma)}';
    Widget cell(String text, {bool head = false, bool end = true}) => Padding(
          padding: EdgeInsetsDirectional.fromSTEB(end ? 14 : 0, 3, 0, 3),
          child: Text(text,
              textAlign: end ? TextAlign.end : TextAlign.start,
              style: TextStyle(color: head ? p.muted : p.text, fontSize: 12)),
        );
    return Container(
      key: const ValueKey('rank_hunter'),
      width: double.infinity,
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 14),
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: p.cardBorder),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Expanded(
            child: Text('🏆 ${rankT('rk_title')}',
                style: TextStyle(color: p.text, fontSize: 14, fontWeight: FontWeight.w800)),
          ),
          if (on && h.hasKey())
            OutlinedButton.icon(
              key: const ValueKey('rank_ask'),
              onPressed: !h.keeper.canAsk ? null : () => unawaited(_ask()),
              icon: const Icon(Icons.sync_rounded, size: 15),
              label: Text(rankT('rk_ladder_btn'), style: const TextStyle(fontSize: 12)),
            ),
          IconButton(
            key: const ValueKey('rank_settings'),
            onPressed: h.openSettings,
            icon: Icon(Icons.settings_rounded, size: 18, color: p.muted),
          ),
        ]),
        Text(rankT('rk_total'), style: small),
        Text(_hours(total, _running > 0 ? 2 : null),
            key: const ValueKey('rank_total'),
            style: TextStyle(
                color: p.text,
                fontSize: 26,
                fontWeight: FontWeight.w800,
                fontFeatures: const [FontFeature.tabularFigures()])),
        const SizedBox(height: 6),
        Center(
          child: Text(next == null ? rankT('rk_all_reached') : rankT('rk_until', {'goal': _goal(next.goal)}),
              key: const ValueKey('rank_until'),
              textAlign: TextAlign.center,
              style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w700)),
        ),
        if (next != null) ...[
          const SizedBox(height: 6),
          _clock(p, r.secondsTo(next.goal, total),
              switch (o['rank_clock']) { 'days' => 1, 'minutes' => 3, _ => 4 }),
          const SizedBox(height: 10),
          ClipRRect(
            borderRadius: BorderRadius.circular(7),
            child: LinearProgressIndicator(
                value: share, minHeight: 12, color: p.accent, backgroundColor: p.muted.withValues(alpha: 0.22)),
          ),
          const SizedBox(height: 4),
          Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
            Text(_hours(r.reached), style: small),
            Text('${L10n.decimalComma ? percent.replaceAll('.', ',') : percent} %', style: small),
            Text(_hours(next.goal.hours), style: small),
          ]),
        ],
        const SizedBox(height: 6),
        Text(
            '${_running > 0 ? rankT('rk_now', {'n': _running}) : rankT('rk_still')} '
            '${rankT('rk_pace', {'hours': _hours(r.pace.perDay), 'source': source})}',
            key: const ValueKey('rank_pace_line'),
            style: small),
        if (beyond != null && r.limit != null)
          Text(
              [
                rankT('rk_limit', {'hours': _hours(r.limit!)}),
                if (r.target > 0) rankT('rk_limit_target', {'goal': _goal(beyond.goal), 'target': _hours(r.target)}),
              ].join(' '),
              key: const ValueKey('rank_limit'),
              style: TextStyle(color: p.warning, fontSize: 12, height: 1.4)),
        const SizedBox(height: 10),
        Wrap(spacing: 10, runSpacing: 10, children: [
          if (o['rank_titles'] == true)
            _tile(
                p,
                'rank_title',
                rankT('rk_rank'),
                rankT('rk_title_$title'),
                title + 1 < kRankTitles.length
                    ? rankT('rk_next_rank', {'hours': _hours(kRankTitles[title + 1].toDouble())})
                    : rankT('rk_top_rank')),
          if (ladder != null && ladder.country > 0)
            _tile(p, 'rank_country', '${rankT('rk_country')} (${ladder.code})', place(ladder.country)),
          if (ladder != null && ladder.region > 0) _tile(p, 'rank_region', rankT('rk_region'), place(ladder.region)),
          if (ladder != null && ladder.world > 0) _tile(p, 'rank_world', rankT('rk_world'), place(ladder.world)),
        ]),
        if (ladderNote.isNotEmpty) ...[
          const SizedBox(height: 8),
          Text(ladderNote, key: const ValueKey('rank_ladder_note'), style: small),
        ],
        InkWell(
          key: const ValueKey('rank_ladder_link'),
          onTap: () => h.openUrl(kLadderSite),
          child: Text('steamladder.com',
              style: small.copyWith(color: p.accent, decoration: TextDecoration.underline, decorationColor: p.accent)),
        ),
        if (r.steps.isNotEmpty) ...[
          const SizedBox(height: 8),
          Table(
            defaultColumnWidth: const IntrinsicColumnWidth(),
            columnWidths: const {0: FlexColumnWidth()},
            children: [
              TableRow(children: [
                cell(rankT('rk_col_goal'), head: true, end: false),
                for (final k in const ['missing', 'time', 'date']) cell(rankT('rk_col_$k'), head: true),
              ]),
              for (final s in r.steps)
                TableRow(children: [
                  cell('${s.beyond ? '⚠ ' : ''}${_goal(s.goal)}', end: false),
                  cell(_hours(s.missing)),
                  cell(s.days == null ? rankT('rk_never') : RunControl.formatDuration(s.days! * 86400)),
                  cell(s.days == null || s.days! > _far
                      ? '–'
                      : _date(DateTime.now().add(Duration(days: s.days!.round())))),
                ]),
            ],
          ),
        ],
      ]),
    );
  }
}

/// Settings card 18.
class RankSettingsCard extends StatefulWidget {
  const RankSettingsCard({
    super.key,
    required this.palette,
    required this.options,
    required this.ladderKey,
    required this.onChanged,
    required this.openUrl,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final TextEditingController ladderKey;
  final ValueChanged<Map<String, Object>> onChanged;
  final void Function(String url) openUrl;

  @override
  State<RankSettingsCard> createState() => _RankSettingsCardState();
}

class _RankSettingsCardState extends State<RankSettingsCard> {
  bool _advanced = false, _badGoals = false;

  void _set(String key, Object value) => widget.onChanged(normalizeRank({...widget.options, key: value}));

  Widget _switch(String key) {
    final p = widget.palette;
    return SwitchListTile(
      key: ValueKey(key),
      contentPadding: EdgeInsets.zero,
      dense: true,
      activeThumbColor: p.accent,
      value: widget.options[key] == true,
      onChanged: (v) => _set(key, v),
      title: Text(rankT(key), style: TextStyle(color: p.text, fontSize: 12.5)),
    );
  }

  Widget _choice(String key) {
    final p = widget.palette;
    return Padding(
      padding: const EdgeInsets.only(bottom: 8, top: 4),
      child: DropdownButtonFormField<String>(
        key: ValueKey('$key ${widget.options[key]}'),
        initialValue: '${widget.options[key]}',
        isExpanded: true,
        dropdownColor: p.surface,
        style: TextStyle(color: p.text, fontSize: 12.5),
        decoration: InputDecoration(isDense: true, labelText: rankT(key)),
        items: [
          for (final c in kRankChoices[key]!)
            DropdownMenuItem(value: c, child: Text(rankT('${key}_$c'), overflow: TextOverflow.ellipsis)),
        ],
        onChanged: (v) => _set(key, v ?? kRankDefaults[key]!),
      ),
    );
  }

  Widget _number(String key, [String hint = '']) {
    final p = widget.palette;
    final (low, high) = kRankLimits[key]!;
    return Padding(
      padding: const EdgeInsets.only(bottom: 8),
      child: Row(children: [
        SizedBox(
          width: 84,
          child: TextFormField(
            key: ValueKey(key),
            initialValue: '${widget.options[key]}',
            keyboardType: TextInputType.number,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: const InputDecoration(isDense: true),
            onChanged: (v) {
              final n = int.tryParse(v.trim());
              if (n != null && n >= low && n <= high) _set(key, n);
            },
          ),
        ),
        const SizedBox(width: 10),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(paceT('pace_rec', {'label': rankT(key), 'value': kRankDefaults[key]}),
                style: TextStyle(color: p.text, fontSize: 12)),
            if (hint.isNotEmpty) Text(rankT(hint), style: TextStyle(color: p.muted, fontSize: 11)),
          ]),
        ),
      ]),
    );
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.palette, o = widget.options;
    final small = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    final ladder = o['rank_ladder'] == true;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      _switch('rank_card'),
      _switch('rank_titles'),
      _choice('rank_goal_mode'),
      if (o['rank_goal_mode'] == 'step') ...[_number('rank_step_hours'), _number('rank_step_rows')],
      TextFormField(
        key: const ValueKey('rank_goals'),
        initialValue: '${o['rank_goals']}',
        style: TextStyle(color: p.text, fontSize: 12.5),
        decoration: InputDecoration(isDense: true, labelText: rankT('rank_goals')),
        onChanged: (v) {
          setState(() => _badGoals = !rankGoalsOk(v));
          if (!_badGoals) _set('rank_goals', v);
        },
      ),
      const SizedBox(height: 4),
      Text(rankT('rk_goals_hint'), style: _badGoals ? small.copyWith(color: p.warning) : small),
      const SizedBox(height: 6),
      _choice('rank_clock'),
      _choice('rank_pace'),
      _switch('rank_ladder'),
      Text(rankT('rk_ladder_hint'), style: small),
      if (ladder) ...[
        const SizedBox(height: 6),
        Row(children: [
          Expanded(
            child: TextField(
              key: const ValueKey('ladder_key'),
              controller: widget.ladderKey,
              obscureText: true,
              onChanged: (_) => widget.onChanged(o),
              style: TextStyle(color: p.text, fontSize: 12.5),
              decoration: InputDecoration(labelText: rankT('ladder_key'), isDense: true),
            ),
          ),
          const SizedBox(width: 8),
          Flexible(
            child: OutlinedButton(
              key: const ValueKey('ladder_get_key'),
              onPressed: () => widget.openUrl(kLadderKeyPage),
              child: Text(rankT('rk_key_btn'), style: const TextStyle(fontSize: 12)),
            ),
          ),
        ]),
        const SizedBox(height: 4),
        Text(rankT('rk_key_hint'), style: small),
        _choice('rank_ladder_area'),
      ],
      TextButton.icon(
        key: const ValueKey('rank_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        _number('rank_window_days'),
        _number('rank_min_hours'),
        _number('rank_history_days', 'rk_history_hint'),
        _switch('rank_count_free'),
        _switch('rank_count_family'),
        if (ladder) ...[_number('rank_ladder_hours', 'rk_hours_hint'), _number('rank_ladder_rows')],
      ],
    ]);
  }
}
