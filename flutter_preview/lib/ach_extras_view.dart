import 'dart:async';
import 'dart:io';
import 'dart:math' as math;

import 'package:flutter/material.dart';

import 'core/achievement_view.dart';
import 'core/ach_extras.dart';
import 'core/ach_extras_texts.dart';
import 'core/l10n.dart';
import 'theme.dart';

/// Text of the achievement extras (same texts as the Python app); fills named placeholders.
String extrasT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kExtrasDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// Keeps the cache in memory and runs one scan at a time; dialog and statistics share it.
class ExtrasRunner extends ChangeNotifier {
  ExtrasRunner(this._path);

  final String Function() _path;
  ExtrasCache? _cache;
  bool running = false;
  bool _stop = false;
  int done = 0, total = 0;
  String note = '';

  ExtrasCache get cache => _cache ??= ExtrasCache(_path());

  /// v4.5.7: how many percent of all players have each achievement, asked at most every [days].
  /// Without an answer the old numbers are better than none.
  Future<Map<String, double>> ratesOf(int appid, num days,
      {Future<Map<String, double>> Function(int appid) fetch = AchievementView.fetchGlobalPercentages}) async {
    final now = DateTime.now().millisecondsSinceEpoch / 1000, book = cache;
    if (!book.ratesFresh(appid, days, now)) {
      final fresh = await fetch(appid);
      if (fresh.isNotEmpty) {
        book.putRates(appid, fresh, now);
        if (!running) book.save();
        return fresh;
      }
    }
    return book.rates[appid]?.$2 ?? const {};
  }

  @visibleForTesting
  void useCache(ExtrasCache value) => _cache = value;

  /// The cache was deleted, marked old, or moves to another folder.
  void forget() {
    _stop = true;
    _cache?.detach();
    _cache = null;
    notifyListeners();
  }

  /// Before the cache is exported or moves to another folder.
  void save() => _cache?.save();

  void stop() => _stop = true;

  Future<void> start(List<ExtrasGame> games, String sid, String apiKey, Directory? steamDir, Map<String, Object> o,
      {ExtrasGet? get}) async {
    if (running) return;
    running = true;
    _stop = false;
    done = total = 0;
    notifyListeners();
    var told = DateTime.now();
    void progress(int d, int t) {
      done = d;
      total = t;
      final now = DateTime.now();
      if (now.difference(told).inMilliseconds < 500) return; // the list is worked out again each time
      told = now;
      notifyListeners();
    }

    try {
      final r = get == null
          ? await AchExtras.scan(games, cache, sid, apiKey, steamDir, o, progress: progress, stopped: () => _stop)
          : await AchExtras.scan(games, cache, sid, apiKey, steamDir, o,
              progress: progress, stopped: () => _stop, get: get);
      note = resultText(r);
    } catch (e) {
      note = '$e';
    }
    running = false;
    notifyListeners();
  }

  static String resultText(ScanResult r) {
    if (r.error.isNotEmpty) {
      return extrasT(switch (r.error) {
        'private' => 'xt_err_private',
        'throttled' => 'xt_err_throttled',
        _ => 'xt_err_network',
      });
    }
    if (r.asked == 0 && r.failed == 0) return extrasT('xt_read_nothing');
    return extrasT('xt_read_done', {'asked': r.asked, 'failed': r.failed});
  }
}

/// What dialog and chart need from the window. Values are asked for each time: they can change.
class ExtrasHost {
  const ExtrasHost({
    required this.runner,
    required this.games,
    required this.steamId,
    required this.hasKey,
    required this.options,
    required this.setOption,
    required this.read,
    required this.openAchievements,
    required this.openUrl,
    this.excluded = _none,
    this.limited = _none,
    this.hours = _noHours,
  });

  static Iterable<int> _none() => const [];
  static Map<int, double> _noHours() => const {};

  final ExtrasRunner runner;
  final List<ExtrasGame> Function() games;
  final String Function() steamId;
  final bool Function() hasKey;
  final Map<String, Object> Function() options;
  final void Function(String key, Object value) setOption;
  final VoidCallback read;
  final void Function(FastCandidate c) openAchievements;
  final void Function(String url) openUrl;
  final Iterable<int> Function() excluded, limited;

  /// How long games take to 100 %, as far as v4.0.7 has looked it up.
  final Map<int, double> Function() hours;
}

String _fixed(double v, [int digits = 1]) {
  final s = v.toStringAsFixed(digits);
  return L10n.decimalComma ? s.replaceAll('.', ',') : s;
}

/// "Read data from Steam", the way back, and how far it is.
class ExtrasReadBar extends StatelessWidget {
  const ExtrasReadBar({super.key, required this.host, required this.palette});
  final ExtrasHost host;
  final AppPalette palette;

  @override
  Widget build(BuildContext context) {
    final r = host.runner;
    final note = r.running
        ? extrasT('xt_reading', {'done': r.done, 'total': r.total})
        : r.note.isNotEmpty
            ? r.note
            : host.hasKey()
                ? ''
                : extrasT('xt_no_key');
    return Row(children: [
      OutlinedButton.icon(
        key: const ValueKey('extras_read'),
        onPressed: r.running ? r.stop : host.read,
        icon: Icon(r.running ? Icons.stop_rounded : Icons.sync_rounded, size: 16),
        label: Text(extrasT(r.running ? 'xt_stop' : 'xt_read'), style: const TextStyle(fontSize: 12)),
      ),
      const SizedBox(width: 10),
      Expanded(child: Text(note, style: TextStyle(color: palette.muted, fontSize: 11.5))),
    ]);
  }
}

Widget _pick(AppPalette p, Map<String, Object> o, String key, String Function(Object) label, void Function(Object) set) =>
    DropdownButton<Object>(
      key: ValueKey(key),
      value: o[key],
      isDense: true,
      underline: const SizedBox.shrink(),
      dropdownColor: p.surface,
      style: TextStyle(color: p.text, fontSize: 12.5),
      items: [
        for (final c in kExtrasChoices[key]!) DropdownMenuItem(value: c, child: Text(label(c))),
      ],
      onChanged: (v) => set(v!),
    );

/// The unfinished games of the library, the ones with the shortest way left first.
class QuickestDialog extends StatefulWidget {
  const QuickestDialog({super.key, required this.host, required this.palette});
  final ExtrasHost host;
  final AppPalette palette;

  @override
  State<QuickestDialog> createState() => _QuickestDialogState();
}

class _QuickestDialogState extends State<QuickestDialog> {
  List<FastCandidate> _rows = [];
  int _missing = 0;
  Map<int, double> _hours = const {};

  @override
  void initState() {
    super.initState();
    _hours = widget.host.hours(); // read once: the list is sorted again after every game
    widget.host.runner.addListener(_refresh);
    _work();
  }

  @override
  void dispose() {
    widget.host.runner.removeListener(_refresh);
    super.dispose();
  }

  void _work() {
    final h = widget.host, cache = h.runner.cache, games = h.games();
    _rows = AchExtras.quickest(games, cache, h.steamId(), h.options(),
        excluded: h.excluded(), limited: h.limited(), hours: _hours);
    _missing = games.where((g) => g.total > g.unlocked && !cache.rates.containsKey(g.appid)).length;
  }

  void _refresh() {
    if (mounted) setState(_work);
  }

  void _set(String key, Object value) {
    widget.host.setOption(key, value);
    _refresh();
  }

  Color _levelColor(AppPalette p, String level) => switch (level) {
        'very_easy' || 'easy' => p.success,
        'medium' => p.warning,
        _ => p.danger,
      };

  Widget _cell(String text, int flex, Color color, {bool right = true, FontWeight? weight}) => Expanded(
        flex: flex,
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 4),
          child: Text(text,
              textAlign: right ? TextAlign.end : TextAlign.start,
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
              style: TextStyle(color: color, fontSize: 12.5, fontWeight: weight)),
        ),
      );

  @override
  Widget build(BuildContext context) {
    final p = widget.palette, h = widget.host, o = h.options();
    final hours = _rows.any((c) => c.hours != null);
    Widget icon(String key, IconData data, String tip, VoidCallback fn) => IconButton(
          key: ValueKey(key),
          tooltip: tip,
          visualDensity: VisualDensity.compact,
          icon: Icon(data, size: 17, color: p.accent),
          onPressed: fn,
        );
    return AlertDialog(
      backgroundColor: p.surface,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(p.cardRadius),
        side: BorderSide(color: p.cardBorder),
      ),
      title: Text(extrasT('xt_fast_title'), style: TextStyle(color: p.text)),
      content: SizedBox(
        width: 940,
        height: 560,
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(extrasT('xt_fast_hint'), style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
          const SizedBox(height: 8),
          Wrap(spacing: 10, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
            Text(extrasT('xt_sort'), style: TextStyle(color: p.text, fontSize: 12.5)),
            _pick(p, o, 'ach_fast_sort', (v) => extrasT('xt_sort_$v'), (v) => _set('ach_fast_sort', v)),
            FilterChip(
              key: const ValueKey('ach_fast_only_started'),
              label: Text(extrasT('xt_only_started'), style: TextStyle(color: p.text, fontSize: 12)),
              selected: o['ach_fast_only_started'] == true,
              backgroundColor: p.card,
              selectedColor: p.accent.withValues(alpha: 0.25),
              checkmarkColor: p.accent,
              onSelected: (v) => _set('ach_fast_only_started', v),
            ),
          ]),
          const SizedBox(height: 6),
          ExtrasReadBar(host: h, palette: p),
          const SizedBox(height: 8),
          Row(children: [
            _cell('#', 1, p.muted),
            _cell(tr('Titel'), 8, p.muted, right: false),
            _cell(extrasT('xt_col_open'), 2, p.muted),
            _cell(extrasT('xt_col_progress'), 3, p.muted),
            _cell(extrasT('xt_col_rarest'), 3, p.muted),
            _cell(extrasT('xt_col_effort'), 2, p.muted),
            _cell(extrasT('xt_col_level'), 3, p.muted, right: false),
            if (hours) _cell(extrasT('xt_col_hours'), 2, p.muted),
            const SizedBox(width: 88),
          ]),
          Divider(color: p.cardBorder, height: 8),
          Expanded(
            child: ListView.builder(
              itemCount: _rows.length,
              itemExtent: 34,
              itemBuilder: (_, i) {
                final c = _rows[i], about = c.exact ? '' : '≈ ';
                return Row(key: ValueKey('fast_${c.appid}'), children: [
                  _cell('${i + 1}', 1, p.muted),
                  _cell(c.name, 8, p.text, right: false, weight: FontWeight.w600),
                  _cell('$about${c.open}', 2, p.text),
                  _cell('${c.unlocked}/${c.total} (${c.progress.toStringAsFixed(0)} %)', 3, p.text),
                  _cell('$about${_fixed(c.rarest)} %', 3, p.text),
                  _cell(_fixed(c.effort), 2, p.text),
                  _cell(extrasT('xt_level_${c.level}'), 3, _levelColor(p, c.level), right: false),
                  if (hours) _cell(c.hours == null ? '–' : '${_fixed(c.hours!)} h', 2, p.text),
                  SizedBox(
                    width: 88,
                    child: Row(mainAxisAlignment: MainAxisAlignment.end, children: [
                      icon('fast_open_${c.appid}', Icons.emoji_events_outlined, extrasT('xt_open_ach'),
                          () => h.openAchievements(c)),
                      icon('fast_guide_${c.appid}', Icons.travel_explore_rounded, extrasT('xt_guide_btn'),
                          () => h.openUrl(AchExtras.guideUrl(c.appid, c.name, '', h.options()))),
                    ]),
                  ),
                ]);
              },
            ),
          ),
          const SizedBox(height: 6),
          Text(extrasT('xt_count', {'n': _rows.length, 'missing': _missing}),
              key: const ValueKey('fast_status'), style: TextStyle(color: p.muted, fontSize: 12)),
        ]),
      ),
      actions: [
        TextButton(
          onPressed: () => Navigator.of(context).pop(),
          child: Text(tr('Schließen'), style: TextStyle(color: p.muted)),
        ),
      ],
    );
  }
}

/// Achievements over time: choices, bars and the numbers below.
class UnlockHistoryCard extends StatefulWidget {
  const UnlockHistoryCard({super.key, required this.host, required this.palette});
  final ExtrasHost host;
  final AppPalette palette;

  @override
  State<UnlockHistoryCard> createState() => _UnlockHistoryCardState();
}

class _UnlockHistoryCardState extends State<UnlockHistoryCard> {
  int _hover = -1;

  @override
  void initState() {
    super.initState();
    widget.host.runner.addListener(_changed);
  }

  @override
  void dispose() {
    widget.host.runner.removeListener(_changed);
    super.dispose();
  }

  void _changed() {
    if (mounted) setState(() {});
  }

  static String _two(int n) => n.toString().padLeft(2, '0');

  static String dayText(DateTime d) => L10n.decimalComma ? '${_two(d.day)}.${_two(d.month)}.${d.year}' : '${d.year}-${_two(d.month)}-${_two(d.day)}';

  static String barText(DateTime d, String group) => switch (group) {
        'year' => '${d.year}',
        'month' => '${_two(d.month)}/${d.year}',
        'week' => '${dayText(d)} – ${dayText(d.add(const Duration(days: 6)))}',
        _ => dayText(d),
      };

  @override
  Widget build(BuildContext context) {
    final p = widget.palette, h = widget.host, o = h.options();
    final (days, undated) = AchExtras.countDays(h.runner.cache.timesOf(h.steamId()));
    final hist = AchExtras.history(days, undated, o, AchExtras.dayOf(DateTime.now()));
    final group = '${o['ach_chart_group']}';
    void set(String key, Object v) {
      h.setOption(key, v);
      setState(() => _hover = -1);
    }

    final best = hist.best;
    final numbers = [
      if (hist.everything > 0)
        extrasT('xt_chart_sum', {
          'n': hist.total,
          'day': best == null ? '–' : dayText(best.$1),
          'best': best?.$2 ?? 0,
          'streak': hist.streak,
          'longest': hist.longest,
        })
      else if (undated == 0)
        extrasT('xt_chart_empty'),
      if (undated > 0) extrasT('xt_chart_undated', {'n': undated}),
    ].join(' ');
    final hovered = _hover >= 0 && _hover < hist.bars.length ? hist.bars[_hover] : null;
    return Container(
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: p.card,
        borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
        border: Border.all(color: p.cardBorder),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Wrap(spacing: 10, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
          Text(extrasT('xt_chart_title'),
              style: TextStyle(color: p.text, fontSize: 13.5, fontWeight: FontWeight.w800)),
          const SizedBox(width: 12),
          Text(extrasT('xt_span'), style: TextStyle(color: p.muted, fontSize: 12)),
          _pick(p, o, 'ach_chart_span', (v) => extrasT('xt_span_$v'), (v) => set('ach_chart_span', v)),
          Text(extrasT('xt_group'), style: TextStyle(color: p.muted, fontSize: 12)),
          _pick(p, o, 'ach_chart_group', (v) => extrasT('xt_group_$v'), (v) => set('ach_chart_group', v)),
        ]),
        const SizedBox(height: 6),
        ExtrasReadBar(host: h, palette: p),
        if (hist.bars.isNotEmpty) ...[
          const SizedBox(height: 6),
          SizedBox(
            height: 18,
            child: Text(hovered == null ? '' : '${barText(hovered.$1, group)}: ${hovered.$2}',
                style: TextStyle(color: p.text, fontSize: 12, fontWeight: FontWeight.w600)),
          ),
          LayoutBuilder(builder: (_, box) {
            void at(Offset pos) {
              final i = DayBars.barAt(pos.dx, box.maxWidth, hist.bars.length);
              if (i != _hover) setState(() => _hover = i);
            }

            return MouseRegion(
              onHover: (e) => at(e.localPosition),
              onExit: (_) => setState(() => _hover = -1),
              child: GestureDetector(
                onTapDown: (e) => at(e.localPosition),
                child: CustomPaint(
                  key: const ValueKey('unlock_chart'),
                  size: Size(box.maxWidth, 200),
                  painter: DayBars(hist.bars, group, o['ach_chart_log'] == true, _hover, p),
                ),
              ),
            );
          }),
        ],
        const SizedBox(height: 6),
        Text(numbers, key: const ValueKey('unlock_numbers'), style: TextStyle(color: p.muted, fontSize: 12)),
      ]),
    );
  }
}

/// One bar per day, week, month or year.
class DayBars extends CustomPainter {
  const DayBars(this.bars, this.group, this.log, this.hover, this.palette);
  final List<(DateTime, int)> bars;
  final String group;
  final bool log;
  final int hover;
  final AppPalette palette;

  static const double left = 40, top = 8, bottom = 22;

  static double _slot(double width, int count) => math.max(1.0, width - left) / math.max(1, count);

  static int barAt(double x, double width, int count) {
    final i = ((x - left) / _slot(width, count)).floor();
    return x >= left && i < count ? i : -1;
  }

  @override
  void paint(Canvas canvas, Size size) {
    if (bars.isEmpty) return;
    final p = palette;
    TextPainter text(String s) => TextPainter(
          text: TextSpan(text: s, style: TextStyle(color: p.muted, fontSize: 11)),
          textDirection: TextDirection.ltr,
        )..layout();
    final peak = bars.map((b) => b.$2).reduce(math.max);
    final base = size.height - bottom, room = base - top, slot = _slot(size.width, bars.length);
    final line = Paint()..color = p.muted.withValues(alpha: 0.25);
    for (final value in {0, if (peak > 1) peak ~/ 2, peak}) {
      final y = base - room * AchExtras.barShare(value, peak, log);
      canvas.drawLine(Offset(left, y), Offset(size.width, y), line);
      final t = text('$value');
      t.paint(canvas, Offset(left - 6 - t.width, y - t.height / 2));
    }
    final width = math.max(1.0, math.min(24.0, slot > 4 ? slot - 2 : slot * 0.8));
    for (var i = 0; i < bars.length; i++) {
      final share = AchExtras.barShare(bars[i].$2, peak, log);
      if (share <= 0) continue;
      final h = math.max(2.0, room * share), x = left + i * slot + (slot - width) / 2;
      final r = Radius.circular(math.min(4, math.min(width / 2, h)));
      canvas.drawRRect(
        RRect.fromRectAndCorners(Rect.fromLTWH(x, base - h, width, h), topLeft: r, topRight: r),
        Paint()..color = i == hover ? Color.lerp(p.accent, p.text, 0.35)! : p.accent,
      );
    }
    String name(DateTime d) =>
        _UnlockHistoryCardState.barText(d, group == 'week' ? 'day' : group); // the first day is enough below a bar
    final widest = text(name(bars.last.$1)).width + 20;
    final step = math.max(1, (widest / slot).ceil());
    for (var i = 0; i < bars.length; i += step) {
      final t = text(name(bars[i].$1));
      final x = math.max(0.0, left + (i + 0.5) * slot - t.width / 2);
      if (i > 0 && x + t.width > size.width) break;
      t.paint(canvas, Offset(x, base + 5));
    }
  }

  @override
  bool shouldRepaint(DayBars old) => true;
}

/// Settings card 13: every option, the finer ones under "Advanced".
class AchExtrasCard extends StatefulWidget {
  const AchExtrasCard({super.key, required this.palette, required this.options, required this.onChanged});
  final AppPalette palette;
  final Map<String, Object> options;
  final ValueChanged<Map<String, Object>> onChanged;

  @override
  State<AchExtrasCard> createState() => _AchExtrasCardState();
}

class _AchExtrasCardState extends State<AchExtrasCard> {
  bool _advanced = false;

  void _set(String key, Object value) => widget.onChanged(AchExtras.normalize({...widget.options, key: value}));

  Widget _head(String key) => Padding(
        padding: const EdgeInsets.only(top: 8, bottom: 6),
        child: Text(extrasT(key), style: TextStyle(color: widget.palette.text, fontSize: 13, fontWeight: FontWeight.w700)),
      );

  Widget _choice(String key, String label, String prefix) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: DropdownButtonFormField<Object>(
          key: ValueKey('set_$key'),
          initialValue: widget.options[key],
          isExpanded: true,
          dropdownColor: widget.palette.surface,
          style: TextStyle(color: widget.palette.text, fontSize: 12.5),
          decoration: InputDecoration(isDense: true, labelText: extrasT(label)),
          items: [
            for (final c in kExtrasChoices[key]!)
              DropdownMenuItem(value: c, child: Text(extrasT('$prefix$c'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => _set(key, v!),
        ),
      );

  Widget _switch(String key, String label) => SwitchListTile(
        key: ValueKey('set_$key'),
        dense: true,
        contentPadding: EdgeInsets.zero,
        activeThumbColor: widget.palette.accent,
        title: Text(extrasT(label), style: TextStyle(color: widget.palette.text, fontSize: 12.5)),
        value: widget.options[key] == true,
        onChanged: (v) => _set(key, v),
      );

  Widget _text(String key, String label, {String? hint, bool Function(String)? ok}) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: TextFormField(
          key: ValueKey('set_$key'),
          initialValue: '${widget.options[key]}',
          style: TextStyle(color: widget.palette.text, fontSize: 12.5),
          autovalidateMode: AutovalidateMode.onUserInteraction,
          validator: (v) => ok == null || (v ?? '').trim().isEmpty || ok(v!) ? null : hint,
          decoration: InputDecoration(
              isDense: true, labelText: extrasT(label), helperText: hint, helperMaxLines: 3, errorMaxLines: 3),
          onChanged: (v) => _set(key, v),
        ),
      );

  Widget _number(String key, String label) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: Row(children: [
          SizedBox(
            width: 84,
            child: TextFormField(
              key: ValueKey('set_$key'),
              initialValue: '${widget.options[key]}',
              keyboardType: const TextInputType.numberWithOptions(decimal: true),
              style: TextStyle(color: widget.palette.text, fontSize: 12.5),
              decoration: const InputDecoration(isDense: true),
              onChanged: (v) {
                final n = double.tryParse(v.trim().replaceAll(',', '.'));
                if (n != null) _set(key, n);
              },
            ),
          ),
          const SizedBox(width: 10),
          Expanded(child: Text(extrasT(label), style: TextStyle(color: widget.palette.text, fontSize: 12))),
        ]),
      );

  @override
  Widget build(BuildContext context) {
    final p = widget.palette, o = widget.options;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      _choice('ach_fast_sort', 'xt_sort', 'xt_sort_'),
      _number('ach_fast_max_open', 'xt_max_open'),
      _number('ach_fast_min_rate', 'xt_min_rate'),
      _number('ach_fast_min_progress', 'xt_min_progress'),
      _switch('ach_fast_only_started', 'xt_only_started'),
      _switch('ach_fast_hide_excluded', 'xt_hide_excluded'),
      _switch('ach_fast_hide_limited', 'xt_hide_limited'),
      _switch('ach_fast_free_games', 'xt_free_games'),
      _head('xt_section_guide'),
      _choice('ach_guide_site', 'xt_guide_site', 'xt_site_'),
      if (o['ach_guide_site'] == 'custom')
        _text('ach_guide_custom', 'xt_guide_custom', hint: extrasT('xt_guide_custom_hint'), ok: AchExtras.customOk),
      _text('ach_guide_words', 'xt_guide_words'),
      _switch('ach_guide_quotes', 'xt_guide_quotes'),
      if (o['ach_guide_site'] == 'steam') _choice('ach_guide_order', 'xt_guide_order', 'xt_order_'),
      _head('xt_section_chart'),
      _choice('ach_chart_span', 'xt_span', 'xt_span_'),
      _choice('ach_chart_group', 'xt_group', 'xt_group_'),
      _choice('ach_chart_source', 'xt_source', 'xt_source_'),
      _switch('ach_chart_log', 'xt_log'),
      _switch('ach_chart_total', 'xt_total'),
      TextButton.icon(
        key: const ValueKey('ach_extras_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(tr('Erweitert'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        _switch('ach_fast_relative', 'xt_relative'),
        _number('ach_fast_overlap', 'xt_overlap'),
        _number('ach_fast_rarity', 'xt_rarity'),
        _number('ach_rates_days', 'xt_rates_days'),
        _number('ach_scan_parallel', 'xt_parallel'),
        _number('ach_scan_delay_ms', 'xt_delay'),
      ],
    ]);
  }
}
