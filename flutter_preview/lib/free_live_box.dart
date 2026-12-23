import 'package:flutter/material.dart';

import 'core/free_live.dart';
import 'core/free_live_texts.dart';
import 'core/l10n.dart';
import 'theme.dart';

/// `tr()` for the texts of the live finder; named placeholders as in the Python app.
String flT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kFlDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// "listening · last look 14:20 · 3 finds, 271 not out yet"
String liveStatus(LiveFinder live) {
  if (live.options()['free_live'] != true) return flT('free_watch_status_off');
  String two(int v) => v.toString().padLeft(2, '0');
  final d = DateTime.fromMillisecondsSinceEpoch((live.lastCheck * 1000).round());
  return [
    live.busy
        ? flT('fl_busy')
        : live.error.isNotEmpty
            ? flT('fl_failed', {'error': live.error})
            : flT('fl_listening'),
    if (live.lastCheck > 0) ...[
      flT('free_watch_last', {'when': '${two(d.day)}.${two(d.month)}. ${two(d.hour)}:${two(d.minute)}'}),
      flT('fl_numbers', {'finds': live.finds().length, 'waiting': live.waiting}),
      if (live.appsKept > 0) flT('fl_kept', {'n': live.appsKept}),
    ],
  ].join('  ·  ');
}

/// The "Live from Steam" box of the Free Packages tab (v4.2.7). It only edits [options]
/// (normalized `free_live*` keys) and hands every change to [onChanged].
class FreeLiveBox extends StatefulWidget {
  const FreeLiveBox({
    super.key,
    required this.palette,
    required this.options,
    required this.onChanged,
    required this.onLook,
    this.busy = false,
    this.status = '',
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final ValueChanged<Map<String, Object>> onChanged;
  final VoidCallback onLook;
  final bool busy;
  final String status;

  @override
  State<FreeLiveBox> createState() => _FreeLiveBoxState();
}

class _FreeLiveBoxState extends State<FreeLiveBox> {
  static const _numbers = {
    'free_live_minutes': 'fl_minutes',
    'free_live_recheck_hours': 'fl_recheck',
    'free_live_keep_days': 'fl_keep',
  };

  final Map<String, TextEditingController> _ctrl = {for (final k in _numbers.keys) k: TextEditingController()};
  final Map<String, FocusNode> _focus = {};
  bool _open = false;

  AppPalette get p => widget.palette;
  Map<String, Object> get o => widget.options;

  @override
  void initState() {
    super.initState();
    for (final k in _numbers.keys) {
      _focus[k] = FocusNode()
        ..addListener(() {
          if (!_focus[k]!.hasFocus) _commit(k);
        });
    }
    _fill();
  }

  @override
  void didUpdateWidget(FreeLiveBox old) {
    super.didUpdateWidget(old);
    _fill();
  }

  @override
  void dispose() {
    for (final c in _ctrl.values) {
      c.dispose();
    }
    for (final f in _focus.values) {
      f.dispose();
    }
    super.dispose();
  }

  /// Options -> fields; the field being typed in is left alone.
  void _fill() => _ctrl.forEach((k, c) {
        if (!_focus[k]!.hasFocus && c.text != '${o[k]}') c.text = '${o[k]}';
      });

  void _set(String key, Object value) => widget.onChanged(liveNormalize({...o, key: value}));

  void _commit(String key) {
    if (!mounted) return;
    final text = _ctrl[key]!.text.trim();
    if (text == '${o[key]}') return;
    final value = liveNormalize({...o, key: text})[key]!;
    _ctrl[key]!.text = '$value';
    if (value != o[key]) _set(key, value);
  }

  TextStyle get _label => TextStyle(color: p.muted, fontSize: 11.5);
  TextStyle get _text => TextStyle(color: p.text, fontSize: 11.5);

  Widget _check(String key, String text) => InkWell(
        key: ValueKey(key),
        borderRadius: BorderRadius.circular(6),
        onTap: () => _set(key, o[key] != true),
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 3),
          child: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              Icon(o[key] == true ? Icons.check_box_rounded : Icons.check_box_outline_blank_rounded,
                  size: 15, color: o[key] == true ? p.accent : p.muted),
              const SizedBox(width: 5),
              Flexible(child: Text(flT(text), style: _text)),
            ],
          ),
        ),
      );

  /// Label and control stay together when the line wraps.
  Widget _pair(String text, Widget control) => Row(
        mainAxisSize: MainAxisSize.min,
        children: [Flexible(child: Text(flT(text), style: _label)), const SizedBox(width: 6), control],
      );

  Widget _number(String key) => _pair(
        _numbers[key]!,
        SizedBox(
          width: 56,
          height: 30,
          child: TextField(
            key: ValueKey(key),
            controller: _ctrl[key],
            focusNode: _focus[key],
            keyboardType: TextInputType.number,
            style: _text,
            decoration: const InputDecoration(
              isDense: true,
              border: OutlineInputBorder(),
              contentPadding: EdgeInsets.symmetric(horizontal: 8, vertical: 7),
            ),
            onSubmitted: (_) => _commit(key),
            onTapOutside: (_) => _focus[key]!.unfocus(),
          ),
        ),
      );

  Widget _choice(String key, String text) => _pair(
        text,
        Flexible(
          child: DropdownButtonHideUnderline(
            child: DropdownButton<String>(
              key: ValueKey(key),
              value: '${o[key]}',
              isDense: true,
              dropdownColor: p.surface,
              style: _text,
              items: [
                for (final c in kLiveChoices) DropdownMenuItem(value: c, child: Text(flT('${text}_$c'))),
              ],
              onChanged: (v) => _set(key, v ?? 'all'),
            ),
          ),
        ),
      );

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          children: [
            InkWell(
              key: const ValueKey('live_toggle'),
              borderRadius: BorderRadius.circular(6),
              onTap: () => setState(() => _open = !_open),
              child: Padding(
                padding: const EdgeInsets.symmetric(vertical: 3),
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Icon(_open ? Icons.expand_more_rounded : Icons.chevron_right_rounded, size: 17, color: p.muted),
                    Text(flT('fl_title'), style: _label.copyWith(fontWeight: FontWeight.w700)),
                  ],
                ),
              ),
            ),
            const SizedBox(width: 6),
            Flexible(child: Text(widget.status, maxLines: 1, overflow: TextOverflow.ellipsis, style: _label)),
            TextButton(
              key: const ValueKey('live_now'),
              onPressed: widget.busy ? null : widget.onLook,
              child: Text(flT('fl_now'), style: const TextStyle(fontSize: 11.5)),
            ),
          ],
        ),
        if (_open)
          Padding(
            padding: const EdgeInsets.only(left: 17),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(flT('fl_hint'), style: _label.copyWith(fontSize: 11)),
                const SizedBox(height: 4),
                Wrap(
                  spacing: 14,
                  runSpacing: 5,
                  crossAxisAlignment: WrapCrossAlignment.center,
                  children: [
                    _check('free_live', 'fl_enable'),
                    _number('free_live_minutes'),
                    _choice('free_live_first', 'fl_first'),
                    _choice('free_live_tell', 'fl_tell'),
                    _check('free_live_claim', 'fl_claim'),
                    _check('free_live_unreleased', 'fl_unreleased'),
                    _number('free_live_recheck_hours'),
                    _number('free_live_keep_days'),
                    _check('free_live_catalog', 'fl_catalog'),
                  ],
                ),
              ],
            ),
          ),
      ],
    );
  }
}
