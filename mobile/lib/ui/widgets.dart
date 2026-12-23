import 'package:material_ui/material_ui.dart';

import '../api/models.dart';
import '../l10n/l10n.dart';
import 'theme.dart';

/// A text from the app state: `=...` is the PC's own words, anything else a text key.
String msgText(String m) => m.startsWith('=') ? m.substring(1) : t(m);

class Section extends StatelessWidget {
  const Section({super.key, required this.title, this.running, this.standby = false, this.tag, this.onTap, required this.children});
  final String title;
  final bool? running;
  final bool standby;
  final String? tag;

  /// Opens the page behind the card (v4.4.8).
  final VoidCallback? onTap;
  final List<Widget> children;

  @override
  Widget build(BuildContext context) {
    final (label, color) = tag != null
        ? (tag!, Sia.muted)
        : standby
            ? (t('state_standby'), Sia.warn)
            : running == true
                ? (t('state_live'), Sia.ok)
                : (t('state_idle'), Sia.muted);
    return Card(
      margin: EdgeInsets.zero,
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Padding(
        padding: const EdgeInsets.all(14),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Row(children: [
            Expanded(child: Text(title, style: Theme.of(context).textTheme.titleMedium)),
            if (label.isNotEmpty)
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 3),
                decoration: BoxDecoration(color: Sia.card2, borderRadius: BorderRadius.circular(99)),
                child: Text(label, style: TextStyle(color: color, fontSize: 12, fontWeight: FontWeight.w600)),
              ),
            if (onTap != null) const Icon(Icons.chevron_right, color: Sia.muted),
          ]),
          for (final c in children) Padding(padding: const EdgeInsets.only(top: 8), child: c),
        ]),
      ),
      ),
    );
  }
}

class Kpis extends StatelessWidget {
  const Kpis(this.items, {super.key});
  final List<(String, String)> items;

  @override
  Widget build(BuildContext context) => Row(children: [
        for (var i = 0; i < items.length; i++) ...[
          if (i > 0) const SizedBox(width: 8),
          Expanded(
            child: Container(
              padding: const EdgeInsets.all(8),
              decoration: BoxDecoration(color: Sia.bg2, borderRadius: BorderRadius.circular(10)),
              child: Column(children: [
                Text(items[i].$2, maxLines: 1, overflow: TextOverflow.ellipsis,
                    style: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold)),
                Text(items[i].$1, maxLines: 1, overflow: TextOverflow.ellipsis, style: const TextStyle(fontSize: 11, color: Sia.muted)),
              ]),
            ),
          ),
        ],
      ]);
}

class Bar extends StatelessWidget {
  const Bar(this.progress, {super.key, this.height = 8});
  final double progress;
  final double height;

  @override
  Widget build(BuildContext context) => ClipRRect(
        borderRadius: BorderRadius.circular(99),
        child: Container(
          height: height,
          color: Sia.bg2,
          alignment: Alignment.centerLeft,
          child: FractionallySizedBox(
            widthFactor: progress.isNaN ? 0 : progress.clamp(0.0, 1.0),
            child: Container(decoration: const BoxDecoration(gradient: LinearGradient(colors: [Sia.accent, Sia.accent2]))),
          ),
        ),
      );
}

class Note extends StatelessWidget {
  const Note(this.text, {super.key, this.color = Sia.muted});
  final String text;
  final Color color;
  @override
  Widget build(BuildContext context) => Text(text, style: TextStyle(color: color, fontSize: 12.5));
}

class StartStop extends StatelessWidget {
  const StartStop({super.key, required this.running, required this.canStart, required this.canStop, required this.onStart, required this.onStop});
  final bool running, canStart, canStop;
  final VoidCallback onStart, onStop;

  @override
  Widget build(BuildContext context) => Row(children: [
        Expanded(child: FilledButton(onPressed: !running && canStart ? onStart : null, child: Text(t('start')))),
        const SizedBox(width: 8),
        Expanded(
          child: FilledButton(
            style: FilledButton.styleFrom(backgroundColor: Sia.bad, foregroundColor: Sia.text),
            onPressed: running && canStop ? onStop : null,
            child: Text(t('stop')),
          ),
        ),
      ]);
}

String stateLabel(String s) => switch (s) {
      'running' => t('st_running'),
      'queued' => t('st_queued'),
      'done' => t('st_done'),
      'excluded' => t('st_excluded'),
      'waiting' => t('st_waiting'),
      'claiming' => t('st_claiming'),
      'cooldown' => t('st_cooldown'),
      'claimed' => t('st_claimed'),
      'skipped' => t('st_skipped'),
      _ => s,
    };

String fmtH(double h) => h >= 100 ? h.round().toString() : h.toStringAsFixed(1);

/// The text under a game's name: state · hours · achievements · detail. Also what the search rules look at.
String gameLine(Game g) => [
      if (g.state.isNotEmpty) stateLabel(g.state),
      if (g.hours != null)
        (g.targetHours ?? 0) > 0 ? t('hours_of', [fmtH(g.hours!), fmtH(g.targetHours!)]) : t('hours', [fmtH(g.hours!)]),
      if (g.achTotal > 0) t('ach_of', [g.achUnlocked, g.achTotal]),
      if (g.detail.isNotEmpty) g.detail,
    ].join(' · ');

class GameRow extends StatelessWidget {
  const GameRow(this.g, {super.key, this.onTap});
  final Game g;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Sia.card,
      borderRadius: BorderRadius.circular(10),
      child: InkWell(
        borderRadius: BorderRadius.circular(10),
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(8),
          child: Row(children: [
            ClipRRect(
              borderRadius: BorderRadius.circular(6),
              child: Container(
                width: 92, height: 34, color: Sia.bg2,
                child: Image.network(g.capsuleUrl, fit: BoxFit.cover,
                    errorBuilder: (_, _, _) => Image.network(g.headerUrl, fit: BoxFit.cover, errorBuilder: (_, _, _) => const SizedBox())),
              ),
            ),
            const SizedBox(width: 10),
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(g.name, maxLines: 1, overflow: TextOverflow.ellipsis),
                const SizedBox(height: 2),
                Text(gameLine(g), maxLines: 2, overflow: TextOverflow.ellipsis, style: const TextStyle(fontSize: 11.5, color: Sia.muted)),
                if (g.progress > 0) Padding(padding: const EdgeInsets.only(top: 4), child: Bar(g.progress, height: 4)),
              ]),
            ),
          ]),
        ),
      ),
    );
  }
}
