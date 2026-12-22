import 'package:flutter/material.dart';

import 'core/beat_times.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

/// v4.0.7, part of the playtime card: how long people need for a game, as target and column.
class BeatTimesBox extends StatefulWidget {
  const BeatTimesBox({
    super.key,
    required this.palette,
    required this.options,
    required this.onChanged,
    required this.clientId,
    required this.clientSecret,
    required this.status,
    required this.onSave,
    required this.onReload,
    required this.onImport,
    required this.onGetKey,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final ValueChanged<Map<String, Object>> onChanged;
  final TextEditingController clientId;
  final TextEditingController clientSecret;
  final String status;
  final VoidCallback onSave;
  final VoidCallback? onReload;
  final VoidCallback? onImport;
  final VoidCallback onGetKey;

  @override
  State<BeatTimesBox> createState() => _BeatTimesBoxState();
}

class _BeatTimesBoxState extends State<BeatTimesBox> {
  bool _advanced = false;

  void _set(String key, Object value) => widget.onChanged(BeatTimes.normalize({...widget.options, key: value}));

  static String _number(num n) => n == n.roundToDouble() ? n.toStringAsFixed(0) : '$n';

  Widget _choice(String key) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: DropdownButtonFormField<String>(
          key: ValueKey(key),
          initialValue: '${widget.options[key]}',
          isExpanded: true,
          dropdownColor: widget.palette.surface,
          style: TextStyle(color: widget.palette.text, fontSize: 12.5),
          decoration: InputDecoration(isDense: true, labelText: beatT(key)),
          items: [
            for (final c in kBeatChoices[key]!)
              DropdownMenuItem(value: c, child: Text(beatT('${key}_$c'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => _set(key, v ?? kBeatDefaults[key]!),
        ),
      );

  Widget _switch(String key) => Row(children: [
        Switch(
          key: ValueKey(key),
          value: widget.options[key] == true,
          activeThumbColor: widget.palette.accent,
          onChanged: (v) => _set(key, v),
        ),
        const SizedBox(width: 8),
        Expanded(child: Text(beatT(key), style: TextStyle(color: widget.palette.text, fontSize: 12.5))),
      ]);

  Widget _amount(String key) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: Row(children: [
          SizedBox(
            width: 84,
            child: TextFormField(
              key: ValueKey(key),
              initialValue: _number(widget.options[key]! as num),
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
              paceT('pace_rec', {'label': beatT(key), 'value': _number(kBeatDefaults[key]! as num)}),
              style: TextStyle(color: widget.palette.text, fontSize: 12),
            ),
          ),
        ]),
      );

  Widget _field(String key, TextEditingController ctrl, {bool secret = false}) => SizedBox(
        width: 280,
        child: TextField(
          key: ValueKey(key),
          controller: ctrl,
          obscureText: secret,
          style: TextStyle(color: widget.palette.text, fontSize: 12.5),
          decoration: InputDecoration(labelText: beatT(key), isDense: true),
          onSubmitted: (_) => widget.onSave(),
        ),
      );

  Widget _button(String key, VoidCallback? onPressed) =>
      OutlinedButton(key: ValueKey(key), onPressed: onPressed, child: Text(beatT(key)));

  @override
  Widget build(BuildContext context) {
    final p = widget.palette;
    final small = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    return Container(
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(
        border: Border.all(color: p.muted.withValues(alpha: 0.3)),
        borderRadius: BorderRadius.circular(8),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text('⏱ ${beatT('group_beat')}', style: TextStyle(color: p.text, fontWeight: FontWeight.w600)),
        const SizedBox(height: 6),
        Text(beatT('beat_intro'), style: small),
        const SizedBox(height: 10),
        _choice('beat_kind'),
        _switch('beat_column'),
        const SizedBox(height: 6),
        Wrap(spacing: 12, runSpacing: 8, children: [
          _field('igdb_client_id', widget.clientId),
          _field('igdb_client_secret', widget.clientSecret, secret: true),
        ]),
        const SizedBox(height: 6),
        Text(beatT('hint_igdb'), style: small),
        const SizedBox(height: 6),
        Wrap(spacing: 8, runSpacing: 6, children: [
          _button('beat_reload', widget.onReload),
          _button('beat_import_csv', widget.onImport),
          _button('igdb_get_key', widget.onGetKey),
        ]),
        if (widget.status.isNotEmpty) ...[
          const SizedBox(height: 4),
          Text(widget.status, key: const ValueKey('beat_status'), style: small),
        ],
        TextButton.icon(
          key: const ValueKey('beat_advanced'),
          onPressed: () => setState(() => _advanced = !_advanced),
          icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
          label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
        if (_advanced) ...[
          _switch('beat_next_best'),
          const SizedBox(height: 6),
          _choice('beat_missing'),
          for (final key in kBeatLimits.keys) _amount(key),
        ],
      ]),
    );
  }
}
