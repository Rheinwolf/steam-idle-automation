import 'package:flutter/material.dart';

import 'core/free_filter.dart';
import 'core/free_filter_texts.dart';
import 'core/l10n.dart';
import 'core/store_search.dart';
import 'theme.dart';

/// `tr()` for the fine-filter texts; named placeholders as in the Python app.
String ffT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kFfDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// One tag for what was typed: the exact name (or #id), else the shortest name containing it.
int? ffPickTag(SsTagNames tags, String word) {
  final hits = tags.findTags(word).toList();
  if (hits.isEmpty) return null;
  final w = word.trim().toLowerCase();
  int rank(int id) => tags.tagName(id).toLowerCase().startsWith(w) ? 0 : 1;
  hits.sort((a, b) {
    var c = rank(a).compareTo(rank(b));
    if (c == 0) c = tags.tagName(a).length.compareTo(tags.tagName(b).length);
    return c != 0 ? c : a.compareTo(b);
  });
  return hits.first;
}

/// What is set, in one line ('' = nothing).
String ffSummary(Map<String, Object> o, SsTagNames tags) {
  String names(String key) => (o[key]! as List<int>).map(tags.tagName).join(', ');
  bool some(String key) => (o[key]! as List<int>).isNotEmpty;
  return [
    if (o['free_min_rating'] != 0) ffT('ff_sum_rating', {'n': o['free_min_rating']}),
    if (o['free_min_reviews'] != 0) ffT('ff_sum_reviews', {'n': o['free_min_reviews']}),
    if (some('free_tags_include')) ffT('ff_sum_tags', {'names': names('free_tags_include')}),
    if (some('free_tags_exclude')) ffT('ff_sum_not', {'names': names('free_tags_exclude')}),
    if (some('free_languages'))
      ffT('ff_sum_languages', {'names': (o['free_languages']! as List<int>).map((i) => kFfLanguages[i]).join(', ')}),
  ].join(' · ');
}

/// The "Fine filter" box of the Free Packages tab (v3.9.4). It only edits [options]
/// (normalized `free_*` keys) and hands every change to [onChanged].
class FreeFilterBox extends StatefulWidget {
  const FreeFilterBox({
    super.key,
    required this.palette,
    required this.options,
    required this.tags,
    required this.onChanged,
    this.status = '',
    this.onOpened,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final SsTagNames tags;
  final ValueChanged<Map<String, Object>> onChanged;
  final String status;
  final VoidCallback? onOpened;

  @override
  State<FreeFilterBox> createState() => _FreeFilterBoxState();
}

class _FreeFilterBoxState extends State<FreeFilterBox> {
  static const _numbers = ['free_min_rating', 'free_min_reviews', 'free_pause_resume_minutes'];
  static const _tagKeys = ['free_tags_include', 'free_tags_exclude'];

  final Map<String, TextEditingController> _ctrl = {
    for (final k in [..._numbers, ..._tagKeys]) k: TextEditingController(),
  };
  final Map<String, FocusNode> _focus = {};
  final Map<String, String> _written = {}; // what this box put into a field itself
  String _tagProblem = '';

  AppPalette get p => widget.palette;
  Map<String, Object> get o => widget.options;
  bool get _open => o['free_refine_open'] == true;

  @override
  void initState() {
    super.initState();
    for (final k in _ctrl.keys) {
      _focus[k] = FocusNode()
        ..addListener(() {
          if (!_focus[k]!.hasFocus) _commit(k);
        });
    }
    _fill();
    if (_open) WidgetsBinding.instance.addPostFrameCallback((_) => widget.onOpened?.call());
  }

  @override
  void didUpdateWidget(FreeFilterBox old) {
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

  String _shown(String key) =>
      _numbers.contains(key) ? '${o[key]}' : (o[key]! as List<int>).map(widget.tags.tagName).join(', ');

  /// Options -> fields; the field being typed in is left alone.
  void _fill() {
    _ctrl.forEach((k, c) {
      final text = _shown(k);
      if (!(_focus[k]?.hasFocus ?? false) && c.text != text) _write(k, text);
    });
  }

  void _write(String key, String text) => _ctrl[key]!.text = _written[key] = text;

  void _set(Map<String, Object> patch) => widget.onChanged(ffNormalize({...o, ...patch}));

  void _commit(String key) {
    if (!mounted) return;
    final text = _ctrl[key]!.text;
    // untouched: keep the IDs, their names may still be missing (Enter also ends the focus)
    if (text == _shown(key) || text == _written[key]) return;
    if (_numbers.contains(key)) {
      final n = num.tryParse(text.replaceAll(',', '.').trim());
      _write(key, '${ffNormalize({...o, key: n ?? 0})[key]}');
      _set({key: n ?? 0});
      return;
    }
    final ids = <int>[];
    var problem = '';
    for (final part in text.split(',')) {
      if (part.trim().isEmpty) continue;
      final id = ffPickTag(widget.tags, part);
      if (id == null) {
        problem = ffT('ff_tag_unknown', {'name': part.trim()});
      } else {
        ids.add(id);
      }
    }
    final next = ffNormalize({...o, key: ids});
    _write(key, (next[key]! as List<int>).map(widget.tags.tagName).join(', '));
    setState(() => _tagProblem = problem);
    widget.onChanged(next);
  }

  void _toggleId(String key, int id) {
    final ids = {...o[key]! as List<int>};
    if (!ids.remove(id)) ids.add(id);
    _focus[key]?.unfocus();
    _set({key: ids.toList()});
  }

  TextStyle get _label => TextStyle(color: p.muted, fontSize: 11.5);
  TextStyle get _text => TextStyle(color: p.text, fontSize: 11.5);

  Widget _field(String key, double width) => SizedBox(
        width: width,
        height: 30,
        child: TextField(
          key: ValueKey('ff_$key'),
          controller: _ctrl[key],
          focusNode: _focus[key],
          keyboardType: _numbers.contains(key) ? TextInputType.number : null,
          style: _text,
          decoration: const InputDecoration(
            isDense: true,
            border: OutlineInputBorder(),
            contentPadding: EdgeInsets.symmetric(horizontal: 8, vertical: 7),
          ),
          onSubmitted: (_) => _commit(key),
          onTapOutside: (_) => _focus[key]!.unfocus(),
        ),
      );

  /// Label and control stay together when the line wraps.
  Widget _pair(String text, Widget control) => Row(
        mainAxisSize: MainAxisSize.min,
        children: [Flexible(child: Text(ffT(text), style: _label)), const SizedBox(width: 6), control],
      );

  Widget _check(String key, String text) => InkWell(
        key: ValueKey('ff_$key'),
        borderRadius: BorderRadius.circular(6),
        onTap: () => _set({key: o[key] != true}),
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 3),
          child: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              Icon(o[key] == true ? Icons.check_box_rounded : Icons.check_box_outline_blank_rounded,
                  size: 15, color: o[key] == true ? p.accent : p.muted),
              const SizedBox(width: 5),
              Flexible(child: Text(ffT(text), style: _text)),
            ],
          ),
        ),
      );

  Widget _mode(String key) => DropdownButtonHideUnderline(
        child: DropdownButton<String>(
          key: ValueKey('ff_$key'),
          value: '${o[key]}',
          isDense: true,
          dropdownColor: p.surface,
          style: _text,
          items: [
            DropdownMenuItem(value: 'any', child: Text(ffT('ff_mode_any'))),
            DropdownMenuItem(value: 'all', child: Text(ffT('ff_mode_all'))),
          ],
          onChanged: (v) => _set({key: v ?? 'any'}),
        ),
      );

  /// A button with a list of check marks; it stays open while you pick.
  Widget _pick(String key, String label, Map<int, String> choices) {
    final chosen = (o[key]! as List<int>).toSet();
    return MenuAnchor(
      style: MenuStyle(
        backgroundColor: WidgetStatePropertyAll(p.surface),
        maximumSize: const WidgetStatePropertyAll(Size(320, 380)),
      ),
      menuChildren: [
        for (final e in choices.entries)
          CheckboxMenuButton(
            closeOnActivate: false,
            value: chosen.contains(e.key),
            onChanged: (_) => _toggleId(key, e.key),
            child: Text(e.value, style: _text),
          ),
      ],
      builder: (ctx, menu, _) => OutlinedButton(
        key: ValueKey('ff_pick_$key'),
        style: OutlinedButton.styleFrom(
          visualDensity: VisualDensity.compact,
          padding: const EdgeInsets.symmetric(horizontal: 10),
          side: BorderSide(color: p.cardBorder),
        ),
        onPressed: () => menu.isOpen ? menu.close() : menu.open(),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 320),
          child: Text('$label ▾', style: _text, maxLines: 1, overflow: TextOverflow.ellipsis),
        ),
      ),
    );
  }

  Widget _tagPick(String key) {
    final t = widget.tags;
    final chosen = o[key]! as List<int>;
    final ids = {...chosen, ...kFfPopularTags.where(t.tags.containsKey)}.toList()
      ..sort((a, b) => t.tagName(a).toLowerCase().compareTo(t.tagName(b).toLowerCase()));
    return _pick(key, ffT('ff_tags_pick'), {for (final i in ids) i: t.tagName(i)});
  }

  Widget _languagePick() {
    final names = [for (final i in o['free_languages']! as List<int>) kFfLanguages[i]!];
    final label = names.isEmpty
        ? ffT('ff_languages_any')
        : (names.length <= 3 ? names.join(', ') : '${names.take(3).join(', ')} +${names.length - 3}');
    final all = kFfLanguages.entries.toList()
      ..sort((a, b) => a.value.toLowerCase().compareTo(b.value.toLowerCase()));
    return _pick('free_languages', label, Map.fromEntries(all));
  }

  Widget _line(String title, List<Widget> children) => Padding(
        padding: const EdgeInsets.only(top: 5),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            SizedBox(
              width: 104,
              child: Padding(
                padding: const EdgeInsets.only(top: 6, right: 6),
                child: Text(ffT(title), style: _label.copyWith(fontWeight: FontWeight.w700)),
              ),
            ),
            Expanded(
              child: Wrap(
                spacing: 12,
                runSpacing: 5,
                crossAxisAlignment: WrapCrossAlignment.center,
                children: children,
              ),
            ),
          ],
        ),
      );

  @override
  Widget build(BuildContext context) {
    final summary = ffSummary(o, widget.tags);
    final status = _tagProblem.isNotEmpty ? _tagProblem : widget.status;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        InkWell(
          key: const ValueKey('ff_toggle'),
          borderRadius: BorderRadius.circular(6),
          onTap: () {
            _set({'free_refine_open': !_open});
            if (!_open) widget.onOpened?.call();
          },
          child: Padding(
            padding: const EdgeInsets.symmetric(vertical: 3),
            child: Row(
              children: [
                Icon(_open ? Icons.expand_more_rounded : Icons.chevron_right_rounded, size: 17, color: p.muted),
                Text(ffT('ff_title'), style: _label.copyWith(fontWeight: FontWeight.w700)),
                const SizedBox(width: 6),
                Flexible(
                  child: Text(summary.isEmpty ? ffT('ff_none') : summary,
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: summary.isEmpty ? _label : _text.copyWith(color: p.accent, fontWeight: FontWeight.w600)),
                ),
              ],
            ),
          ),
        ),
        if (status.isNotEmpty) Text(status, style: TextStyle(color: p.warning, fontSize: 11)),
        if (_open) ...[
          _line('ff_rating', [
            _pair('ff_rating_min', _field('free_min_rating', 56)),
            _pair('ff_reviews_min', _field('free_min_reviews', 80)),
            _check('free_keep_unrated', 'ff_keep_unrated'),
            _check('free_rating_from_base', 'ff_rating_from_base'),
          ]),
          _line('ff_tags', [
            _pair('ff_tags_want', _field('free_tags_include', 210)),
            _tagPick('free_tags_include'),
            _mode('free_tags_mode'),
            _pair('ff_tags_not', _field('free_tags_exclude', 210)),
            _tagPick('free_tags_exclude'),
            Text(ffT('ff_tags_hint'), style: _label.copyWith(fontSize: 11)),
          ]),
          _line('ff_languages', [
            _languagePick(),
            _mode('free_languages_mode'),
            _check('free_language_audio', 'ff_language_audio'),
          ]),
          _line('ff_other', [
            _check('free_keep_unknown', 'ff_keep_unknown'),
            _check('free_playtest_request', 'ff_playtest_request'),
          ]),
          _line('ff_pause', [
            _check('free_pause_when_playing', 'ff_pause_when'),
            _pair('ff_pause_resume', _field('free_pause_resume_minutes', 56)),
            TextButton(
              key: const ValueKey('ff_reset'),
              onPressed: () {
                setState(() => _tagProblem = '');
                _set({for (final k in kFfFilterKeys) k: kFfDefaults[k]!});
              },
              child: Text(ffT('ff_reset'), style: const TextStyle(fontSize: 11.5)),
            ),
          ]),
        ],
      ],
    );
  }
}
