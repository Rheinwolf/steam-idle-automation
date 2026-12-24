import 'dart:async';

import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_preview/core/column_filter.dart' show cellMatches;

import '../api/models.dart';
import '../api/pairing.dart';
import '../api/reach.dart';
import '../app_state.dart';
import '../l10n/l10n.dart';
import '../version.dart';
import 'detail_page.dart';
import 'pair_page.dart';
import 'push_section.dart';
import 'settings_page.dart';
import 'steam_login_section.dart';
import 'theme.dart';
import 'widgets.dart';

String reachText(Reach r) => switch (r) {
      Reach.home => t('via_home'),
      Reach.tailscale => 'Tailscale',
      Reach.cloudflare => 'Cloudflare',
      Reach.direct => t('via_direct'),
    };

enum _Tab { home, lists, log, settings }

class RemotePage extends StatefulWidget {
  const RemotePage({super.key, required this.state});
  final AppState state;

  @override
  State<RemotePage> createState() => _RemotePageState();
}

class _RemotePageState extends State<RemotePage> with WidgetsBindingObserver {
  _Tab tab = _Tab.home;
  Timer? _timer;
  StreamSubscription<String>? _msgs;
  AppState get s => widget.state;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    _msgs = s.messages.stream.listen((m) {
      if (!mounted) return;
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(SnackBar(content: Text(msgText(m))));
    });
    _startPolling();
  }

  // Poll every 3 seconds while the app is in the foreground – like the web remote.
  void _startPolling() {
    _timer?.cancel();
    _timer = Timer.periodic(const Duration(seconds: 3), (_) {
      s.refresh();
      if (tab == _Tab.log) s.loadLog();
    });
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState st) {
    if (st == AppLifecycleState.resumed) {
      s.refresh();
      if (tab == _Tab.lists) s.reloadList();
      _startPolling();
    } else if (st == AppLifecycleState.paused) {
      _timer?.cancel();
    }
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    _timer?.cancel();
    _msgs?.cancel();
    super.dispose();
  }

  void _select(_Tab t) {
    setState(() => tab = t);
    if (t == _Tab.lists) s.reloadList();
    if (t == _Tab.log) s.loadLog();
  }

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: s,
      builder: (context, _) {
        final pc = s.current;
        if (pc == null) return const SizedBox();
        final st = s.status;
        final dot = switch (s.conn) { Conn.online => Sia.ok, Conn.connecting => Sia.muted, _ => Sia.bad };
        return PopScope(
          canPop: !s.prefs.overview && s.openId == s.startPc,
          onPopInvokedWithResult: (didPop, _) {
            if (!didPop) s.back();
          },
          child: Scaffold(
            appBar: AppBar(
              automaticallyImplyLeading: false,
              leading: s.prefs.overview ? IconButton(icon: const Icon(Icons.arrow_back), onPressed: s.close) : null,
              titleSpacing: s.prefs.overview ? 0 : 16,
              title: Row(children: [
                Container(width: 10, height: 10, decoration: BoxDecoration(color: dot, shape: BoxShape.circle)),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text(pc.name, style: const TextStyle(fontSize: 17)),
                    Text((st != null ? '${pc.programLabel} v${st.version}' : '${pc.host}:${pc.port}') + (s.reach == null ? '' : ' · ${reachText(s.reach!)}'),
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: const TextStyle(fontSize: 12, color: Sia.muted)),
                  ]),
                ),
              ]),
              actions: [
                IconButton(
                  tooltip: t('settings_title'),
                  icon: const Icon(Icons.settings_outlined),
                  onPressed: () =>
                      Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => SettingsPage(state: s))),
                ),
              ],
            ),
            bottomNavigationBar: NavigationBar(
              selectedIndex: tab.index,
              onDestinationSelected: (i) => _select(_Tab.values[i]),
              destinations: [
                NavigationDestination(icon: const Icon(Icons.dashboard_outlined), selectedIcon: const Icon(Icons.dashboard), label: t('tab_home')),
                NavigationDestination(icon: const Icon(Icons.list), label: t('tab_lists')),
                NavigationDestination(icon: const Icon(Icons.terminal), label: t('tab_log')),
                NavigationDestination(icon: const Icon(Icons.settings_outlined), selectedIcon: const Icon(Icons.settings), label: t('tab_settings')),
              ],
            ),
            body: Column(children: [
              _ConnBanner(s.conn, s.roadError),
              Expanded(
                child: switch (tab) {
                  _Tab.home => _Overview(s),
                  _Tab.lists => _Lists(s),
                  _Tab.log => _Log(s),
                  _Tab.settings => _Settings(s),
                },
              ),
            ]),
          ),
        );
      },
    );
  }
}

class _ConnBanner extends StatelessWidget {
  const _ConnBanner(this.conn, this.road);
  final Conn conn;
  final String road;
  @override
  Widget build(BuildContext context) {
    final key = switch (conn) {
      Conn.offline => switch (road) {
          'offline' || 'silent' => 'road_offline',
          'key' || 'limit' || 'gone' => 'road_$road',
          _ => 'offline_banner',
        },
      Conn.auth => 'err_auth',
      Conn.locked => 'err_locked',
      Conn.tooNew => 'err_api',
      Conn.cert => 'conn_cert',
      _ => null,
    };
    if (key == null) return const SizedBox.shrink();
    return Container(
      width: double.infinity,
      color: conn == Conn.offline ? Sia.warn : Sia.bad,
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: Text(t(key), style: const TextStyle(color: Sia.bg)),
    );
  }
}

// ------------------------------------------------------------------ overview

class _Overview extends StatelessWidget {
  const _Overview(this.s);
  final AppState s;

  Future<void> _askAchievements(BuildContext context) async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (c) => AlertDialog(
        title: Text(t('ach_confirm_title')),
        content: Text(t('ach_confirm_text')),
        actions: [
          TextButton(onPressed: () => Navigator.pop(c, false), child: Text(t('cancel'))),
          TextButton(onPressed: () => Navigator.pop(c, true), child: Text(t('ach_confirm_ok'))),
        ],
      ),
    );
    if (ok == true) await s.action('achievements_start', {'confirm': true});
  }

  @override
  Widget build(BuildContext context) {
    final st = s.status;
    if (st == null) return const Center(child: CircularProgressIndicator());
    bool can(String a) => s.ping?.can(a) ?? true;
    final pt = st.playtime, ach = st.achievements, fr = st.free, lib = st.library;
    final locale = Localizations.localeOf(context).toString();
    String time(int unix) {
      final d = DateTime.fromMillisecondsSinceEpoch(unix * 1000);
      return '${d.hour.toString().padLeft(2, '0')}:${d.minute.toString().padLeft(2, '0')}';
    }

    return RefreshIndicator(
      onRefresh: s.refresh,
      child: ListView(padding: const EdgeInsets.all(14), children: [
        Section(title: t('sec_playtime'), onTap: () => openDetail(context, s, Detail.playtime), running: pt.running, standby: pt.standby, children: [
          Kpis([
            (t('k_active'), '${pt.active} / ${pt.slots}'),
            (t('k_open'), '${pt.open}'),
            (pt.etaSub.isNotEmpty ? pt.etaSub : t('k_eta'), pt.eta.isNotEmpty ? pt.eta : '–'),
          ]),
          Bar(pt.progress),
          Note(t('progress_done', [(pt.progress * 100).round(), pt.done, pt.total])),
          StartStop(running: pt.running, canStart: can('playtime_start'), canStop: can('playtime_stop'),
              onStart: () => s.action('playtime_start'), onStop: () => s.action('playtime_stop')),
        ]),
        const SizedBox(height: 12),
        Section(title: t('sec_achievements'), onTap: () => openDetail(context, s, Detail.achievements), running: ach.running, standby: ach.standby, children: [
          Kpis([
            (t('k_active'), '${ach.active} / ${ach.slots}'),
            (t('k_open'), '${ach.openGames}'),
            (ach.etaSub.isNotEmpty ? ach.etaSub : t('k_eta'), ach.eta.isNotEmpty ? ach.eta : '–'),
          ]),
          Bar(ach.progress),
          Note(t('ach_progress', [ach.unlocked, ach.total])),
          StartStop(running: ach.running, canStart: can('achievements_start'), canStop: can('achievements_stop'),
              onStart: () => _askAchievements(context), onStop: () => s.action('achievements_stop')),
        ]),
        const SizedBox(height: 12),
        Section(title: t('sec_free'), onTap: () => openDetail(context, s, Detail.free), running: fr.running, standby: fr.pauseReason.isNotEmpty, children: [
          Kpis([(t('k_waiting'), '${fr.waiting}'), (t('k_claimed'), '${fr.claimed}'), (t('k_session'), '${fr.claimedSession}')]),
          if (fr.pauseReason.isNotEmpty)
            Note(fr.pauseReason + (fr.pauseUntil != null ? ' · ${t('free_pause_until', [time(fr.pauseUntil!)])}' : ''), color: Sia.warn),
          if (!fr.available) Note(t('free_no_session'), color: Sia.warn),
          SteamLoginSection(key: ValueKey(s.openId), s: s),
          StartStop(running: fr.running, canStart: can('free_start') && fr.available, canStop: can('free_stop'),
              onStart: () => s.action('free_start'), onStop: () => s.action('free_stop')),
        ]),
        const SizedBox(height: 12),
        Section(
          title: t('sec_library'),
          onTap: () => openDetail(context, s, Detail.library),
          tag: lib.loading ? t('lib_loading') : t('lib_titles', [lib.total]),
          children: [
            Note(t('lib_source', [lib.source.isNotEmpty ? lib.source : '–'])),
            if (can('library_reload'))
              FilledButton.tonal(onPressed: lib.loading ? null : () => s.action('library_reload'), child: Text(t('reload_library'))),
          ],
        ),
        if (s.ping?.canDetails ?? false) ...[
          const SizedBox(height: 12),
          Section(title: t('d_hours'), tag: '', onTap: () => openDetail(context, s, Detail.rank), children: const []),
        ],
        if (st.tripwire != null && st.tripwire!['state'] != 'off') ...[
          const SizedBox(height: 12),
          Section(title: t('d_tripwire'), tag: '', onTap: () => openDetail(context, s, Detail.tripwire), children: [
            Note(tripwireText(st.tripwire!), color: st.tripwire!['state'] == 'bad' ? Sia.bad : Sia.muted),
          ]),
        ],
        if (st.events != null && st.events!['mode'] != 'off') ...[
          const SizedBox(height: 12),
          Section(title: t('d_events'), tag: '', onTap: () => openDetail(context, s, Detail.events), children: [Note(eventsText(st.events!))]),
        ],
        const SizedBox(height: 16),
        Text('${t('active_title')} (${st.active.length})', key: ValueKey(locale), style: Theme.of(context).textTheme.titleMedium),
        const SizedBox(height: 8),
        if (st.active.isEmpty) Note(t('nothing_running')),
        for (final g in st.active)
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: GameRow(g, onTap: () => openGame(context, s, g)),
          ),
      ]),
    );
  }
}

// ------------------------------------------------------------------ lists

String _filterLabel(String f) => switch (f) {
      'running' => t('f_running'),
      'open' => t('f_open'),
      'done' => t('f_done'),
      'checked' => t('f_checked'),
      'skipped' => t('f_skipped'),
      'waiting' => t('f_waiting'),
      'claimed' => t('f_claimed'),
      'cooldown' => t('f_cooldown'),
      _ => t('f_all'),
    };

String _listLabel(GameList l) => switch (l) {
      GameList.playtime => t('sec_playtime'),
      GameList.achievements => t('sec_achievements'),
      GameList.free => t('sec_free'),
    };

class _Lists extends StatefulWidget {
  const _Lists(this.s);
  final AppState s;
  @override
  State<_Lists> createState() => _ListsState();
}

class _ListsState extends State<_Lists> {
  late final _search = TextEditingController(text: widget.s.lists.query);

  @override
  Widget build(BuildContext context) {
    final s = widget.s;
    final ls = s.lists;
    final advanced = isAdvancedQuery(ls.query);
    // Same search rules as the tables on the PC (shared code: column_filter.dart).
    final items = advanced ? ls.items.where((g) => cellMatches(ls.query, '${g.name} ${g.appid} ${gameLine(g)}')).toList() : ls.items;
    final total = advanced ? items.length : ls.total;
    return Column(children: [
      Padding(
        padding: const EdgeInsets.fromLTRB(14, 10, 14, 4),
        child: SegmentedButton<GameList>(
          segments: [for (final l in GameList.values) ButtonSegment(value: l, label: Text(_listLabel(l), maxLines: 1, overflow: TextOverflow.ellipsis))],
          selected: {ls.list},
          showSelectedIcon: false,
          onSelectionChanged: (v) {
            _search.clear();
            s.setList(v.first);
          },
        ),
      ),
      SingleChildScrollView(
        scrollDirection: Axis.horizontal,
        padding: const EdgeInsets.symmetric(horizontal: 14),
        child: Row(children: [
          for (final f in ls.list.filters)
            Padding(
              padding: const EdgeInsets.only(right: 6),
              child: FilterChip(label: Text(_filterLabel(f)), selected: ls.filter == f, onSelected: (_) => s.setFilter(f)),
            ),
        ]),
      ),
      Padding(
        padding: const EdgeInsets.fromLTRB(14, 6, 14, 2),
        child: TextField(
          controller: _search,
          onChanged: s.setQuery,
          decoration: InputDecoration(
            prefixIcon: const Icon(Icons.search),
            hintText: t('search_hint'),
            isDense: true,
            border: const OutlineInputBorder(),
          ),
        ),
      ),
      Padding(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 4),
        child: Align(alignment: Alignment.centerLeft, child: Note(t('list_count', [total]))),
      ),
      Expanded(
        child: RefreshIndicator(
          onRefresh: () async => s.reloadList(),
          child: ListView.builder(
            padding: const EdgeInsets.fromLTRB(14, 4, 14, 14),
            itemCount: items.length + 1,
            itemBuilder: (_, i) {
              if (i == items.length) {
                return Padding(
                  padding: const EdgeInsets.all(8),
                  child: Center(
                    child: ls.loading
                        ? const CircularProgressIndicator()
                        : (!advanced && ls.items.length < ls.total)
                            ? OutlinedButton(onPressed: s.loadMore, child: Text(t('load_more')))
                            : const SizedBox(),
                  ),
                );
              }
              final g = items[i];
              return Padding(
                padding: const EdgeInsets.only(bottom: 8),
                child: GameRow(g, onTap: () => openGame(context, s, g)),
              );
            },
          ),
        ),
      ),
    ]);
  }
}

// ------------------------------------------------------------------ log

class _Log extends StatelessWidget {
  const _Log(this.s);
  final AppState s;
  @override
  Widget build(BuildContext context) {
    if (s.log.isEmpty) return Center(child: Text(t('log_empty'), style: const TextStyle(color: Sia.muted)));
    return ListView.builder(
      padding: const EdgeInsets.all(12),
      itemCount: s.log.length,
      itemBuilder: (_, i) {
        final line = s.log[i];
        final up = line.toUpperCase();
        final color = up.contains('ERROR') || up.contains('FEHLER') ? Sia.bad : (up.contains('WARN') ? Sia.warn : Sia.text);
        return Padding(
          padding: const EdgeInsets.symmetric(vertical: 2),
          child: Text(line, style: TextStyle(fontFamily: 'monospace', fontSize: 11.5, color: color)),
        );
      },
    );
  }
}

// ------------------------------------------------------------------ settings

class _Settings extends StatefulWidget {
  const _Settings(this.s);
  final AppState s;
  @override
  State<_Settings> createState() => _SettingsState();
}

class _SettingsState extends State<_Settings> {
  double? _slots;

  @override
  Widget build(BuildContext context) {
    final s = widget.s;
    final pc = s.current!;
    final st = s.status;
    final slots = _slots ?? (st?.playtime.slots ?? 1).clamp(1, 32).toDouble();
    return ListView(padding: const EdgeInsets.all(14), children: [
      if (st != null && (s.ping?.can('set_playtime_slots') ?? true)) ...[
        Section(title: t('slots'), tag: '${slots.round()}', children: [
          Slider(
            value: slots,
            min: 1,
            max: 32,
            divisions: 31,
            label: '${slots.round()}',
            onChanged: (v) => setState(() => _slots = v),
            onChangeEnd: (v) async {
              await s.action('set_playtime_slots', {'value': v.round()});
              if (mounted) setState(() => _slots = null);
            },
          ),
        ]),
        const SizedBox(height: 12),
      ],
      Section(title: t('notifications'), tag: '', children: [
        Row(children: [
          Expanded(child: Note(t('notifications_text'))),
          Switch(value: pc.notify, onChanged: (v) => s.setNotify(pc.id, v)),
        ]),
        if (pc.notify) ...[
          const SizedBox(height: 8),
          Row(children: [
            Expanded(child: Note(t('offline_alarm_text'))),
            Switch(
              key: const ValueKey('offline_alarm'),
              value: pc.offlineAlarm,
              onChanged: (v) => s.setOfflineAlarm(pc.id, on: v),
            ),
          ]),
          if (pc.offlineAlarm)
            Row(children: [
              Expanded(child: Note(t('offline_after'))),
              DropdownButton<int>(
                key: const ValueKey('offline_minutes'),
                value: const [15, 30, 60, 120, 240].contains(pc.offlineMinutes) ? pc.offlineMinutes : 30,
                items: [
                  for (final m in const [15, 30, 60, 120, 240])
                    DropdownMenuItem(value: m, child: Text(t('minutes_n', [m]))),
                ],
                onChanged: (m) => m == null ? null : s.setOfflineAlarm(pc.id, minutes: m),
              ),
            ]),
        ],
      ]),
      const SizedBox(height: 12),
      if (s.ping?.canPush ?? false) ...[
        PushSection(key: ValueKey('push_${pc.id}'), s: s),
        const SizedBox(height: 12),
      ],
      Section(title: t('about'), tag: '', children: [
        Note(t('app_version', [kAppVersion])),
        Note('${t('pc_program')}: ${pc.programLabel} v${st?.version ?? pc.version} · ${pc.host}:${pc.port}'),
        if (s.reach != null) Note(t('via_now', [reachText(s.reach!)])),
        Note(pc.encrypted ? '🔒 ${t('enc_on')} · ${Pairing.prettyFingerprint(pc.fp, 4)}' : '⚠ ${t('enc_off')}'),
      ]),
      if (!s.prefs.overview) ...[
        // the overview is switched off: its list lives here
        const SizedBox(height: 12),
        Section(title: t('pcs_title'), tag: '', children: [
          for (final p in s.pcs)
            ListTile(
              key: ValueKey('pc_${p.id}'),
              contentPadding: EdgeInsets.zero,
              leading: const Icon(Icons.computer, color: Sia.accent),
              title: Text(p.name),
              subtitle: Text('${p.host}:${p.port}', style: const TextStyle(color: Sia.muted)),
              trailing: p.id == pc.id ? const Icon(Icons.check, color: Sia.ok) : null,
              onTap: p.id == pc.id ? null : () => s.open(p.id),
            ),
          TextButton.icon(
            onPressed: () => Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => PairPage(state: s))),
            icon: const Icon(Icons.add),
            label: Text(t('add_pc')),
          ),
        ]),
      ],
      const SizedBox(height: 16),
      OutlinedButton(
        style: OutlinedButton.styleFrom(foregroundColor: Sia.bad),
        onPressed: () async {
          final ok = await showDialog<bool>(
            context: context,
            builder: (c) => AlertDialog(
              content: Text(t('forget_confirm', [pc.name])),
              actions: [
                TextButton(onPressed: () => Navigator.pop(c, false), child: Text(t('cancel'))),
                TextButton(onPressed: () => Navigator.pop(c, true), child: Text(t('remove'), style: const TextStyle(color: Sia.bad))),
              ],
            ),
          );
          if (ok == true) await s.forget(pc.id);
        },
        child: Text(t('forget_pc')),
      ),
    ]);
  }
}
