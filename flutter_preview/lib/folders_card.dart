import 'dart:async';
import 'dart:io';

import 'package:flutter/material.dart';

import 'core/cache_manager.dart' show describeBytes;
import 'core/config_store.dart';
import 'core/desktop_shell.dart';
import 'core/folder_merge.dart';
import 'core/folder_move.dart';
import 'core/folder_texts.dart';
import 'core/l10n.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

String foldT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kFoldersDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

String foldError(MoveError e, {bool stays = true}) {
  final bytes = e.code == 'space' ? int.tryParse(e.detail) : null;
  final text = foldT('fold_err_${e.code}', {'path': e.path, 'detail': bytes == null ? e.detail : describeBytes(bytes)});
  return stays ? '${text.trim()}\n${foldT('fold_err_stays')}' : text.trim();
}

String foldResult(MoveResult r) {
  final error = r.error;
  if (error != null) return foldError(error);
  final joined = r.moved.where((m) => r.merged.contains(m.$1)).firstOrNull;
  return [
    if (r.files > 0) foldT('fold_done', {'files': r.files, 'size': describeBytes(r.size)}),
    if (joined != null) foldT('fold_done_merge', {'path': joined.$3}), // the other places went along
    for (final (place, _, dst) in r.moved.where((m) => !r.merged.contains(m.$1)))
      r.adopted.contains(place) ? foldT('fold_done_adopt', {'path': dst}) : '${foldT('fold_$place')}: $dst',
    if (r.left.isNotEmpty) foldT('fold_left', {'n': r.left.length, 'path': r.left.first}),
    if (r.both.isNotEmpty) foldT('fold_both', {'n': r.both.length, 'path': r.both.first}),
    for (final path in r.replaced) foldT('fold_replaced', {'path': path}),
    if (r.lost.isNotEmpty) '\n${foldLost(r.lost)}',
  ].join('\n');
}

/// Secrets by what the person calls them; several belong together.
const Map<String, String> _secrets = {
  'ai_key': 'fold_secret_ai',
  'free_sessionid': 'fold_secret_login',
  'free_steam_login_secure': 'fold_secret_login',
  'remote_token': 'fold_secret_phone',
  'remote_pair_secret': 'fold_secret_phone',
  'remote_relay_access': 'fold_secret_phone',
  'remote_relay_key': 'fold_secret_phone',
  'push_topic': 'fold_secret_push',
  'push_token': 'fold_secret_push',
};

/// v4.5.8: what has to be typed in again after Windows was installed anew.
String foldLost(List<String> lost) => foldT('fold_connect_lost', {
      'list': {for (final k in lost) foldT(_secrets[k] ?? k).replaceAll(RegExp(r'[\s:]+$'), '')}.join(', '),
    });

String _names(Iterable<String> places, String between) => [for (final x in places) foldT('fold_$x')].join(between);

/// What lies in the folder and what will happen to it.
String foldFound(MovePlan plan, FoundFolder found) {
  final used = found.used?.toIso8601String().substring(0, 16).replaceAll('T', ' ') ?? '?';
  return [
    foldT(found.places.contains(kData) ? 'fold_connect_ask' : 'fold_connect_caches',
        {'path': found.root, 'places': _names(found.places, '; '), 'when': used, 'games': found.games}),
    if (found.account.isNotEmpty) foldT('fold_connect_account', {'account': found.account}),
    if (found.missing.isNotEmpty) foldT('fold_connect_missing', {'list': found.missing.join(', ')}),
    if (found.lost.isNotEmpty) foldLost(found.lost),
    if (plan.steps.any((s) => inCloud(s.dst))) foldT('fold_ask_cloud', {'path': found.root}),
    if (plan.restart) foldT('fold_ask_restart'),
  ].join('\n\n');
}

String foldProgress(MoveProgress p) =>
    '${foldT(p.deleting ? 'fold_deleting' : p.merging ? 'fold_merging' : 'fold_copying', {'done': p.files, 'total': p.totalFiles, 'percent': (100 * p.share).round()})}\n${p.name}';

/// The question before a move. A place without files that only goes along is not worth a line.
String foldQuestion(MovePlan plan, Map<String, (int, int)> sizes, Set<String> chosen) {
  final moved = [for (final s in plan.steps) if (s.conflict != kAdopt) sizes[s.place] ?? (0, 0)];
  var steps = [for (final s in plan.steps) if (chosen.contains(s.place) || (sizes[s.place]?.$1 ?? 0) > 0) s];
  if (steps.isEmpty) steps = plan.steps;
  final cloud = plan.steps.where((s) => inCloud(s.dst)).firstOrNull;
  return [
    foldT('fold_ask', {
      'files': moved.fold<int>(0, (a, s) => a + s.$1),
      'size': describeBytes(moved.fold<int>(0, (a, s) => a + s.$2)),
      'list': [for (final s in steps) '${foldT('fold_${s.place}')}\n    ${s.src}\n    → ${s.dst}'].join('\n'),
    }),
    if (cloud != null) foldT('fold_ask_cloud', {'path': cloud.dst}),
    if (plan.restart) foldT('fold_ask_restart'),
  ].join('\n\n');
}

/// v4.2.6: every folder of the program in one table, moved after one question.
class FoldersCard extends StatefulWidget {
  const FoldersCard({
    super.key,
    required this.palette,
    required this.settings,
    required this.tiedUp,
    required this.save,
    required this.switchOver,
    required this.hold,
    required this.restart,
    required this.open,
    required this.say,
  });

  final AppPalette palette;
  final FolderSettings Function() settings;

  /// Something runs that a restart would break off.
  final bool Function() tiedUp;

  /// Saves one of the two options.
  final Future<void> Function(Map<String, Object> patch) save;

  /// The new places of backups and logs count from now on.
  final Future<void> Function(Map<String, String> changes) switchOver;

  /// Loads no store pictures while their file is being copied.
  final Future<void> Function(bool on) hold;

  /// Starts the program again; it comes back only when that did not work.
  final Future<void> Function() restart;
  final void Function(String folder) open;
  final void Function(String text) say;

  @override
  State<FoldersCard> createState() => FoldersCardState();
}

class FoldersCardState extends State<FoldersCard> {
  final Map<String, String> _targets = {};
  Map<String, (int, int)> _sizes = {};
  MoveProgress? _progress;
  File? _cancel;
  bool _busy = false, _advanced = false;
  String _wait = '';

  AppPalette get p => widget.palette;

  @override
  void initState() {
    super.initState();
    unawaited(_count());
  }

  /// A moment later and in slices: a browser profile has thousands of files.
  Future<void> _count() async {
    final s = widget.settings(), sizes = <String, (int, int)>{};
    for (final place in kFolderPlaces) {
      await Future<void>.delayed(const Duration(milliseconds: 20));
      if (!mounted) return;
      sizes[place] = measureStep(MoveStep(place, s.current(place), s.current(place)));
    }
    setState(() => _sizes = sizes);
  }

  void _set(String place, String target) => setState(() => _targets[place] = target);

  Future<String?> _askFolder(String title, String now) async {
    final text = TextEditingController(text: now);
    final folder = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        title: Text(title, style: TextStyle(color: p.text, fontSize: 16)),
        content: SizedBox(
          width: 560,
          child: TextField(
            key: const ValueKey('fold_path'),
            controller: text,
            autofocus: true,
            style: TextStyle(color: p.text, fontSize: 13),
            onSubmitted: (v) => Navigator.of(ctx).pop(v),
          ),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.of(ctx).pop(), child: Text(tr('Abbrechen'))),
          ElevatedButton(
            key: const ValueKey('fold_path_ok'),
            onPressed: () => Navigator.of(ctx).pop(text.text),
            child: Text(tr('OK')),
          ),
        ],
      ),
    );
    final path = folder?.trim() ?? '';
    return path.isEmpty ? null : path;
  }

  Future<void> _choose(String place) async {
    final s = widget.settings();
    final folder = await _askFolder(foldT('fold_$place'), _going(place) ?? s.current(place));
    if (folder != null && mounted) _set(place, suggestFolder(place, folder));
  }

  String? _going(String place) {
    final target = _targets[place] ?? '';
    return target.isEmpty || target.startsWith(':') ? null : target;
  }

  Future<void> _allInOne() async {
    final folder = await _askFolder(foldT('fold_all'), widget.settings().data);
    if (folder == null || !mounted) return;
    setState(() => _targets
      ..addAll({for (final place in kFolderPlaces) place: kStandard})
      ..[kData] = suggestFolder(kData, folder));
  }

  Future<String?> _dialog(String text, List<(String, String)> answers) => showDialog<String>(
        context: context,
        builder: (ctx) => AlertDialog(
          backgroundColor: p.surface,
          title: Text(foldT('fold_title'), style: TextStyle(color: p.text, fontSize: 16)),
          content: SizedBox(
            width: 620,
            child: SingleChildScrollView(child: Text(text, style: TextStyle(color: p.text, fontSize: 13, height: 1.4))),
          ),
          actions: [
            for (final (value, label) in answers)
              TextButton(key: ValueKey('fold_$value'), onPressed: () => Navigator.of(ctx).pop(value), child: Text(label)),
          ],
        ),
      );

  Future<void> _tell(String text) async {
    widget.say(text);
    if (mounted) await _dialog(text, [('ok', tr('OK'))]);
  }

  Future<void> _confirm() async {
    final s = widget.settings();
    final MovePlan plan;
    try {
      plan = makeMovePlan(_targets, s);
    } on MoveError catch (e) {
      return _tell(foldError(e));
    }
    if (plan.restart && widget.tiedUp()) return _tell(foldT('fold_busy'));
    final taken = plan.taken();
    if (taken.isNotEmpty) {
      final both = await _threeWays('fold_merge_ask', taken, kMerge, 'one');
      if (both == kMerge) return _join(() => mergePlan(plan, s), s);
      if (both != 'one' || !mounted) return;
      final answer = await _threeWays('fold_taken', taken, kAdopt, kReplace);
      if (answer != kAdopt && answer != kReplace) return;
      plan.answer(answer!);
    }
    if (!mounted) return;
    final sizes = {..._sizes, for (final step in plan.steps) if (_sizes[step.place] == null) step.place: measureStep(step)};
    final ok = await _dialog(foldQuestion(plan, sizes, _targets.keys.toSet()),
        [('cancel', tr('Abbrechen')), ('apply', foldT('fold_apply'))]);
    if (ok == 'apply' && mounted) await _move(plan, s);
  }

  /// The answers stand in the text itself, one "Yes = …" per line.
  Future<String?> _threeWays(String key, List<String> places, String yes, String no) {
    final text = foldT(key, {'places': _names(places, ', ')});
    final names = [for (final line in text.split('\n')) if (line.contains('=')) line.split('=').first.trim()];
    return _dialog(text, [
      ('cancel', names.length > 2 ? names[2] : tr('Abbrechen')),
      (no, names.length > 1 ? names[1] : no),
      (yes, names.isEmpty ? yes : names.first),
    ]);
  }

  /// v4.5.8: the folder the program used before, for example after Windows was installed again.
  Future<void> _connect() async {
    final s = widget.settings();
    final folder = await _askFolder(foldT('fold_connect'), Directory(s.data).parent.path);
    if (folder != null && mounted) await _join(() => connectPlan(folder, s), s);
  }

  /// Says what was found, then merges.
  Future<void> _join(Future<(MovePlan, FoundFolder)> Function() look, FolderSettings s) async {
    final MovePlan plan;
    final FoundFolder found;
    try {
      (plan, found) = await look();
    } on MoveError catch (e) {
      return _tell(foldError(e));
    } on Exception catch (e) {
      return _tell(foldError(MoveError('read', '', '$e')));
    }
    if (plan.restart && widget.tiedUp()) return _tell(foldT('fold_busy'));
    if (!mounted) return;
    final ok = await _dialog(foldFound(plan, found), [('cancel', tr('Abbrechen')), ('apply', foldT('fold_apply'))]);
    if (ok == 'apply' && mounted) await _move(plan, s);
  }

  Future<void> _move(MovePlan plan, FolderSettings s) async {
    final cancel = _cancel = File('${Directory.systemTemp.path}${Platform.pathSeparator}sia-stop-$pid-${identityHashCode(plan)}');
    final pictures = plan.steps.any((x) => x.place == kPictures);
    setState(() {
      _busy = true;
      _progress = const MoveProgress();
    });
    MoveResult? result;
    MoveError? error;
    var tiedUp = false;
    try {
      if (pictures) await widget.hold(true);
      final mover = await FolderMove.copyBeside(plan, s, cancelFile: cancel.path, report: (x) {
        if (mounted) setState(() => _progress = x);
      });
      if (!plan.restart) {
        result = await FolderMove.finishNow(plan, mover, widget.switchOver);
      } else if (widget.tiedUp()) {
        tiedUp = true; // started while we copied
        mover.undo();
      } else {
        FolderMove.saveJournal(plan, mover, s);
        if (mounted) setState(() => _wait = foldT('fold_wait'));
        await widget.restart(); // ends the program
        FolderMove.dropJournal();
        mover.undo();
      }
    } on MoveError catch (e) {
      error = e;
    } on Exception catch (e) {
      error = MoveError('read', '', '$e');
    } finally {
      if (pictures) await widget.hold(false);
      if (cancel.existsSync()) cancel.deleteSync();
      _cancel = null;
    }
    if (!mounted) return;
    setState(() {
      _busy = false;
      _progress = null;
      _wait = '';
      if (result != null) _targets.clear();
    });
    unawaited(_count());
    if (tiedUp) return _tell(foldT('fold_busy'));
    if (error != null) return _tell(foldError(error));
    if (result != null) await _tell(foldResult(result));
  }

  Widget _button(String key, String label, VoidCallback? press) => OutlinedButton(
        key: ValueKey(key),
        onPressed: press,
        style: OutlinedButton.styleFrom(foregroundColor: p.accent, side: BorderSide(color: p.cardBorder)),
        child: Text(label, style: const TextStyle(fontSize: 12)),
      );

  Widget _choice(String key, String value, List<String> values) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 6),
        child: DropdownButtonFormField<String>(
          key: ValueKey(key),
          initialValue: value,
          isExpanded: true,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12.5),
          decoration: InputDecoration(isDense: true, labelText: foldT(key)),
          items: [
            for (final v in values)
              DropdownMenuItem(value: v, child: Text(foldT('${key}_$v'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => unawaited(widget.save({key: v ?? values.first})),
        ),
      );

  Widget _place(String place, FolderSettings s, String? target) {
    final (files, size) = _sizes[place] ?? (0, 0);
    final path = s.current(place);
    VoidCallback? press(VoidCallback f) => _busy ? null : f;
    return Padding(
      padding: const EdgeInsets.only(top: 10),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text('${foldT('fold_$place')}${files > 0 ? '  ·  ${describeBytes(size)}' : ''}',
            style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
        SelectableText('$path${s.isDefault(place) ? ' ${foldT('fold_is_standard')}' : ''}',
            key: ValueKey('fold_now_$place'), style: TextStyle(color: p.muted, fontSize: 11.5)),
        if (target != null)
          Text('→ $target',
              key: ValueKey('fold_to_$place'),
              style: TextStyle(color: p.success, fontSize: 12, fontWeight: FontWeight.w600)),
        const SizedBox(height: 4),
        Wrap(spacing: 6, runSpacing: 6, children: [
          _button('fold_new_$place', foldT('fold_new'), press(() => unawaited(_choose(place)))),
          _button('fold_standard_$place', foldT('cache_dir_default_btn'), press(() => _set(place, kStandard))),
          if (place == kData) ...[
            _button('fold_appdata', foldT('storage_appdata'), press(() => _set(place, kInAppData))),
            _button('fold_local', foldT('storage_local'), press(() => _set(place, kPortable))),
          ],
          _button('fold_open_$place', foldT('storage_open'), () {
            var dir = Directory(path);
            while (!dir.existsSync() && dir.parent.path != dir.path) {
              dir = dir.parent;
            }
            widget.open(dir.path);
          }),
        ]),
      ]),
    );
  }

  @override
  Widget build(BuildContext context) {
    final s = widget.settings();
    var going = <String, String>{}, error = '';
    if (_targets.isNotEmpty) {
      try {
        going = {for (final step in makeMovePlan(_targets, s).steps) step.place: step.dst};
      } on MoveError catch (e) {
        error = foldError(e, stays: false);
        if (e.code != 'same') going = {for (final k in _targets.keys) if (_going(k) != null) k: _going(k)!};
      }
    }
    final progress = _progress;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(foldT('fold_hint'), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
      for (final place in kFolderPlaces) _place(place, s, going[place]),
      const SizedBox(height: 12),
      Wrap(spacing: 6, runSpacing: 6, children: [
        _button('fold_all', foldT('fold_all'), _busy ? null : () => unawaited(_allInOne())),
        _button('fold_all_standard', foldT('fold_all_standard'),
            _busy ? null : () => setState(() => _targets.addAll({for (final x in kFolderPlaces) x: kStandard}))),
      ]),
      const SizedBox(height: 8),
      _button('fold_connect', foldT('fold_connect'), _busy ? null : () => unawaited(_connect())),
      const SizedBox(height: 4),
      Text(foldT('fold_connect_hint'), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
      const SizedBox(height: 8),
      Wrap(spacing: 8, runSpacing: 6, children: [
        ElevatedButton(
          key: const ValueKey('fold_confirm'),
          onPressed: _busy || _targets.isEmpty || error.isNotEmpty ? null : () => unawaited(_confirm()),
          child: Text(foldT('fold_apply'), style: const TextStyle(fontSize: 12.5)),
        ),
        _button('fold_discard', foldT(_busy ? 'fold_cancel' : 'fold_discard'), _busy
            ? () => _cancel?.writeAsStringSync('')
            : _targets.isEmpty ? null : () => setState(_targets.clear)),
      ]),
      if (error.isNotEmpty || progress != null)
        Padding(
          padding: const EdgeInsets.only(top: 6),
          child: Text(_wait.isNotEmpty ? _wait : progress == null ? error : foldProgress(progress),
              key: const ValueKey('fold_line'), style: TextStyle(color: progress == null ? p.warning : p.text, fontSize: 12)),
        ),
      if (progress != null)
        Padding(
          padding: const EdgeInsets.only(top: 6),
          child: LinearProgressIndicator(
              value: progress.share, minHeight: 4, color: p.accent, backgroundColor: p.cardBorder),
        ),
      TextButton.icon(
        key: const ValueKey('fold_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        _choice('move_compare', s.compare, kMoveCompare),
        _choice('move_originals', s.originals, kMoveOriginals),
        _choice('connect_settings', s.connect, kConnectSettings),
      ],
    ]);
  }
}

/// Before the window: finishes a move of the settings or caches, with a word of comfort if it takes long.
Future<void> finishFolderMove() async {
  if (!FolderMove.pending) return;
  final state = ValueNotifier(const MoveProgress());
  L10n.setLanguage(FolderMove.language());
  final place = DesktopShell.savedIn(ConfigStore.activeDataDir());
  Future<void>? placed;
  final window = Timer(const Duration(milliseconds: 400), () {
    placed = DesktopShell.placeAtStart(place);
    runApp(MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: AppPalette.of(AppStylePreset.steamNeon).toThemeData(),
      home: Scaffold(
        body: Center(
          child: SizedBox(
            width: 520,
            child: ValueListenableBuilder(
              valueListenable: state,
              builder: (_, progress, _) => Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(foldT('fold_wait'), style: const TextStyle(fontSize: 16)),
                const SizedBox(height: 14),
                LinearProgressIndicator(value: progress.share),
                const SizedBox(height: 10),
                Text(foldProgress(progress)),
              ]),
            ),
          ),
        ),
      ),
    ));
  });
  FolderMove.finished = await FolderMove.resumeBeside((x) => state.value = x);
  window.cancel();
  await placed; // the program puts its window there itself in a moment: not both at once
}
