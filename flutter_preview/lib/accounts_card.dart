import 'package:flutter/material.dart';

import 'core/account_switch.dart';
import 'core/account_texts.dart';
import 'core/l10n.dart';
import 'theme.dart';

/// Text of the account switch (same texts as the Python app); fills named placeholders.
String accT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kAccDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// v4.0.2, settings card 13: the Steam accounts this PC remembers.
class AccountsCard extends StatefulWidget {
  const AccountsCard({
    super.key,
    required this.palette,
    required this.options,
    required this.onOptions,
    required this.load,
    required this.onSwitch,
    required this.onOpenBackups,
    this.busy = false,
    this.status = '',
    this.generation = 0,
  });

  final AppPalette palette;
  final AccOptions options;
  final ValueChanged<Map<String, dynamic>> onOptions;

  /// The accounts Steam remembers and the SteamID whose lists are loaded.
  final Future<(List<SteamAccount>, String)> Function() load;
  final void Function(SteamAccount account, {required bool listsOnly}) onSwitch;
  final VoidCallback onOpenBackups;
  final bool busy;
  final String status;

  /// A new number reads the list again (after a switch).
  final int generation;

  @override
  State<AccountsCard> createState() => _AccountsCardState();
}

class _AccountsCardState extends State<AccountsCard> {
  List<SteamAccount>? _accounts;
  String _owner = '';
  bool _advanced = false;
  late final Map<String, TextEditingController> _numbers = {
    for (final k in kAccLimits.keys) k: TextEditingController(text: '${widget.options.number(k)}'),
  };

  @override
  void initState() {
    super.initState();
    _refresh();
  }

  @override
  void didUpdateWidget(AccountsCard old) {
    super.didUpdateWidget(old);
    if (old.generation != widget.generation) _refresh();
    if (old.options != widget.options) {
      _numbers.forEach((k, c) {
        if (int.tryParse(c.text) != widget.options.number(k)) c.text = '${widget.options.number(k)}';
      });
    }
  }

  @override
  void dispose() {
    for (final c in _numbers.values) {
      c.dispose();
    }
    super.dispose();
  }

  Future<void> _refresh() async {
    final (accounts, owner) = await widget.load();
    if (!mounted) return;
    setState(() {
      _accounts = accounts;
      _owner = owner;
    });
  }

  void _saveNumbers() {
    FocusManager.instance.primaryFocus?.unfocus();
    widget.onOptions({for (final e in _numbers.entries) e.key: e.value.text});
    _numbers.forEach((k, c) => c.text = '${widget.options.patched({k: c.text}).number(k)}');
  }

  String _nameOf(String id) =>
      (_accounts ?? const []).where((a) => a.steamId == id).map((a) => a.name).followedBy([id]).first;

  static String _date(int stamp) {
    if (stamp <= 0) return '–';
    final t = DateTime.fromMillisecondsSinceEpoch(stamp * 1000);
    String two(int n) => n.toString().padLeft(2, '0');
    return '${t.year}-${two(t.month)}-${two(t.day)} ${two(t.hour)}:${two(t.minute)}';
  }

  Widget _account(SteamAccount a) {
    final p = widget.palette;
    final o = widget.options;
    final state = [
      if (a.mostRecent) accT('acc_state_steam'),
      if (a.steamId == _owner) accT('acc_state_lists'),
      if (!a.saved) accT('acc_state_unsaved'),
    ].join(' · ');
    final usable = !widget.busy && (a.saved || o.on('account_allow_unsaved'));
    return Container(
      margin: const EdgeInsets.only(top: 8),
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(
        border: Border.all(color: a.steamId == _owner ? p.accent : p.muted.withValues(alpha: 0.35)),
        borderRadius: BorderRadius.circular(8),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(a.name, style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w700)),
        Text(
          [
            if (o.on('account_show_login')) '${accT('acc_col_login')}: ${a.login}',
            a.steamId,
            '${accT('acc_col_last')}: ${_date(a.timestamp)}',
          ].join(' · '),
          style: TextStyle(color: p.muted, fontSize: 11.5),
        ),
        if (state.isNotEmpty) Text(state, style: TextStyle(color: p.accent, fontSize: 11.5)),
        const SizedBox(height: 6),
        Wrap(spacing: 8, runSpacing: 6, children: [
          FilledButton(
            key: ValueKey('account_switch_${a.steamId}'),
            onPressed: usable ? () => widget.onSwitch(a, listsOnly: false) : null,
            child: Text(accT('acc_switch'), style: const TextStyle(fontSize: 12)),
          ),
          if (a.steamId != _owner)
            OutlinedButton(
              key: ValueKey('account_lists_${a.steamId}'),
              onPressed: widget.busy ? null : () => widget.onSwitch(a, listsOnly: true),
              child: Text(accT('acc_lists_only'), style: const TextStyle(fontSize: 12)),
            ),
        ]),
      ]),
    );
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.palette;
    final o = widget.options;
    final small = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    final text = TextStyle(color: p.text, fontSize: 12.5);
    final accounts = _accounts;
    final recent = (accounts ?? const []).where((a) => a.mostRecent);
    final status = widget.status.isNotEmpty
        ? widget.status
        : accounts == null
            ? ''
            : accounts.isEmpty
                ? accT('acc_none')
                : recent.isNotEmpty && _owner.isNotEmpty && recent.first.steamId != _owner
                    ? accT('acc_mismatch', {'steam': recent.first.name, 'lists': _nameOf(_owner)})
                    : '';
    Widget check(String key, String label, bool value, void Function(bool) onChanged) => Row(children: [
          Checkbox(key: ValueKey(key), value: value, onChanged: (v) => onChanged(v ?? false)),
          Flexible(child: Text(label, style: text)),
        ]);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(accT('acc_hint'), style: small),
      for (final a in accounts ?? const <SteamAccount>[]) _account(a),
      if (status.isNotEmpty)
        Padding(
          padding: const EdgeInsets.only(top: 8),
          child: Text(status, key: const ValueKey('account_status'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
      const SizedBox(height: 8),
      Text(accT('acc_add_hint'), style: small),
      Wrap(spacing: 4, children: [
        TextButton.icon(
          key: const ValueKey('account_refresh'),
          onPressed: _refresh,
          icon: Icon(Icons.refresh_rounded, color: p.accent, size: 16),
          label: Text(accT('acc_refresh'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
        TextButton.icon(
          key: const ValueKey('account_advanced'),
          onPressed: () => setState(() => _advanced = !_advanced),
          icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
          label: Text(tr('Erweitert'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
      ]),
      if (_advanced) ...[
        Text(accT('acc_after'), style: text),
        DropdownButton<String>(
          key: const ValueKey('account_after'),
          isExpanded: true,
          value: o.after,
          dropdownColor: p.surface,
          style: text,
          items: [
            for (final a in kAccAfter)
              DropdownMenuItem(value: a, child: Text(accT('acc_after_$a'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => widget.onOptions({'account_after': v}),
        ),
        Text(accT('acc_after_hint'), style: small),
        const SizedBox(height: 6),
        Text(accT('acc_parts'), style: text),
        for (final part in kAccParts)
          check('account_part_$part', accT('acc_part_$part'), o.parts.contains(part), (v) {
            widget.onOptions({
              'account_parts': [
                for (final x in kAccParts)
                  if (x == part ? v : o.parts.contains(x)) x,
              ],
            });
          }),
        const SizedBox(height: 6),
        for (final key in const [
          'account_confirm',
          'account_start_steam',
          'account_silent',
          'account_go_online',
          'account_show_login',
          'account_allow_unsaved',
          'account_force_close',
        ])
          check(key, accT(key.replaceFirst('account_', 'acc_opt_')), o.on(key), (v) => widget.onOptions({key: v})),
        for (final key in kAccLimits.keys)
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 3),
            child: Row(children: [
              SizedBox(
                width: 76,
                child: TextField(
                  key: ValueKey(key),
                  controller: _numbers[key],
                  keyboardType: TextInputType.number,
                  style: text,
                  decoration: const InputDecoration(isDense: true),
                  onSubmitted: (_) => _saveNumbers(),
                  onTapOutside: (_) => _saveNumbers(),
                ),
              ),
              const SizedBox(width: 10),
              Flexible(child: Text(accT(key.replaceFirst('account_', 'acc_')), style: text)),
            ]),
          ),
        TextButton(
          key: const ValueKey('account_backups'),
          onPressed: widget.onOpenBackups,
          child: Text(accT('acc_open_backups'), style: TextStyle(color: p.accent, fontSize: 12)),
        ),
      ],
    ]);
  }
}
