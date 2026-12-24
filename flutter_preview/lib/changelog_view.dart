import 'dart:async';

import 'package:flutter/material.dart';

import 'core/changelog.dart';
import 'core/l10n.dart';
import 'core/update_auto.dart';
import 'core/update_texts.dart';
import 'core/updater.dart';
import 'core/version_back.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

/// Text of the update window; named placeholders: `updateT('upd_log_new', {'count': 3})`.
String updateT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kUpdateDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// v4.1.4: the change log in a window: versions on the left, their text on the right.
class ChangeLogView extends StatefulWidget {
  const ChangeLogView({
    super.key,
    required this.palette,
    required this.installed,
    required this.upto,
    required this.load,
    this.stored,
    this.releases = const [],
    this.fetch,
    this.goBack,
  });

  final AppPalette palette;
  final String installed;

  /// The version that is offered; everything above [installed] counts as new.
  final String upto;
  final Future<ChangeLog> Function(String upto, List<UpdateInfo> releases) load;

  /// v4.5.6: what the cache holds; shown until [load] has the newest.
  final Future<ChangeLog?> Function(String upto, List<UpdateInfo> releases)? stored;
  final List<UpdateInfo> releases;

  /// v4.6.3: asks GitHub which versions are finished; again every [lookEvery] while one is not.
  final Future<List<UpdateInfo>> Function()? fetch;
  static const lookEvery = Duration(minutes: 3);

  /// v4.6.3: changes to an older version. `say` shows one line next to the button, `''` = press again.
  final Future<void> Function(String version, void Function(String text) say)? goBack;

  @override
  State<ChangeLogView> createState() => _ChangeLogViewState();
}

class _ChangeLogViewState extends State<ChangeLogView> {
  ChangeLog? _log;
  String _words = '';
  String _picked = '';
  final _scroll = ScrollController();
  List<UpdateInfo> _releases = const [];
  String _upto = '', _said = '';
  Timer? _again;

  static const _allNew = 'new';

  @override
  void initState() {
    super.initState();
    _releases = widget.releases;
    _upto = ChangeLogs.newest(_releases, widget.upto);
    _load();
    unawaited(_look());
  }

  void _load() {
    final upto = _upto, releases = _releases;
    widget.stored?.call(upto, releases).then((log) {
      if (mounted && log != null && _log == null) setState(() => _log = log);
    }, onError: (Object _) {}); // then it is loaded
    widget.load(upto, releases).catchError((Object _) {
      return ChangeLog(entries: ChangeLogs.withReleases(const [], releases, upto), english: true, offline: true);
    }).then((log) {
      if (mounted && upto == _upto) setState(() => _log = log);
    });
  }

  /// Marks change by themselves, a version that just came is added.
  Future<void> _look() async {
    final fetch = widget.fetch;
    if (fetch == null) return;
    var found = const <UpdateInfo>[];
    try {
      found = await fetch();
    } catch (_) {} // the marks stay as they are
    if (!mounted) return;
    if (found.isNotEmpty) {
      final before = _upto;
      setState(() {
        _releases = found;
        _upto = ChangeLogs.newest(found, before);
      });
      if (_upto != before || (_log?.entries.isEmpty ?? false)) _load();
    }
    if (_releases.any((r) => r.unfinished)) _again = Timer(ChangeLogView.lookEvery, () => unawaited(_look()));
  }

  Future<void> _goBack(String version) async {
    await widget.goBack!(version, (text) {
      if (mounted) setState(() => _said = text);
    });
  }

  @override
  void dispose() {
    _again?.cancel();
    _scroll.dispose();
    super.dispose();
  }

  void _pick(String what) {
    setState(() => _picked = what);
    if (_scroll.hasClients) _scroll.jumpTo(0);
  }

  bool _isNew(LogEntry e) => AppUpdater.isNewer(e.version, widget.installed);

  @override
  Widget build(BuildContext context) {
    final p = widget.palette;
    final log = _log;
    final muted = TextStyle(color: p.muted, fontSize: 12.5);
    if (log == null) return Center(child: Text(updateT('upd_log_loading'), style: muted));
    final found = [for (final e in log.entries) if (ChangeLogs.matches(e, _words.trim())) e];
    final fresh = found.where(_isNew).toList();
    final rows = <(String, String)>[
      if (fresh.length > 1) (_allNew, updateT('upd_log_new', {'count': fresh.length})),
      for (final e in found)
        (e.version, 'v${e.version}${ChangeLogs.mark(e.version, _releases, widget.installed, updateT)}'),
    ];
    final picked = rows.any((r) => r.$1 == _picked) ? _picked : (rows.isEmpty ? '' : rows.first.$1);
    final shown = picked == _allNew ? fresh : found.where((e) => e.version == picked);
    final lines = ChangeLogs.lines(ChangeLogs.markdown(shown, updateT('upd_log_nothing')));
    final back = widget.goBack != null &&
        VersionBack.possible(picked, widget.installed, [for (final r in _releases) if (r.unfinished) r.version]);
    final note = log.offline ? 'upd_log_offline' : (log.english ? 'upd_log_english' : '');

    final list = Column(children: [
      TextField(
        key: const ValueKey('changelog_search'),
        onChanged: (v) => setState(() => _words = v),
        style: TextStyle(color: p.text, fontSize: 12.5),
        decoration: InputDecoration(
          isDense: true,
          hintText: updateT('upd_log_search'),
          hintStyle: muted,
          prefixIcon: Icon(Icons.search_rounded, size: 17, color: p.muted),
        ),
      ),
      const SizedBox(height: 6),
      Expanded(
        child: ListView.builder(
          key: const ValueKey('changelog_versions'),
          itemCount: rows.length,
          itemBuilder: (_, i) {
            final on = rows[i].$1 == picked;
            return InkWell(
              key: ValueKey('changelog_${rows[i].$1}'),
              borderRadius: BorderRadius.circular(6),
              onTap: () => _pick(rows[i].$1),
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
                decoration: BoxDecoration(
                  color: on ? p.accent.withValues(alpha: 0.16) : null,
                  borderRadius: BorderRadius.circular(6),
                ),
                child: Text(rows[i].$2,
                    style: TextStyle(
                        color: on ? p.accent : p.text, fontSize: 12.5, fontWeight: on ? FontWeight.w700 : FontWeight.w400)),
              ),
            );
          },
        ),
      ),
    ]);
    final text = Container(
      decoration: BoxDecoration(
        border: Border.all(color: p.cardBorder),
        borderRadius: BorderRadius.circular(p.cardRadius),
      ),
      child: rows.isEmpty
          ? Center(
              child: Text(log.entries.isEmpty ? tr('Keine Änderungen für diese Version angegeben.') : updateT('upd_log_empty'),
                  style: muted))
          : SelectionArea(
              child: ListView.builder(
                key: const ValueKey('changelog_text'),
                controller: _scroll,
                padding: const EdgeInsets.fromLTRB(14, 4, 14, 14),
                itemCount: lines.length,
                itemBuilder: (_, i) => _line(p, lines[i]),
              ),
            ),
    );
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Expanded(
        child: LayoutBuilder(builder: (_, box) {
          return Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            SizedBox(width: box.maxWidth < 620 ? box.maxWidth * 0.36 : 230, child: list),
            const SizedBox(width: 12),
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                Expanded(child: text),
                if (back)
                  Padding(
                    padding: const EdgeInsets.only(top: 8),
                    child: Wrap(spacing: 12, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
                      OutlinedButton.icon(
                        key: const ValueKey('version_back'),
                        onPressed: _said.isEmpty ? () => unawaited(_goBack(picked)) : null,
                        icon: const Icon(Icons.history_rounded, size: 17),
                        label: Text(updateT('vb_btn', {'version': picked})),
                      ),
                      if (_said.isNotEmpty) Text(_said, key: const ValueKey('version_back_said'), style: muted),
                    ]),
                  ),
              ]),
            ),
          ]);
        }),
      ),
      if (note.isNotEmpty)
        Padding(padding: const EdgeInsets.only(top: 6), child: Text(updateT(note), style: muted.copyWith(fontSize: 11.5))),
    ]);
  }

  Widget _line(AppPalette p, (String, List<(String, String)>) line) {
    final (kind, spans) = line;
    final (double size, double above) = switch (kind) {
      'h2' => (18, 14),
      'h3' => (14.5, 10),
      'h4' => (13.5, 10),
      'li' => (12.5, 4),
      _ => (12.5, 6),
    };
    final heading = kind.startsWith('h');
    final body = Text.rich(
      TextSpan(children: [
        for (final (text, style) in spans)
          TextSpan(
            text: text,
            style: switch (style) {
              'b' => const TextStyle(fontWeight: FontWeight.w700),
              'i' => const TextStyle(fontStyle: FontStyle.italic),
              'code' => TextStyle(
                  fontFamily: 'Consolas', fontFamilyFallback: const ['DejaVu Sans Mono', 'monospace'], color: p.accentSecondary),
              _ => null,
            },
          ),
      ]),
      style: TextStyle(
        color: kind == 'h2' ? p.accent : p.text,
        fontSize: size,
        height: 1.45,
        fontWeight: heading ? FontWeight.w700 : FontWeight.w400,
      ),
    );
    return Padding(
      padding: EdgeInsetsDirectional.only(top: above, start: kind == 'li' ? 8 : 0),
      child: kind != 'li'
          ? body
          : Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text('•  ', style: TextStyle(color: p.accent, fontSize: size, height: 1.45)),
              Expanded(child: body),
            ]),
    );
  }
}

/// v4.2.0: always visible, as far as they change something; all others are behind "Advanced".
const _basicOptions = [
  'update_mode', 'update_check_start', 'update_check_plan', 'update_check_every', 'update_check_unit', //
  'update_unfinished',
];
const _optionHints = {'update_mode': 'update_mode_hint', 'update_check_plan': 'update_check_plan_hint', 'update_check_unit': 'update_check_unit_hint'};

/// v4.1.4: the options for updates and the change log.
class UpdateOptionsBox extends StatefulWidget {
  const UpdateOptionsBox(
      {super.key,
      required this.palette,
      required this.options,
      required this.onChanged,
      this.checkUpdates = true,
      this.onCheckUpdates,
      this.permission});

  final AppPalette palette;
  final Map<String, Object> options;
  final ValueChanged<Map<String, Object>> onChanged;

  /// Only asked at the level "off": still look and tell about new versions? (`check_updates`)
  final bool checkUpdates;
  final ValueChanged<bool>? onCheckUpdates;
  final Widget? permission;

  @override
  State<UpdateOptionsBox> createState() => _UpdateOptionsBoxState();
}

class _UpdateOptionsBoxState extends State<UpdateOptionsBox> {
  bool _open = false;

  void _set(String key, Object value) => widget.onChanged(AppUpdater.normalize({...widget.options, key: value}));

  Widget _choice(String key, Map<String, String> items) {
    final p = widget.palette;
    final value = '${widget.options[key]}';
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 5),
      child: DropdownButtonFormField<String>(
        key: ValueKey('$key $value'),
        initialValue: items.containsKey(value) ? value : items.keys.first,
        isExpanded: true,
        dropdownColor: p.surface,
        style: TextStyle(color: p.text, fontSize: 12.5),
        decoration: InputDecoration(isDense: true, labelText: updateT(key)),
        items: [
          for (final MapEntry(key: v, value: text) in items.entries)
            DropdownMenuItem(value: v, child: Text(text, overflow: TextOverflow.ellipsis)),
        ],
        onChanged: (v) => _set(key, v ?? items.keys.first),
      ),
    );
  }

  Widget _number(String key) {
    final p = widget.palette;
    final (low, high) = kUpdateLimits[key]!;
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Row(children: [
        SizedBox(
          width: 84,
          child: TextFormField(
            key: ValueKey(key),
            initialValue: '${widget.options[key]}',
            keyboardType: TextInputType.number,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: InputDecoration(isDense: true, helperText: '$low–$high', helperStyle: TextStyle(color: p.muted, fontSize: 10)),
            onChanged: (v) {
              final n = int.tryParse(v.trim());
              if (n != null && n >= low && n <= high) _set(key, n);
            },
          ),
        ),
        const SizedBox(width: 10),
        Expanded(child: Text(updateT(key), style: TextStyle(color: p.text, fontSize: 12))),
      ]),
    );
  }

  Widget _switch(String key, String text, bool value, ValueChanged<bool> onChanged) {
    final p = widget.palette;
    return SwitchListTile(
      key: ValueKey(key),
      contentPadding: EdgeInsets.zero,
      dense: true,
      activeThumbColor: p.accent,
      value: value,
      onChanged: onChanged,
      title: Text(text, style: TextStyle(color: p.text, fontSize: 12.5)),
    );
  }

  List<Widget> _option(String key) {
    final hint = _optionHints[key], choices = kUpdateChoices[key];
    return [
      if (key == 'update_log_language')
        _choice(key, {'': updateT('update_log_language_app'), ...L10n.languageNames})
      else if (choices != null)
        _choice(key, {for (final c in choices) c: updateT('${key}_$c')})
      else if (kUpdateDefaults[key] is bool)
        _switch(key, updateT(key), widget.options[key] == true, (v) => _set(key, v))
      else
        _number(key),
      if (hint != null)
        Padding(
          padding: const EdgeInsets.only(bottom: 6),
          child: Text(updateT(hint), style: TextStyle(color: widget.palette.muted, fontSize: 11.5)),
        ),
    ];
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.palette, off = widget.options['update_mode'] == kUpdateOff;
    bool fits(String key) => updateFits(key, widget.options, looking: !off || widget.checkUpdates);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      for (final key in _basicOptions)
        if (fits(key)) ...[
          ..._option(key),
          if (key == 'update_mode') ...[
            if (off && widget.onCheckUpdates != null)
              _switch('check_updates_switch', updateT('check_updates_only'), widget.checkUpdates, widget.onCheckUpdates!),
            ?widget.permission,
          ],
        ],
      TextButton.icon(
        key: const ValueKey('updates_advanced'),
        onPressed: () => setState(() => _open = !_open),
        icon: Icon(_open ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_open) ...[
        for (final key in kUpdateDefaults.keys)
          if (!_basicOptions.contains(key) && fits(key)) ..._option(key),
      ],
    ]);
  }
}
