import 'package:flutter/material.dart';

import 'core/l10n.dart';
import 'core/limit_watch.dart';
import 'core/limit_watch_texts.dart';
import 'core/unlock_pacing.dart';
import 'slot_share_card.dart' show shareT;
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

/// Text of the watch (same texts as the Python app); fills named placeholders.
String limitT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kLimitDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

String limitMessage(String games, int count, Map<String, Object> o, {required bool pausing}) =>
    '${limitT('lw_text', {'game': games, 'count': count})} '
    '${limitT('lw_then_${pausing ? 'pause' : o['limit_watch_action']}')}';

/// v4.4.2: what happens when the person starts a game while every Steam place is taken.
class LimitWatchBox extends StatefulWidget {
  const LimitWatchBox({
    super.key,
    required this.palette,
    required this.options,
    required this.onChanged,
    required this.pauseWhenPlaying,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final ValueChanged<Map<String, Object>> onChanged;
  final bool pauseWhenPlaying;

  @override
  State<LimitWatchBox> createState() => _LimitWatchBoxState();
}

class _LimitWatchBoxState extends State<LimitWatchBox> {
  bool _advanced = false;

  void _set(String key, Object value) => widget.onChanged(normalizeLimitWatch({...widget.options, key: value}));

  Widget _switch(String key, String label) => SwitchListTile(
        key: ValueKey(key),
        contentPadding: EdgeInsets.zero,
        dense: true,
        activeThumbColor: widget.palette.accent,
        value: widget.options[key] == true,
        onChanged: (v) => _set(key, v),
        title: Text(limitT(label), style: TextStyle(color: widget.palette.text, fontSize: 12.5)),
      );

  Widget _choice(String key, String label, String Function(String) text) => Padding(
        padding: const EdgeInsets.only(bottom: 8, top: 4),
        child: DropdownButtonFormField<String>(
          key: ValueKey('$key ${widget.options[key]}'),
          initialValue: '${widget.options[key]}',
          isExpanded: true,
          dropdownColor: widget.palette.surface,
          style: TextStyle(color: widget.palette.text, fontSize: 12.5),
          decoration: InputDecoration(isDense: true, labelText: text(label)),
          items: [
            for (final c in kLimitChoices[key]!)
              DropdownMenuItem(value: c, child: Text(text('${label}_$c'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => _set(key, v ?? kLimitDefaults[key]!),
        ),
      );

  Widget _number(String key, String label) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: Row(children: [
          SizedBox(
            width: 84,
            child: TextFormField(
              key: ValueKey(key),
              initialValue: UnlockPacing.formatNumber(widget.options[key]! as num),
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
          Expanded(
            child: Text(
              paceT('pace_rec',
                  {'label': limitT(label), 'value': UnlockPacing.formatNumber(kLimitDefaults[key]! as num)}),
              style: TextStyle(color: widget.palette.text, fontSize: 12),
            ),
          ),
        ]),
      );

  @override
  Widget build(BuildContext context) {
    final p = widget.palette;
    final small = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      _switch('limit_watch', 'lw_on'),
      Text(limitT('lw_on_hint'), style: small),
      if (widget.options['limit_watch'] == true) ...[
        const SizedBox(height: 6),
        _choice('limit_watch_action', 'lw_action', limitT),
        if (widget.pauseWhenPlaying)
          Text(limitT('lw_pause_note'), key: const ValueKey('limit_watch_note'), style: small.copyWith(color: p.accent)),
        TextButton.icon(
          key: const ValueKey('limit_watch_advanced'),
          onPressed: () => setState(() => _advanced = !_advanced),
          icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
          label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
        if (_advanced) ...[
          _choice('limit_watch_pick', 'share_pick', shareT),
          _number('limit_watch_total', 'lw_total'),
          _number('limit_watch_after_seconds', 'lw_after'),
          _number('limit_watch_repeat_minutes', 'lw_repeat'),
          _number('limit_watch_seconds', 'lw_seconds'),
          _switch('limit_watch_desktop', 'lw_desktop'),
          _switch('limit_watch_phone', 'lw_phone'),
        ],
      ],
    ]);
  }
}
