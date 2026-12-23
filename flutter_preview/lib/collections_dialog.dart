// Window "Tidy up collections" (v3.9.6): built-in rules, own auto rules, preview, write.
//
// Same rules as the Python window (src/steam_idle/collections_window.py): the user's own collections
// are never touched, nothing reaches Steam without preview, confirmation and a verified backup, and
// writing is locked while store facts are missing – otherwise a rule that knows only half of the
// library would throw the other half out of its collection.

import 'dart:async';

import 'package:flutter/material.dart';

import 'core/family.dart' show famT;
import 'core/beat_times_texts.dart';
import 'core/catalog.dart';
import 'core/collection_extras.dart';
import 'core/collection_rules.dart';
import 'core/collection_rules_texts.dart';
import 'core/collections_tidy.dart';
import 'core/game_facts.dart';
import 'core/game_facts_texts.dart';
import 'core/l10n.dart';
import 'core/protondb.dart';
import 'core/store_search.dart';
import 'core/store_search_texts.dart';
import 'theme.dart';

/// Text of the auto rules (same texts as the Python app); fills named placeholders.
String crT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kFactsDe[key] ?? kCrDe[key] ?? kSsDe[key] ?? kBeatDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

const Map<String, String> _opText = {
  '>=': '≥', '<=': '≤', '=': '=', //
};
const Map<String, String> _opKey = {
  '<|': 'cr_op_less_none', //
};

/// Everything the window needs from the app (so tests can hand in fakes).
class CollectionsHost {
  CollectionsHost({
    required this.folder,
    required this.dataDir,
    required this.games,
    required this.tagNames,
    required this.tagLanguage,
    required this.save,
    required this.confirm,
    required this.toast,
    required this.log,
    required this.steamRunning,
    this.installed = const {},
    this.knownStore = const {},
    this.loadStore = collLoadStore,
    this.mainTags = CollectionsTidy.mainTags,
    this.refreshTags,
    required this.facts,
    this.played = const {},
    this.fetchFacts,
  });
  final String folder; // Steam's cloudstorage folder of the account
  final String dataDir;
  final List<TidyGame> games;
  final Set<int> installed;
  final SsTagNames tagNames;
  final String tagLanguage;
  final Map<int, CatalogApp> knownStore;
  final void Function(Map<String, Object?> patch) save;
  final Future<bool> Function({required String title, required String message, String okLabel, bool danger}) confirm;
  final void Function(String) toast;
  final void Function(String) log;
  final Future<bool> Function() steamRunning;
  final Future<Map<int, CatalogApp>> Function(List<int> ids,
      {Map<int, CatalogApp> known, bool Function()? shouldStop, void Function(int, int)? onProgress}) loadStore;
  final Future<Map<int, String>> Function(List<int> ids, String dataDir, String language) mainTags;
  final Future<void> Function(String language)? refreshTags;
  final FactOptions facts; // for playthrough times and ProtonDB
  final Map<int, int> played; // AppID -> last started (Unix time)
  final FactFetch? fetchFacts;

  // -- texts of a rule ---------------------------------------------------------------------------
  String tagName(int id) => tagNames.tags[id] ?? kCollGenres[id] ?? '#$id';

  String fieldText(String name) => switch (name) {
        'vr' => 'VR',
        'installed' => tr('Installiert'),
        'free_license' => tr('Gratis-Lizenzen'),
        'kind' => crT('ss_col_kind'),
        'tag' => crT('ss_col_tags'),
        'platform' => crT('ss_col_platforms'),
        'deck' => crT('ss_sort_deck'),
        'reviews' => crT('ss_sort_reviews'),
        'votes' => crT('ss_sort_votes'),
        'price' => crT('ss_sort_price'),
        'f2p' => crT('ss_f2p_short'),
        'cards' => crT('ss_col_cards'),
        'name' => crT('ss_sort_name'),
        'dev' => crT('ss_sort_dev'),
        'pub' => crT('ss_sort_pub'),
        'proton' => crT('ss_sort_proton'),
        _ => crT('cr_f_$name'),
      };

  String splitText(String split) => switch (split) {
        '' => crT('cr_split_none'),
        'genre' => crT('cr_f_genre'),
        'reviews' => crT('cr_tpl_levels'),
        'kind' => crT('ss_col_kind'),
        'year' => crT('cr_f_year'),
        'dev' => crT('ss_sort_dev'),
        'deck' => crT('ss_sort_deck'),
        'beat' => crT('cr_f_beat'),
        'proton' => crT('ss_sort_proton'),
        _ => crT('cr_split_$split'),
      };

  String opText(String op) => _opText[op] ?? crT(_opKey[op] ?? 'cr_op_$op');

  String valueName(String field, Object? value) => switch (field) {
        'kind' => crT('ss_row_kind_$value'),
        'platform' => crT('ss_plat_$value'),
        'deck' => crT('cr_deck_$value'),
        'proton' => crT('proton_$value'),
        'cat' => tagNames.catName(value as int),
        _ => tagName(value as int),
      };

  /// Names of the part collections (see [collSplitKeys]).
  String label(String key) {
    const playtime = {
      'pt_never': 'Nie gespielt', 'pt_under1': 'Unter 1 Stunde', 'pt_1to10': '1–10 Stunden',
      'pt_over10': 'Über 10 Stunden', //
    };
    if (playtime.containsKey(key)) return tr(playtime[key]!);
    if (key.startsWith('proton_')) return crT(key);
    if (key == 'kind_no_store') return crT('ss_row_kind_no_store');
    if (key.startsWith('kind_') && key != 'kind_other') return crT('ss_$key');
    return crT('cr_$key');
  }

  String condText(CollRule c) {
    final name = c['f'] as String, op = c['op'] as String;
    final field = fieldText(name);
    switch (kCollFields[name]!) {
      case CollType.flag:
        return '$field: ${opText(op)}';
      case CollType.choice:
        return '$field ${opText(op)} ${(c['v'] as List).map((v) => valueName(name, v)).join(', ')}';
      case CollType.number:
      case CollType.text:
        return '$field ${opText(op)} ${'${c['v']}'.isEmpty ? '…' : c['v']}';
    }
  }

  String ruleText(CollRule r) {
    final conds = (r['conds'] as List).cast<CollRule>().map(condText).join(r['match'] == 'any' ? '  /  ' : '  +  ');
    return [
      conds.isEmpty ? crT('cr_no_conds') : conds,
      if ((r['split'] as String).isNotEmpty) '${crT('cr_split')} ${splitText(r['split'] as String)}',
      if ((r['limit'] as int) > 0) '${crT('cr_limit')} ${r['limit']}',
    ].join(' · ');
  }
}

class CollectionsDialog extends StatefulWidget {
  const CollectionsDialog({
    super.key,
    required this.host,
    required this.palette,
    required this.rules,
    required this.autoRules,
    required this.prefix,
    required this.minSize,
  });
  final CollectionsHost host;
  final AppPalette palette;
  final List<String> rules;
  final List<CollRule> autoRules;
  final String prefix;
  final int minSize;

  @override
  State<CollectionsDialog> createState() => _CollectionsDialogState();
}

class _Row {
  _Row(this.before, this.after, this.what, this.color);
  final SteamCollection? before, after;
  final String what;
  final Color color;
  SteamCollection get shown => (after ?? before)!;
}

class _CollectionsDialogState extends State<CollectionsDialog> {
  late final Set<String> _chosen = widget.rules.toSet();
  late List<CollRule> _auto = List.of(widget.autoRules);
  late final TextEditingController _prefix = TextEditingController(text: widget.prefix);
  late final TextEditingController _min = TextEditingController(text: '${widget.minSize}');
  Map<int, String>? _tags;
  Map<int, CatalogApp> _store = {};
  bool _loaded = false, _busy = false, _closed = false;
  Future<void>? _loading;
  String _status = '', _locked = '';
  List<SteamCollection> _existing = [];
  CollectionPlan? _plan;
  List<_Row> _rows = [];
  int _selected = -1; // auto rule
  late final CollExtras _extras =
      CollExtras(h.games, h.dataDir, h.facts, played: h.played, fetchFacts: h.fetchFacts);
  bool _extrasRead = false;
  FactRun? _run; // playthrough times and ProtonDB ratings on their way
  String _runText = '';
  String _open = ''; // name of the collection whose games are listed

  CollectionsHost get h => widget.host;
  AppPalette get p => widget.palette;

  @override
  void initState() {
    super.initState();
    if (_auto.isNotEmpty) _selected = 0;
    unawaited(Future.microtask(_preview));
  }

  @override
  void dispose() {
    _closed = true;
    _run?.stop();
    _prefix.dispose();
    _min.dispose();
    super.dispose();
  }

  void _set(VoidCallback fn) {
    if (mounted) setState(fn);
  }

  List<String> get _rulesNow => [for (final r in CollectionsTidy.rules) if (_chosen.contains(r)) r];
  int get _minNow => collWhole(_min.text, 1, 9999, 2);

  void _saveChoice() => h.save({
        'collections_rules': _rulesNow,
        'collections_prefix': CollectionsTidy.normalizePrefix(_prefix.text),
        'collections_min_size': _minNow,
      });

  void _storeRules(List<CollRule> rules, int select) {
    _set(() {
      _auto = normalizeAutoRules(rules);
      _selected = _auto.isEmpty ? -1 : select.clamp(0, _auto.length - 1);
    });
    h.save({'collections_auto_rules': _auto});
    _changed();
  }

  void _changed() {
    _run?.stop(); // other rules may need other games
    unawaited(_preview());
  }

  String _freeName(String name) {
    final taken = {for (final r in _auto) r['name']};
    while (taken.contains(name) && name.length <= 80) {
      name = crT('cr_copy_name', {'name': name});
    }
    return name;
  }

  CollFacts get _facts {
    final mine = <String, Set<int>>{};
    for (final c in _existing.where((c) => !c.own)) {
      (mine[c.name] ??= {}).addAll(c.added);
    }
    final facts = CollFacts(store: _store, installed: h.installed, mine: mine, label: h.label, tagName: h.tagName);
    _extras.addTo(facts);
    return facts;
  }

  /// Fetches what is missing; several callers share one run.
  Future<void> _load({bool tags = false, bool store = false}) async {
    while (_loading != null) {
      await _loading;
    }
    if (!mounted || (!(tags && _tags == null) && !(store && !_loaded))) return;
    final run = _loading = () async {
      _set(() {
        _busy = true;
        _status = tr('Lade Genres aus dem Steam-Store …');
      });
      final ids = [for (final g in h.games) g.appid];
      if (tags && _tags == null) {
        try {
          _tags = await h.mainTags(ids, h.dataDir, L10n.steamLanguage);
        } catch (_) {
          _tags = {}; // writing stays locked
        }
      }
      if (store && !_loaded) {
        if (h.tagNames.isDue(h.tagLanguage)) {
          try {
            await (h.refreshTags ?? h.tagNames.refresh)(h.tagLanguage);
          } catch (_) {
            // genres have a fallback name, other tags show as numbers
          }
        }
        try {
          _store = await h.loadStore(ids,
              known: {...h.knownStore, ..._store},
              shouldStop: () => _closed,
              onProgress: (done, total) =>
                  _set(() => _status = crT('cr_loading', {'done': done, 'total': total})));
        } catch (_) {
          // keep what is there; the missing games lock the write button
        }
        _loaded = true;
      }
      _set(() => _busy = false);
    }();
    try {
      await run;
    } finally {
      _loading = null;
    }
  }

  Future<void> _preview() async {
    final tags = _chosen.contains(CollectionsTidy.ruleTag), store = collNeedsStore(_auto);
    if (_busy || (tags && _tags == null) || (store && !_loaded)) await _load(tags: tags, store: store);
    if (mounted) await _show();
    if (mounted) _loadExtras();
  }

  /// Playthrough times and ProtonDB ratings come beside the preview, which is drawn again at the end.
  void _loadExtras() {
    if (_run != null || _busy) return;
    final todo = _extras.todo(_auto, _facts);
    if (todo.isEmpty) return;
    final run = _run = FactRun(todo);
    void text(int done, int total) =>
        _set(() => _runText = crT('fx_loading', {'done': done, 'total': total == 0 ? run.protonCount : total}));
    text(0, run.protonCount);
    unawaited(() async {
      await _extras.fetch(run, text);
      _run = null;
      _runText = '';
      if (mounted) await _preview();
    }());
  }

  Future<void> _retry() async {
    _extras.again();
    if (_tags != null && _tags!.isEmpty) _tags = null;
    _loaded = false;
    await _preview();
  }

  Future<void> _show() async {
    if (!_extrasRead) {
      _extrasRead = true;
      await _extras.load();
    }
    final ex = await CollectionsTidy.read(h.folder);
    if (!mounted) return;
    _existing = ex;
    final prefix = CollectionsTidy.normalizePrefix(_prefix.text);
    final builtIn = CollectionsTidy.build(h.games, _rulesNow,
        prefix: prefix,
        installed: h.installed,
        tags: _tags ?? const {},
        minSize: _minNow,
        labels: (k) => switch (k) {
              'installed' => tr('Installiert'),
              'kind_free' => tr('Gratis-Lizenzen'),
              'kind_family' => famT('coll_kind_family'),
              'kind_app' => tr('Apps & Tools'),
              'done' => tr('100 % Achievements'),
              _ => h.label(k),
            });
    final wanted = collMerge(builtIn, collBuildAuto(h.games, _auto, _facts, prefix: prefix));
    final plan = CollectionsTidy.plan(ex, wanted);
    final old = {for (final c in ex) if (c.own) c.cid: c};
    final same = {for (final c in plan.same) c.cid};
    final mine = [for (final c in ex) if (!c.own) c];
    var missing = collNeedsStore(_auto) ? collMissingStore(h.games, _store).length : 0;
    if (_chosen.contains(CollectionsTidy.ruleTag) && (_tags ?? const {}).isEmpty) missing = h.games.length;
    // without tag names the collections would be called "#19", "#122" …
    if (h.tagNames.tags.isEmpty && _auto.any((r) => r['on'] == true && r['split'] == 'tag')) missing = h.games.length;
    final noAch = collNeedsAchievements(_auto) ? collMissingAchievements(h.games) : 0;
    final (hints, open) = missing > 0 ? (const <String>[], '') : _extras.notes(crT, _auto, _facts);
    setState(() {
      _plan = plan;
      _locked = missing > 0 ? crT('cr_missing', {'n': missing}) : open;
      _rows = [
        for (final c in wanted)
          if (!old.containsKey(c.cid))
            _Row(null, c, tr('neu'), p.accent)
          else if (same.contains(c.cid))
            _Row(old[c.cid], c, crT('cr_state_same'), p.muted)
          else
            _Row(old[c.cid], c, tr('aktualisieren'), p.accent),
        for (final cid in plan.delete) _Row(old[cid], null, tr('entfernen'), p.warning),
        for (final c in mine) _Row(c, null, tr('deine (unberührt)'), p.muted),
      ];
      _status = [
        tr('{0} App-Sammlungen ({1} Einträge), {2} zu entfernen · {3} eigene bleiben unberührt', [
          '${wanted.length}',
          '${wanted.fold<int>(0, (a, c) => a + c.added.length)}',
          '${plan.delete.length}',
          '${mine.length}',
        ]),
        if (_locked.isNotEmpty) _locked,
        ...hints,
        if (noAch > 0) crT('cr_ach_missing', {'n': noAch}),
      ].join('\n');
    });
  }

  Future<bool> _steamClosed() async {
    if (!await h.steamRunning()) return true;
    h.toast(tr('Steam läuft noch. Bitte Steam erst ganz beenden – sonst überschreibt es die Sammlungen.'));
    return false;
  }

  Future<void> _write() async {
    if (_plan == null || _busy) return;
    await _preview(); // Steam's file or the options may have changed since
    if (!mounted || _busy) return;
    if (_locked.isNotEmpty) {
      h.toast(_locked);
      return;
    }
    final plan = _plan!;
    if (plan.write.isEmpty && plan.delete.isEmpty) {
      _saveChoice();
      _set(() => _status = crT('cr_nothing'));
      return;
    }
    if (!await _steamClosed()) return;
    var came = 0, went = 0;
    for (final r in _rows.where((r) => r.after != null || (r.before?.own ?? false))) {
      final (a, b) = CollectionsTidy.change(r.before, r.after);
      came += a;
      went += b;
    }
    final ok = await h.confirm(
      title: tr('Bibliothek aufräumen (Steam-Sammlungen)'),
      message: '${tr('{0} App-Sammlungen schreiben und {1} alte entfernen?\nDeine eigenen Sammlungen bleiben unberührt. Vorher wird ein Backup angelegt.', [
            '${plan.write.length}',
            '${plan.delete.length}'
          ])}\n${crT('cr_confirm_games', {'a': came, 'r': went})}',
      okLabel: tr('In Steam schreiben'),
    );
    if (!ok || !mounted) return;
    _saveChoice();
    await _commit(plan);
  }

  Future<void> _commit(CollectionPlan plan) async {
    final String msg;
    try {
      final bak = await CollectionsTidy.backup(h.folder, h.dataDir);
      final (w, d) = await CollectionsTidy.apply(h.folder, plan);
      msg = tr('Fertig: {0} geschrieben, {1} entfernt. Backup: {2}', ['$w', '$d', bak]);
    } catch (e) {
      _set(() => _status = tr('Schreiben fehlgeschlagen: {0}', ['$e']));
      return;
    }
    h.log(msg);
    h.toast(msg);
    if (mounted) await _show();
  }

  Future<void> _removeAll() async {
    final own = [for (final c in await CollectionsTidy.read(h.folder)) if (c.own) c.cid];
    if (own.isEmpty) {
      _set(() => _status = tr('Nichts zu entfernen.'));
      return;
    }
    if (!await _steamClosed()) return;
    final ok = await h.confirm(
      title: tr('Bibliothek aufräumen (Steam-Sammlungen)'),
      message: tr('Alle {0} von der App angelegten Sammlungen entfernen?\nDie Spiele bleiben in der Bibliothek, deine eigenen Sammlungen bleiben unberührt.', ['${own.length}']),
      okLabel: tr('App-Sammlungen entfernen'),
      danger: true,
    );
    if (ok && mounted) await _commit(CollectionPlan(const [], own));
  }

  Future<void> _restoreLatest() async {
    final list = await CollectionsTidy.listBackups(h.dataDir);
    if (list.isEmpty) {
      _set(() => _status = tr('Noch kein Backup vorhanden.'));
      return;
    }
    if (!await _steamClosed()) return;
    final name = list.first.split(RegExp(r'[\\/]')).last;
    final ok = await h.confirm(
      title: tr('Bibliothek aufräumen (Steam-Sammlungen)'),
      message: tr('Backup vom {0} wiederherstellen?\nDas ersetzt die aktuelle Sammlungsdatei (auch seitdem gemachte Änderungen).', [name]),
      okLabel: tr('Backup wiederherstellen …'),
      danger: true,
    );
    if (!ok) return;
    try {
      final n = await CollectionsTidy.restore(list.first, h.folder);
      h.log(tr('Backup wiederhergestellt ({0} Dateien).', ['$n']));
    } catch (e) {
      _set(() => _status = tr('Schreiben fehlgeschlagen: {0}', ['$e']));
      return;
    }
    if (mounted) await _show();
  }

  /// How many games and collections [rule] gives right now, and how many games it cannot decide yet
  /// (loads store data when needed).
  Future<(int, int, int)> _count(CollRule rule) async {
    if (collNeedsStore([rule])) await _load(store: true);
    final facts = _facts, found = collBuildAuto(h.games, [rule], facts);
    return ({for (final c in found) ...c.added}.length, found.length, _extras.waiting(rule, facts));
  }

  Future<void> _edit(int? index) async {
    final made = await showDialog<CollRule>(
      context: context,
      builder: (_) => CollRuleDialog(host: h, palette: p, rule: index == null ? null : _auto[index], count: _count),
    );
    if (made == null || !mounted) return;
    if (index == null) {
      _storeRules([..._auto, made], _auto.length);
    } else {
      _storeRules([for (var i = 0; i < _auto.length; i++) i == index ? made : _auto[i]], index);
    }
  }

  Future<void> _delete(int i) async {
    final ok = await h.confirm(
      title: crT('cr_rules'),
      message: crT('cr_confirm_delete', {'name': _auto[i]['name']}),
      okLabel: crT('ss_preset_delete'),
      danger: true,
    );
    if (ok && mounted) _storeRules([..._auto]..removeAt(i), i);
  }

  void _toggle(int i) => _storeRules(
      [for (var k = 0; k < _auto.length; k++) k == i ? {..._auto[k], 'on': _auto[k]['on'] != true} : _auto[k]], i);

  // -- drawing -----------------------------------------------------------------------------------
  TextStyle _cell([Color? c, double size = 12]) => TextStyle(color: c ?? p.text, fontSize: size);

  Widget _box(double height, Widget child) => Container(
        height: height,
        decoration: BoxDecoration(border: Border.all(color: p.cardBorder), borderRadius: BorderRadius.circular(6)),
        child: child,
      );

  @override
  Widget build(BuildContext context) {
    final ruleNames = <String, String>{
      CollectionsTidy.ruleTag: tr('Haupt-Genre im Store (Action, Strategie …)'),
      CollectionsTidy.rulePlaytime: tr('Spielzeit (nie / < 1 h / 1–10 h / > 10 h)'),
      CollectionsTidy.ruleInstalled: tr('Auf diesem PC installiert'),
      CollectionsTidy.ruleKind: tr('Gratis-Lizenzen / Apps & Tools'),
      CollectionsTidy.ruleDone: tr('Alle Achievements freigeschaltet'),
    };
    final sel = _selected;
    final hasRule = sel >= 0 && sel < _auto.length;
    return AlertDialog(
      backgroundColor: p.surface,
      title: Text(tr('Bibliothek aufräumen (Steam-Sammlungen)'), style: TextStyle(color: p.text)),
      content: SizedBox(
        width: 980,
        child: SingleChildScrollView(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
            Text(
                tr('Optional: legt zusätzliche Steam-Sammlungen nach Regeln an, die du auswählst. Deine eigenen Sammlungen und Sortierungen werden nie angefasst – die App schreibt und entfernt nur Sammlungen, die sie selbst angelegt hat (sie beginnen mit dem Präfix unten). Steam muss beim Schreiben geschlossen sein; vor jedem Schreiben wird ein Backup angelegt.'),
                style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
            const SizedBox(height: 8),
            Wrap(spacing: 8, runSpacing: 4, children: [
              for (final r in CollectionsTidy.rules)
                FilterChip(
                  key: ValueKey('coll_rule_$r'),
                  label: Text(ruleNames[r]!, style: const TextStyle(fontSize: 12)),
                  selected: _chosen.contains(r),
                  onSelected: _busy
                      ? null
                      : (v) {
                          setState(() => v ? _chosen.add(r) : _chosen.remove(r));
                          unawaited(_preview());
                        },
                ),
            ]),
            const SizedBox(height: 12),
            Text(crT('cr_rules'), style: TextStyle(color: p.text, fontWeight: FontWeight.w600)),
            Text(crT('cr_hint'), style: _cell(p.muted)),
            const SizedBox(height: 6),
            _box(
              150,
              ListView.builder(
                itemCount: _auto.length,
                itemBuilder: (_, i) => ListTile(
                  key: ValueKey('coll_auto_$i'),
                  dense: true,
                  visualDensity: VisualDensity.compact,
                  selected: i == sel,
                  selectedTileColor: p.accent.withValues(alpha: 0.15),
                  leading: Checkbox(value: _auto[i]['on'] == true, onChanged: (_) => _toggle(i)),
                  title: Text('${_auto[i]['name']}', style: _cell(null, 13)),
                  subtitle: Text(h.ruleText(_auto[i]),
                      maxLines: 1, overflow: TextOverflow.ellipsis, style: _cell(p.muted, 11.5)),
                  onTap: () => setState(() => _selected = i),
                ),
              ),
            ),
            const SizedBox(height: 6),
            Wrap(spacing: 8, runSpacing: 6, children: [
              FilledButton.tonal(
                  key: const ValueKey('coll_new'), onPressed: () => unawaited(_edit(null)), child: Text(crT('cr_new'))),
              PopupMenuButton<String>(
                key: const ValueKey('coll_template'),
                tooltip: '',
                onSelected: (k) => _storeRules([..._auto, collTemplate(k, _freeName(crT('cr_tpl_$k')))], _auto.length),
                itemBuilder: (_) =>
                    [for (final k in kCollTemplates.keys) PopupMenuItem(value: k, child: Text(crT('cr_tpl_$k')))],
                child: Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 9),
                  child: Text('${crT('cr_tpl_btn')} ▾', style: TextStyle(color: p.accent)),
                ),
              ),
              OutlinedButton(
                  key: const ValueKey('coll_edit'),
                  onPressed: hasRule ? () => unawaited(_edit(sel)) : null,
                  child: Text(crT('cr_edit'))),
              OutlinedButton(
                  key: const ValueKey('coll_copy'),
                  onPressed: hasRule
                      ? () => _storeRules([
                            ..._auto.take(sel + 1),
                            {..._auto[sel], 'name': _freeName('${_auto[sel]['name']}')},
                            ..._auto.skip(sel + 1),
                          ], sel + 1)
                      : null,
                  child: Text(crT('cr_copy'))),
              OutlinedButton(
                  key: const ValueKey('coll_delete'),
                  onPressed: hasRule ? () => unawaited(_delete(sel)) : null,
                  child: Text(crT('ss_preset_delete'))),
            ]),
            const SizedBox(height: 10),
            Wrap(spacing: 12, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.end, children: [
              SizedBox(
                width: 180,
                child: TextField(
                  key: const ValueKey('coll_prefix'),
                  controller: _prefix,
                  style: _cell(),
                  decoration: InputDecoration(labelText: tr('Namens-Präfix:'), isDense: true),
                  onSubmitted: (_) => unawaited(_preview()),
                ),
              ),
              SizedBox(
                width: 330,
                child: TextField(
                  key: const ValueKey('coll_min'),
                  controller: _min,
                  keyboardType: TextInputType.number,
                  style: _cell(),
                  decoration: InputDecoration(labelText: crT('cr_min_builtin'), isDense: true),
                  onSubmitted: (_) => unawaited(_preview()),
                ),
              ),
              OutlinedButton(
                  key: const ValueKey('coll_preview'),
                  onPressed: _busy ? null : () => unawaited(_preview()),
                  child: Text(tr('Vorschau'))),
              if (_locked.isNotEmpty && _run == null)
                OutlinedButton(
                    key: const ValueKey('coll_retry'),
                    onPressed: _busy ? null : () => unawaited(_retry()),
                    child: Text(crT('cr_retry'))),
            ]),
            const SizedBox(height: 8),
            _box(250, _previewList()),
            const SizedBox(height: 6),
            Text(_runText.isEmpty ? _status : '$_status\n$_runText',
                key: const ValueKey('coll_status'), style: _cell(_locked.isEmpty ? p.muted : p.warning, 11.5)),
          ]),
        ),
      ),
      actions: [
        TextButton(
            onPressed: _busy ? null : () => unawaited(_restoreLatest()), child: Text(tr('Backup wiederherstellen …'))),
        TextButton(
          key: const ValueKey('coll_remove'),
          onPressed: _busy ? null : () => unawaited(_removeAll()),
          child: Text(tr('App-Sammlungen entfernen'), style: TextStyle(color: p.warning)),
        ),
        TextButton(
          key: const ValueKey('coll_write'),
          onPressed: _busy || _plan == null || _locked.isNotEmpty ? null : () => unawaited(_write()),
          child: Text(tr('In Steam schreiben')),
        ),
        TextButton(onPressed: () => Navigator.of(context).pop(), child: Text(tr('Schließen'))),
      ],
    );
  }

  Widget _previewList() {
    final names = {for (final g in h.games) g.appid: g.name};
    _Row? open;
    for (final r in _rows) {
      if (r.shown.name == _open) open = r;
    }
    final games = <String>[];
    if (open != null) {
      final before = {...?open.before?.added}, after = {...?open.after?.added};
      void put(String mark, Iterable<int> ids) {
        final list = [for (final a in ids) names[a] ?? '#$a'];
        list.sort((a, b) => a.toLowerCase().compareTo(b.toLowerCase()));
        games.addAll(list.map((n) => '$mark$n'));
      }

      if (open.after == null) {
        put('', before);
      } else {
        put('＋ ', after.difference(before));
        put('− ', before.difference(after));
        put('', after.intersection(before));
      }
    }
    return Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Expanded(
        flex: 3,
        child: ListView.builder(
          itemCount: _rows.length,
          itemBuilder: (_, i) {
            final r = _rows[i];
            final (came, went) = CollectionsTidy.change(r.before, r.after);
            final own = r.after != null || r.before!.own;
            return ListTile(
              key: ValueKey('coll_row_$i'),
              dense: true,
              visualDensity: VisualDensity.compact,
              selected: r.shown.name == _open,
              selectedTileColor: p.accent.withValues(alpha: 0.15),
              title: Text(r.shown.name, style: _cell()),
              subtitle: Text(
                  '${r.shown.added.length} ${tr('Spiele')}'
                  '${own && came > 0 ? '  +$came' : ''}${own && went > 0 ? '  −$went' : ''}',
                  style: _cell(p.muted)),
              trailing: Text(r.what, style: TextStyle(color: r.color, fontSize: 12)),
              onTap: () => setState(() => _open = r.shown.name),
            );
          },
        ),
      ),
      VerticalDivider(width: 1, color: p.cardBorder),
      Expanded(
        flex: 2,
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          if (open != null)
            Padding(
              padding: const EdgeInsets.all(8),
              child: Text(crT('cr_games_in', {'name': open.shown.name, 'n': open.shown.added.length}),
                  maxLines: 2, overflow: TextOverflow.ellipsis, style: _cell(p.muted)),
            ),
          Expanded(
            child: ListView.builder(
              key: const ValueKey('coll_games'),
              itemCount: games.length,
              itemExtent: 22,
              itemBuilder: (_, i) => Padding(
                padding: const EdgeInsets.symmetric(horizontal: 8),
                child: Text(games[i], maxLines: 1, overflow: TextOverflow.ellipsis, style: _cell()),
              ),
            ),
          ),
        ]),
      ),
    ]);
  }
}

/// Dialog for one rule; pops the finished rule, or null on Cancel.
class CollRuleDialog extends StatefulWidget {
  const CollRuleDialog({super.key, required this.host, required this.palette, required this.rule, required this.count});
  final CollectionsHost host;
  final AppPalette palette;
  final CollRule? rule;
  final Future<(int, int, int)> Function(CollRule rule) count;

  @override
  State<CollRuleDialog> createState() => _CollRuleDialogState();
}

class _Cond {
  _Cond(this.field, this.op);
  String field, op;
  Set<Object> picked = {};
  final TextEditingController text = TextEditingController();
}

class _CollRuleDialogState extends State<CollRuleDialog> {
  static const _picked = {'kind', 'platform', 'deck', 'proton', 'genre'}; // chosen from chips instead of typed
  late final CollRule _base = widget.rule ??
      {
        'name': '', 'on': true, 'match': 'all', 'split': '', 'min': 1, 'limit': 0, 'by': 'name',
        'skip': <int>[], 'add': <int>[],
        'conds': <CollRule>[{'f': 'kind', 'op': 'is', 'v': ['game']}], //
      };
  late final _name = TextEditingController(text: '${_base['name']}');
  late final _min = TextEditingController(text: '${_base['min']}');
  late final _limit = TextEditingController(text: '${_base['limit']}');
  late final _skip = TextEditingController(text: (_base['skip'] as List).join(', '));
  late final _add = TextEditingController(text: (_base['add'] as List).join(', '));
  late String _match = '${_base['match']}', _split = '${_base['split']}', _by = '${_base['by']}';
  late final List<_Cond> _conds = [for (final c in (_base['conds'] as List).cast<CollRule>()) _fromRule(c)];
  late bool _advanced = _base['limit'] != 0 || _base['min'] != 1 || _skip.text.isNotEmpty || _add.text.isNotEmpty;
  String _fits = '', _error = '';
  Timer? _timer;
  int _run = 0;

  CollectionsHost get h => widget.host;
  AppPalette get p => widget.palette;

  @override
  void initState() {
    super.initState();
    unawaited(Future.microtask(_recount));
  }

  @override
  void dispose() {
    _timer?.cancel();
    for (final c in [_name, _min, _limit, _skip, _add, for (final c in _conds) c.text]) {
      c.dispose();
    }
    super.dispose();
  }

  _Cond _fromRule(CollRule c) {
    final name = c['f'] as String;
    final out = _Cond(name, c['op'] as String);
    final v = c['v'];
    if (v is List) {
      if (_picked.contains(name)) {
        out.picked = {for (final x in v) x as Object};
      } else {
        out.text.text = v.map((x) {
          final n = h.valueName(name, x);
          return n.contains(',') ? '#$x' : n;
        }).join(', ');
      }
    } else if (v != null) {
      out.text.text = '$v';
    }
    return out;
  }

  CollRule? _readCond(_Cond c) {
    Object? value = c.text.text;
    if (_picked.contains(c.field)) {
      value = c.picked.toList();
    } else if (kCollIdFields.contains(c.field)) {
      final ids = <int>{};
      for (final w in c.text.text.split(',').where((w) => w.trim().isNotEmpty)) {
        final found = c.field == 'cat' ? h.tagNames.findCats(w) : h.tagNames.findTags(w);
        if (found.isEmpty) return null; // a word nobody knows: say so instead of ignoring it
        ids.addAll(found);
      }
      value = ids.toList();
    }
    return normalizeCollCond({'f': c.field, 'op': c.op, 'v': value});
  }

  (CollRule?, String) _read(String name) {
    final conds = <CollRule>[];
    for (final (i, c) in _conds.indexed) {
      final made = _readCond(c);
      if (made == null) return (null, crT('cr_err_cond', {'n': i + 1}));
      conds.add(made);
    }
    List<String> ids(TextEditingController c) => c.text.split(RegExp(r'[,;\s]+'));
    final rule = normalizeCollRule({
      'name': name, 'on': _base['on'], 'match': _match, 'conds': conds, 'split': _split, 'min': _min.text,
      'limit': _limit.text, 'by': _by, 'skip': ids(_skip), 'add': ids(_add), //
    });
    return (rule, rule == null ? crT('cr_err_name') : '');
  }

  void _later([VoidCallback? change]) {
    setState(() {
      change?.call();
      _error = '';
    });
    _timer?.cancel();
    _timer = Timer(const Duration(milliseconds: 400), _recount);
  }

  Future<void> _recount() async {
    if (!mounted) return;
    final run = ++_run;
    final (rule, error) = _read(_name.text.trim().isEmpty ? '?' : _name.text);
    setState(() => _fits = rule == null ? error : '…');
    if (rule == null) return;
    final (n, c, open) = await widget.count({...rule, 'on': true});
    if (!mounted || run != _run) return;
    setState(() => _fits =
        crT('cr_fits', {'n': n, 'c': c}) + (open > 0 ? ' ${crT('cr_fits_open', {'n': open})}' : ''));
  }

  void _save() {
    final (rule, error) = _read(_name.text);
    if (rule == null) {
      setState(() => _error = error);
    } else {
      Navigator.of(context).pop(rule);
    }
  }

  Widget _drop(String key, double width, String value, Map<String, String> items, void Function(String) set) => SizedBox(
        width: width,
        child: DropdownButton<String>(
          key: ValueKey(key),
          value: value,
          isExpanded: true,
          isDense: true,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12.5),
          items: [
            for (final e in items.entries)
              DropdownMenuItem(value: e.key, child: Text(e.value, overflow: TextOverflow.ellipsis))
          ],
          onChanged: (v) => _later(() => set(v!)),
        ),
      );

  Widget _text(String key, double width, TextEditingController c, String label, {bool number = false}) => SizedBox(
        width: width,
        child: TextField(
          key: ValueKey(key),
          controller: c,
          keyboardType: number ? const TextInputType.numberWithOptions(decimal: true) : null,
          style: TextStyle(color: p.text, fontSize: 12.5),
          decoration: InputDecoration(labelText: label.isEmpty ? null : label, isDense: true),
          onChanged: (_) => _later(),
        ),
      );

  Widget _condRow(int i) {
    final c = _conds[i];
    final type = kCollFields[c.field]!;
    final options = <Object>[
      ...switch (c.field) {
        'kind' => kCollKinds,
        'platform' => kCollPlatforms,
        'deck' => kCollDecks,
        'proton' => kProtonTiers,
        'genre' => kCollGenres.keys,
        _ => const <Object>[],
      },
    ];
    options.addAll(c.picked.where((v) => !options.contains(v)).toList());
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Expanded(
          child: Wrap(spacing: 10, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
            _drop('coll_field_$i', 260, c.field, {for (final f in kCollFields.keys) f: h.fieldText(f)}, (v) {
              c
                ..field = v
                ..op = kCollOps[kCollFields[v]!]!.first
                ..picked = {}
                ..text.clear();
            }),
            _drop('coll_op_$i', 130, c.op, {for (final o in kCollOps[type]!) o: h.opText(o)}, (v) => c.op = v),
            if (_picked.contains(c.field))
              for (final o in options)
                FilterChip(
                  label: Text(h.valueName(c.field, o), style: const TextStyle(fontSize: 11.5)),
                  visualDensity: VisualDensity.compact,
                  selected: c.picked.contains(o),
                  onSelected: (on) => _later(() => on ? c.picked.add(o) : c.picked.remove(o)),
                )
            else if (type != CollType.flag)
              _text('coll_value_$i', type == CollType.number ? 100 : 260, c.text,
                  kCollIdFields.contains(c.field) ? crT('cr_value_hint') : '',
                  number: type == CollType.number),
          ]),
        ),
        IconButton(
          key: ValueKey('coll_cond_remove_$i'),
          icon: Icon(Icons.close_rounded, size: 16, color: p.muted),
          onPressed: () => _later(() => _conds.removeAt(i).text.dispose()),
        ),
      ]),
    );
  }

  @override
  Widget build(BuildContext context) {
    final muted = TextStyle(color: p.muted, fontSize: 12);
    final text = TextStyle(color: p.text, fontSize: 12.5);
    return AlertDialog(
      backgroundColor: p.surface,
      title: Text(crT('cr_editor'), style: TextStyle(color: p.text)),
      content: SizedBox(
        width: 860,
        child: SingleChildScrollView(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
            _text('coll_name', 420, _name, crT('cr_name')),
            const SizedBox(height: 10),
            Wrap(spacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
              Text(crT('cr_match'), style: text),
              for (final m in ['all', 'any'])
                ChoiceChip(
                  key: ValueKey('coll_match_$m'),
                  label: Text(crT('cr_match_$m'), style: const TextStyle(fontSize: 12)),
                  selected: _match == m,
                  onSelected: (_) => _later(() => _match = m),
                ),
            ]),
            const SizedBox(height: 4),
            if (_conds.isEmpty) Text(crT('cr_no_conds'), style: muted),
            for (var i = 0; i < _conds.length; i++) _condRow(i),
            OutlinedButton(
              key: const ValueKey('coll_add_cond'),
              onPressed:
                  _conds.length >= kCollMaxConds ? null : () => _later(() => _conds.add(_Cond('kind', 'is'))),
              child: Text(crT('cr_add_cond')),
            ),
            const SizedBox(height: 10),
            Wrap(spacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
              Text(crT('cr_split'), style: text),
              _drop('coll_split', 260, _split, {for (final s in kCollSplits) s: h.splitText(s)}, (v) => _split = v),
            ]),
            const SizedBox(height: 6),
            TextButton.icon(
              key: const ValueKey('coll_advanced'),
              icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, size: 16),
              label: Text(crT('cr_advanced')),
              onPressed: () => setState(() => _advanced = !_advanced),
            ),
            if (_advanced) ...[
              Wrap(spacing: 16, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.end, children: [
                _text('coll_rule_min', 250, _min, crT('cr_min'), number: true),
                _text('coll_limit', 290, _limit, crT('cr_limit'), number: true),
                Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(crT('cr_by'), style: muted),
                  _drop('coll_by', 260, _by, {for (final b in kCollBy) b: crT('cr_by_$b')}, (v) => _by = v),
                ]),
              ]),
              const SizedBox(height: 8),
              _text('coll_skip', 560, _skip, crT('cr_skip')),
              const SizedBox(height: 8),
              _text('coll_add', 560, _add, crT('cr_add')),
            ],
            const SizedBox(height: 12),
            Text(_error.isEmpty ? _fits : _error,
                key: const ValueKey('coll_fits'), style: _error.isEmpty ? muted : muted.copyWith(color: p.warning)),
          ]),
        ),
      ),
      actions: [
        TextButton(onPressed: () => Navigator.of(context).pop(), child: Text(tr('Abbrechen'))),
        FilledButton(key: const ValueKey('coll_save'), onPressed: _save, child: Text(tr('Speichern'))),
      ],
    );
  }
}
