import 'dart:async';

import 'package:flutter/material.dart';

import 'core/cache_dir.dart';
import 'core/cache_manager.dart' show describeBytes;
import 'core/eta.dart' show EtaEngine;
import 'core/l10n.dart';
import 'core/store_picture_texts.dart';
import 'core/store_pictures.dart';
import 'core/unlock_pacing.dart' show UnlockPacing;
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

String _count(int n) => '$n'.replaceAllMapped(RegExp(r'\B(?=(\d{3})+$)'), (_) => '\u202f');
String _clock(int unix) {
  final t = unix == 0 ? DateTime.now() : DateTime.fromMillisecondsSinceEpoch(unix * 1000);
  return '${'${t.hour}'.padLeft(2, '0')}:${'${t.minute}'.padLeft(2, '0')}';
}

/// What the archive is doing, in one line.
String storePictureState(PicStatus s) {
  final text = storePictureT('spic_st_${s.state}', {'time': _clock(s.until), 'detail': s.detail});
  if (s.detail.isNotEmpty && (s.state == PicState.steam || s.state == PicState.offline)) return '$text (${s.detail})';
  if (s.state != PicState.running) return text;
  return [
    text,
    storePictureT('spic_progress',
        {'done': _count(s.done), 'total': _count(s.total), 'percent': s.total == 0 ? 0 : 100 * s.done ~/ s.total}),
    if (s.rate >= 0.5)
      storePictureT('spic_rate', {'rate': s.rate.round(), 'time': EtaEngine.formatDuration(s.seconds)}),
  ].join(' · ');
}

/// The question before the start; `question` false = nothing to ask, only to say.
({String text, bool question}) storePictureQuestion(PicEstimate e, Map<String, Object> options) {
  if (e.error == PicState.catalogOff) return (text: storePictureT('spic_need_catalog'), question: true);
  if (e.error == PicState.steam || e.error == PicState.offline) {
    return (text: storePictureT('spic_test_failed', {'detail': e.detail.isEmpty ? '?' : e.detail}), question: false);
  }
  if (e.error.isNotEmpty) return (text: storePictureT('spic_st_${e.error}', {'time': _clock(0)}), question: false);
  if (e.count == 0) return (text: storePictureT('spic_nothing'), question: false);
  final least = options['spic_min_free_gb']! as int;
  final text = storePictureT('spic_ask', {
    'count': _count(e.count),
    'size': describeBytes(e.size),
    'time': EtaEngine.formatDuration(e.seconds),
    'sample': e.sample,
    'free': e.free < 0 ? '?' : describeBytes(e.free),
  });
  final tight = e.free >= 0 && e.free < e.size + least * kGb;
  return (text: tight ? '${storePictureT('spic_tight', {'free': least})}\n\n$text' : text, question: true);
}

/// v4.1.7, inside the cache card: the pictures of the whole Steam store.
class StorePicturesCard extends StatefulWidget {
  const StorePicturesCard({
    super.key,
    required this.palette,
    required this.options,
    required this.pictures,
    required this.changed,
    required this.confirm,
    required this.say,
    required this.catalogOn,
    required this.onChanged,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final StorePictures pictures;
  final Listenable changed; // a new status of [pictures]
  final Future<bool> Function(String title, String text, {bool danger}) confirm;
  final void Function(String text) say;
  final Future<bool> Function() catalogOn; // switches the Steam catalog on; false = not possible
  final ValueChanged<Map<String, Object>> onChanged;

  @override
  State<StorePicturesCard> createState() => _StorePicturesCardState();
}

class _StorePicturesCardState extends State<StorePicturesCard> {
  bool _advanced = false, _busy = false;
  late final Map<String, TextEditingController> _text = {
    for (final k in [...kStorePictureLimits.keys, 'spic_folder']) k: TextEditingController(text: '${widget.options[k]}'),
  };

  AppPalette get p => widget.palette;
  Map<String, Object> get o => widget.options;

  @override
  void initState() {
    super.initState();
    unawaited(widget.pictures.count());
  }

  @override
  void dispose() {
    for (final c in _text.values) {
      c.dispose();
    }
    super.dispose();
  }

  void _set(Map<String, Object> values) => widget.onChanged(normalizeStorePictures({...o, ...values}));

  /// Text fields count when they are left or Enter is pressed.
  void _commit(String key) {
    final text = _text[key]!.text.trim();
    final Object value = key == 'spic_folder' ? text : int.tryParse(text) ?? o[key]!;
    if (key == 'spic_folder' && text.isNotEmpty && CacheDir.check(text) == null) {
      widget.say(tr('{0} geht nicht als Cache-Ordner (Systemordner oder kein vollständiger Pfad). Der Cache-Ordner bleibt, wie er war. Nimm einen Ordner in deinem Benutzerordner, im Programmordner oder auf einem anderen Laufwerk.', [text]));
      _text[key]!.text = '${o[key]}';
      return;
    }
    final next = normalizeStorePictures({...o, key: value});
    _text[key]!.text = '${next[key]}';
    if (next[key] != o[key]) widget.onChanged(next);
  }

  Future<void> _start() async {
    setState(() => _busy = true);
    try {
      final e = await widget.pictures.estimate();
      if (!mounted) return;
      final (:text, :question) = storePictureQuestion(e, o);
      if (!question) {
        widget.say(text);
        if (e.error.isEmpty) _set({'spic_on': true, 'spic_paused': false}); // new store pages are still added later
        return;
      }
      if (!await widget.confirm(storePictureT('spic_title'), text)) return;
      if (e.error == PicState.catalogOff && !await widget.catalogOn()) return;
      _set({'spic_on': true, 'spic_paused': false});
    } catch (e) {
      widget.say('$e');
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  Future<void> _delete() async {
    final s = widget.pictures.status;
    final text = storePictureT('spic_delete_ask', {'files': _count(s.files), 'size': describeBytes(s.size)});
    if (!await widget.confirm(storePictureT('spic_title'), text, danger: true)) return;
    _set({'spic_on': false, 'spic_paused': false});
    if (mounted) setState(() => _busy = true);
    try {
      await widget.pictures.delete();
      widget.say(storePictureT('spic_deleted'));
    } catch (e) {
      widget.say('$e');
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  Widget _switch(String key) => SwitchListTile(
        key: ValueKey(key),
        contentPadding: EdgeInsets.zero,
        dense: true,
        activeThumbColor: p.accent,
        value: o[key] == true,
        onChanged: (v) => _set({key: v}),
        title: Text(storePictureT(key), style: TextStyle(color: p.text, fontSize: 12.5)),
      );

  Widget _choice(String key) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 6),
        child: DropdownButtonFormField<String>(
          key: ValueKey('$key ${o[key]}'),
          initialValue: '${o[key]}',
          isExpanded: true,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12.5),
          decoration: InputDecoration(isDense: true, labelText: storePictureT(key)),
          items: [
            for (final v in kStorePictureChoices[key]!)
              DropdownMenuItem(value: v, child: Text(storePictureT('${key}_$v'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => _set({key: v ?? o[key]!}),
        ),
      );

  Widget _field(String key, {String? label}) => Focus(
        onFocusChange: (has) => has ? null : _commit(key),
        child: TextField(
          key: ValueKey(key),
          controller: _text[key],
          keyboardType: label == null ? TextInputType.number : TextInputType.text,
          style: TextStyle(color: p.text, fontSize: 12.5),
          decoration: InputDecoration(isDense: true, labelText: label),
          onSubmitted: (_) => _commit(key),
        ),
      );

  Widget _number(String key) {
    const says = {'spic_parallel', 'spic_per_second', 'qt_pic_memory_mb'}; // the label names the value itself
    final label = storePictureT(key);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Row(children: [
        SizedBox(width: 84, child: _field(key)),
        const SizedBox(width: 10),
        Expanded(
          child: Text(
            says.contains(key)
                ? label
                : paceT('pace_rec',
                    {'label': label, 'value': UnlockPacing.formatNumber(kStorePictureDefaults[key]! as num)}),
            style: TextStyle(color: p.text, fontSize: 12),
          ),
        ),
      ]),
    );
  }

  Widget _button(String key, IconData icon, VoidCallback? press, {Color? color}) => OutlinedButton.icon(
        key: ValueKey(key),
        onPressed: press,
        style: OutlinedButton.styleFrom(foregroundColor: color ?? p.accent, side: BorderSide(color: p.cardBorder)),
        icon: Icon(icon, size: 15),
        label: Text(storePictureT(key), style: const TextStyle(fontSize: 12)),
      );

  Widget _state() {
    final s = widget.pictures.status, on = o['spic_on'] == true, paused = o['spic_paused'] == true;
    final small = TextStyle(color: p.accentSecondary, fontSize: 12);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Wrap(spacing: 8, runSpacing: 8, children: [
        if (!on) _button('spic_start', Icons.download_rounded, _busy ? null : _start),
        if (on && !paused) _button('spic_pause', Icons.pause_rounded, () => _set({'spic_paused': true})),
        if (on && paused) _button('spic_resume', Icons.play_arrow_rounded, () => _set({'spic_paused': false})),
        if (on)
          _button('spic_stop', Icons.close_rounded, () => _set({'spic_on': false, 'spic_paused': false}),
              color: p.muted),
        if (s.files > 0)
          _button('spic_delete', Icons.delete_sweep_rounded, _busy ? null : _delete, color: p.warning),
      ]),
      if (on && s.total > 0)
        Padding(
          padding: const EdgeInsets.only(top: 8),
          child: LinearProgressIndicator(
              value: s.done / s.total, minHeight: 4, color: p.accent, backgroundColor: p.cardBorder),
        ),
      if (_busy || on)
        Padding(
          padding: const EdgeInsets.only(top: 6),
          child: Text(_busy ? storePictureT('spic_measuring') : storePictureState(s),
              key: const ValueKey('spic_line'), style: small),
        ),
      if (s.files > 0)
        Padding(
          padding: const EdgeInsets.only(top: 4),
          child: Text(storePictureT('spic_state', {'files': _count(s.files), 'size': describeBytes(s.size)}),
              key: const ValueKey('spic_disk'), style: small),
        ),
    ]);
  }

  @override
  Widget build(BuildContext context) {
    final muted = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    final store = o['spic_scope'] == 'store';
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(storePictureT('spic_title'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
      const SizedBox(height: 4),
      Text(storePictureT('spic_hint'), style: muted),
      _choice('spic_scope'),
      _choice('spic_size'),
      _number('spic_cap_gb'),
      const SizedBox(height: 4),
      ListenableBuilder(listenable: widget.changed, builder: (_, _) => _state()),
      TextButton.icon(
        key: const ValueKey('spic_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      _switch('pic_store_lists'),
      if (_advanced) ...[
        _field('spic_folder', label: storePictureT('spic_folder')),
        const SizedBox(height: 4),
        Text(widget.pictures.folder, style: muted),
        if (store) ...[
          for (final k in [...kStorePictureKinds, 'spic_soon']) _switch(k),
          _number('spic_min_reviews'),
        ],
        _choice('spic_when'),
        if (o['spic_when'] == 'window') ...[_number('spic_from_hour'), _number('spic_to_hour')],
        _switch('spic_pause_playing'),
        for (final k in const [
          'spic_min_free_gb', 'spic_parallel', 'spic_per_second', 'spic_mbit', 'spic_refresh_days', 'qt_pic_memory_mb',
        ])
          _number(k),
      ],
    ]);
  }
}
