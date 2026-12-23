import 'package:flutter/material.dart';

import 'core/l10n.dart';
import 'core/stop_all.dart';
import 'core/stop_all_texts.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

/// Text of "Stop everything" (same texts as the Python app); fills named placeholders.
String stopT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kStopDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// What the line below the title says: [left] things are still stopping, or automatic starts rest
/// ([until] = clock time, '' = until something is started by hand).
typedef StopState = ({int left, bool held, String until});

const StopState kStopIdle = (left: 0, held: false, until: '');

/// The two buttons at the bottom of the menu.
class StopButtons extends StatelessWidget {
  const StopButtons({super.key, required this.palette, required this.shown, required this.onStop, required this.onQuit});

  final AppPalette palette;
  final Object? shown; // stop_all_buttons
  final VoidCallback? onStop, onQuit;

  Widget _button(String name, IconData icon, String text, VoidCallback? press) => Padding(
        padding: const EdgeInsets.only(bottom: 6),
        child: SizedBox(
          width: double.infinity,
          child: OutlinedButton(
            key: ValueKey('stop_all_$name'),
            onPressed: press,
            style: OutlinedButton.styleFrom(
              foregroundColor: palette.danger,
              side: BorderSide(color: palette.danger.withValues(alpha: 0.55)),
              padding: const EdgeInsets.symmetric(vertical: 9, horizontal: 8),
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(palette.cardRadius * 0.65)),
            ),
            child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
              Icon(icon, size: 16),
              const SizedBox(width: 6),
              Flexible(
                child: Text(text,
                    maxLines: 2,
                    textAlign: TextAlign.center,
                    style: const TextStyle(fontSize: 11.5, height: 1.2, fontWeight: FontWeight.w700)),
              ),
            ]),
          ),
        ),
      );

  @override
  Widget build(BuildContext context) => Column(mainAxisSize: MainAxisSize.min, children: [
        if (shown == 'both' || shown == 'stop') _button('stop', Icons.stop_rounded, stopT('stopall_btn'), onStop),
        if (shown == 'both' || shown == 'quit')
          _button('quit', Icons.power_settings_new_rounded, stopT('stopall_quit_btn'), onQuit),
      ]);
}

/// One line above the page while something is still stopping or automatic starts rest.
class StopBar extends StatelessWidget {
  const StopBar({super.key, required this.palette, required this.state, required this.onResume});

  final AppPalette palette;
  final ValueNotifier<StopState> state;
  final VoidCallback onResume;

  @override
  Widget build(BuildContext context) => ValueListenableBuilder<StopState>(
        valueListenable: state,
        builder: (_, s, _) => s.left == 0 && !s.held
            ? const SizedBox.shrink()
            : Container(
                key: const ValueKey('stop_all_bar'),
                margin: const EdgeInsets.fromLTRB(16, 10, 16, 0),
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                decoration: BoxDecoration(
                  color: palette.surface,
                  borderRadius: BorderRadius.circular(palette.cardRadius),
                  border: Border.all(color: palette.danger.withValues(alpha: 0.55)),
                ),
                child: Row(children: [
                  Icon(s.left > 0 ? Icons.stop_rounded : Icons.pause_rounded, size: 16, color: palette.danger),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(
                      s.left > 0
                          ? stopT('stopall_running', {'n': s.left})
                          : '${stopT('stopall_done')} '
                              '${s.until.isEmpty ? stopT('stopall_held') : stopT('stopall_held_until', {'time': s.until})}',
                      style: TextStyle(color: palette.text, fontSize: 12.5),
                    ),
                  ),
                  if (s.left == 0)
                    TextButton.icon(
                      key: const ValueKey('stop_all_resume'),
                      onPressed: onResume,
                      icon: Icon(Icons.play_arrow_rounded, size: 16, color: palette.accent),
                      label: Text(stopT('stopall_resume'), style: TextStyle(color: palette.accent, fontSize: 12.5)),
                    ),
                ]),
              ),
      );
}

/// Everything is shutting down; the only button left is "right now".
class StopQuitDialog extends StatelessWidget {
  const StopQuitDialog({super.key, required this.palette, required this.left, required this.onNow});

  final AppPalette palette;
  final ValueNotifier<int> left;
  final VoidCallback onNow;

  @override
  Widget build(BuildContext context) {
    final p = palette;
    return PopScope(
      canPop: false,
      child: AlertDialog(
        key: const ValueKey('stop_quit_dialog'),
        backgroundColor: p.surface,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius),
          side: BorderSide(color: p.cardBorder),
        ),
        title: Text(stopT('stopall_quit_title'), style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 420,
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            ValueListenableBuilder<int>(
              valueListenable: left,
              builder: (_, n, _) =>
                  Text(stopT('stopall_running', {'n': n}), style: TextStyle(color: p.text, fontSize: 13.5)),
            ),
            const SizedBox(height: 12),
            LinearProgressIndicator(color: p.accent, backgroundColor: p.bg),
            const SizedBox(height: 12),
            Text(stopT('stopall_quit_note'), style: TextStyle(color: p.muted, fontSize: 12.5, height: 1.4)),
          ]),
        ),
        actions: [
          TextButton(
            key: const ValueKey('stop_quit_now'),
            onPressed: onNow,
            child: Text(stopT('stopall_quit_now'), style: TextStyle(color: p.danger)),
          ),
        ],
      ),
    );
  }
}

/// Settings card 18.
class StopAllCard extends StatefulWidget {
  const StopAllCard({super.key, required this.palette, required this.options, required this.onChanged});

  final AppPalette palette;
  final Map<String, Object> options;
  final ValueChanged<Map<String, Object>> onChanged;

  @override
  State<StopAllCard> createState() => _StopAllCardState();
}

class _StopAllCardState extends State<StopAllCard> {
  bool _advanced = false;

  AppPalette get p => widget.palette;

  void _set(String key, Object value) => widget.onChanged(normalizeStopAll({...widget.options, key: value}));

  Widget _choice(String key, String label, String prefix) => Padding(
        padding: const EdgeInsets.only(bottom: 8, top: 6),
        child: DropdownButtonFormField<String>(
          key: ValueKey('$key ${widget.options[key]}'),
          initialValue: '${widget.options[key]}',
          isExpanded: true,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12.5),
          decoration: InputDecoration(isDense: true, labelText: stopT(label)),
          items: [
            for (final c in kStopChoices[key]!)
              DropdownMenuItem(value: c, child: Text(stopT('$prefix$c'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => _set(key, v ?? kStopDefaults[key]!),
        ),
      );

  Widget _number(String key, String label) => Padding(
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
                if (n != null) _set(key, n);
              },
            ),
          ),
          const SizedBox(width: 10),
          Expanded(
            child: Text(paceT('pace_rec', {'label': stopT(label), 'value': '${kStopDefaults[key]}'}),
                style: TextStyle(color: p.text, fontSize: 12)),
          ),
        ]),
      );

  Widget _switch(String key, String label) => SwitchListTile(
        key: ValueKey(key),
        contentPadding: EdgeInsets.zero,
        dense: true,
        activeThumbColor: p.accent,
        value: widget.options[key] == true,
        onChanged: (v) => _set(key, v),
        title: Text(stopT(label), style: TextStyle(color: p.text, fontSize: 12.5)),
      );

  @override
  Widget build(BuildContext context) {
    final parts = widget.options['stop_all_parts']! as List;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(stopT('stopall_hint'), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
      const SizedBox(height: 6),
      _choice('stop_all_buttons', 'stopall_buttons', 'stopall_buttons_'),
      _choice('stop_all_hold', 'stopall_hold', 'stopall_hold_'),
      if (widget.options['stop_all_hold'] == 'minutes') _number('stop_all_hold_minutes', 'stopall_hold_time'),
      TextButton.icon(
        key: const ValueKey('stop_all_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, size: 16, color: p.accent),
        label: Text(tr('Erweitert'), style: TextStyle(color: p.accent, fontSize: 12.5)),
      ),
      if (_advanced) ...[
        Text(stopT('stopall_parts'), style: TextStyle(color: p.text, fontSize: 12.5)),
        const SizedBox(height: 6),
        Wrap(spacing: 6, runSpacing: 6, children: [
          for (final part in kStopParts)
            FilterChip(
              key: ValueKey('stop_part_$part'),
              label: Text(stopT('stopall_part_$part'), style: const TextStyle(fontSize: 11.5)),
              selected: parts.contains(part),
              onSelected: (on) => _set('stop_all_parts', [...parts.where((x) => x != part), if (on) part]),
            ),
        ]),
        const SizedBox(height: 6),
        _choice('stop_all_ask', 'stopall_ask_label', 'stopall_when_'),
        _choice('stop_quit_ask', 'stopall_quit_ask_label', 'stopall_when_'),
        _number('stop_quit_wait_seconds', 'stopall_wait'),
        _switch('stop_quit_resume', 'stopall_quit_resume'),
        _switch('stop_quit_server', 'stopall_quit_server'),
      ],
    ]);
  }
}
