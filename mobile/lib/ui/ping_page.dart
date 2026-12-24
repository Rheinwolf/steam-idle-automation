import 'package:flutter/scheduler.dart';
import 'package:material_ui/material_ui.dart';

import '../api/ping_history.dart';
import '../api/ping_log.dart';
import '../api/reach.dart';
import '../app_state.dart';
import '../l10n/l10n.dart';
import 'detail_page.dart' show Fact;
import 'theme.dart';
import 'widgets.dart';

String pingText(double? ms) => ms == null ? '–' : '${ms.round().clamp(1, 1 << 30)} ms';

/// Quick is green, slow is orange, very slow or no answer red.
Color pingColor(double? ms) => ms == null ? Sia.bad : switch (PingLog.remark(ms)) { <= 3 => Sia.ok, <= 5 => Sia.warn, _ => Sia.bad };

String reachText(Reach r) => switch (r) {
      Reach.home => t('via_home'),
      Reach.tailscale => 'Tailscale',
      Reach.cloudflare => 'Cloudflare',
      Reach.direct => t('via_direct'),
    };

String _remark(AppState s) {
  if (s.pinging != null) return t('ping_wait');
  if (s.pings.run == 0) return t('ping_hint');
  final ms = s.pings.result;
  return ms == null ? t('ping_none') : (s.prefs.pingJokes ? t('ping_j${PingLog.remark(ms)}') : '');
}

/// The milliseconds: counting while the call is on its way, then the result.
class _Number extends StatefulWidget {
  const _Number(this.s, this.size);
  final AppState s;
  final double size;
  @override
  State<_Number> createState() => _NumberState();
}

class _NumberState extends State<_Number> with SingleTickerProviderStateMixin {
  late final Ticker _ticker = createTicker((_) => setState(() {}));

  void _follow() {
    final wait = widget.s.pinging != null;
    if (wait && !_ticker.isActive) _ticker.start();
    if (!wait && _ticker.isActive) _ticker.stop();
  }

  @override
  void initState() {
    super.initState();
    _follow();
  }

  @override
  void didUpdateWidget(_Number old) {
    super.didUpdateWidget(old);
    _follow();
  }

  @override
  void dispose() {
    _ticker.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final s = widget.s, since = s.pinging, ms = s.pings.result;
    return Text(
      since != null ? pingText(since.elapsedMicroseconds / 1000) : pingText(ms),
      maxLines: 1,
      style: TextStyle(
          fontSize: widget.size,
          fontWeight: FontWeight.w800,
          fontFeatures: const [FontFeature.tabularFigures()],
          color: since != null || s.pings.run == 0 ? Sia.muted : pingColor(ms)),
    );
  }
}

class _PingButton extends StatelessWidget {
  const _PingButton(this.s);
  final AppState s;
  @override
  Widget build(BuildContext context) => FilledButton.icon(
        key: const ValueKey('ping'),
        onPressed: s.pinging == null ? s.measure : null,
        icon: const Icon(Icons.network_ping),
        label: Text(t('ping_go')),
      );
}

/// The card of the first page: press, wait, read the milliseconds. A tap beside the button opens the page.
class PingCard extends StatelessWidget {
  const PingCard(this.s, {super.key});
  final AppState s;
  @override
  Widget build(BuildContext context) {
    final way = s.pinging == null ? s.pings.shots.lastOrNull?.reach : null, text = _remark(s);
    return Section(
      title: t('ping_title'),
      tag: way == null ? '' : reachText(way),
      onTap: () => Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => PingPage(s: s))),
      children: [
        if (s.pings.run > 0 || s.pinging != null) _Number(s, 34),
        if (s.pinging == null && s.pings.down != null) Note('${t('ping_down')}: ${pingText(s.pings.down)}'),
        if (text.isNotEmpty) Note(text),
        _PingButton(s),
      ],
    );
  }
}

/// The page behind it: the last measurements, what the number means, and the options.
class PingPage extends StatelessWidget {
  const PingPage({super.key, required this.s});
  final AppState s;

  @override
  Widget build(BuildContext context) => ListenableBuilder(
        listenable: s,
        builder: (context, _) {
          final log = s.pings, last = s.pinging == null ? log.shots.lastOrNull : null, text = _remark(s);
          const gap = SizedBox(height: 12);
          return Scaffold(
            appBar: AppBar(title: Text(t('ping_title'))),
            body: ListView(padding: const EdgeInsets.all(14), children: [
              Card(
                margin: EdgeInsets.zero,
                child: Padding(
                  padding: const EdgeInsets.all(18),
                  child: Column(children: [
                    _Number(s, 56),
                    if (last?.reach case final way?) Note(t('via_now', [reachText(way)])),
                    if (last != null && log.down != null) ...[
                      const SizedBox(height: 6),
                      Fact(t('ping_up'), pingText(log.result), color: pingColor(log.result)),
                      Fact(t('ping_down'), pingText(log.down), color: pingColor(log.down)),
                    ],
                    if (text.isNotEmpty) Padding(padding: const EdgeInsets.only(top: 8), child: Text(text, textAlign: TextAlign.center)),
                    if (last != null && last.problem.isNotEmpty)
                      Note(t(const {'key', 'limit', 'gone'}.contains(last.problem) ? 'road_${last.problem}' : 'road_offline'), color: Sia.warn),
                    if (last != null && log.run > 1 && log.result != null) Note(t('ping_avg', [log.run])),
                    const SizedBox(height: 14),
                    _PingButton(s),
                  ]),
                ),
              ),
              if (s.ping?.canPings ?? false) ...[
                gap,
                _History(s),
              ] else if (log.shots.isNotEmpty) ...[
                gap,
                Section(title: t('ping_history'), tag: '', children: [
                  _Bars([for (final shot in log.shots) shot.ms]),
                  if (log.best != null) ...[
                    Fact(t('ping_best'), pingText(log.best)),
                    Fact(t('ping_mean'), pingText(log.mean)),
                    Fact(t('ping_slowest'), pingText(log.slowest)),
                  ],
                ]),
              ],
              gap,
              Section(title: t('ping_what'), tag: '', children: [
                Note(t('ping_what_text')),
                if (s.ping?.canPings ?? false) Note(t('ping_both_text')),
                if (last?.reach == Reach.cloudflare) Note(t('ping_far_text')),
              ]),
              gap,
              Section(title: t('ping_options'), tag: '', children: [
                Row(children: [
                  Expanded(child: Text(t('ping_count'))),
                  DropdownButton<int>(
                    key: const ValueKey('ping_count'),
                    value: s.prefs.pingCount,
                    items: [for (final n in const [1, 3, 5, 10]) DropdownMenuItem(value: n, child: Text('$n'))],
                    onChanged: (n) => s.setPrefs(s.prefs.copyWith(pingCount: n)),
                  ),
                ]),
                if (s.ping?.canPings ?? false)
                  SwitchListTile(
                    key: const ValueKey('ping_both'),
                    contentPadding: EdgeInsets.zero,
                    value: s.prefs.pingBoth,
                    title: Text(t('ping_both')),
                    onChanged: (on) => s.setPrefs(s.prefs.copyWith(pingBoth: on)),
                  ),
                SwitchListTile(
                  key: const ValueKey('ping_jokes'),
                  contentPadding: EdgeInsets.zero,
                  value: s.prefs.pingJokes,
                  title: Text(t('ping_jokes')),
                  onChanged: (on) => s.setPrefs(s.prefs.copyWith(pingJokes: on)),
                ),
              ]),
            ]),
          );
        },
      );
}

/// What the PC wrote down (v4.7.2), split by direction; loaded when the page opens and after every press.
class _History extends StatefulWidget {
  const _History(this.s);
  final AppState s;
  @override
  State<_History> createState() => _HistoryState();
}

class _HistoryState extends State<_History> {
  @override
  void initState() {
    super.initState();
    widget.s.loadPings();
  }

  Widget _choice(String key, String label, String value, Map<String, String> names, void Function(String) set) => Row(children: [
        Expanded(child: Text(label)),
        DropdownButton<String>(
          key: ValueKey(key),
          value: value,
          items: [for (final e in names.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
          onChanged: (v) => set(v!),
        ),
      ]);

  @override
  Widget build(BuildContext context) {
    final s = widget.s, p = s.prefs, h = s.pingHistory, words = MaterialLocalizations.of(context);
    final rows = [
      for (final e in h?.entries.reversed ?? const <PingEntry>[])
        if (p.pingDir == 'both' || e.down == (p.pingDir == 'down')) e
    ];
    List<Widget> side(bool down) {
      final stats = down ? h!.down : h!.up, all = h.of(down: down);
      if (stats.count == 0) return const [];
      return [
        const SizedBox(height: 8),
        Text(t(down ? 'ping_down' : 'ping_up'), style: const TextStyle(fontWeight: FontWeight.w700)),
        _Bars([for (final e in all.skip(all.length > 30 ? all.length - 30 : 0)) e.ms]),
        Fact(t('ping_best'), pingText(stats.best)),
        Fact(t('ping_mean'), pingText(stats.mean)),
        Fact(t('ping_slowest'), pingText(stats.slowest)),
      ];
    }

    return Section(title: t('ping_history'), tag: '', children: [
      _choice('ping_period', t('ping_period'), p.pingPeriod,
          {'day': t('ping_day'), 'week': t('ping_week'), 'all': t('ping_everything')}, (v) async {
        await s.setPrefs(s.prefs.copyWith(pingPeriod: v));
        await s.loadPings();
      }),
      _choice('ping_dir', t('ping_dir'), p.pingDir,
          {'both': t('ping_dir_both'), 'up': t('ping_up'), 'down': t('ping_down')}, (v) => s.setPrefs(s.prefs.copyWith(pingDir: v))),
      if (h != null) ...[
        if (!h.keep) Note(t('ping_off'), color: Sia.warn),
        if (rows.isEmpty) Note(t('ping_empty')),
        if (p.pingDir != 'down') ...side(false),
        if (p.pingDir != 'up') ...side(true),
        if (rows.isNotEmpty)
          ExpansionTile(
            key: const ValueKey('ping_list'),
            tilePadding: EdgeInsets.zero,
            shape: const Border(),
            title: Text(t('ping_list')),
            subtitle: Text(t('ping_kept', [h.total])),
            children: [
              for (final e in rows.take(50))
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 4),
                  child: Fact(
                      [
                        '${words.formatShortMonthDay(e.at)}, ${words.formatTimeOfDay(TimeOfDay.fromDateTime(e.at))}',
                        t(e.down ? 'ping_down' : 'ping_up'),
                        if (e.reach case final way?) reachText(way),
                        if (e.name.isNotEmpty) e.name,
                      ].join(' · '),
                      pingText(e.ms),
                      color: pingColor(e.ms)),
                ),
            ],
          ),
      ],
    ]);
  }
}

class _Bars extends StatelessWidget {
  const _Bars(this.times);

  /// `null` = no answer.
  final List<double?> times;
  @override
  Widget build(BuildContext context) {
    final top = times.whereType<double>().fold(1.0, (double a, b) => a > b ? a : b);
    return ExcludeSemantics(
      child: SizedBox(
        height: 64,
        child: Row(crossAxisAlignment: CrossAxisAlignment.end, children: [
          for (final ms in times)
            Flexible(
              child: Container(
                constraints: const BoxConstraints(maxWidth: 12),
                margin: const EdgeInsets.only(right: 3),
                height: ms == null ? 64 : (64 * ms / top).clamp(4, 64).toDouble(),
                decoration:
                    BoxDecoration(color: pingColor(ms).withValues(alpha: ms == null ? 0.35 : 1), borderRadius: BorderRadius.circular(6)),
              ),
            ),
        ]),
      ),
    );
  }
}
