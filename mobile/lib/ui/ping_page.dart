import 'package:flutter/scheduler.dart';
import 'package:material_ui/material_ui.dart';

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
                    if (text.isNotEmpty) Padding(padding: const EdgeInsets.only(top: 8), child: Text(text, textAlign: TextAlign.center)),
                    if (last != null && last.problem.isNotEmpty)
                      Note(t(const {'key', 'limit', 'gone'}.contains(last.problem) ? 'road_${last.problem}' : 'road_offline'), color: Sia.warn),
                    if (last != null && log.run > 1 && log.result != null) Note(t('ping_avg', [log.run])),
                    const SizedBox(height: 14),
                    _PingButton(s),
                  ]),
                ),
              ),
              if (log.shots.isNotEmpty) ...[
                gap,
                Section(title: t('ping_history'), tag: '', children: [
                  _Bars(log),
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

class _Bars extends StatelessWidget {
  const _Bars(this.log);
  final PingLog log;
  @override
  Widget build(BuildContext context) {
    final top = log.slowest ?? 1;
    return ExcludeSemantics(
      child: SizedBox(
        height: 64,
        child: Row(crossAxisAlignment: CrossAxisAlignment.end, children: [
          for (final shot in log.shots)
            Flexible(
              child: Container(
                constraints: const BoxConstraints(maxWidth: 12),
                margin: const EdgeInsets.only(right: 3),
                height: shot.ms == null ? 64 : (64 * shot.ms! / top).clamp(4, 64).toDouble(),
                decoration: BoxDecoration(
                    color: pingColor(shot.ms).withValues(alpha: shot.ms == null ? 0.35 : 1), borderRadius: BorderRadius.circular(6)),
              ),
            ),
        ]),
      ),
    );
  }
}
