import 'package:flutter/material.dart';

import 'core/l10n.dart';
import 'core/run_control.dart';
import 'core/slot_share.dart';
import 'core/slot_share_texts.dart';
import 'core/unlock_pacing.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

/// Text of the shared places (same texts as the Python app); fills named placeholders.
String shareT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kShareDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// What the options mean together; the second value asks for a warning colour.
(String, bool) shareNote(Map<String, Object> o,
    {required int achSlots, required bool pauseWhenPlaying, required Map<String, Object> pace, int maxCount = 0}) {
  final total = SlotShare.total(o);
  final full = total >= kSteamLimit && !pauseWhenPlaying;
  final seconds = UnlockPacing.isActive(pace) ? UnlockPacing.estimateSeconds(40, 40, pace, maxCount) : 0.0;
  return (
    [
      shareT('share_note', {'total': total, 'ach': achSlots < total ? achSlots : total}),
      if (full) shareT('share_note_full'),
      if (seconds > 0 && SlotShare.isSlow(seconds, o))
        shareT('share_note_slow', {'time': RunControl.formatDuration(seconds)}),
    ].join('\n'),
    full,
  );
}

/// v4.0.9, settings card 14: Playtime uses the places of Achievements while they are free.
class SlotShareCard extends StatefulWidget {
  const SlotShareCard({
    super.key,
    required this.palette,
    required this.options,
    required this.onChanged,
    required this.note,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final ValueChanged<Map<String, Object>> onChanged;
  final (String, bool) Function(Map<String, Object> options) note;

  @override
  State<SlotShareCard> createState() => _SlotShareCardState();
}

class _SlotShareCardState extends State<SlotShareCard> {
  bool _advanced = false;
  double? _dragged; // the slider while it moves: a smaller number pauses games, so only the final one counts

  void _set(String key, Object value) => widget.onChanged(SlotShare.normalize({...widget.options, key: value}));

  Widget _switch(String key, String label) {
    final p = widget.palette;
    return SwitchListTile(
      key: ValueKey(key),
      contentPadding: EdgeInsets.zero,
      dense: true,
      activeThumbColor: p.accent,
      value: widget.options[key] == true,
      onChanged: (v) => _set(key, v),
      title: Text(shareT(label), style: TextStyle(color: p.text, fontSize: 12.5)),
    );
  }

  Widget _choice(String key, String label) {
    final p = widget.palette;
    return Padding(
      padding: const EdgeInsets.only(bottom: 8, top: 4),
      child: DropdownButtonFormField<String>(
        key: ValueKey('$key ${widget.options[key]}'),
        initialValue: '${widget.options[key]}',
        isExpanded: true,
        dropdownColor: p.surface,
        style: TextStyle(color: p.text, fontSize: 12.5),
        decoration: InputDecoration(isDense: true, labelText: shareT(label)),
        items: [
          for (final c in kShareChoices[key]!)
            DropdownMenuItem(value: c, child: Text(shareT('${label}_$c'), overflow: TextOverflow.ellipsis)),
        ],
        onChanged: (v) => _set(key, v ?? kShareDefaults[key]!),
      ),
    );
  }

  Widget _number(String key, String label) {
    final p = widget.palette;
    return Padding(
      padding: const EdgeInsets.only(bottom: 8),
      child: Row(children: [
        SizedBox(
          width: 84,
          child: TextFormField(
            key: ValueKey(key),
            initialValue: UnlockPacing.formatNumber(widget.options[key]! as num),
            keyboardType: const TextInputType.numberWithOptions(decimal: true),
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: const InputDecoration(isDense: true),
            onChanged: (v) {
              final n = double.tryParse(v.trim().replaceAll(',', '.'));
              if (n != null) _set(key, n);
            },
          ),
        ),
        const SizedBox(width: 10),
        Expanded(
          child: Text(
            paceT('pace_rec', {
              'label': shareT(label),
              'value': UnlockPacing.formatNumber(kShareDefaults[key]! as num),
            }),
            style: TextStyle(color: p.text, fontSize: 12),
          ),
        ),
      ]),
    );
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.palette;
    final o = widget.options;
    final total = _dragged ?? SlotShare.total(o).toDouble();
    final (note, warn) = widget.note(o);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      _switch('slot_share', 'share_on'),
      Text(shareT('share_on_hint'), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
      if (SlotShare.isOn(o)) ...[
        const SizedBox(height: 10),
        Text('${shareT('share_total')}: ${total.round()}', style: TextStyle(color: p.text, fontSize: 12)),
        Slider(
          key: const ValueKey('slot_share_total'),
          value: total,
          min: 1,
          max: kSteamLimit.toDouble(),
          divisions: kSteamLimit - 1,
          activeColor: p.accent,
          onChanged: (v) => setState(() => _dragged = v),
          onChangeEnd: (v) {
            _dragged = null;
            _set('slot_share_total', v.round());
          },
        ),
        _choice('slot_share_pick', 'share_pick'),
        Text(note,
            key: const ValueKey('slot_share_note'),
            style: TextStyle(color: warn ? p.warning : p.accent, fontSize: 12, height: 1.35)),
        TextButton.icon(
          key: const ValueKey('slot_share_advanced'),
          onPressed: () => setState(() => _advanced = !_advanced),
          icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
          label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
        if (_advanced) ...[
          _switch('slot_share_same_game', 'share_same_game'),
          _choice('slot_share_resume', 'share_resume'),
          _number('slot_share_batch', 'share_batch'),
          _number('slot_share_wait_minutes', 'share_wait'),
          _number('slot_share_keep_minutes', 'share_keep'),
          _number('slot_share_min_run_minutes', 'share_min_run'),
          _number('slot_share_return_seconds', 'share_return'),
          _number('slot_share_slow_max', 'share_slow_max'),
          _number('slot_share_slow_minutes', 'share_slow_minutes'),
        ],
      ],
    ]);
  }
}
