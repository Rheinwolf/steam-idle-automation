// The pages behind the cards and rows (v4.4.8), the same content as the iPhone app.
// The answers of `GET /details`, `/game` and `/achievements` are read as they are: a missing field hides its line.
import 'package:material_ui/material_ui.dart';
import 'package:url_launcher/url_launcher.dart';

import '../api/models.dart' hide GamePage;
import '../app_state.dart';
import '../l10n/l10n.dart';
import 'theme.dart';
import 'widgets.dart';

enum Detail { playtime, achievements, free, library, rank, tripwire, events }

typedef Json = Map<String, dynamic>;
Json _m(Object? v) => v is Map ? v.cast<String, dynamic>() : const {};
List<Json> _l(Object? v) => v is List ? [for (final x in v) if (x is Map) x.cast<String, dynamic>()] : const [];
double? _d(Object? v) => v is num ? v.toDouble() : null;
int _i(Object? v) => v is num ? v.toInt() : 0;

String _two(int n) => n.toString().padLeft(2, '0');
String whenText(int unix) {
  final d = DateTime.fromMillisecondsSinceEpoch(unix * 1000);
  return '${_two(d.day)}.${_two(d.month)}. ${_two(d.hour)}:${_two(d.minute)}';
}

String money(double v, String currency) => '${v.toStringAsFixed(2)} $currency';

String waitReason(String reason) => switch (reason) {
      '' => '',
      'own_play' => t('d_wait_own'),
      'other_device' => t('d_wait_device'),
      'schedule' => t('d_wait_schedule'),
      'steam' => t('d_wait_steam'),
      _ => t('state_standby'),
    };

String tripwireText(Json w) => switch (w['state']) {
      'ok' => t('d_tw_ok', [_i(w['games'])]),
      'bad' => t('d_tw_bad'),
      'no_key' => t('d_tw_no_key'),
      'error' => t('d_tw_error'),
      'wait' => t('d_tw_wait'),
      'off' => t('d_tw_off'),
      _ => t('d_tw_idle'),
    };

String eventsText(Json e) {
  if (_i(e['items_total']) > 0) return t('d_ev_items', [_i(e['items_earned']), _i(e['items_total'])]);
  final now = _l(e['events']).where((x) => x['now'] == true).firstOrNull;
  return now == null ? t('d_ev_none') : '${now['name']}';
}

void openDetail(BuildContext context, AppState s, Detail what) =>
    Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => DetailPage(s: s, what: what)));

void openGame(BuildContext context, AppState s, Game g) =>
    Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => GamePage(s: s, game: g)));

/// One line of a card: name on the left, value on the right.
class Fact extends StatelessWidget {
  const Fact(this.label, this.value, {super.key, this.color});
  final String label, value;
  final Color? color;
  @override
  Widget build(BuildContext context) => Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Expanded(child: Text(label, style: const TextStyle(color: Sia.muted))),
        const SizedBox(width: 12),
        Flexible(child: Text(value, textAlign: TextAlign.end, style: TextStyle(color: color ?? Sia.text, fontWeight: FontWeight.w600))),
      ]);
}

class DetailPage extends StatefulWidget {
  const DetailPage({super.key, required this.s, required this.what});
  final AppState s;
  final Detail what;
  @override
  State<DetailPage> createState() => _DetailPageState();
}

class _DetailPageState extends State<DetailPage> {
  AppState get s => widget.s;

  @override
  void initState() {
    super.initState();
    s.loadDetails();
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(
        listenable: s,
        builder: (context, _) {
          final st = s.status;
          final cards = st == null ? const <Widget>[] : _cards(st);
          return Scaffold(
            appBar: AppBar(title: Text(_title)),
            body: RefreshIndicator(
              onRefresh: () async {
                await s.refresh();
                await s.loadDetails();
              },
              child: ListView(padding: const EdgeInsets.all(14), children: [
                for (final c in cards) Padding(padding: const EdgeInsets.only(bottom: 12), child: c),
                if (s.ping != null && !s.ping!.canDetails) Note(t('d_old_pc', [st?.version ?? ''])),
              ]),
            ),
          );
        },
      );

  String get _title => switch (widget.what) {
        Detail.playtime => t('sec_playtime'),
        Detail.achievements => t('sec_achievements'),
        Detail.free => t('sec_free'),
        Detail.library => t('sec_library'),
        Detail.rank => t('d_hours'),
        Detail.tripwire => t('d_tripwire'),
        Detail.events => t('d_events'),
      };

  List<Widget> _schedule(String mode) {
    final m = _m(_m(_m(s.details?['schedule'])['modes'])[mode]);
    if (m.isEmpty) return const [];
    final next = _i(m['next']), allowed = m['allowed'] != false;
    return [
      Section(title: t('d_schedule'), tag: '', children: [
        Fact(allowed ? t('d_sched_on') : t('d_sched_off'), next > 0 ? whenText(next) : '–', color: allowed ? null : Sia.warn),
      ]),
    ];
  }

  List<Widget> _games(Iterable<Game> games) => [
        for (final g in games) GameRow(g, onTap: () => openGame(context, s, g)),
      ];

  Widget _ranked(String title, Object? list, String Function(Json) value) {
    final rows = _l(list);
    return Section(title: title, tag: '', children: [
      for (final g in rows.take(10))
        InkWell(
          onTap: () => openGame(context, s, Game(appid: _i(g['appid']), name: '${g['name']}', hours: _d(g['hours']))),
          child: Padding(padding: const EdgeInsets.symmetric(vertical: 4), child: Fact('${g['name']}', value(g))),
        ),
    ]);
  }

  List<Widget> _cards(Status st) {
    final d = s.details ?? const {};
    final stats = _m(d['stats']), rank = _m(d['rank']);
    switch (widget.what) {
      case Detail.playtime:
        final p = st.playtime;
        return [
          Section(title: '${(p.progress * 100).round()} %', running: p.running, standby: p.standby, children: [
            Bar(p.progress),
            Fact(p.etaSub.isNotEmpty ? p.etaSub : t('k_eta'), p.eta.isEmpty ? '–' : p.eta),
            Fact(t('k_active'), '${p.active} / ${p.slots}'),
            Fact(t('k_open'), '${p.open}'),
            Fact(t('f_done'), '${p.done} / ${p.total}'),
            if (st.playPaused.isNotEmpty) Note(waitReason(st.playPaused), color: Sia.warn),
          ]),
          ..._schedule('playtime'),
          ..._games(st.active.where((g) => g.mode != 'achievements')),
        ];
      case Detail.achievements:
        final a = st.achievements, x = _m(stats['achievements']);
        return [
          Section(title: t('ach_of', [a.unlocked, a.total]), running: a.running, standby: a.standby, children: [
            Bar(a.progress),
            Fact(t('k_open'), '${a.openGames}'),
            if (st.achPaused.isNotEmpty) Note(waitReason(st.achPaused), color: Sia.warn),
          ]),
          if (_i(x['games']) > 0)
            Section(title: t('d_stats'), tag: '', children: [
              Fact(t('d_perfect'), '${_i(x['perfect'])} / ${_i(x['games'])}'),
              Fact(t('d_started'), '${_i(x['started'])}'),
              Fact(t('d_ach_avg'), '${(_d(x['percent']) ?? 0).toStringAsFixed(1)} %'),
            ]),
          ..._schedule('achievements'),
          ..._games(st.active.where((g) => g.mode == 'achievements')),
        ];
      case Detail.free:
        final f = st.free;
        return [
          Section(title: t('sec_free'), running: f.running, standby: f.pauseReason.isNotEmpty, children: [
            Fact(t('k_waiting'), '${f.waiting}'),
            Fact(t('k_claimed'), '${f.claimed}'),
            Fact(t('f_skipped'), '${f.skipped}'),
            Fact(t('k_session'), '${f.claimedSession}'),
            if (f.pauseReason.isNotEmpty) Note(f.pauseReason, color: Sia.warn),
          ]),
          ..._schedule('free'),
        ];
      case Detail.library:
        if (stats.isEmpty) return [Section(title: t('lib_titles', [st.library.total]), tag: '', children: const [])];
        final v = _m(stats['value']), cur = '${v['currency'] ?? 'EUR'}';
        final buckets = _l(stats['buckets']);
        final most = buckets.fold<int>(1, (n, b) => _i(b['count']) > n ? _i(b['count']) : n);
        String label(Json b) => b['key'] == 'never'
            ? '0 h'
            : b['to'] == null
                ? '${_i(b['from'])}+ h'
                : _i(b['from']) <= 0
                    ? '<${_i(b['to'])} h'
                    : '${_i(b['from'])}–${_i(b['to'])} h';
        return [
          Section(title: t('d_games_n', [_i(stats['games'])]), tag: '', children: [
            Note(t('d_played_sub', ['${_i(stats['played'])}', '${_i(stats['unplayed'])}'])),
          ]),
          Section(title: t('d_buckets'), tag: '', children: [
            for (final b in buckets)
              Row(children: [
                SizedBox(width: 76, child: Text(label(b), style: const TextStyle(fontSize: 12.5, color: Sia.muted))),
                Expanded(child: Bar(_i(b['count']) / most, height: 10)),
                SizedBox(width: 48, child: Text('${_i(b['count'])}', textAlign: TextAlign.end)),
              ]),
          ]),
          Section(title: t('d_hours'), tag: '${(_d(stats['hours']) ?? 0).round()} h', children: [
            Fact(t('d_nonstop'), t('d_days_n', ['${((_d(stats['hours']) ?? 0) / 24).floor()}'])),
            Fact(t('d_two_weeks'), '${fmtH(_d(stats['recent_hours']) ?? 0)} h'),
            Fact(t('d_avg'), '${fmtH(_d(stats['avg_hours']) ?? 0)} h'),
          ]),
          if (_i(v['priced']) > 0)
            Section(title: t('d_value'), tag: money(_d(v['chosen']) ?? 0, cur), children: [
              Fact(t('d_regular'), money(_d(v['regular']) ?? 0, cur)),
              Fact(t('d_now'), money(_d(v['current']) ?? 0, cur)),
              if (_d(v['lowest']) case final low?) Fact(t('d_lowest'), money(low, cur)),
              Fact(t('d_shame'), money(_d(v['unplayed']) ?? 0, cur)),
              if (_d(v['per_hour']) case final per?) Fact(t('d_per_hour'), money(per, cur)),
              Fact(t('d_at_goal'), '${_i(v['at_goal'])}'),
            ]),
          _ranked(t('d_top'), stats['top'], (g) => '${fmtH(_d(g['hours']) ?? 0)} h'),
          if (_l(stats['closest']).isNotEmpty) _ranked(t('d_closest'), stats['closest'], (g) => '${money(_d(g['per_hour']) ?? 0, cur)}/h'),
          if (_l(stats['worst']).isNotEmpty) _ranked(t('d_worst'), stats['worst'], (g) => '${money(_d(g['per_hour']) ?? 0, cur)}/h'),
        ];
      case Detail.rank:
        final steps = _l(rank['steps']);
        return [
          Section(title: '${(_d(rank['total_hours']) ?? 0).round()} h', tag: '', children: [
            Note(t('d_per_day', ['${(_d(rank['per_day']) ?? 0).round()}'])),
          ]),
          if (steps.isNotEmpty)
            Section(title: t('d_goals'), tag: '', children: [
              for (final x in steps)
                Fact(['${x['name'] ?? ''}', '${(_d(x['hours']) ?? 0).round()} h'].where((v) => v.isNotEmpty).join(' · '),
                    _d(x['days']) == null ? '–' : t('d_days_n', ['${_d(x['days'])!.ceil()}'])),
            ]),
        ];
      case Detail.tripwire:
        final w = st.tripwire ?? const {};
        return [
          Section(title: tripwireText(w), tag: '', children: [
            Note(t('d_tw_hint')),
            if (_i(w['checked']) > 0) Fact(t('d_checked'), whenText(_i(w['checked']))),
          ]),
        ];
      case Detail.events:
        final e = st.events ?? const {};
        final total = _i(e['items_total']);
        return [
          Section(title: eventsText(e), tag: '', children: [
            if (total > 0) Bar(_i(e['items_earned']) / total),
            if (_i(e['ends']) > 0) Note(t('free_pause_until', [whenText(_i(e['ends']))])),
          ]),
          if (_l(e['events']).isNotEmpty)
            Section(title: t('d_ev_dates'), tag: '', children: [
              for (final x in _l(e['events']))
                Fact('${x['name']}', '${whenText(_i(x['start']))} – ${whenText(_i(x['end']))}', color: x['now'] == true ? Sia.ok : null),
            ]),
        ];
    }
  }
}

/// Everything the PC knows about one game.
class GamePage extends StatefulWidget {
  const GamePage({super.key, required this.s, required this.game});
  final AppState s;
  final Game game;
  @override
  State<GamePage> createState() => _GamePageState();
}

class _GamePageState extends State<GamePage> {
  Json game = const {};
  List<Json> list = const [];
  final revealed = <String>{};
  AppState get s => widget.s;
  int get appid => widget.game.appid;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    final g = await s.gameDetails(appid);
    if (!mounted) return;
    if (g != null) setState(() => game = g);
    final a = await s.achievementList(appid);
    if (mounted && a != null) setState(() => list = a);
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(
        listenable: s,
        builder: (context, _) {
          final live = s.status?.active.where((g) => g.appid == appid && g.mode != 'achievements').firstOrNull;
          final row = live ?? (game['playtime'] is Map ? Game.fromJson(_m(game['playtime'])) : widget.game);
          final running = row.state == 'running';
          final p = _m(game['price']), b = _m(game['beat']), proton = _m(game['proton']);
          final cur = '${p['currency'] ?? 'EUR'}', tier = '${proton['tier'] ?? ''}';
          final got = list.where((a) => a['unlocked'] == true).length;
          final can = s.ping?.can('game_toggle') ?? true;
          return Scaffold(
            appBar: AppBar(title: Text(widget.game.name)),
            body: RefreshIndicator(
              onRefresh: _load,
              child: ListView(padding: const EdgeInsets.all(14), children: [
                ClipRRect(
                  borderRadius: BorderRadius.circular(12),
                  child: AspectRatio(
                    aspectRatio: 460 / 215,
                    child: Image.network(widget.game.headerUrl, fit: BoxFit.cover, errorBuilder: (_, _, _) => Container(color: Sia.card2)),
                  ),
                ),
                const SizedBox(height: 12),
                Row(children: [
                  if (can)
                    Expanded(
                      child: FilledButton(
                        style: running ? FilledButton.styleFrom(backgroundColor: Sia.bad, foregroundColor: Sia.text) : null,
                        onPressed: () async {
                          await s.action('game_toggle', {'appid': appid});
                          await _load();
                        },
                        child: Text(running ? t('stop') : t('start')),
                      ),
                    ),
                  if (can) const SizedBox(width: 8),
                  Expanded(
                    child: OutlinedButton(
                      onPressed: () => launchUrl(Uri.parse('https://store.steampowered.com/app/$appid/'), mode: LaunchMode.externalApplication),
                      child: Text(t('d_store')),
                    ),
                  ),
                ]),
                const SizedBox(height: 12),
                Section(title: t('sec_playtime'), tag: stateLabel(row.state), children: [
                  Bar(row.progress),
                  Text(gameLine(row)),
                  if ((_d(game['recent_hours']) ?? 0) > 0) Fact(t('d_two_weeks'), '${fmtH(_d(game['recent_hours'])!)} h'),
                ]),
                if (_d(p['chosen']) != null || _d(p['regular']) != null) ...[
                  const SizedBox(height: 12),
                  Section(title: t('d_price'), tag: _d(p['per_hour']) == null ? '' : '${money(_d(p['per_hour'])!, cur)}/h', children: [
                    for (final (key, label) in const [('current', 'd_now'), ('regular', 'd_regular'), ('lowest', 'd_lowest'), ('own', 'd_paid')])
                      if (_d(p[key]) case final v?) Fact(t(label), money(v, cur)),
                    if (_d(p['target_hours']) case final v?) Fact(t('d_zero_at'), '${fmtH(v)} h'),
                  ]),
                ],
                if (['main', 'extra', 'full', 'own'].any((k) => _d(b[k]) != null)) ...[
                  const SizedBox(height: 12),
                  Section(title: t('d_length'), tag: '', children: [
                    for (final (key, label) in const [('main', 'd_beat_main'), ('extra', 'd_beat_extra'), ('full', 'd_beat_full'), ('own', 'd_own')])
                      if (_d(b[key]) case final v?) Fact(t(label), '${fmtH(v)} h'),
                  ]),
                ],
                if (const ['native', 'platinum', 'gold', 'silver', 'bronze', 'borked'].contains(tier)) ...[
                  const SizedBox(height: 12),
                  Section(title: 'ProtonDB', tag: t('d_proton_$tier'), children: [Note(t('d_reports', [_i(proton['reports'])]))]),
                ],
                if (list.isNotEmpty) ...[
                  const SizedBox(height: 12),
                  Section(title: t('sec_achievements'), tag: '$got / ${list.length}', children: [
                    Bar(got / list.length),
                    for (final a in list) _achievement(a),
                  ]),
                ],
                if (s.ping != null && !s.ping!.canDetails) ...[
                  const SizedBox(height: 12),
                  Note(t('d_old_pc', [s.status?.version ?? ''])),
                ],
              ]),
            ),
          );
        },
      );

  Widget _achievement(Json a) {
    final done = a['unlocked'] == true, id = '${a['name']}';
    final covered = a['hidden'] == true && !done && !revealed.contains(id);
    final locked = '${a['icon_locked'] ?? ''}';
    final icon = !done && locked.isNotEmpty ? locked : '${a['icon'] ?? ''}';
    return InkWell(
      onTap: covered ? () => setState(() => revealed.add(id)) : null,
      child: Row(children: [
        ClipRRect(
          borderRadius: BorderRadius.circular(8),
          child: Container(
            width: 42, height: 42, color: Sia.card2,
            child: covered || icon.isEmpty ? const Icon(Icons.lock_outline, color: Sia.muted) : Image.network(icon, errorBuilder: (_, _, _) => const SizedBox()),
          ),
        ),
        const SizedBox(width: 10),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(covered ? t('d_ach_hidden') : '${a['display'] ?? id}'),
            Note(covered ? t('d_tap_reveal') : '${a['desc'] ?? ''}'),
          ]),
        ),
        if (done) const Icon(Icons.check_circle, color: Sia.ok, size: 18),
        if (_d(a['percent']) case final v?) Padding(padding: const EdgeInsets.only(left: 6), child: Note('${v.toStringAsFixed(v < 10 ? 1 : 0)} %')),
      ]),
    );
  }
}
