import 'package:flutter/foundation.dart' show compute;
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_preview/core/changelog.dart' show ChangeLogs, LogEntry;
import 'package:steam_idle_preview/core/updater.dart' show AppUpdater;

import '../api/change_log.dart';
import '../app_state.dart';
import '../l10n/l10n.dart';
import '../version.dart';
import 'theme.dart';
import 'widgets.dart';

/// The version of the app; a tap opens the change log (v4.6.8).
class VersionTile extends StatelessWidget {
  const VersionTile(this.s, {super.key});
  final AppState s;
  @override
  Widget build(BuildContext context) => ListTile(
        key: const ValueKey('changelog'),
        contentPadding: EdgeInsets.zero,
        dense: true,
        leading: const Icon(Icons.history, color: Sia.accent),
        title: Text(t('app_version', [kAppVersion])),
        subtitle: Text(t('cl_title'), style: const TextStyle(color: Sia.accent)),
        trailing: const Icon(Icons.chevron_right, color: Sia.muted),
        onTap: () => Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => ChangeLogPage(s: s))),
      );
}

List<LogEntry> _build((Map<String, String>, bool, bool) want) =>
    ChangeLogs.build(want.$1, '999999999.0.0', own: 'mobile', others: want.$2, tests: want.$3);

/// Every version, newest first: the copy on this phone at once, the newest one as soon as GitHub answers.
class ChangeLogPage extends StatefulWidget {
  const ChangeLogPage({super.key, required this.s});
  final AppState s;
  @override
  State<ChangeLogPage> createState() => _ChangeLogPageState();
}

class _ChangeLogPageState extends State<ChangeLogPage> {
  List<LogEntry> _entries = [];
  Set<String> _unfinished = {};
  bool _english = false, _offline = false, _loading = true;
  String _query = '';
  final _toggled = <String>{};
  int _turn = 0;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    final turn = ++_turn, loader = LogLoader.create(), p = widget.s.prefs, language = L10n.language;
    if (!_loading) setState(() => _loading = true);
    Future<void> show(LogCache cache) async {
      final (texts, english) = cache.texts(language);
      final entries = await compute(_build, (texts, p.logOthers, p.logTests)); // some hundred kilobytes: not on the screen's thread
      if (!mounted || turn != _turn) return;
      setState(() {
        _entries = entries;
        _english = english;
        _unfinished = cache.unfinished;
      });
    }

    await show(await loader.stored());
    final (cache, offline) = await loader.load(language, others: p.logOthers);
    await show(cache);
    if (!mounted || turn != _turn) return;
    setState(() {
      _offline = offline;
      _loading = false;
    });
  }

  Future<void> _option(String name) async {
    final p = widget.s.prefs;
    await widget.s.setPrefs(name == 'others' ? p.copyWith(logOthers: !p.logOthers) : p.copyWith(logTests: !p.logTests));
    if (mounted) await _load();
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.s.prefs;
    final shown = _query.trim().isEmpty ? _entries : [for (final e in _entries) if (ChangeLogs.matches(e, _query.trim())) e];
    return Scaffold(
      appBar: AppBar(title: Text(t('cl_title')), actions: [
        PopupMenuButton<String>(
          key: const ValueKey('cl_options'),
          icon: const Icon(Icons.filter_list),
          tooltip: t('ping_options'),
          onSelected: _option,
          itemBuilder: (_) => [
            CheckedPopupMenuItem(value: 'others', checked: p.logOthers, child: Text(t('cl_others'))),
            CheckedPopupMenuItem(value: 'tests', checked: p.logTests, child: Text(t('cl_tests'))),
          ],
        ),
      ]),
      body: Column(children: [
        if (_loading) const LinearProgressIndicator(minHeight: 2),
        Padding(
          padding: const EdgeInsets.fromLTRB(14, 10, 14, 4),
          child: TextField(
            onChanged: (v) => setState(() => _query = v),
            decoration: InputDecoration(
                prefixIcon: const Icon(Icons.search), hintText: t('cl_search'), isDense: true, border: const OutlineInputBorder()),
          ),
        ),
        for (final (on, key) in [(_offline, 'cl_offline'), (_english, 'cl_english')])
          if (on)
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 4),
              child: Align(alignment: AlignmentDirectional.centerStart, child: Note(t(key), color: Sia.warn)),
            ),
        Expanded(
          child: RefreshIndicator(
            onRefresh: _load,
            child: shown.isEmpty
                ? ListView(padding: const EdgeInsets.all(40), children: [Center(child: Note(t(_loading ? 'cl_loading' : 'cl_empty')))])
                : ListView.builder(
                    padding: const EdgeInsets.fromLTRB(14, 6, 14, 24),
                    itemCount: shown.length,
                    itemBuilder: (_, i) => _card(shown[i], _query.trim().isNotEmpty || (i < 3) != _toggled.contains(shown[i].version)),
                  ),
          ),
        ),
      ]),
    );
  }

  Widget _card(LogEntry e, bool open) {
    final marks = [
      if (e.version == kAppVersion) (t('cl_installed'), Sia.ok),
      if (e.version == widget.s.status?.version) (t('cl_on_pc'), Sia.accent),
      if (AppUpdater.isNewer(e.version, kAppVersion)) (t('cl_new'), Sia.warn),
      if (_unfinished.contains(e.version)) ('(${t('cl_preview')})', Sia.muted),
    ];
    final first = open ? null : e.parts.map((p) => ChangeLogs.lines(p.$2)).where((l) => l.isNotEmpty).firstOrNull?.first;
    return Card(
      key: ValueKey('v${e.version}'),
      margin: const EdgeInsets.only(bottom: 10),
      clipBehavior: Clip.antiAlias,
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        InkWell(
          onTap: _query.trim().isNotEmpty
              ? null
              : () => setState(() => _toggled.contains(e.version) ? _toggled.remove(e.version) : _toggled.add(e.version)),
          child: Padding(
            padding: const EdgeInsets.all(14),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Row(children: [
                Text('v${e.version}', style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w800)),
                const SizedBox(width: 10),
                Expanded(child: Note(e.date)),
                Icon(open ? Icons.expand_less : Icons.expand_more, color: Sia.muted),
              ]),
              if (marks.isNotEmpty)
                Wrap(spacing: 10, children: [
                  for (final (text, color) in marks) Text(text, style: TextStyle(color: color, fontSize: 12, fontWeight: FontWeight.w700)),
                ]),
              if (first != null)
                Text(first.$2.map((s) => s.$1).join(), maxLines: 2, overflow: TextOverflow.ellipsis,
                    style: const TextStyle(color: Sia.muted, fontSize: 12.5)),
            ]),
          ),
        ),
        if (open)
          Padding(
            padding: const EdgeInsets.fromLTRB(14, 0, 14, 14),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              if (e.parts.isEmpty) Note(t('cl_nothing')),
              for (final (kind, text) in e.parts) ...[
                if (ChangeLogs.names[kind] case final name?)
                  Padding(
                    padding: const EdgeInsets.only(top: 6),
                    child: Text(name, style: const TextStyle(color: Sia.accent, fontWeight: FontWeight.w700)),
                  ),
                for (final line in ChangeLogs.lines(text)) _line(line),
              ],
            ]),
          ),
      ]),
    );
  }

  Widget _line((String, List<(String, String)>) line) {
    final (kind, spans) = line;
    final head = kind.startsWith('h');
    final text = Text.rich(
      TextSpan(children: [
        for (final (piece, style) in spans)
          TextSpan(
            text: piece,
            style: switch (style) {
              'b' => const TextStyle(fontWeight: FontWeight.w700),
              'i' => const TextStyle(fontStyle: FontStyle.italic),
              'code' => const TextStyle(fontFamily: 'monospace'),
              _ => null,
            },
          ),
      ]),
      style: TextStyle(fontSize: 14, height: 1.35, fontWeight: head ? FontWeight.w700 : null),
    );
    return Padding(
      padding: EdgeInsets.only(top: head ? 10 : 6),
      child: kind == 'li'
          ? Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              const Text('•  ', style: TextStyle(color: Sia.accent)),
              Expanded(child: text),
            ])
          : text,
    );
  }
}
