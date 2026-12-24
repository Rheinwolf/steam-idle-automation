import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'core/game_cheats.dart';
import 'core/game_mods.dart';
import 'core/kept.dart';
import 'core/l10n.dart';
import 'core/save_editor.dart';
import 'core/savegames.dart';
import 'theme.dart';

/// What the window „Cheats & plain text“ needs from the app.
class CheatHost {
  const CheatHost({
    required this.palette,
    required this.language,
    required this.options,
    required this.saveOptions,
    required this.library,
    required this.saves,
    required this.sedOptions,
    required this.backupRoot,
    required this.runningGames,
    required this.installFolder,
    required this.openUrl,
    required this.confirm,
    required this.askPath,
    required this.openExpert,
    required this.log,
    this.cacheRules = const {},
  });

  final Map<dynamic, dynamic> cacheRules; // v4.5.7: how old the newest mod version may be

  final AppPalette palette;
  final String language;
  final Map<String, Object> options;
  final Future<void> Function(Map<String, Object> options) saveOptions;
  final Set<int> library;

  /// The saves on this PC (looks for them first when nobody did yet).
  final Future<List<SaveSet>> Function() saves;
  final SedOptions sedOptions;
  final String backupRoot;

  /// Games that run right now and were not started by this app.
  final Future<Set<int>> Function() runningGames;
  final Future<String?> Function(int appid) installFolder;
  final void Function(String url) openUrl;
  final Future<bool> Function(String title, String message) confirm;
  final Future<String?> Function(String title) askPath;
  final Future<void> Function(SaveSet? save, String? file) openExpert;
  final void Function(String message) log;
}

/// Values in plain words, ready-made cheats, the game's own codes and mods (v4.0.0).
/// All rules are in `game_cheats.dart` / `game_mods.dart`.
class CheatDialog extends StatefulWidget {
  const CheatDialog({super.key, required this.host, required this.defs, this.appid = 0, this.save});
  final CheatHost host;
  final CheatDefinitions defs;
  final int appid;
  final SaveSet? save;

  static Future<void> show(BuildContext context, CheatHost host, {int appid = 0, SaveSet? save}) async {
    final defs = await CheatDefinitions.load(own: '${host.options['cheats_own_file'] ?? ''}');
    if (!context.mounted) return;
    await showDialog<void>(
        context: context,
        barrierDismissible: false,
        builder: (_) => CheatDialog(host: host, defs: defs, appid: appid, save: save));
  }

  @override
  State<CheatDialog> createState() => _CheatDialogState();
}

class _CheatDialogState extends State<CheatDialog> {
  late CheatDefinitions defs = widget.defs;
  late Map<String, Object> opts = Map.of(widget.host.options);
  final query = TextEditingController();
  late final own = TextEditingController(text: '${opts['cheats_own_file'] ?? ''}');
  final inputs = <String, TextEditingController>{};
  final focus = <String, FocusNode>{};
  final folders = <int, String?>{};
  final releases = <String, ModRelease>{};
  var saves = <SaveSet>[];
  var scanning = true;
  var busy = false;
  var advanced = false;
  Json? game;
  var appid = 0;
  var lock = '';
  var status = '';
  var openError = '';
  PlainDoc? doc;
  var slots = <CheatSlot>[];
  var targets = <CheatSlot>[];
  var target = 0;

  CheatHost get host => widget.host;
  AppPalette get p => host.palette;
  bool get group => opts['cheats_group_digits'] != false;

  String tx(String key, [Map<String, Object?> args = const {}]) => defs.text(key, host.language, args);
  String number(num v) => formatNumber(v, host.language, group);
  List<Json> list(String key) => [for (final x in game?[key] as List? ?? const []) (x as Map).cast<String, dynamic>()];

  @override
  void initState() {
    super.initState();
    if (widget.save != null) saves = [widget.save!];
    if (defs.errors.isNotEmpty) status = tx('own_errors', {'error': defs.errors.join(' · ')});
    final g = widget.appid == 0 ? null : defs.game(widget.appid);
    if (g != null) _openGame(g, widget.appid);
    unawaited(_findSaves());
  }

  @override
  void dispose() {
    query.dispose();
    own.dispose();
    _clearInputs();
    super.dispose();
  }

  void _clearInputs() {
    for (final c in inputs.values) {
      c.dispose();
    }
    for (final f in focus.values) {
      f.dispose();
    }
    inputs.clear();
    focus.clear();
  }

  Future<void> _findSaves() async {
    final found = await host.saves();
    if (!mounted) return;
    setState(() {
      saves = [if (widget.save != null) widget.save!, for (final s in found) if (s.appid != widget.save?.appid) s];
      scanning = false;
      if (game != null && doc == null) _loadSlots();
    });
  }

  // ---- one game
  SaveSet? get _save {
    final ids = game == null ? const <int>[] : CheatDefinitions.appids(game!);
    return saves.where((s) => ids.contains(s.appid)).firstOrNull;
  }

  void _openGame(Json g, int id) {
    game = g;
    appid = id;
    lock = defs.lockReason(id);
    _loadSlots();
    unawaited(_lookUpFolder(g, id));
  }

  void _loadSlots() {
    _setDoc(null);
    openError = '';
    slots = [];
    targets = [];
    target = 0;
    final s = _save;
    if (s == null || lock.isNotEmpty) return;
    final files = SaveEditor.listFiles(
        cloud: s.path,
        places: [for (final l in s.locations) (l.portable.isNotEmpty ? l.portable : l.path, l.path, l.kind)],
        options: SedOptions(listAll: true));
    slots = list('fields').isEmpty ? [] : cheatSlots(files, game!);
    targets = cheatSlots(files, game!, key: 'import');
    if (slots.isNotEmpty) _openPath(slots.first.path);
  }

  void _setDoc(PlainDoc? d) {
    doc = d;
    _clearInputs();
    if (d == null) return;
    for (final id in d.fields.keys) {
      inputs[id] = TextEditingController(text: number(d.value(id)));
      focus[id] = FocusNode()
        ..addListener(() {
          if (mounted && focus[id]?.hasFocus == false) setState(() => _typed(id));
        });
    }
  }

  bool _openPath(String path) {
    try {
      _setDoc(PlainDoc.open(path, game!, options: host.sedOptions, opts: opts));
      return true;
    } catch (e) {
      _setDoc(null);
      status = openError = tx('open_failed', {'error': '$e'});
      return false;
    }
  }

  /// Install folder (anti-cheat check, mods) and the newest mod versions.
  Future<void> _lookUpFolder(Json g, int id) async {
    final folder = await host.installFolder(id);
    final found = <String, ModRelease>{};
    if (opts['cheats_mod_updates'] != false) {
      for (final m in list('mods')) {
        if (GameMods.check(m).isNotEmpty || releases.containsKey(m['id'])) continue;
        try {
          found['${m['id']}'] = await Kept.latestMod(m, host.cacheRules);
        } catch (_) {} // no network: the button asks again
      }
    }
    if (!mounted) return;
    setState(() {
      folders[id] = folder;
      releases.addAll(found);
      if (!identical(game, g)) return;
      final now = defs.lockReason(id, folder);
      if (now != lock) {
        lock = now;
        _setDoc(null);
      }
    });
  }

  Future<bool> _mayLeave() async => doc?.dirty != true || await host.confirm(tx('title'), tx('discard'));

  Future<void> _pick(CheatRow r) async {
    if (identical(r.game, game) || !await _mayLeave() || !mounted) return;
    setState(() {
      status = '';
      _openGame(r.game, r.appid);
    });
  }

  void _refresh() {
    final d = doc;
    if (d == null) return;
    for (final e in inputs.entries) {
      final text = number(d.value(e.key));
      if (e.value.text != text) e.value.text = text;
    }
    status = d.edits.isEmpty ? '' : tx('unsaved', {'n': d.edits.length});
  }

  void _typed(String id) {
    final d = doc, text = inputs[id]?.text;
    if (d == null || text == null || text == number(d.value(id))) return;
    try {
      d.setPlain(id, parseNumber(text, d.kindOf(id)));
      _refresh();
    } catch (_) {
      final (low, high) = d.limits(id);
      _refresh();
      status = tx('bad_value', {'min': number(low), 'max': number(high)});
    }
  }

  Future<bool> _running() async {
    if (opts['cheats_check_running'] == false) return false;
    final ids = CheatDefinitions.appids(game!);
    return (await host.runningGames()).any(ids.contains);
  }

  void _say(String text) {
    if (mounted) setState(() => status = text);
  }

  Future<void> _saveDoc() async {
    final d = doc;
    if (d == null) return;
    setState(() => inputs.keys.toList().forEach(_typed)); // a number typed without leaving the field
    if (!d.dirty) return;
    if (await _running()) return _say(tx('running'));
    if (opts['cheats_confirm'] != false &&
        !await host.confirm(
            tx('title'), '${tx('confirm')}\n\n${describeCheatChanges(d, defs, host.language, group)}')) {
      return;
    }
    try {
      final made = d.save(backupRoot: host.backupRoot, appid: appid);
      host.log('${game!['name']}: ${tx('saved')} ${made ?? ''}'.trimRight());
      if (!mounted) return;
      setState(() {
        _refresh();
        status = '${tx('saved')} ${tx('cloud_hint')}';
      });
    } on SedChangedOnDisk {
      _say(tx('changed_on_disk'));
    } catch (e) {
      _say('$e' == 'verify' ? tx('verify_failed') : tx('failed', {'error': '$e'}));
    }
  }

  Future<void> _undo(String path) async {
    if (await _running()) return _say(tx('running'));
    try {
      final done = await SaveEditor.restoreLast(host.backupRoot, path, appid);
      if (!mounted) return;
      setState(() {
        if (done != null && doc?.path == path) _openPath(path);
        status = tx(done != null ? 'undone' : 'no_backup');
      });
    } catch (e) {
      _say(tx('failed', {'error': '$e'}));
    }
  }

  Future<void> _chooseFile() async {
    if (!await _mayLeave()) return;
    final path = (await host.askPath(tx('slot')))?.trim() ?? '';
    if (path.isEmpty || !mounted) return;
    setState(() {
      if (_openPath(path) && slots.every((s) => s.path != path)) {
        slots.insert(0, CheatSlot(path, cheatSlotLabel(game!, path), DateTime.now()));
      }
    });
  }

  Future<void> _import(String to) async {
    if (await _running()) return _say(tx('running'));
    final from = (await host.askPath(tx('import')))?.trim() ?? '';
    if (from.isEmpty || !await host.confirm(tx('title'), tx('import_confirm', {'file': to.split(RegExp(r'[\\/]')).last}))) return;
    try {
      cheatImportFile(from, to, backupRoot: host.backupRoot, appid: appid, keep: host.sedOptions.backupKeep);
      _say('${tx('import_done')} ${tx('cloud_hint')}');
    } catch (e) {
      _say(tx('failed', {'error': '$e'}));
    }
  }

  Future<void> _runMod(Json mod, {bool remove = false}) async {
    final folder = GameMods.gameFolder(mod, folders[appid]);
    if (await _running()) return _say(tx('running'));
    var rel = releases[mod['id']];
    final ok = await host.confirm(
        tx('title'),
        remove
            ? tx('m_remove_confirm', {'name': mod['name']})
            : tx('m_confirm', {'name': mod['name'], 'v': rel?.version ?? '', 'repo': mod['repo']}));
    if (!ok || !mounted) return;
    setState(() => busy = true);
    String msg;
    try {
      if (!remove || rel == null) rel = await GameMods.fetchLatest(mod); // what is installed is asked for now
      releases['${mod['id']}'] = rel;
      await GameMods.runSetup(mod, rel, folder, remove: remove);
      msg = remove ? tx('m_removed') : tx('m_done', {'key': mod['key']});
    } on ModError catch (e) {
      msg = switch (e.code) {
        'windows' => tx('m_windows'),
        'no_game' => tx('m_no_game'),
        _ => tx('failed', {'error': '$e'}),
      };
    } catch (e) {
      msg = tx('failed', {'error': '$e'});
    }
    host.log('${mod['name']}: $msg');
    if (!mounted) return;
    setState(() {
      busy = false;
      status = msg;
    });
  }

  Future<void> _setOption(String key, Object value) async {
    final ownBefore = opts['cheats_own_file'];
    setState(() {
      opts[key] = value;
      doc?.opts = opts;
      if (key == 'cheats_group_digits') _refresh();
    });
    await host.saveOptions(opts);
    if (opts['cheats_own_file'] == ownBefore) return;
    final fresh = await CheatDefinitions.load(own: '${opts['cheats_own_file']}');
    if (!mounted) return;
    setState(() {
      defs = fresh;
      status = fresh.errors.isEmpty ? '' : tx('own_errors', {'error': fresh.errors.join(' · ')});
    });
  }

  // ---- drawing
  TextStyle _st([Color? c, double size = 12.5]) => TextStyle(color: c ?? p.text, fontSize: size);

  Widget _hint(String text) =>
      Padding(padding: const EdgeInsets.only(top: 6), child: Text(text, style: _st(p.muted, 12).copyWith(height: 1.35)));

  Widget _box(String title, List<Widget> children) => Container(
        width: double.infinity,
        margin: const EdgeInsets.only(top: 10),
        padding: const EdgeInsets.all(10),
        decoration: BoxDecoration(
            color: p.card,
            borderRadius: BorderRadius.circular(p.cardRadius * 0.6),
            border: Border.all(color: p.cardBorder)),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(title, style: _st().copyWith(fontWeight: FontWeight.w700)),
          const SizedBox(height: 6),
          ...children,
        ]),
      );

  Widget _check(String key, String label) => Row(mainAxisSize: MainAxisSize.min, children: [
        Checkbox(key: ValueKey(key), value: opts[key] == true, onChanged: (v) => unawaited(_setOption(key, v == true))),
        Flexible(child: Text(tx(label), style: _st(null, 12))),
        const SizedBox(width: 8),
      ]);

  Widget _small(String label, VoidCallback? onTap, {Key? key}) => OutlinedButton(
      key: key,
      style: OutlinedButton.styleFrom(visualDensity: VisualDensity.compact, padding: const EdgeInsets.symmetric(horizontal: 10)),
      onPressed: onTap,
      child: Text(label, style: const TextStyle(fontSize: 12)));

  String _slotText(CheatSlot s) {
    String two(int v) => '$v'.padLeft(2, '0');
    final t = s.modified.toLocal();
    return '${s.label}  (${two(t.day)}.${two(t.month)}.${t.year} ${two(t.hour)}:${two(t.minute)})';
  }

  Widget _slotPicker(List<CheatSlot> from, int value, void Function(int) set) => DropdownButton<int>(
        value: value,
        isDense: true,
        dropdownColor: p.surface,
        style: _st(null, 12),
        items: [for (final (i, s) in from.indexed) DropdownMenuItem(value: i, child: Text(_slotText(s)))],
        onChanged: (v) {
          if (v != null) set(v);
        },
      );

  Widget _values() {
    final d = doc;
    return _box(tx('values'), [
      Wrap(spacing: 6, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
        Text(tx('slot'), style: _st()),
        if (d != null && slots.isNotEmpty)
          _slotPicker(slots, slots.indexWhere((s) => s.path == d.path).clamp(0, slots.length - 1), (i) async {
            if (await _mayLeave() && mounted) setState(() => _openPath(slots[i].path));
          }),
        _small(tx('reload'), () async {
          if (!await _mayLeave() || !mounted) return;
          setState(() {
            status = '';
            d == null ? _loadSlots() : _openPath(d.path!);
          });
        }),
        _small(tx('choose'), () => unawaited(_chooseFile())),
        _small(tx('expert'), () => unawaited(host.openExpert(_save, d?.path)), key: const ValueKey('cheat_expert')),
      ]),
      if (d == null)
        _hint(scanning ? tx('scanning') : (openError.isEmpty ? tx('no_saves') : openError))
      else ...[
        const SizedBox(height: 6),
        for (final MapEntry(key: id, value: f) in d.fields.entries)
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 3),
            child: Wrap(spacing: 8, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
              SizedBox(width: 210, child: Text(tx('${f['label']}'), style: _st())),
              SizedBox(
                width: 170,
                child: TextField(
                  key: ValueKey('cheat_value_$id'),
                  controller: inputs[id],
                  focusNode: focus[id],
                  textAlign: TextAlign.right,
                  style: _st(null, 13),
                  decoration: const InputDecoration(isDense: true),
                  onSubmitted: (_) => setState(() => _typed(id)),
                ),
              ),
              for (final q in [for (final x in f['quick'] as List? ?? const []) (x as Map).cast<String, dynamic>()])
                _small(cheatQuickLabel(q, defs, host.language, group), () {
                  setState(() {
                    d.change(id, '${q['op']}', q['value'] as num? ?? 0);
                    _refresh();
                  });
                }, key: ValueKey('cheat_quick_${id}_${q['op']}_${q['value']}')),
            ]),
          ),
        if (d.cheats().isNotEmpty) ...[
          const SizedBox(height: 8),
          Text(tx('ready'), style: _st().copyWith(fontWeight: FontWeight.w700)),
          const SizedBox(height: 4),
          Wrap(spacing: 6, runSpacing: 6, children: [
            for (final c in d.cheats())
              FilledButton.tonal(
                  key: ValueKey('cheat_run_${c['id']}'),
                  onPressed: () => setState(() {
                        d.apply(c);
                        _refresh();
                      }),
                  child: Text('★ ${defs.itemText(c, 'label', host.language, group)}', style: const TextStyle(fontSize: 12.5))),
          ]),
        ],
      ],
    ]);
  }

  Widget _importBox() => _box(tx('slot'), [
        if (targets.isEmpty)
          _hint(tx(scanning ? 'scanning' : 'no_saves'))
        else
          Wrap(spacing: 8, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
            _slotPicker(targets, target, (i) => setState(() => target = i)),
            _small(tx('import'), () => unawaited(_import(targets[target].path))),
            _small(tx('undo'), () => unawaited(_undo(targets[target].path))),
          ]),
      ]);

  Widget _codesBox() => _box(tx('own'), [
        for (final c in list('codes'))
          ListTile(
            dense: true,
            visualDensity: VisualDensity.compact,
            contentPadding: EdgeInsets.zero,
            title: Text.rich(TextSpan(children: [
              TextSpan(text: '${c['code']}', style: _st(p.accent).copyWith(fontFamily: 'monospace', fontWeight: FontWeight.w700)),
              TextSpan(text: '   ${defs.itemText(c, 'effect', host.language, group)}', style: _st()),
            ])),
            subtitle: Text(defs.itemText(c, 'where', host.language, group), style: _st(p.muted, 11.5)),
            trailing: IconButton(
              tooltip: tx('copy'),
              icon: Icon(Icons.copy_rounded, size: 16, color: p.accent),
              onPressed: () {
                unawaited(Clipboard.setData(ClipboardData(text: '${c['code']}')));
                _say(tx('copied', {'code': c['code']}));
              },
            ),
          ),
      ]);

  Widget _modBox(Json mod) {
    final known = !busy && folders.containsKey(appid);
    final folder = known ? GameMods.gameFolder(mod, folders[appid]) : null;
    final now = GameMods.installedVersion(mod, folder);
    final rel = releases[mod['id']];
    final newer = rel != null && GameMods.hasUpdate(now, rel.version);
    final text = !known
        ? tx('m_working')
        : [
            now.isNotEmpty ? tx('m_installed', {'v': now}) : tx(folder != null ? 'm_not_installed' : 'm_no_game'),
            if (rel != null) tx('m_latest', {'v': rel.version}),
          ].join(' · ');
    return _box('🧩 ${tx('m_mod')}: ${mod['name']}', [
      Text(tx('${mod['about']}'), style: _st(p.muted, 12)),
      Padding(padding: const EdgeInsets.symmetric(vertical: 6), child: Text(text, style: _st())),
      Wrap(spacing: 6, runSpacing: 6, children: [
        FilledButton(
            key: ValueKey('cheat_mod_${mod['id']}'),
            onPressed: folder != null && (now.isEmpty || newer || rel == null) ? () => unawaited(_runMod(mod)) : null,
            child: Text(tx(now.isNotEmpty ? 'm_update' : 'm_install'))),
        OutlinedButton(
            onPressed: now.isNotEmpty ? () => unawaited(_runMod(mod, remove: true)) : null, child: Text(tx('m_remove'))),
        OutlinedButton(onPressed: () => host.openUrl(GameMods.pageUrl(mod)), child: Text('🌐 ${tx('m_page')}')),
      ]),
    ]);
  }

  Widget _body() {
    final g = game;
    if (g == null) return _hint(tx('pick'));
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text('${g['name']}', style: TextStyle(color: p.text, fontSize: 16, fontWeight: FontWeight.w800)),
      if (lock.isNotEmpty)
        _hint('🔒 ${tx('locked_$lock')}')
      else ...[
        for (final m in list('mods'))
          if (GameMods.check(m).isEmpty) _modBox(m),
        if (list('fields').isNotEmpty) _values(),
        if ((g['import'] as List? ?? const []).isNotEmpty) _importBox(),
        if (list('codes').isNotEmpty) _codesBox(),
        for (final n in g['notes'] as List? ?? const []) _hint('ℹ ${tx('$n')}'),
        for (final u in g['links'] as List? ?? const [])
          TextButton(onPressed: () => host.openUrl('$u'), child: Text('🌐 ${Uri.parse('$u').host}')),
      ],
    ]);
  }

  @override
  Widget build(BuildContext context) {
    final rows = cheatRows(defs,
        library: host.library,
        saves: {for (final s in saves) s.appid},
        query: query.text,
        onlyLibrary: opts['cheats_only_library'] == true);
    final can = doc != null && lock.isEmpty && !busy;
    return AlertDialog(
      backgroundColor: p.surface,
      title: Text(tx('title'), style: TextStyle(color: p.text)),
      content: SizedBox(
        width: 1120,
        height: 720,
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(tx('intro'), style: _st(p.muted, 12)),
          const SizedBox(height: 8),
          Expanded(
            child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              SizedBox(
                width: 290,
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  TextField(
                    key: const ValueKey('cheat_search'),
                    controller: query,
                    onChanged: (_) => setState(() {}),
                    style: _st(),
                    decoration: InputDecoration(
                        isDense: true, hintText: tx('search'), prefixIcon: const Icon(Icons.search_rounded, size: 18)),
                  ),
                  _check('cheats_only_library', 'only_library'),
                  Expanded(
                    child: ListView(key: const ValueKey('cheat_list'), children: [
                      for (final r in rows)
                        ListTile(
                          key: ValueKey('cheat_game_${r.game['id']}'),
                          dense: true,
                          visualDensity: VisualDensity.compact,
                          selected: identical(r.game, game),
                          selectedTileColor: p.accent.withValues(alpha: 0.14),
                          title: Text(
                              '${const {'locked': '🔒', 'values': '💾', 'cheats': '🎮'}[r.offers]} ${r.game['name']}'
                              '${r.inLibrary ? ' ✓' : ''}',
                              style: _st()),
                          onTap: () => unawaited(_pick(r)),
                        ),
                    ]),
                  ),
                  TextButton(onPressed: () => host.openUrl(kCheatsSuggestUrl), child: Text(tx('suggest'))),
                ]),
              ),
              const SizedBox(width: 12),
              Expanded(child: SingleChildScrollView(key: const ValueKey('cheat_body'), child: _body())),
            ]),
          ),
          if (advanced)
            Wrap(crossAxisAlignment: WrapCrossAlignment.center, children: [
              _check('cheats_prefer', 'opt_prefer'),
              _check('cheats_verify', 'opt_verify'),
              _check('cheats_check_running', 'opt_check_running'),
              _check('cheats_group_digits', 'opt_group_digits'),
              _check('cheats_mod_updates', 'opt_mods'),
              SizedBox(
                width: 420,
                child: TextField(
                  key: const ValueKey('cheats_own_file'),
                  controller: own,
                  style: _st(null, 12),
                  decoration: InputDecoration(isDense: true, labelText: tx('opt_own_file')),
                  onSubmitted: (v) => unawaited(_setOption('cheats_own_file', v.trim())),
                ),
              ),
            ]),
          const SizedBox(height: 6),
          Text(status, key: const ValueKey('cheat_status'), style: _st(p.muted, 12)),
          Wrap(spacing: 8, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
            FilledButton(
                key: const ValueKey('cheat_save'),
                onPressed: can ? () => unawaited(_saveDoc()) : null,
                child: Text(tx('save'))),
            OutlinedButton(
                key: const ValueKey('cheat_undo'),
                onPressed: can ? () => unawaited(_undo(doc!.path!)) : null,
                child: Text(tx('undo'))),
            _check('cheats_confirm', 'opt_confirm'),
            _check('cheats_clamp', 'opt_clamp'),
            TextButton(
                key: const ValueKey('cheat_advanced'),
                onPressed: () => setState(() => advanced = !advanced),
                child: Text('${tx('advanced')} ${advanced ? '▾' : '▸'}')),
          ]),
        ]),
      ),
      actions: [
        TextButton(
            key: const ValueKey('cheat_close'),
            onPressed: () async {
              if (await _mayLeave() && context.mounted) Navigator.of(context).pop();
            },
            child: Text(tr('Schließen'))),
      ],
    );
  }
}
