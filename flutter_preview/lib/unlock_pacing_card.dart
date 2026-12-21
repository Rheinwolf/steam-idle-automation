import 'package:flutter/material.dart';

import 'core/l10n.dart';
import 'core/run_control.dart';
import 'core/unlock_pacing.dart';
import 'core/unlock_pacing_texts.dart';
import 'theme.dart';

/// Text of the unlock pace (same texts as the Python app); fills named placeholders.
String paceT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kPaceDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// What the options mean, in one sentence (also used in the "really start?" question).
String pacePreview(Map<String, Object> o, {int maxCount = 0}) {
  if (!UnlockPacing.isActive(o)) return paceT('pace_preview_manual');
  if (UnlockPacing.isFriend(o)) {
    return paceT(UnlockPacing.parseFriend('${o['ach_pace_friend']}') == null ? 'pace_err_invalid' : 'pace_preview_friend');
  }
  final seconds = UnlockPacing.estimateSeconds(40, 40, o, maxCount);
  return paceT('pace_preview_active', {'time': RunControl.formatDuration(seconds)});
}

/// v3.9.7, settings card 11: order and pauses of the achievements like a real playthrough.
class UnlockPacingCard extends StatefulWidget {
  const UnlockPacingCard({
    super.key,
    required this.palette,
    required this.options,
    required this.onChanged,
    required this.apiKey,
    this.maxCount = 0,
    this.check = UnlockPacing.checkFriend,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final ValueChanged<Map<String, Object>> onChanged;
  final String Function() apiKey;
  final int maxCount;
  final Future<(String, String, int)> Function(String apiKey, String text) check;

  @override
  State<UnlockPacingCard> createState() => _UnlockPacingCardState();
}

class _UnlockPacingCardState extends State<UnlockPacingCard> {
  bool _advanced = false;
  bool _checking = false;
  String _status = '';

  void _set(String key, Object value) {
    widget.onChanged(UnlockPacing.normalize({...widget.options, key: value}));
  }

  Future<void> _check() async {
    final text = '${widget.options['ach_pace_friend']}';
    setState(() {
      _checking = true;
      _status = paceT('pace_checking');
    });
    String message;
    try {
      final (_, name, count) = await widget.check(widget.apiKey(), text);
      message = paceT('pace_ok', {'name': name, 'n': count});
    } on FriendError catch (e) {
      message = paceT('pace_err_${e.code == 'no_data' ? 'private' : e.code}');
    }
    if (!mounted) return;
    setState(() {
      _checking = false;
      _status = '${widget.options['ach_pace_friend']}' == text ? message : ''; // edited meanwhile
    });
  }

  Widget _choice(String key, String label, String prefix) {
    final p = widget.palette;
    return Padding(
      padding: const EdgeInsets.only(bottom: 8),
      child: DropdownButtonFormField<String>(
        key: ValueKey(key),
        initialValue: '${widget.options[key]}',
        isExpanded: true,
        dropdownColor: p.surface,
        style: TextStyle(color: p.text, fontSize: 12.5),
        decoration: InputDecoration(isDense: true, labelText: paceT(label)),
        items: [
          for (final c in kPaceChoices[key]!)
            DropdownMenuItem(value: c, child: Text(paceT('$prefix$c'), overflow: TextOverflow.ellipsis)),
        ],
        onChanged: (v) => _set(key, v ?? kPaceDefaults[key]!),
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
              'label': paceT(label),
              'value': UnlockPacing.formatNumber(kPaceDefaults[key]! as num),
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
    final friend = UnlockPacing.isFriend(o);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(paceT('pace_intro'), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
      const SizedBox(height: 10),
      _choice('ach_pace_mode', 'pace_mode', 'pace_mode_'),
      if (friend) ...[
        TextFormField(
          key: const ValueKey('ach_pace_friend'),
          initialValue: '${o['ach_pace_friend']}',
          style: TextStyle(color: p.text, fontSize: 12.5),
          decoration: InputDecoration(isDense: true, labelText: paceT('pace_friend')),
          onChanged: (v) {
            _status = '';
            _set('ach_pace_friend', v);
          },
        ),
        const SizedBox(height: 6),
        Wrap(spacing: 10, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
          OutlinedButton(
            key: const ValueKey('ach_pace_check'),
            onPressed: _checking ? null : _check,
            child: Text(paceT('pace_check'), style: const TextStyle(fontSize: 12)),
          ),
          if (_status.isNotEmpty) Text(_status, style: TextStyle(color: p.accent, fontSize: 12)),
        ]),
        const SizedBox(height: 8),
        _number('ach_pace_friend_speed', 'pace_speed'),
        _choice('ach_pace_missing', 'pace_missing', 'pace_missing_'),
        _choice('ach_pace_fallback', 'pace_fallback', 'pace_fallback_'),
      ],
      if (UnlockPacing.isActive(o)) ...[
        _choice('ach_pace_basis', 'pace_basis', 'pace_basis_'),
        if (o['ach_pace_basis'] == 'game')
          _number('ach_pace_hours', 'pace_hours')
        else
          _number('ach_pace_minutes', 'pace_minutes'),
      ],
      Text(pacePreview(o, maxCount: widget.maxCount),
          key: const ValueKey('ach_pace_preview'), style: TextStyle(color: p.accent, fontSize: 12, height: 1.35)),
      TextButton.icon(
        key: const ValueKey('ach_pace_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        _number('ach_pace_first_delay_minutes', 'pace_first_delay'),
        _number('ach_pace_even_share', 'pace_even_share'),
        _number('ach_pace_jitter', 'pace_jitter'),
        _number('ach_pace_min_gap_seconds', 'pace_min_gap'),
        _number('ach_pace_max_gap_minutes', 'pace_max_gap'),
      ],
    ]);
  }
}
