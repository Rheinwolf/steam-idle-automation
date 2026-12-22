// Window "Screenshots & Workshop" (v4.0.6), the twin of src/steam_idle/qt_ui/media_page.py.

import 'dart:async';
import 'dart:io';

import 'package:flutter/material.dart';

import 'core/cache_store.dart';
import 'core/l10n.dart';
import 'core/media_library.dart';
import 'core/media_texts.dart';
import 'core/savegames.dart';
import 'core/storage.dart';
import 'theme.dart';

/// Text of this window (same texts as the Python app); fills named placeholders.
String medT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kMedDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// Everything the window needs from the app (so tests can hand in fakes).
class MediaHost {
  MediaHost({
    required this.steam,
    required this.account,
    required this.dataDir,
    required this.cacheFile,
    required this.names,
    required this.save,
    required this.confirm,
    required this.toast,
    required this.log,
    required this.openPath,
    required this.openUrl,
    this.cacheDays = 7,
    this.steamRunning = Savegames.steamRunning,
    this.post = MediaLibrary.postForm,
    this.trash = StorageScan.moveToTrash,
  });
  final String steam, dataDir, cacheFile;
  final int account; // 0 = not clear
  final Map<int, String> names; // library and installed games
  final void Function(Map<String, dynamic> patch) save;
  final Future<bool> Function({required String title, required String message, String okLabel, bool danger}) confirm;
  final void Function(String) toast, log, openPath, openUrl;
  final double cacheDays;
  final SteamRunning steamRunning;
  final Future<Object?> Function(String url, Map<String, String> form) post;
  final Future<(bool, String)> Function(String path) trash;
}

class MediaDialog extends StatefulWidget {
  const MediaDialog({super.key, required this.host, required this.palette, required this.options});
  final MediaHost host;
  final AppPalette palette;
  final MediaOptions options;

  @override
  State<MediaDialog> createState() => _MediaDialogState();
}

class _MediaDialogState extends State<MediaDialog> {
  late MediaOptions o = widget.options;
  AppPalette get p => widget.palette;
  MediaHost get h => widget.host;

  int _tab = 0; // screenshots, Workshop, options
  bool _busy = false;
  String _status = '';
  ShotReport? _report;
  List<WorkshopItem>? _items;
  final Set<String> _games = {}, _picked = {}, _rows = {};
  final _search = TextEditingController();
  late final Map<String, TextEditingController> _fields = {
    for (final k in [...kMediaLimits.keys, 'shots_backup_dir']) k: TextEditingController(text: _shown(k)),
  };

  String get _folder => o.text('shots_backup_dir').isNotEmpty
      ? o.text('shots_backup_dir')
      : [h.dataDir, 'screenshots'].join(Platform.pathSeparator);
  String _shown(String key) => key == 'shots_backup_dir' ? _folder : '${o.number(key)}';
  String _size(int n) => StorageScan.humanSize(n);

  @override
  void initState() {
    super.initState();
    if (o.on('shots_autoscan')) unawaited(_scan());
  }

  @override
  void dispose() {
    _search.dispose();
    for (final c in _fields.values) {
      c.dispose();
    }
    super.dispose();
  }

  String _name(String game) =>
      _report?.shortcuts[game] ?? h.names[int.tryParse(game) ?? -1] ?? 'App $game';

  // -- work ----------------------------------------------------------------------------------------
  /// One job at a time; errors become a sentence for the person.
  Future<bool> _work(Future<void> Function() job) async {
    if (_busy) return false;
    setState(() {
      _busy = true;
      _status = medT('med_loading');
    });
    var ok = false;
    try {
      await job();
      ok = true;
    } catch (e) {
      final text = e is MediaException ? medT(e.key, e.values) : '$e';
      h.log(text);
      h.toast(text);
      _status = text;
    }
    if (mounted) setState(() => _busy = false);
    return ok;
  }

  bool get _missing => o.on('shots_autoscan') && (_tab == 0 ? _report == null : _tab == 1 && _items == null);

  Future<void> _scan() async {
    final ok = await _work(() => _tab == 1 ? _readWorkshop() : _readShots());
    if (ok && mounted && _missing) unawaited(_scan()); // tab changed while reading
  }

  Future<void> _readShots() async {
    final report = await MediaLibrary.scanShots(h.steam, account: o.on('shots_all_accounts') ? 0 : h.account);
    _report = report;
    final there = {for (final s in report.shots) s.path};
    _picked.retainAll(there);
    _games.retainAll({for (final s in report.shots) s.game});
    report.problems.forEach(h.log);
    if (report.problems.isNotEmpty) h.toast(medT('med_err_index', {'detail': report.problems.first}));
  }

  Future<void> _readWorkshop() async {
    final items = await MediaLibrary.scanWorkshop(h.steam);
    if (o.on('workshop_titles') && items.isNotEmpty) {
      final cached = CacheStore.load(h.cacheFile)?['items'];
      final known = cached is Map ? Map<String, dynamic>.from(cached) : <String, dynamic>{};
      try {
        final asked = await MediaLibrary.fetchDetails(items.map((i) => i.item), known, post: h.post, days: h.cacheDays);
        if (asked > 0) CacheStore.save(h.cacheFile, {'items': known});
      } on Exception catch (e) {
        if (known.isNotEmpty) CacheStore.save(h.cacheFile, {'items': known});
        final text = medT('med_names_failed', {'detail': e});
        h.log(text);
        h.toast(text);
      }
      MediaLibrary.applyDetails(items, known);
    }
    _items = items;
    _rows.retainAll({for (final i in items) i.folder});
  }

  void _finished(MediaOutcome out, String text) {
    h.log(text);
    h.toast(text);
    out.problems.forEach(h.log);
    if (out.problems.isNotEmpty) h.toast(medT('med_failed', {'n': out.problems.length, 'detail': out.problems.first}));
  }

  // -- what is shown ----------------------------------------------------------------------------------
  bool _hit(List<String> texts) {
    final all = texts.join(' ').toLowerCase();
    return _search.text.toLowerCase().split(RegExp(r'\s+')).every(all.contains);
  }

  List<Shot> get _shots => [
        for (final s in MediaLibrary.pick(_report?.shots ?? const [], show: o.text('shots_show'), sort: o.text('shots_sort')))
          if (_hit([_name(s.game), s.game, s.name, s.caption])) s,
      ];

  /// Chosen pictures, otherwise every picture of the chosen games.
  List<Shot> get _chosen {
    final shots = _shots;
    final some = [for (final s in shots) if (_picked.contains(s.path)) s];
    return some.isNotEmpty ? some : [for (final s in shots) if (_games.contains(s.game)) s];
  }

  List<WorkshopItem> get _shownItems => [
        for (final i in MediaLibrary.pickItems(_items ?? const [], o.text('workshop_show')))
          if (_hit([i.title, i.item, _name('${i.appid}'), '${i.appid}'])) i,
      ];

  void _set(String key, Object value) {
    setState(() => o = o.patched({key: value}));
    h.save({key: o.toConfig()[key]});
    if ((key == 'shots_all_accounts' && _report != null) || (key == 'workshop_titles' && _items != null)) {
      unawaited(_work(key == 'workshop_titles' ? _readWorkshop : _readShots));
    }
  }

  // -- screenshots ---------------------------------------------------------------------------------------
  void _pickFirst() => setState(() => _status = medT('med_pick_first'));

  void _act(String action, [Shot? shot]) {
    if (action == 'steam') return h.openUrl(MediaLibrary.steamShotsUrl);
    final chosen = shot ?? _chosen.firstOrNull;
    if (chosen == null) return _pickFirst();
    if (!File(chosen.path).existsSync()) return unawaited(_scan()); // gone meanwhile
    h.openPath(action == 'open' ? chosen.path : File(chosen.path).parent.path);
  }

  Future<void> _delete() async {
    final shots = _chosen;
    if (shots.isEmpty) return _pickFirst();
    final ok = await h.confirm(
        title: medT('med_title'),
        message: medT('med_ask_delete', {
          'n': shots.length,
          'size': _size(shots.fold(0, (a, s) => a + s.size)),
          'u': shots.where((s) => s.uploaded).length,
        }),
        okLabel: medT('med_delete'),
        danger: true);
    if (!ok) return;
    await _work(() async {
      final out = await MediaLibrary.delete(shots, h.steam, _folder, running: h.steamRunning, keep: o.number('shots_backup_keep'));
      await _readShots();
      _finished(out, medT('med_deleted', {'n': out.done, 'size': _size(out.size), 'path': out.backup ?? '–'}));
    });
  }

  Future<void> _backups() async {
    final list = await MediaLibrary.listBackups(_folder);
    if (!mounted) return;
    final chosen = await showDialog<MediaBackup>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        title: Text(medT('med_opt_backup'), style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 560,
          height: 340,
          child: list.isEmpty
              ? Text(medT('med_no_backups'), style: _cell(p.muted))
              : ListView(children: [
                  for (final (i, b) in list.indexed)
                    ListTile(
                      dense: true,
                      title: Text(_when(b.created), style: _cell()),
                      subtitle: Text(
                          '${medT('med_col_count')}: ${b.files} · ${_size(b.size)} · ${b.games.map(_name).join(', ')}',
                          maxLines: 2, overflow: TextOverflow.ellipsis, style: _cell(p.muted)),
                      trailing: TextButton(
                          key: ValueKey('med_restore_$i'),
                          onPressed: () => Navigator.of(ctx).pop(b),
                          child: Text(medT('med_restore'))),
                    ),
                ]),
        ),
        actions: [
          TextButton(onPressed: () => h.openPath(_folder), child: Text(medT('med_folder'))),
          TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Schließen'))),
        ],
      ),
    );
    if (chosen == null) return;
    final ok = await h.confirm(
        title: medT('med_title'),
        message: medT('med_ask_restore', {'n': chosen.files, 'date': _when(chosen.created)}),
        okLabel: medT('med_restore'));
    if (!ok) return;
    await _work(() async {
      final out = await MediaLibrary.restore(chosen.path, h.steam, _folder, running: h.steamRunning);
      await _readShots();
      _finished(out, medT('med_restored', {'n': out.done, 's': out.skipped}));
    });
  }

  Future<void> _export() async {
    final shots = _chosen;
    if (shots.isEmpty) return _pickFirst();
    final zip = o.text('shots_export_kind') == 'zip';
    final day = DateTime.now().toIso8601String().substring(0, 10);
    final target = await _ask(medT('med_opt_export'), medT('med_target'),
        [h.dataDir, 'exports', 'Steam-Screenshots-$day${zip ? '.zip' : ''}'].join(Platform.pathSeparator));
    if (target == null) return;
    final path = zip && !target.toLowerCase().endsWith('.zip') ? '$target.zip' : target;
    await _work(() async {
      final out = await MediaLibrary.export(shots, path, _name,
          kind: o.text('shots_export_kind'),
          readable: o.on('shots_export_readable'),
          folders: o.on('shots_export_folders'), onProgress: (done, total) {
        if (mounted && (done % 10 == 0 || done == total)) {
          setState(() => _status = '${medT('med_loading')} $done / $total');
        }
      });
      _finished(out, medT('med_exported', {'n': out.done, 'size': _size(out.size), 'path': path}));
    });
  }

  Future<void> _add() async {
    final paths = await _ask(medT('med_opt_add'), medT('med_paths'), '', lines: 4);
    if (paths == null) return;
    final pictures = await MediaLibrary.picturesOf(paths);
    if (!mounted || pictures.isEmpty) return;
    final game = _games.length == 1 ? _games.first : await _askGame();
    if (game == null) return;
    await _work(() async {
      final account = h.account > 0 ? h.account : (await Savegames.accounts(h.steam)).singleOrNull ?? 0;
      final out = await MediaLibrary.addPictures(pictures, h.steam, account, game, _folder,
          running: h.steamRunning,
          quality: o.number('shots_add_quality'),
          maxSide: o.number('shots_add_max_side'),
          date: o.text('shots_add_date'),
          shortcut: _report?.shortcuts[game] ?? '');
      await _readShots();
      _finished(out, medT('med_added', {'n': out.done}));
    });
  }

  Future<String?> _ask(String title, String label, String text, {int lines = 1}) async {
    final field = TextEditingController(text: text);
    final out = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        title: Text(title, style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 560,
          child: TextField(
              key: const ValueKey('med_ask'),
              controller: field,
              autofocus: true,
              maxLines: lines,
              style: _cell(),
              decoration: InputDecoration(labelText: label)),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Abbrechen'))),
          FilledButton(
              key: const ValueKey('med_ask_ok'),
              onPressed: () => Navigator.of(ctx).pop(field.text.trim()),
              child: Text(tr('OK'))),
        ],
      ),
    );
    return out == null || out.isEmpty ? null : out;
  }

  Future<String?> _askGame() {
    final all = {
      for (final e in h.names.entries) '${e.key}': e.value,
      ...?_report?.shortcuts,
    }.entries.toList()
      ..sort((a, b) => a.value.toLowerCase().compareTo(b.value.toLowerCase()));
    var words = '';
    return showDialog<String>(
      context: context,
      builder: (ctx) => StatefulBuilder(builder: (ctx, setD) {
        final rows = [for (final e in all) if ('${e.value} ${e.key}'.toLowerCase().contains(words)) e];
        return AlertDialog(
          backgroundColor: p.surface,
          title: Text(medT('med_pick_game'), style: TextStyle(color: p.text)),
          content: SizedBox(
            width: 520,
            height: 420,
            child: Column(children: [
              TextField(
                  key: const ValueKey('med_game_search'),
                  style: _cell(),
                  decoration: InputDecoration(hintText: medT('med_search')),
                  onChanged: (v) => setD(() => words = v.trim().toLowerCase())),
              Expanded(
                child: ListView.builder(
                  itemCount: rows.length,
                  itemBuilder: (_, i) => ListTile(
                      key: ValueKey('med_game_${rows[i].key}'),
                      dense: true,
                      title: Text(rows[i].value, style: _cell()),
                      subtitle: Text(rows[i].key, style: _cell(p.muted)),
                      onTap: () => Navigator.of(ctx).pop(rows[i].key)),
                ),
              ),
            ]),
          ),
          actions: [TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Abbrechen')))],
        );
      }),
    );
  }

  // -- Workshop ----------------------------------------------------------------------------------------------
  void _actItem(String action, [WorkshopItem? item]) {
    item ??= _shownItems.where((i) => _rows.contains(i.folder)).firstOrNull;
    if (item == null) return _pickFirst();
    switch (action) {
      case 'folder':
        if (item.state == 'missing') return setState(() => _status = medT('med_state_missing'));
        h.openPath(item.folder);
      case 'subs':
        h.openUrl(MediaLibrary.subscriptionsUrl(item.appid));
      default:
        h.openUrl(action == 'steam' ? item.steamUrl : item.url);
    }
  }

  Future<void> _clean() async {
    var rest = [for (final i in _items ?? const <WorkshopItem>[]) if (i.state == 'orphan') i];
    final chosen = {for (final i in rest) if (_rows.contains(i.folder)) i.appFolder};
    if (chosen.isNotEmpty) rest = [for (final i in rest) if (chosen.contains(i.appFolder)) i];
    if (rest.isEmpty) return setState(() => _status = medT('med_nothing'));
    final names = {for (final i in rest) _name('${i.appid}')}.toList()..sort();
    final ok = await h.confirm(
        title: medT('med_title'),
        message: medT('med_ask_clean', {
          'n': names.length,
          'size': _size(rest.fold(0, (a, i) => a + i.size)),
          'games': names.take(12).join('\n') + (names.length > 12 ? '\n…' : ''),
        }),
        okLabel: medT('med_clean'),
        danger: true);
    if (!ok) return;
    await _work(() async {
      final out = await MediaLibrary.clean(rest, h.steam, trash: h.trash);
      await _readWorkshop();
      _finished(out, medT('med_cleaned', {'n': out.done, 'size': _size(out.size)}));
    });
  }

  // -- look ------------------------------------------------------------------------------------------------------
  TextStyle _cell([Color? color, double size = 12.5]) => TextStyle(color: color ?? p.text, fontSize: size);

  static String _when(num seconds) {
    if (seconds <= 0) return '';
    final d = DateTime.fromMillisecondsSinceEpoch((seconds * 1000).round());
    String two(int n) => '$n'.padLeft(2, '0');
    return '${d.year}-${two(d.month)}-${two(d.day)} ${two(d.hour)}:${two(d.minute)}';
  }

  Widget _button(String key, VoidCallback onPressed, {bool danger = false}) => OutlinedButton(
      key: ValueKey(key),
      onPressed: _busy ? null : onPressed,
      style: OutlinedButton.styleFrom(foregroundColor: danger ? p.danger : p.accent, side: BorderSide(color: p.cardBorder)),
      child: Text(medT(key), style: const TextStyle(fontSize: 12)));

  Widget _choice(String key, Map<String, String> texts, [String label = '']) => SizedBox(
        width: 330,
        child: DropdownButtonFormField<String>(
          key: ValueKey('opt_$key'),
          initialValue: o.text(key),
          isExpanded: true,
          isDense: true,
          dropdownColor: p.surface,
          style: _cell(),
          decoration: InputDecoration(labelText: label.isEmpty ? null : medT(label), isDense: true),
          items: [
            for (final e in texts.entries)
              DropdownMenuItem(value: e.key, child: Text(medT(e.value), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => _set(key, v!),
        ),
      );

  Widget _check(String key, String label) => CheckboxListTile(
      key: ValueKey('opt_$key'),
      dense: true,
      contentPadding: EdgeInsets.zero,
      controlAffinity: ListTileControlAffinity.leading,
      value: o.on(key),
      title: Text(medT(label), style: _cell()),
      onChanged: (v) => _set(key, v == true));

  Widget _field(String key, String label) => SizedBox(
        width: 330,
        child: Focus(
          onFocusChange: (on) {
            if (!on) _take(key);
          },
          child: TextField(
              key: ValueKey('opt_$key'),
              controller: _fields[key],
              style: _cell(),
              decoration: InputDecoration(labelText: medT(label), labelStyle: _cell(p.muted), isDense: true),
              onSubmitted: (_) => _take(key)),
        ),
      );

  void _take(String key) {
    final text = _fields[key]!.text.trim();
    if (text != _shown(key)) _set(key, text);
    _fields[key]!.text = _shown(key);
  }

  Widget _options() {
    Widget part(String title, List<Widget> rows) => Padding(
          padding: const EdgeInsets.only(bottom: 14),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(medT(title), style: TextStyle(color: p.accent, fontSize: 13, fontWeight: FontWeight.w700)),
            for (final r in rows) Padding(padding: const EdgeInsets.only(top: 6), child: r),
          ]),
        );
    return Material(
      type: MaterialType.transparency,
      child: ListView(key: const ValueKey('med_options'), children: [
        part('med_tab_shots', [
          _choice('shots_double', {'open': 'med_open', 'folder': 'med_folder', 'steam': 'med_steam'}, 'med_opt_double'),
          _field('shots_thumb_size', 'med_opt_thumb'),
          _check('shots_autoscan', 'med_opt_autoscan'),
          _check('shots_all_accounts', 'med_opt_accounts'),
        ]),
        part('med_tab_workshop', [
          _choice('workshop_double', {'web': 'med_web', 'steam': 'med_in_steam', 'folder': 'med_folder'}, 'med_opt_double'),
          _check('workshop_titles', 'med_opt_titles'),
        ]),
        part('med_opt_export', [
          _choice('shots_export_kind', {for (final k in kMediaChoices['shots_export_kind']!) k: 'med_opt_kind_$k'}),
          _check('shots_export_readable', 'med_opt_readable'),
          _check('shots_export_folders', 'med_opt_folders'),
        ]),
        part('med_opt_add', [
          _choice('shots_add_date', {for (final k in kMediaChoices['shots_add_date']!) k: 'med_opt_date_$k'}),
          _field('shots_add_quality', 'med_opt_quality'),
          _field('shots_add_max_side', 'med_opt_side'),
        ]),
        part('med_opt_backup', [
          _field('shots_backup_dir', 'med_opt_backup_dir'),
          _field('shots_backup_keep', 'med_opt_keep'),
        ]),
      ]),
    );
  }

  void _flip(Set<String> set, String key) => setState(() => set.contains(key) ? set.remove(key) : set.add(key));

  Widget _shotsView(List<Shot> shots) {
    final games = MediaLibrary.byGame(shots, _name);
    final shown = _games.isEmpty ? shots : [for (final s in shots) if (_games.contains(s.game)) s];
    final width = o.number('shots_thumb_size').toDouble();
    return Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      SizedBox(
        width: 270,
        child: Material(
          type: MaterialType.transparency,
          child: ListView.builder(
            itemCount: games.length,
            itemBuilder: (_, i) {
              final g = games[i];
              return ListTile(
                  key: ValueKey('med_row_${g.game}'),
                  dense: true,
                  visualDensity: VisualDensity.compact,
                  selected: _games.contains(g.game),
                  selectedTileColor: p.accent.withValues(alpha: 0.15),
                  title: Text(g.name, maxLines: 1, overflow: TextOverflow.ellipsis, style: _cell()),
                  subtitle: Text('${medT('med_col_count')}: ${g.shots.length} · ${_size(g.size)}\n${_when(g.newest)}', style: _cell(p.muted, 11.5)),
                  onTap: () => _flip(_games, g.game));
            },
          ),
        ),
      ),
      VerticalDivider(width: 9, color: p.cardBorder),
      Expanded(
        child: GridView.builder(
          key: const ValueKey('med_grid'),
          gridDelegate: SliverGridDelegateWithMaxCrossAxisExtent(
              maxCrossAxisExtent: width + 12, mainAxisExtent: width * 9 / 16 + 30, crossAxisSpacing: 6, mainAxisSpacing: 6),
          itemCount: shown.length,
          itemBuilder: (_, i) => _picture(shown[i], width),
        ),
      ),
    ]);
  }

  Widget _picture(Shot s, double width) {
    final on = _picked.contains(s.path);
    final small = s.thumb != null && width <= kThumbWidth;
    return Tooltip(
      message: [if (s.caption.isNotEmpty) s.caption, s.name, _size(s.size)].join('\n'),
      waitDuration: const Duration(milliseconds: 600),
      child: InkWell(
        key: ValueKey('med_shot_${s.name}'),
        onTap: () => _flip(_picked, s.path),
        onDoubleTap: () => _act(o.text('shots_double'), s),
        child: Container(
          padding: const EdgeInsets.all(3),
          decoration: BoxDecoration(
              border: Border.all(color: on ? p.accent : p.cardBorder, width: on ? 2 : 1), borderRadius: BorderRadius.circular(6)),
          child: Column(children: [
            Expanded(
              child: Image.file(File(small ? s.thumb! : s.path),
                  cacheWidth: width.round() * 2,
                  fit: BoxFit.contain,
                  gaplessPlayback: true,
                  errorBuilder: (_, _, _) => Icon(Icons.broken_image_outlined, color: p.muted)),
            ),
            Row(children: [
              Expanded(child: Text(_when(s.taken), maxLines: 1, overflow: TextOverflow.ellipsis, style: _cell(p.muted, 11))),
              if (s.uploaded) Icon(Icons.cloud_done_outlined, size: 13, color: p.accent),
            ]),
          ]),
        ),
      ),
    );
  }

  Widget _workshopView(List<WorkshopItem> items) => Material(
        type: MaterialType.transparency,
        child: ListView.builder(
          key: const ValueKey('med_items'),
          itemCount: items.length,
          itemBuilder: (_, i) {
            final w = items[i];
            final color = switch (w.state) { 'ok' => p.text, 'outdated' => p.warning, 'gone' || 'missing' => p.danger, _ => p.muted };
            return GestureDetector(
              onDoubleTap: () => _actItem(o.text('workshop_double'), w),
              child: ListTile(
                key: ValueKey('med_item_${w.item}'),
                dense: true,
                visualDensity: VisualDensity.compact,
                selected: _rows.contains(w.folder),
                selectedTileColor: p.accent.withValues(alpha: 0.15),
                title: Text(w.title.isEmpty ? w.item : w.title, maxLines: 1, overflow: TextOverflow.ellipsis, style: _cell()),
                subtitle: Text(
                    [
                      _name('${w.appid}'),
                      if (w.size > 0) _size(w.size),
                      if (w.updated > 0) '${medT('med_col_updated')}: ${_when(w.updated)}',
                      if (w.subscribers > 0) '${medT('med_col_subs')}: ${w.subscribers}',
                    ].join(' · '),
                    maxLines: 1, overflow: TextOverflow.ellipsis, style: _cell(p.muted, 11.5)),
                trailing: Text(medT('med_state_${w.state}'), style: _cell(color, 12)),
                onTap: () => _flip(_rows, w.folder),
              ),
            );
          },
        ),
      );

  @override
  Widget build(BuildContext context) {
    final shots = _tab == 0 ? _shots : const <Shot>[];
    final items = _tab == 1 ? _shownItems : const <WorkshopItem>[];
    final sum = switch (_tab) {
      0 when _report != null => medT('med_sum_shots', {
          'n': shots.length,
          'size': _size(shots.fold(0, (a, s) => a + s.size)),
          'u': shots.where((s) => s.uploaded).length,
          'g': {for (final s in shots) s.game}.length,
        }),
      1 when _items != null => medT('med_sum_items', {
          'n': items.length,
          'size': _size(items.fold(0, (a, i) => a + i.size)),
          'o': items.where((i) => i.state == 'outdated').length,
          'r': items.where((i) => i.state == 'orphan').length,
        }),
      _ => '',
    };
    return AlertDialog(
      backgroundColor: p.surface,
      insetPadding: const EdgeInsets.all(20),
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(p.cardRadius), side: BorderSide(color: p.cardBorder)),
      title: Text(medT('med_title'), style: TextStyle(color: p.text)),
      content: SizedBox(
        width: 1060,
        height: 640,
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(medT('med_hint'), style: _cell(p.muted, 12)),
          const SizedBox(height: 8),
          Wrap(spacing: 8, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
            for (final (i, text) in [medT('med_tab_shots'), medT('med_tab_workshop'), medT('med_options')].indexed)
              ChoiceChip(
                  key: ValueKey('med_tab_$i'),
                  label: Text(text, style: _cell()),
                  selected: _tab == i,
                  onSelected: (_) {
                    setState(() {
                      _tab = i;
                      _status = '';
                    });
                    if (_missing) unawaited(_scan());
                  }),
            if (_tab < 2) ...[
              SizedBox(
                width: 260,
                child: TextField(
                    key: const ValueKey('med_search'),
                    controller: _search,
                    style: _cell(),
                    decoration: InputDecoration(isDense: true, hintText: medT('med_search')),
                    onChanged: (_) => setState(() {})),
              ),
              _button('med_scan', () => unawaited(_scan())),
            ],
          ]),
          const SizedBox(height: 8),
          if (_tab == 0) ...[
            Wrap(spacing: 10, runSpacing: 6, children: [
              _choice('shots_show', {for (final k in kMediaChoices['shots_show']!) k: 'med_opt_show_$k'}),
              _choice('shots_sort', {for (final k in kMediaChoices['shots_sort']!) k: 'med_opt_sort_$k'}, 'med_opt_sort'),
            ]),
            const SizedBox(height: 6),
          ],
          if (_tab == 1) ...[
            _choice('workshop_show', {for (final k in kMediaChoices['workshop_show']!) k: 'med_opt_w_$k'}),
            const SizedBox(height: 6),
          ],
          Expanded(child: switch (_tab) { 0 => _shotsView(shots), 1 => _workshopView(items), _ => _options() }),
          const SizedBox(height: 8),
          if (_tab == 0)
            Wrap(spacing: 8, runSpacing: 6, children: [
              _button('med_open', () => _act('open')),
              _button('med_folder', () => _act('folder')),
              _button('med_export', () => unawaited(_export())),
              _button('med_add', () => unawaited(_add())),
              _button('med_delete', () => unawaited(_delete()), danger: true),
              _button('med_backups', () => unawaited(_backups())),
              _button('med_steam', () => _act('steam')),
            ]),
          if (_tab == 1)
            Wrap(spacing: 8, runSpacing: 6, children: [
              _button('med_web', () => _actItem('web')),
              _button('med_in_steam', () => _actItem('steam')),
              _button('med_folder', () => _actItem('folder')),
              _button('med_subs', () => _actItem('subs')),
              _button('med_own', () => h.openUrl(MediaLibrary.ownItemsUrl)),
              _button('med_clean', () => unawaited(_clean()), danger: true),
            ]),
          const SizedBox(height: 6),
          Text(_status.isEmpty || (!_busy && _status.startsWith(medT('med_loading'))) ? sum : _status,
              key: const ValueKey('med_status'), maxLines: 2, overflow: TextOverflow.ellipsis, style: _cell(p.muted, 12)),
        ]),
      ),
      actions: [TextButton(onPressed: () => Navigator.of(context).pop(), child: Text(tr('Schließen')))],
    );
  }
}
