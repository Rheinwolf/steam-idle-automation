import 'package:flutter/material.dart';

import 'core/eta.dart' show EtaEngine;
import 'core/l10n.dart';
import 'core/packages_texts.dart';
import 'core/steam_packages.dart';
import 'core/unlock_pacing.dart' show UnlockPacing;
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

String _num(int n) =>
    '$n'.replaceAllMapped(RegExp(r'(?<=\d)(?=(\d{3})+$)'), (_) => L10n.thousandsSeparator);

String _two(int v) => '$v'.padLeft(2, '0');
DateTime _time(double stamp) => DateTime.fromMillisecondsSinceEpoch((stamp * 1000).round());

String _day(double stamp) {
  if (stamp <= 0) return packagesT('pk_never');
  final d = _time(stamp);
  return '${d.year}-${_two(d.month)}-${_two(d.day)} ${_two(d.hour)}:${_two(d.minute)}';
}

/// What the catalog is doing, one line.
String packagesState(PkStatus s) {
  if (s.state == PkState.running) {
    final total = s.total < 1 ? 1 : s.total, done = s.done > total ? total : s.done;
    return packagesT('pk_running', {
      'phase': packagesT('pk_ph_${s.phase.isEmpty ? kPkListed : s.phase}'),
      'done': _num(done),
      'total': _num(total),
      'percent': 100 * done ~/ total,
      'left': s.seconds > 0 ? EtaEngine.formatDuration(s.seconds) : '…',
    });
  }
  if (s.state == PkState.waiting) {
    final d = _time(s.until);
    return packagesT('pk_st_waiting', {'error': s.error, 'when': '${_two(d.hour)}:${_two(d.minute)}'});
  }
  return packagesT('pk_st_${s.state}', {'n': _num(s.waiting)});
}

/// What is in the database, up to four lines.
String packagesStock(PkStatus s) => !s.some
    ? ''
    : [
        packagesT('pk_counts', {'bundles': _num(s.bundles), 'subs': _num(s.subs), 'hidden': _num(s.hidden)}),
        if (s.exist > 0) packagesT('pk_exist', {'n': _num(s.exist)}),
        packagesT('pk_dates', {'when': _day(s.updated), 'full': _day(s.full)}),
        if (s.liveAt > 0) packagesT('pk_stream', {'when': _day(s.liveAt), 'n': _num(s.live)}),
      ].join('\n');

/// The buttons that make sense now.
List<String> packagesButtons(PkStatus s, Map<String, Object> options) {
  final on = options['pkgs_on'] == true, busy = s.state == PkState.running, open = s.walk.isNotEmpty;
  return [
    if (!busy && !s.some && !open) 'pk_start',
    if (!busy && open) 'pk_go_on',
    if (!busy && s.some && !open) 'pk_update',
    if (on && (busy || options['pkgs_paused'] != true && (s.some || open))) 'pk_pause',
    if (!busy && s.some && s.full > 0) 'pk_full',
    if (s.some) 'pk_delete',
  ];
}

/// Stands below the pack search while the catalog provides its list.
String packagesPackState(PkStatus s) =>
    s.state == PkState.idle ? packagesT('bd_kept') : '${packagesT('bd_kept')}: ${packagesState(s)}';

/// Key of the button that loads the packs.
String packagesPackButton(PkStatus s) => s.state == PkState.running
    ? 'pk_pause'
    : s.walk.isNotEmpty
        ? 'pk_go_on'
        : s.subs > 0
            ? 'pk_update'
            : 'pk_start';

/// v4.6.2, inside the cache card: every package of Steam.
class PackagesCard extends StatefulWidget {
  const PackagesCard({
    super.key,
    required this.palette,
    required this.options,
    required this.catalog,
    required this.confirm,
    required this.onStart,
    required this.onDelete,
    required this.onChanged,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final PackageCatalog catalog;
  final Future<bool> Function(String title, String text, {bool danger}) confirm;
  final void Function({bool full}) onStart;
  final VoidCallback onDelete; // asks before it deletes
  final ValueChanged<Map<String, Object>> onChanged;

  @override
  State<PackagesCard> createState() => _PackagesCardState();
}

class _PackagesCardState extends State<PackagesCard> {
  bool _advanced = false;
  late final Map<String, TextEditingController> _text = {
    for (final k in kPkLimits.keys) k: TextEditingController(text: '${widget.options[k]}'),
  };

  AppPalette get p => widget.palette;
  Map<String, Object> get o => widget.options;

  @override
  void dispose() {
    for (final c in _text.values) {
      c.dispose();
    }
    super.dispose();
  }

  void _set(String key, Object value) => widget.onChanged(packageOptions({...o, key: value}));

  /// Text fields count when they are left or Enter is pressed.
  void _commit(String key) {
    final next = packageOptions({...o, key: int.tryParse(_text[key]!.text.trim()) ?? o[key]!});
    _text[key]!.text = '${next[key]}';
    if (next[key] != o[key]) widget.onChanged(next);
  }

  Future<void> _full() async {
    if (await widget.confirm(packagesT('pk_title'), packagesT('pk_full_ask'))) widget.onStart(full: true);
  }

  Widget _switch(String key) => SwitchListTile(
        key: ValueKey(key),
        contentPadding: EdgeInsets.zero,
        dense: true,
        activeThumbColor: p.accent,
        value: o[key] == true,
        onChanged: (v) => _set(key, v),
        title: Text(packagesT(key), style: TextStyle(color: p.text, fontSize: 12.5)),
      );

  Widget _number(String key) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 4),
        child: Row(children: [
          SizedBox(
            width: 84,
            child: Focus(
              onFocusChange: (has) => has ? null : _commit(key),
              child: TextField(
                key: ValueKey(key),
                controller: _text[key],
                keyboardType: TextInputType.number,
                style: TextStyle(color: p.text, fontSize: 12.5),
                decoration: const InputDecoration(isDense: true),
                onSubmitted: (_) => _commit(key),
              ),
            ),
          ),
          const SizedBox(width: 10),
          Expanded(
            child: Text(
              paceT('pace_rec', {'label': packagesT(key), 'value': UnlockPacing.formatNumber(kPkLimits[key]!.$1)}),
              style: TextStyle(color: p.text, fontSize: 12),
            ),
          ),
        ]),
      );

  Widget _button(String key) {
    final (icon, press) = switch (key) {
      'pk_pause' => (Icons.pause_rounded, widget.catalog.pause),
      'pk_full' => (Icons.restart_alt_rounded, _full),
      'pk_delete' => (Icons.delete_sweep_rounded, widget.onDelete),
      'pk_update' => (Icons.refresh_rounded, () => widget.onStart()),
      _ => (Icons.download_rounded, () => widget.onStart()),
    };
    return OutlinedButton.icon(
      key: ValueKey(key),
      onPressed: press,
      style: OutlinedButton.styleFrom(
          foregroundColor: key == 'pk_delete' ? p.warning : p.accent, side: BorderSide(color: p.cardBorder)),
      icon: Icon(icon, size: 15),
      label: Text(packagesT(key), style: const TextStyle(fontSize: 12)),
    );
  }

  Widget _state() {
    final s = widget.catalog.status, stock = packagesStock(s);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Wrap(spacing: 8, runSpacing: 8, children: [for (final key in packagesButtons(s, o)) _button(key)]),
      if (s.state == PkState.running)
        Padding(
          padding: const EdgeInsets.only(top: 8),
          child: LinearProgressIndicator(
              value: s.total < 1 ? 0 : (s.done / s.total).clamp(0, 1).toDouble(),
              minHeight: 4,
              color: p.accent,
              backgroundColor: p.cardBorder),
        ),
      Padding(
        padding: const EdgeInsets.only(top: 6),
        child: Text(packagesState(s),
            key: const ValueKey('pk_line'), style: TextStyle(color: p.accentSecondary, fontSize: 12)),
      ),
      if (stock.isNotEmpty)
        Padding(
          padding: const EdgeInsets.only(top: 4),
          child: Text(stock,
              key: const ValueKey('pk_stock'), style: TextStyle(color: p.text, fontSize: 12, height: 1.4)),
        ),
    ]);
  }

  @override
  Widget build(BuildContext context) => Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(packagesT('pk_hint'), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
        _switch('pkgs_on'),
        ListenableBuilder(listenable: widget.catalog, builder: (_, _) => _state()),
        Padding(
          padding: const EdgeInsets.symmetric(vertical: 8),
          child: DropdownButtonFormField<String>(
            key: ValueKey('pkgs_scope ${o['pkgs_scope']}'),
            initialValue: '${o['pkgs_scope']}',
            isExpanded: true,
            dropdownColor: p.surface,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: InputDecoration(isDense: true, labelText: packagesT('pkgs_scope')),
            items: [
              for (final v in kPkScopes)
                DropdownMenuItem(value: v, child: Text(packagesT('pkgs_scope_$v'), overflow: TextOverflow.ellipsis)),
            ],
            onChanged: (v) => _set('pkgs_scope', v ?? o['pkgs_scope']!),
          ),
        ),
        _switch('pkgs_stream'),
        TextButton.icon(
          key: const ValueKey('pkgs_advanced'),
          onPressed: () => setState(() => _advanced = !_advanced),
          icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
          label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
        if (_advanced) ...[for (final k in kPkLimits.keys) _number(k), _switch('pkgs_single')],
      ]);
}
