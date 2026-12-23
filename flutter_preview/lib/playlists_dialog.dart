import 'dart:async';

import 'package:flutter/material.dart';

import 'core/l10n.dart';
import 'core/playlists.dart';
import 'models.dart';
import 'theme.dart';

/// What the window needs from the app (so tests can hand in fakes).
class PlaylistsHost {
  PlaylistsHost({
    required this.state,
    required this.games,
    required this.excluded,
    required this.running,
    required this.change,
    required this.start,
    required this.stop,
  });

  final PlaylistState Function() state;
  final List<PreviewGame> Function() games;
  final Set<int> Function() excluded;
  final bool Function() running;
  final Future<void> Function(PlaylistState next) change;
  final Future<void> Function(String id) start;
  final Future<void> Function() stop;
}

Future<String> askPlaylistName(BuildContext context, AppPalette p, String start) async {
  final ctrl = TextEditingController(text: start)..selection = TextSelection(baseOffset: 0, extentOffset: start.length);
  final name = await showDialog<String>(
    context: context,
    builder: (ctx) => AlertDialog(
      backgroundColor: p.surface,
      title: Text(playlistT('pl_name_ask'), style: TextStyle(color: p.text, fontSize: 16)),
      content: TextField(
        key: const ValueKey('playlist_name'),
        controller: ctrl,
        autofocus: true,
        maxLength: kPlaylistMaxName,
        style: TextStyle(color: p.text),
        onSubmitted: (v) => Navigator.pop(ctx, v),
      ),
      actions: [
        TextButton(onPressed: () => Navigator.pop(ctx), child: Text(tr('Abbrechen'))),
        FilledButton(onPressed: () => Navigator.pop(ctx, ctrl.text), child: const Text('OK')),
      ],
    ),
  );
  return cleanPlaylistName(name);
}

/// v4.5.1: create, fill, order and start playlists; the first entry is "paid games only".
class PlaylistsDialog extends StatefulWidget {
  const PlaylistsDialog({super.key, required this.palette, required this.host, this.first = ''});

  final AppPalette palette;
  final PlaylistsHost host;
  final String first;

  @override
  State<PlaylistsDialog> createState() => _PlaylistsDialogState();
}

class _PlaylistsDialogState extends State<PlaylistsDialog> {
  late String _id = widget.first;
  final _find = TextEditingController();
  final _hours = TextEditingController();
  bool _advanced = false;
  String _note = '';
  late final Timer _tick = Timer.periodic(const Duration(seconds: 1), (_) => setState(() {}));

  PlaylistsHost get _host => widget.host;
  PlaylistState get _state => _host.state();
  Playlist? get _list => _state.find(_id);
  Map<String, Object> get _options => _list?.options ?? _state.paid;

  @override
  void initState() {
    super.initState();
    _tick.isActive;
    _show(_id);
  }

  @override
  void dispose() {
    _tick.cancel();
    _find.dispose();
    _hours.dispose();
    super.dispose();
  }

  void _show(String id) {
    _id = _state.find(id) != null || id == kPaidId ? id : (_state.lists.firstOrNull?.id ?? kPaidId);
    _hours.text = PlaylistState.hoursText(_options['hours']);
    _note = '';
  }

  Future<void> _change(PlaylistState next, {String? show, String note = ''}) async {
    await _host.change(next);
    if (!mounted) return;
    setState(() {
      if (show != null) _show(show);
      _note = note;
    });
  }

  Future<void> _set(String key, Object value) {
    final list = _list;
    return _change(list == null ? _state.setPaid({key: value}) : _state.put(list.change(options: {key: value})));
  }

  Future<void> _games(List<int> games) => _change(_state.put(_list!.change(games: games)));

  Future<void> _add(Iterable<int> ids) {
    final list = _list!;
    final (next, left) = list.add(ids);
    return _change(_state.put(next),
        note: left > 0
            ? playlistT('pl_full', {'name': list.name, 'n': left})
            : playlistT('pl_added', {'name': list.name, 'n': next.games.length - list.games.length}));
  }

  Future<void> _create({Playlist? like}) async {
    final name = await askPlaylistName(context, widget.palette, like?.name ?? playlistT('pl_new_name'));
    if (name.isEmpty || !mounted) return;
    final fresh = _state.create(name, like: like);
    await _change(_state.put(fresh), show: fresh.id);
  }

  Future<void> _rename() async {
    final list = _list!, name = await askPlaylistName(context, widget.palette, list.name);
    if (name.isNotEmpty && mounted) await _change(_state.put(list.change(name: name)));
  }

  Future<void> _delete() async {
    final list = _list!, live = _host.running() && _state.active == list.id;
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: widget.palette.surface,
        content: Text([
          playlistT('pl_delete_ask', {'name': list.name}),
          if (live) playlistT('pl_delete_running'),
        ].join('\n\n'), style: TextStyle(color: widget.palette.text)),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(tr('Abbrechen'))),
          FilledButton(
              key: const ValueKey('playlist_delete_yes'),
              onPressed: () => Navigator.pop(ctx, true),
              child: Text(playlistT('pl_delete'))),
        ],
      ),
    );
    if (ok != true) return;
    if (live) await _host.stop(); // never let the whole library take over from a deleted list
    if (mounted) await _change(_state.remove(list.id), show: '');
  }

  /// Why a game of the list runs or does not run.
  (String, Color) _stateOf(int appid, PreviewGame? g) {
    final p = widget.palette;
    final live = _state.active == _id;
    final key = g == null
        ? 'missing'
        : g.state == GameRunState.running
            ? 'running'
            : _host.excluded().contains(appid) && _options['excluded'] != true
                ? 'excluded'
                : g.ptHold.isNotEmpty && g.ptHold != kPlaylistHold
                    ? 'held'
                    : live && g.state == GameRunState.done
                        ? 'done'
                        : 'ok';
    return (playlistT('pl_state_$key'), key == 'running' ? p.success : key == 'ok' ? p.muted : p.warning);
  }

  Widget _button(String key, IconData icon, VoidCallback? onTap) => OutlinedButton.icon(
        key: ValueKey(key),
        onPressed: onTap,
        style: OutlinedButton.styleFrom(foregroundColor: widget.palette.accent),
        icon: Icon(icon, size: 16),
        label: Text(playlistT(key), style: const TextStyle(fontSize: 12)),
      );

  Widget _choice(String key, String label, Map<String, String> values, String value, ValueChanged<String> set) => Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text('${playlistT(label)} ', style: TextStyle(color: widget.palette.muted, fontSize: 12)),
          DropdownButton<String>(
            key: ValueKey(key),
            value: value,
            dropdownColor: widget.palette.surface,
            style: TextStyle(color: widget.palette.text, fontSize: 12.5),
            items: [for (final e in values.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
            onChanged: (v) => v == null ? null : set(v),
          ),
        ],
      );

  Widget _switch(String option, String label) => SwitchListTile(
        key: ValueKey(label),
        contentPadding: EdgeInsets.zero,
        dense: true,
        value: _options[option] == true,
        onChanged: (v) => unawaited(_set(option, v)),
        title: Text(playlistT(label), style: TextStyle(color: widget.palette.text, fontSize: 12.5)),
        subtitle: option != 'excluded'
            ? null
            : Text(playlistT('pl_excluded_hint'), style: TextStyle(color: widget.palette.muted, fontSize: 11.5)),
      );

  Widget _row(String title, double hours, Widget end, {Widget? lead}) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 1, horizontal: 8),
        child: Row(children: [
          ?lead,
          Expanded(
              child: Text(title,
                  overflow: TextOverflow.ellipsis, style: TextStyle(color: widget.palette.text, fontSize: 12.5))),
          Text('${hours.toStringAsFixed(1)} h ', style: TextStyle(color: widget.palette.muted, fontSize: 11.5)),
          end,
        ]),
      );

  Widget _icon(String key, IconData icon, String tip, VoidCallback? onTap) => IconButton(
        key: ValueKey(key),
        tooltip: playlistT(tip),
        visualDensity: VisualDensity.compact,
        iconSize: 16,
        color: widget.palette.accent,
        onPressed: onTap,
        icon: Icon(icon),
      );

  Widget _box(Widget child) => Container(
        decoration: BoxDecoration(
            color: widget.palette.card,
            borderRadius: BorderRadius.circular(10),
            border: Border.all(color: widget.palette.cardBorder)),
        clipBehavior: Clip.antiAlias,
        child: child,
      );

  Widget _lists(Playlist list) {
    final p = widget.palette, all = _host.games(), byId = {for (final g in all) g.appid: g};
    final words = _find.text.toLowerCase().split(' ').where((w) => w.isNotEmpty).toList();
    final free = [
      for (final g in all)
        if (!list.games.contains(g.appid) && words.every((w) => g.name.toLowerCase().contains(w) || '${g.appid}' == w)) g
    ]..sort((a, b) => b.playtimeMinutes.compareTo(a.playtimeMinutes));
    final excluded = list.options['excluded'] == true ? const <int>{} : _host.excluded();
    final top = [for (final g in free) if (g.playtimeMinutes > 0 && !excluded.contains(g.appid)) g.appid];
    final search = Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      TextField(
        key: const ValueKey('playlist_find'),
        controller: _find,
        style: TextStyle(color: p.text, fontSize: 13),
        decoration: InputDecoration(isDense: true, labelText: playlistT('pl_find'), prefixIcon: const Icon(Icons.search, size: 18)),
        onChanged: (_) => setState(() {}),
      ),
      const SizedBox(height: 6),
      Expanded(
        child: _box(ListView.builder(
          itemCount: free.length,
          itemBuilder: (_, i) => _row(free[i].name, free[i].playtimeMinutes / 60,
              _icon('playlist_add_${free[i].appid}', Icons.add_rounded, 'pl_add', () => unawaited(_add([free[i].appid])))),
        )),
      ),
      const SizedBox(height: 6),
      _button('pl_top', Icons.history_rounded,
          list.games.length >= kPlaylistMaxGames ? null : () => unawaited(_add(top.take(kPlaylistMaxGames - list.games.length)))),
    ]);
    final mine = Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      SizedBox(
          height: 40,
          child: Align(
              alignment: AlignmentDirectional.centerStart,
              child: Text(playlistT('pl_count', {'n': list.games.length}),
                  style: TextStyle(color: p.text, fontWeight: FontWeight.w700)))),
      Expanded(
        child: _box(ListView.builder(
          itemCount: list.games.length,
          itemBuilder: (_, i) {
            final id = list.games[i], g = byId[id];
            final (text, color) = _stateOf(id, g);
            return Tooltip(
              message: text,
              waitDuration: const Duration(milliseconds: 500),
              child: _row(
                g?.name ?? 'App $id',
                (g?.playtimeMinutes ?? 0) / 60,
                Row(mainAxisSize: MainAxisSize.min, children: [
                  ConstrainedBox(
                      constraints: const BoxConstraints(maxWidth: 120),
                      child: Text(text, overflow: TextOverflow.ellipsis, style: TextStyle(color: color, fontSize: 11.5))),
                  _icon('playlist_up_$id', Icons.arrow_upward_rounded, 'pl_up',
                      i == 0 ? null : () => unawaited(_games(movePlaylistGames(list.games, {id}, -1)))),
                  _icon('playlist_down_$id', Icons.arrow_downward_rounded, 'pl_down',
                      i == list.games.length - 1 ? null : () => unawaited(_games(movePlaylistGames(list.games, {id}, 1)))),
                  _icon('playlist_remove_$id', Icons.close_rounded, 'pl_remove',
                      () => unawaited(_games([for (final x in list.games) if (x != id) x]))),
                ]),
                lead: SizedBox(width: 26, child: Text('${i + 1}', style: TextStyle(color: p.muted, fontSize: 11.5))),
              ),
            );
          },
        )),
      ),
    ]);
    return LayoutBuilder(
      builder: (_, c) => c.maxWidth < 620
          ? Column(children: [Expanded(child: search), const SizedBox(height: 8), Expanded(child: mine)])
          : Row(children: [Expanded(child: search), const SizedBox(width: 12), Expanded(child: mine)]),
    );
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.palette, state = _state, list = _list, o = _options, paid = PlaylistState.paidIds;
    final goal = o['goal']! as String;
    final hint = TextStyle(color: p.muted, fontSize: 12, height: 1.4);
    return Dialog(
      backgroundColor: p.surface,
      insetPadding: const EdgeInsets.all(20),
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 1060, maxHeight: 780),
        child: Padding(
          padding: const EdgeInsets.all(18),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(playlistT('pl_title'), style: TextStyle(color: p.text, fontSize: 18, fontWeight: FontWeight.w800)),
            Text(playlistT('pl_hint'), style: hint),
            const SizedBox(height: 8),
            Wrap(spacing: 8, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
              DropdownButton<String>(
                key: const ValueKey('playlist_which'),
                value: list?.id ?? kPaidId,
                dropdownColor: p.surface,
                style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w700),
                items: [
                  for (final e in state.choices.entries)
                    if (e.key.isNotEmpty)
                      DropdownMenuItem(value: e.key, child: Text('${e.key == state.active ? '▶ ' : ''}${e.value}')),
                ],
                onChanged: (v) => setState(() => _show(v ?? _id)),
              ),
              _button('pl_new', Icons.add_rounded, () => unawaited(_create())),
              _button('pl_rename', Icons.edit_outlined, list == null ? null : () => unawaited(_rename())),
              _button('pl_copy', Icons.copy_rounded, list == null ? null : () => unawaited(_create(like: list))),
              _button('pl_delete', Icons.delete_outline_rounded, list == null ? null : () => unawaited(_delete())),
            ]),
            Wrap(spacing: 14, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
              _choice('playlist_goal', 'pl_goal', {for (final g in kPlaylistGoals) g: playlistT('pl_goal_$g', {'hours': 'X'})}, goal,
                  (v) => unawaited(_set('goal', v))),
              if (goal == 'total' || goal == 'each')
                SizedBox(
                  width: 130,
                  child: TextField(
                    key: const ValueKey('playlist_hours'),
                    controller: _hours,
                    style: TextStyle(color: p.text, fontSize: 13),
                    decoration: InputDecoration(isDense: true, labelText: playlistT('pl_hours')),
                    onChanged: (v) {
                      final n = double.tryParse(v.trim().replaceAll(',', '.'));
                      if (n != null && n > 0) unawaited(_set('hours', n));
                    },
                  ),
                ),
              TextButton(
                  key: const ValueKey('playlist_advanced'),
                  onPressed: () => setState(() => _advanced = !_advanced),
                  child: Text('${tr('Erweitert')} ${_advanced ? '▾' : '▸'}')),
            ]),
            if (_advanced) ...[
              Wrap(spacing: 14, crossAxisAlignment: WrapCrossAlignment.center, children: [
                _choice('playlist_parallel', 'pl_parallel', {for (var i = 0; i <= kPlaylistMaxGames; i++) '$i': '$i'},
                    '${o['parallel']}', (v) => unawaited(_set('parallel', int.parse(v)))),
                if (list != null)
                  _choice('playlist_order', 'pl_order', {for (final x in kPlaylistOrders) x: playlistT('pl_order_$x')},
                      '${o['order']}', (v) => unawaited(_set('order', v))),
              ]),
              list == null ? _switch('unsold', 'pl_unsold') : _switch('excluded', 'pl_excluded'),
            ],
            const SizedBox(height: 6),
            Expanded(
              child: list != null
                  ? _lists(list)
                  : SingleChildScrollView(
                      child: Text(
                          [
                            playlistT('pl_paid_hint'),
                            paid == null ? playlistT('pl_paid_unknown') : playlistT('pl_paid_count', {'n': paid.length}),
                            if (state.lists.isEmpty) playlistT('pl_empty'),
                          ].join('\n\n'),
                          style: TextStyle(color: p.text, fontSize: 13, height: 1.45))),
            ),
            const SizedBox(height: 8),
            Wrap(spacing: 8, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
              FilledButton.icon(
                key: const ValueKey('playlist_start'),
                onPressed: list != null && list.games.isEmpty ? null : () => unawaited(_host.start(list?.id ?? kPaidId)),
                icon: const Icon(Icons.play_arrow_rounded, size: 18),
                label: Text(playlistT('pl_start')),
              ),
              OutlinedButton.icon(
                key: const ValueKey('playlist_stop'),
                onPressed: _host.running() ? () => unawaited(_host.stop()) : null,
                icon: const Icon(Icons.stop_rounded, size: 18),
                label: Text(tr('Stoppen')),
              ),
              TextButton(onPressed: () => Navigator.pop(context), child: Text(tr('Schließen'))),
              Text(_note, style: hint),
            ]),
          ]),
        ),
      ),
    );
  }
}
