import '../models.dart';
import 'config_store.dart';
import 'l10n.dart';
import 'playlists_texts.dart';
import 'price_target.dart';
import 'run_control.dart';

/// Playlists and "paid games only" (v4.5.1): what a Playtime run is made of.
///
/// Same rules and `config.json` keys as `src/steam_idle/playlists.py`; both are checked against
/// `tests/fixtures/shared/playlists.json`. A playlist stays an ordinary Playtime run: games that are
/// not part of it only get the hold reason [kPlaylistHold], and [PlaylistState.run] hands the run the
/// target of the list instead of the one from the settings.
const int kPlaylistMaxGames = 32; // Steam counts no more games at the same time
const int kPlaylistMaxLists = 100;
const int kPlaylistMaxName = 60;
const String kPaidId = '@paid';
const String kPlaylistHold = 'playlist';

const List<String> kPlaylistGoals = ['endless', 'total', 'each', 'app'];
const List<String> kPlaylistOrders = ['list', 'app'];
const Map<String, Object> kPlaylistDefaults = {
  'goal': 'endless',
  'hours': 100.0,
  'parallel': 0, // 0 = everything at once
  'order': 'list',
  'excluded': false,
};
const Map<String, Object> kPaidDefaults = {'goal': 'app', 'hours': 100.0, 'parallel': 0, 'unsold': false};
const List<String> kPlaylistKeys = ['playlists', 'playlist_active', 'playlist_paid'];

/// Text of the playlists (same texts as the Python app); fills named placeholders.
String playlistT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kPlaylistDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

double _number(Object? value, double fallback, double low, double high) {
  final n = value is num ? value.toDouble() : (value is String ? double.tryParse(value.trim().replaceAll(',', '.')) : null);
  return n == null || n.isNaN ? fallback : n.clamp(low, high).toDouble();
}

Map<String, Object> _options(Map<dynamic, dynamic> raw, Map<String, Object> defaults) => {
      for (final MapEntry(:key, value: fallback) in defaults.entries)
        key: switch (key) {
          'goal' => kPlaylistGoals.contains(raw[key]) ? raw[key] as String : fallback,
          'order' => kPlaylistOrders.contains(raw[key]) ? raw[key] as String : fallback,
          'hours' => _number(raw[key], fallback as double, 0.1, 100000),
          'parallel' => _number(raw[key], (fallback as int).toDouble(), 0, kPlaylistMaxGames.toDouble()).truncate(),
          _ => raw[key] is bool ? raw[key] as bool : fallback,
        },
    };

/// The first 32 different AppIDs, in their order.
List<int> cleanPlaylistGames(Object? value) {
  final out = <int>{};
  for (final item in value is Iterable ? value : const []) {
    final id = item is num ? (item.isFinite ? item.truncate() : null) : (item is String ? int.tryParse(item.trim()) : null);
    if (id != null && id > 0) out.add(id);
  }
  return out.take(kPlaylistMaxGames).toList();
}

String cleanPlaylistName(Object? value) {
  final words = '${value ?? ''}'.trim().split(RegExp(r'\s+')).join(' ');
  return String.fromCharCodes(words.runes.take(kPlaylistMaxName)).trim();
}

String _newId(Iterable<String> used) {
  var n = 1;
  while (used.contains('pl$n')) {
    n++;
  }
  return 'pl$n';
}

/// One playlist. [options] holds every key of [kPlaylistDefaults].
class Playlist {
  const Playlist(this.id, this.name, this.games, [this.options = kPlaylistDefaults]);

  final String id;
  final String name;
  final List<int> games;
  final Map<String, Object> options;

  Map<String, Object> toJson() => {'id': id, 'name': name, 'games': games, ...options};

  Playlist change({String? id, String? name, List<int>? games, Map<String, Object> options = const {}}) => Playlist(
      id ?? this.id, name ?? this.name, games ?? this.games, _options({...this.options, ...options}, kPlaylistDefaults));

  /// The list with [appids] behind its games, and how many found no place.
  (Playlist, int) add(Iterable<int> appids) {
    final fresh = [for (final a in appids.toSet()) if (!games.contains(a)) a];
    final room = kPlaylistMaxGames - games.length;
    return (change(games: [...games, ...fresh.take(room)]), fresh.length > room ? fresh.length - room : 0);
  }

  static List<Playlist> listFrom(Object? value) {
    final out = <Playlist>[];
    final used = <String>{};
    for (final raw in value is List ? value : const []) {
      if (raw is! Map || out.length >= kPlaylistMaxLists) continue;
      var id = '${raw['id'] ?? ''}'.trim();
      if (id.isEmpty || id.startsWith('@') || used.contains(id)) id = _newId(used);
      used.add(id);
      final name = cleanPlaylistName(raw['name']);
      out.add(Playlist(id, name.isEmpty ? 'Playlist ${out.length + 1}' : name, cleanPlaylistGames(raw['games']),
          _options(raw, kPlaylistDefaults)));
    }
    return out;
  }
}

/// The marked games one place up (-1) or down (1); a block at the edge stays where it is.
List<int> movePlaylistGames(List<int> games, Set<int> marked, int step) {
  final out = [...games];
  for (var k = 0; k < out.length; k++) {
    final i = step < 0 ? k : out.length - 1 - k, j = i + step;
    if (marked.contains(out[i]) && j >= 0 && j < out.length && !marked.contains(out[j])) {
      final mine = out[i];
      out[i] = out[j];
      out[j] = mine;
    }
  }
  return out;
}

/// A free licence and borrowed games cost nothing, whatever the store says today; a price entered by
/// hand always counts. [unsold] also takes games Steam sells no more: they have no price today. Titles
/// that are not among the owned games ([extra], often tools) need a real price.
bool isPaidGame(
    {required bool free, required bool family, bool extra = false, StorePrice? store, double own = 0, bool unsold = false}) {
  if (own > 0) return true;
  if (free || family || store == null || store.free) return false;
  final regular = store.regularCents ?? 0;
  return (regular != 0 ? regular : store.finalCents ?? 0) > 0 || (unsold && !extra);
}

/// The three settings and what follows from them.
class PlaylistState {
  const PlaylistState({this.lists = const [], this.active = '', this.paid = kPaidDefaults});

  final List<Playlist> lists;
  final String active; // '' = whole library, [kPaidId] or the id of a list
  final Map<String, Object> paid;

  /// AppIDs that cost money; `null` = the prices have not been looked at yet.
  static Set<int>? paidIds;

  static PlaylistState from(Map<String, dynamic> raw) {
    final lists = Playlist.listFrom(raw['playlists']);
    final paid = raw['playlist_paid'];
    return PlaylistState(lists: lists, paid: _options(paid is Map ? paid : const {}, kPaidDefaults))
        .choose('${raw['playlist_active'] ?? ''}');
  }

  Map<String, Object> toPatch() => {
        'playlists': [for (final p in lists) p.toJson()],
        'playlist_active': active,
        'playlist_paid': paid,
      };

  Playlist? find(String id) => lists.where((p) => p.id == id).firstOrNull;
  Playlist? get list => find(active);
  bool get paidOnly => active == kPaidId;
  bool get waitsForPrices => paidOnly && paidIds == null;

  /// The options of what runs, `null` = the whole library.
  Map<String, Object>? get options => paidOnly ? paid : list?.options;

  /// A list that does not exist means the whole library.
  PlaylistState choose(String id) =>
      PlaylistState(lists: lists, paid: paid, active: id == kPaidId || find(id) != null ? id : '');

  PlaylistState setPaid(Map<String, Object> change) =>
      PlaylistState(lists: lists, active: active, paid: _options({...paid, ...change}, kPaidDefaults));

  PlaylistState put(Playlist p) => PlaylistState(
      lists: find(p.id) == null ? [...lists, p] : [for (final x in lists) x.id == p.id ? p : x], active: active, paid: paid);

  PlaylistState remove(String id) =>
      PlaylistState(lists: [for (final p in lists) if (p.id != id) p], active: active == id ? '' : active, paid: paid);

  /// A new list; with [like] a copy of that one.
  Playlist create(String name, {Iterable<int> games = const [], Playlist? like}) {
    final clean = cleanPlaylistName(name);
    return Playlist(_newId({for (final p in lists) p.id}), clean.isEmpty ? 'Playlist ${lists.length + 1}' : clean,
        like?.games ?? cleanPlaylistGames(games.toList()), like?.options ?? kPlaylistDefaults);
  }

  String get label => paidOnly ? playlistT('pl_paid') : list?.name ?? playlistT('pl_library');

  /// What the box beside the start button offers.
  Map<String, String> get choices => {
        '': playlistT('pl_library'),
        kPaidId: playlistT('pl_paid'),
        for (final p in lists) p.id: '${p.name} (${p.games.length})',
      };

  static String hoursText(Object? hours) => '$hours'.replaceFirst(RegExp(r'\.0$'), '');

  String startText(int count, int slots) {
    final o = options;
    if (o == null) return '';
    return playlistT('pl_started', {
      'name': label,
      'count': count,
      'slots': slots < count ? slots : (count < 1 ? 1 : count),
      'goal': playlistT('pl_goal_${o['goal']}', {'hours': hoursText(o['hours'])}),
    });
  }

  // -- the run ---------------------------------------------------------------------------------
  /// May this game run at all with what is chosen?
  bool takes(int appid) => paidOnly ? (paidIds?.contains(appid) ?? false) : list?.games.contains(appid) ?? true;

  /// A list with its own goal neither asks nor writes the list of finished games.
  bool get ignoresDone => options != null && options!['goal'] != 'app';

  int get _parallel => options?['parallel'] as int? ?? 0;

  /// The most games at once: [own] is the number from the settings.
  int slots(int own) => _parallel > 0 ? _parallel : (list != null ? kPlaylistMaxGames : own);

  /// The same with shared places, where a list never gets more than Achievements leaves.
  int sharedSlots(int places) => _parallel > 0 && _parallel < places ? _parallel : places;

  /// The settings as the run sees them.
  AppConfig run(AppConfig base) => options == null ? base : RunConfig(base, this);

  /// Writes into every game whether it takes part and what is left to do. Running games keep their
  /// state; [finished] are the games that ended in this run, [refresh] = work out every state again.
  void settle(Iterable<PreviewGame> games, AppConfig base, Set<int> doneIds, Set<int> finished, {bool refresh = false}) {
    final cfg = run(base);
    for (final g in games) {
      final excluded = base.excluded.contains(g.appid);
      final allowed = options == null
          ? !g.onlyPlaylist
          : takes(g.appid) && (!excluded || list?.options['excluded'] == true);
      if (g.ptHold.isEmpty || g.ptHold == kPlaylistHold) g.ptHold = allowed ? '' : kPlaylistHold;
      // The list lets the game run for Playtime only: Achievements still leaves it alone.
      final guarded = excluded || g.onlyPlaylist;
      if (g.achHold.isEmpty || g.achHold == kPlaylistHold) g.achHold = guarded ? kPlaylistHold : '';
      if (g.state == GameRunState.running) continue;
      if (excluded) {
        g.state = options != null && allowed ? GameRunState.queued : GameRunState.excluded;
        if (g.state == GameRunState.excluded) continue;
      }
      if (options == null && !refresh) continue;
      final done = (ignoresDone && finished.contains(g.appid)) ||
          RunControl.isPlaytimeDone(ignoresDone ? const {} : doneIds, g.appid, g.playtimeMinutes, cfg);
      g.state = done ? GameRunState.done : GameRunState.queued;
    }
  }
}

/// The settings with the chosen playlist laid over them, for the rules of a Playtime run.
/// Only what those rules and the time estimate read is passed on.
class RunConfig extends AppConfig {
  RunConfig(AppConfig base, PlaylistState state)
      : ranks = state.list != null && state.list!.options['order'] == 'list'
            ? {for (final (i, id) in state.list!.games.indexed) id: i}
            : const {},
        super(
          targetMode: state.ignoresDone ? PriceTarget.modeHours : base.targetMode,
          skipAboveHours: _hours(state, 'total', base.skipAboveHours),
          hoursPerGame: _hours(state, 'each', base.hoursPerGame),
          beatOptions: base.beatOptions,
          paceOptions: base.paceOptions,
          achievementsMax: base.achievementsMax,
          achievementsDelaySeconds: base.achievementsDelaySeconds,
          achievementsDelayMaxSeconds: base.achievementsDelayMaxSeconds,
          achievementsNatural: base.achievementsNatural,
          pipelineClaim: base.pipelineClaim,
          pipelineAchievements: base.pipelineAchievements,
          pipelinePlaytime: base.pipelinePlaytime,
          excluded: base.excluded,
          dataDirPath: base.dataDirPath,
        );

  /// AppID -> place, when the run follows the order of the list.
  final Map<int, int> ranks;

  static double _hours(PlaylistState state, String goal, double own) =>
      !state.ignoresDone ? own : (state.options!['goal'] == goal ? state.options!['hours']! as double : 0);
}
