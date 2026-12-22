import 'package:flutter/material.dart';

import 'core/family.dart';
import 'core/other_device.dart' show odParseNames;
import 'core/unlock_pacing.dart' show UnlockPacing;
import 'models.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

const Map<String, String> _switches = {
  'family_enabled': 'fam_enabled',
  'include_family': 'include_family',
  'family_show_all': 'fam_show_all',
  'family_owner_column': 'fam_owner_column',
  'family_idle': 'fam_idle',
  'family_achievements': 'fam_achievements',
  'family_playtime': 'fam_playtime',
};
const Map<String, String> _numbers = {
  'family_quiet_days': 'fam_quiet',
  'family_max_parallel': 'fam_max_parallel',
  'family_min_copies': 'fam_min_copies',
  'family_guard_own_days': 'fam_guard_own',
  'family_refresh_hours': 'fam_refresh_hours',
};
const Map<String, String> _hints = {
  'family_idle': 'fam_idle_hint',
  'family_achievements': 'fam_achievements_hint',
  'family_quiet_days': 'fam_quiet_hint',
};

/// v4.1.2, settings card 17: the Steam family, its members and when borrowed games run (read only).
class FamilyCard extends StatefulWidget {
  const FamilyCard({
    super.key,
    required this.palette,
    required this.options,
    required this.games,
    required this.busy,
    required this.onChanged,
    required this.onRefresh,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final List<PreviewGame> games;
  final bool busy;
  final ValueChanged<Map<String, Object>> onChanged;
  final VoidCallback onRefresh;

  @override
  State<FamilyCard> createState() => _FamilyCardState();
}

class _FamilyCardState extends State<FamilyCard> {
  bool _advanced = false;

  /// Text fields count when they are left or Enter is pressed: a half typed "1" of "14" must not start games.
  late final Map<String, TextEditingController> _text = {
    for (final k in [..._numbers.keys, 'family_skip_members']) k: TextEditingController(text: _shown(k)),
  };

  AppPalette get p => widget.palette;

  String _shown(String key) {
    final v = widget.options[key]!;
    return v is List ? v.join(', ') : '$v';
  }

  @override
  void dispose() {
    for (final c in _text.values) {
      c.dispose();
    }
    super.dispose();
  }

  void _set(String key, Object value) => widget.onChanged(normalizeFamily({...widget.options, key: value}));

  void _commit(String key) {
    final text = _text[key]!.text.trim();
    final Object? value = key == 'family_skip_members' ? odParseNames(text) : int.tryParse(text);
    final next = value == null ? widget.options : normalizeFamily({...widget.options, key: value});
    final shown = next[key]!;
    _text[key]!.text = shown is List ? shown.join(', ') : '$shown';
    if ('$shown' != '${widget.options[key]}') widget.onChanged(next);
  }

  Widget _note(String text, {Color? color}) => Padding(
        padding: const EdgeInsets.only(bottom: 6),
        child: Text(text, style: TextStyle(color: color ?? p.muted, fontSize: 11.5, height: 1.35)),
      );

  Widget _heading(String key) => Padding(
        padding: const EdgeInsets.only(top: 12, bottom: 4),
        child: Text(famT(key), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
      );

  Widget _switch(String key) => Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        SwitchListTile(
          key: ValueKey(key),
          contentPadding: EdgeInsets.zero,
          dense: true,
          activeThumbColor: p.accent,
          value: widget.options[key] == true,
          onChanged: (v) => _set(key, v),
          title: Text(famT(_switches[key]!), style: TextStyle(color: p.text, fontSize: 12.5)),
        ),
        if (_hints.containsKey(key)) _note(famT(_hints[key]!)),
      ]);

  Widget _field(String key, {bool number = true}) => Focus(
        onFocusChange: (has) => has ? null : _commit(key),
        child: TextField(
          key: ValueKey(key),
          controller: _text[key],
          keyboardType: number ? TextInputType.number : TextInputType.text,
          style: TextStyle(color: p.text, fontSize: 12.5),
          decoration: InputDecoration(
              isDense: true,
              labelText: number ? null : famT('fam_skip_members'),
              helperText: number ? null : famT('fam_skip_members_hint')),
          onSubmitted: (_) => _commit(key),
        ),
      );

  Widget _number(String key) => Padding(
        padding: const EdgeInsets.only(top: 4, bottom: 6),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(children: [
            SizedBox(width: 84, child: _field(key)),
            const SizedBox(width: 10),
            Expanded(
              child: Text(
                paceT('pace_rec', {
                  'label': famT(_numbers[key]!),
                  'value': UnlockPacing.formatNumber(kFamilyDefaults[key]! as num),
                }),
                style: TextStyle(color: p.text, fontSize: 12),
              ),
            ),
          ]),
          if (_hints.containsKey(key)) ...[const SizedBox(height: 4), _note(famT(_hints[key]!))],
        ]),
      );

  Widget _table(List<FamRow> rows) {
    Text cell(String s, {bool head = false}) =>
        Text(s, style: TextStyle(color: head ? p.muted : p.text, fontSize: 11.5, fontWeight: head ? FontWeight.w700 : null));
    return SingleChildScrollView(
      scrollDirection: Axis.horizontal,
      child: DataTable(
        key: const ValueKey('family_table'),
        headingRowHeight: 30,
        dataRowMinHeight: 28,
        dataRowMaxHeight: 30,
        horizontalMargin: 0,
        columnSpacing: 20,
        columns: [
          for (final (i, c) in const ['name', 'role', 'owned', 'shared', 'only', 'borrowed'].indexed)
            DataColumn(label: cell(famT('fam_col_$c'), head: true), numeric: i > 1),
        ],
        rows: [
          for (final r in rows)
            DataRow(cells: [
              DataCell(cell(r.me ? '${r.member.label} (${famT('fam_me')})' : r.member.label)),
              DataCell(cell(r.member.role.isEmpty ? '' : famT('fam_role_${r.member.role}'))),
              for (final n in [r.owned, r.shared, r.only, r.borrowed]) DataCell(cell('$n')),
            ]),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final on = widget.options['family_enabled'] == true;
    final rows = Family.share?.rows() ?? const <FamRow>[];
    final unshared = Family.notSharedText();
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      _note(famT('fam_hint')),
      _switch('family_enabled'),
      if (on) ...[
        _note(Family.about(widget.games), color: p.accent),
        if (rows.isNotEmpty) _table(rows),
        TextButton.icon(
          key: const ValueKey('family_refresh'),
          onPressed: widget.busy ? null : widget.onRefresh,
          icon: Icon(Icons.sync_rounded, color: p.accent, size: 18),
          label: Text(famT('fam_refresh'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
        if (unshared.isNotEmpty) _note(unshared),
        _note(famT('fam_limits')),
        _heading('fam_section_show'),
        for (final k in const ['include_family', 'family_show_all', 'family_owner_column']) _switch(k),
        _heading('fam_section_run'),
        _switch('family_idle'),
        _switch('family_achievements'),
        _number('family_quiet_days'),
        _number('family_max_parallel'),
        TextButton.icon(
          key: const ValueKey('family_advanced'),
          onPressed: () => setState(() => _advanced = !_advanced),
          icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
          label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
        if (_advanced) ...[
          _number('family_min_copies'),
          Padding(padding: const EdgeInsets.only(bottom: 8), child: _field('family_skip_members', number: false)),
          _number('family_guard_own_days'),
          _switch('family_playtime'),
          _number('family_refresh_hours'),
        ],
      ],
    ]);
  }
}
