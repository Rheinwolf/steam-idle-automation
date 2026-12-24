import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import '../models.dart';
import 'catalog.dart';
import 'debug_log.dart';
import 'safe_store.dart';
import 'steam_stream.dart';

/// New free packages the moment Steam creates them, instead of at the next Store search (v4.2.7).
///
/// Same rules as the Python app's `free_live.py`; both keep their state in `free_live.json`:
/// a free package that can be had now is a *find* and goes in front of the queue, one that is not out
/// yet is remembered, one without an offer (keys for testers …) is left alone.

const int kLiveMinutesMax = 1440, kLiveKeepDaysMax = 365, kLiveRecheckHoursMax = 168;
const List<String> kLiveChoices = ['all', 'timed', 'off'];
const Map<String, Object> kLiveDefaults = {
  'free_live': true,
  'free_live_minutes': 5,
  'free_live_first': 'all',
  'free_live_claim': false,
  'free_live_tell': 'all',
  'free_live_unreleased': true,
  'free_live_recheck_hours': 6,
  'free_live_keep_days': 30,
  'free_live_catalog': true,
};

const Map<int, String> kLiveKinds = {0: 'games', 1: 'demos', 2: 'mods', 4: 'dlc', 6: 'software', 11: 'soundtracks'};
const Map<String, String> _itemTypes = {
  'games': 'game', 'demos': 'demo', 'mods': 'mod', 'dlc': 'dlc', 'software': 'software', 'soundtracks': 'soundtrack', //
};
const List<int> _lookBack = [30000, 15000, 5000]; // Steam remembers about half a day of changes
const int _probeMax = 60000, _probeGap = 750, _waitingMax = 5000, _findsMax = 300;

int _int(Object? raw, int or, int low, int high) {
  final n = raw is num ? raw : (raw is bool ? (raw ? 1 : 0) : num.tryParse('${raw ?? ''}'.trim()));
  return n == null || !n.isFinite ? or : n.toInt().clamp(low, high);
}

/// Every option of this module, cleaned up (config.json may hold anything).
Map<String, Object> liveNormalize(Map<String, dynamic> raw) {
  bool flag(String key) => raw[key] is bool ? raw[key] as bool : kLiveDefaults[key]! as bool;
  int number(String key, int high) =>
      raw.containsKey(key) ? _int(raw[key], kLiveDefaults[key]! as int, 1, high) : kLiveDefaults[key]! as int;
  String choice(String key) => kLiveChoices.contains(raw[key]) ? raw[key] as String : 'all';
  return {
    'free_live': flag('free_live'),
    'free_live_minutes': number('free_live_minutes', kLiveMinutesMax),
    'free_live_first': choice('free_live_first'),
    'free_live_claim': flag('free_live_claim'),
    'free_live_tell': choice('free_live_tell'),
    'free_live_unreleased': flag('free_live_unreleased'),
    'free_live_recheck_hours': number('free_live_recheck_hours', kLiveRecheckHoursMax),
    'free_live_keep_days': number('free_live_keep_days', kLiveKeepDaysMax),
    'free_live_catalog': flag('free_live_catalog'),
  };
}

// -- what a package is ------------------------------------------------------------------------------
/// A free package. [starts]/[ends] are Unix times, 0 = no limit.
class LiveOffer {
  const LiveOffer(this.subid, this.apps, [this.starts = 0, this.ends = 0]);
  final int subid;
  final List<int> apps;
  final int starts;
  final int ends;

  List<Object> toJson() => [subid, apps, starts, ends];

  static LiveOffer? fromJson(Object? raw) => raw is List &&
          raw.length == 4 &&
          raw[0] is int &&
          raw[1] is List &&
          (raw[1] as List).every((a) => a is int) &&
          raw[2] is int &&
          raw[3] is int
      ? LiveOffer(raw[0] as int, List<int>.from(raw[1] as List), raw[2] as int, raw[3] as int)
      : null;
}

/// The offer in one package record; null: not free, switched off, over, or only a free weekend.
LiveOffer? offerFrom(Map<String, Object> package, double now) {
  if (package['billingtype'] != 12 || (package['status'] ?? 0) != 0) return null;
  final extra = package['extended'] is Map ? package['extended']! as Map : const {};
  final apps = package['appids'] is Map ? package['appids']! as Map : const {};
  final starts = _int(extra['starttime'], 0, 0, 1 << 40), ends = _int(extra['expirytime'], 0, 0, 1 << 40);
  bool set(String key) => !const {'0', ''}.contains('${extra[key] ?? 0}');
  if (set('freeweekend') || set('deactivated_demo')) return null;
  final ids = [
    for (final v in apps.values)
      if (_int(v, 0, 0, 1 << 31) > 0) _int(v, 0, 0, 1 << 31)
  ];
  final subid = _int(package['packageid'], 0, 0, 1 << 31);
  if (subid == 0 || ids.isEmpty || ends > 0 && ends <= now) return null;
  return LiveOffer(subid, ids, starts, ends);
}

class LiveFind {
  LiveFind(this.subid, this.appid,
      {this.name = '', this.kind = 'games', this.ends = 0, this.found = 0, this.achievements, this.cards = false});
  final int subid;
  final int appid;
  final String name;
  final String kind;
  final int ends;
  final double found;
  int? achievements;
  final bool cards;

  String get key => appid > 0 ? 'app:$appid' : 'sub:$subid';

  LiveFind endingAt(int ends) => LiveFind(subid, appid,
      name: name, kind: kind, ends: ends, found: found, achievements: achievements, cards: cards);

  PreviewFreePackage package() => PreviewFreePackage(
        appid: appid,
        subid: subid,
        name: name.isEmpty ? 'App $appid' : name,
        achievements: achievements ?? -1,
        isDemo: kind == 'demos',
        itemType: _itemTypes[kind] ?? 'game',
        hasTradingCards: cards,
        live: true,
      );

  Map<String, Object?> toJson() => {
        'subid': subid, 'appid': appid, 'name': name, 'kind': kind, 'ends': ends, 'found': found, //
        'achievements': achievements, 'cards': cards,
      };

  static LiveFind? fromJson(Object? raw) {
    if (raw is! Map || raw['subid'] is! int || raw['appid'] is! int) return null;
    return LiveFind(raw['subid'] as int, raw['appid'] as int,
        name: '${raw['name'] ?? ''}',
        kind: kLiveKinds.containsValue(raw['kind']) ? raw['kind'] as String : 'games',
        ends: _int(raw['ends'], 0, 0, 1 << 40),
        found: raw['found'] is num ? (raw['found'] as num).toDouble() : 0,
        achievements: raw['achievements'] is num ? (raw['achievements'] as num).toInt() : null,
        cards: raw['cards'] == true);
  }
}

enum LiveVerdict { find, wait, drop }

/// What the Store says about an offer: can it be had now, later, or not at all?
(LiveVerdict, LiveFind?) liveJudge(LiveOffer offer, Map<int, Map> store, double now) {
  if (offer.ends > 0 && offer.ends <= now) return (LiveVerdict.drop, null);
  final shown = [
    for (final a in offer.apps)
      if (store[a]?['success'] == 1 && store[a]?['visible'] != false) (a, store[a]!)
  ];
  if (shown.isEmpty || offer.starts > now) return (LiveVerdict.wait, null);
  var soon = false;
  for (final (appid, entry) in shown) {
    final kind = kLiveKinds[_int(entry['type'], 0, 0, 99)];
    if (kind == null) continue;
    if (entry['release'] is Map && (entry['release'] as Map)['is_coming_soon'] == true) {
      soon = true;
      continue;
    }
    final best = entry['best_purchase_option'] is Map ? entry['best_purchase_option'] as Map : const {};
    final costsNothing = _int(best['packageid'], 0, 0, 1 << 31) == offer.subid &&
        _int(best['final_price_in_cents'], 1, 0, 1 << 40) == 0;
    if (entry['is_free'] != true && offer.ends == 0 && !costsNothing) continue;
    final cats = entry['categories'] is Map ? (entry['categories'] as Map)['feature_categoryids'] : null;
    final features = cats is List ? cats : const [];
    return (
      LiveVerdict.find,
      LiveFind(offer.subid, appid,
          name: '${entry['name'] ?? ''}',
          kind: kind,
          ends: offer.ends,
          found: now,
          achievements: features.contains(22) ? null : 0,
          cards: features.contains(29))
    );
  }
  return (soon ? LiveVerdict.wait : LiveVerdict.drop, null);
}

// -- what is remembered --------------------------------------------------------------------------------
class LiveState {
  LiveState(
      {this.number = 0,
      this.top = 0,
      this.lastCheck = 0,
      this.lastRecheck = 0,
      Map<int, LiveOffer>? waiting,
      Map<int, LiveFind>? finds})
      : waiting = waiting ?? {},
        finds = finds ?? {};

  final int number; // Steam's number of the last change that was read
  final int top; // the highest package number ever seen
  final double lastCheck;
  final double lastRecheck;
  Map<int, LiveOffer> waiting;
  Map<int, LiveFind> finds;

  Map<String, Object> toJson() => {
        'number': number,
        'top': top,
        'last_check': lastCheck,
        'last_recheck': lastRecheck,
        'waiting': [for (final o in waiting.values) o.toJson()],
        'finds': [for (final f in finds.values) f.toJson()],
      };

  static LiveState fromJson(Object? raw) {
    if (raw is! Map) return LiveState();
    List rows(String key) => raw[key] is List ? raw[key] as List : const [];
    double stamp(String key) => raw[key] is num ? (raw[key] as num).toDouble() : 0;
    return LiveState(
      number: _int(raw['number'], 0, 0, 1 << 40),
      top: _int(raw['top'], 0, 0, 1 << 31),
      lastCheck: stamp('last_check'),
      lastRecheck: stamp('last_recheck'),
      waiting: {for (final o in rows('waiting').map(LiveOffer.fromJson).nonNulls) o.subid: o},
      finds: {for (final f in rows('finds').map(LiveFind.fromJson).nonNulls) f.subid: f},
    );
  }

  static File file(String dataDir) => File('$dataDir${Platform.pathSeparator}free_live.json');

  static Future<LiveState> load(String dataDir) async {
    try {
      return fromJson(jsonDecode(await file(dataDir).readAsString()));
    } catch (_) {
      return LiveState();
    }
  }

  void tidy(double now, int keepDays) {
    final kept = [
      for (final f in finds.values)
        if (!(f.ends > 0 && f.ends <= now) && now - f.found < keepDays * 86400) f
    ];
    final place = {for (final (i, f) in kept.indexed) f.subid: i};
    kept.sort((a, b) {
      final c = a.found.compareTo(b.found);
      return c != 0 ? c : place[a.subid]!.compareTo(place[b.subid]!);
    });
    finds = {for (final f in kept.skip(math.max(0, kept.length - _findsMax))) f.subid: f};
    final late = [
      for (final o in waiting.values)
        if (!(o.ends > 0 && o.ends <= now)) o
    ]..sort((a, b) => a.subid.compareTo(b.subid));
    waiting = {for (final o in late.skip(math.max(0, late.length - _waitingMax))) o.subid: o};
  }
}

// -- one look ----------------------------------------------------------------------------------------------
class LiveLook {
  LiveLook([this.changed = 0, this.free = 0]);
  final List<LiveFind> fresh = [];
  final int changed; // packages Steam named
  final int free; // free ones among them
}

/// What Steam's list of changes says since the last look. [apps] null: too many to tell.
/// v4.6.2: [packages] is every changed or new package, [details] what Steam tells everybody about them,
/// [lost] true when there were more changes than these.
typedef LiveNews = ({
  Map<int, LiveOffer> offers,
  Set<int> gone,
  Set<int>? apps,
  int changed,
  int number,
  int top,
  Set<int> packages,
  Map<int, Map<String, Object>> details,
  bool lost,
});

Future<LiveNews> readNews(ChangeSource stream, LiveState state, double now, bool Function() keepOn) async {
  final offers = <int, LiveOffer>{}, named = <int>{}, details = <int, Map<String, Object>>{};
  var changed = 0, top = state.top;
  final newest = await stream.changes(state.number == 0 ? 1 : state.number);
  var answer = newest;
  if (newest.packagesLost || state.number == 0) {
    for (final back in _lookBack) {
      answer = await stream.changes(math.max(1, newest.number - back));
      if (!answer.packagesLost) break;
    }
  }
  void take(List<Map<String, Object>> packages) {
    for (final p in packages) {
      final number = _int(p['packageid'], 0, 0, 1 << 31);
      if (number == 0) continue;
      named.add(number);
      details[number] = p;
    }
    for (final offer in packages.map((p) => offerFrom(p, now)).nonNulls) {
      offers[offer.subid] = offer;
    }
  }

  if (!answer.packagesLost) {
    named.addAll(answer.packages);
    changed = answer.packages.length;
    await for (final (packages, _) in stream.packages(answer.packages, keepOn)) {
      take(packages);
    }
    top = answer.packages.fold(top, math.max);
  }
  if (newest.packagesLost && state.top > 0) {
    // A long break: ask for the numbers that did not exist back then.
    var empty = 0;
    final numbers = Iterable<int>.generate(_probeMax, (i) => state.top + 1 + i);
    await for (final (packages, exist) in stream.packages(numbers, keepOn)) {
      take(packages);
      empty = exist > 0 ? 0 : empty + 250;
      changed += exist;
      top = packages.fold(top, (t, p) => math.max(t, _int(p['packageid'], 0, 0, 1 << 31)));
      if (empty >= _probeGap) break;
    }
  }
  return (
    offers: offers,
    gone: answer.packages.toSet().difference(offers.keys.toSet()),
    apps: newest.appsLost || state.number == 0 ? null : newest.apps.toSet(),
    changed: changed,
    number: newest.number,
    top: top,
    packages: named,
    details: details,
    lost: newest.packagesLost || state.number == 0,
  );
}

/// The list in its own order, with the finds moved to the top.
List<PreviewFreePackage> findsFirst(List<PreviewFreePackage> rows, Map<String, int> front) {
  bool first(PreviewFreePackage r) => r.state == FreePkgState.waiting && front.containsKey(r.key);
  if (front.isEmpty || !rows.any(first)) return rows;
  return [
    ...rows.where(first).toList()..sort((a, b) => front[a.key]!.compareTo(front[b.key]!)),
    ...rows.where((r) => !first(r)),
  ];
}

Future<Map<int, Map>> liveStoreItems(List<int> ids) async {
  final data = await catalogHttpGet(catalogStoreItemsUri(ids));
  final items = data['response'] is Map ? (data['response'] as Map)['store_items'] : null;
  return {
    for (final e in (items is List ? items : const []).whereType<Map>())
      if ((e['appid'] ?? e['id']) is int) (e['appid'] ?? e['id']) as int: e
  };
}

/// Looks every few minutes; the owner calls [tick] regularly.
class LiveFinder {
  LiveFinder({
    required this.dataDir,
    required this.options,
    this.onChange,
    this.onLook,
    this.fetchItems = liveStoreItems,
    this.count,
    this.catalogOn,
    this.takeApps,
    this.takePackages,
    this.rests,
    this.appsPause = const Duration(seconds: 1),
    this.openStream = SteamStream.open,
    double Function()? clock,
  }) : _clock = clock ?? (() => DateTime.now().millisecondsSinceEpoch / 1000.0) {
    nextAt = _clock() + firstDelay;
  }

  static const double firstDelay = 20, retryMax = 3600;
  static const int appsMax = 10000; // changed apps kept for the catalog; its daily update knows the rest

  final String Function() dataDir;
  final Map<String, Object> Function() options;
  final void Function()? onChange;
  final Future<void> Function(LiveLook look)? onLook;
  final Future<Map<int, Map>> Function(List<int> ids) fetchItems;
  final Future<Map<int, int>> Function(List<int> ids)? count;
  final bool Function()? catalogOn;
  final void Function(Map<int, Map> items)? takeApps;
  final void Function(LiveNews news)? takePackages; // v4.6.2: the package catalog
  final bool Function()? rests; // v4.4.0: no look by itself after "Stop everything"
  final Duration appsPause;
  final Future<ChangeSource> Function() openStream;
  final double Function() _clock;

  LiveState _state = LiveState();
  String? _from; // the folder the state belongs to
  bool busy = false, closed = false;
  String error = '';
  final Set<int> _appsDue = {}; // changed apps the catalog does not have yet
  Map<int, Map> _appsKnown = {}; // Store answers this look needed anyway
  bool _keeping = false;

  /// Catalog entries refreshed since the program started.
  int appsKept = 0;
  int _failed = 0;
  late double nextAt;

  double get lastCheck => _state.lastCheck;
  int get waiting => _state.waiting.length;

  /// Newest first, what ends soon before everything else.
  List<LiveFind> finds() {
    final now = _clock();
    final rows = [
      for (final f in _state.finds.values)
        if (!(f.ends > 0 && f.ends <= now)) f
    ];
    final place = {for (final (i, f) in rows.indexed) f.subid: i};
    num rank(LiveFind f) => f.ends > 0 ? f.ends : -f.found;
    return rows
      ..sort((a, b) {
        if ((a.ends == 0) != (b.ends == 0)) return a.ends == 0 ? 1 : -1;
        final c = rank(a).compareTo(rank(b));
        return c != 0 ? c : place[a.subid]!.compareTo(place[b.subid]!);
      });
  }

  /// Place of every find that is added before everything else, by its key.
  Map<String, int> front() {
    final first = options()['free_live_first'];
    if (first == 'off') return const {};
    return {
      for (final (i, f) in finds().indexed)
        if (first == 'all' || f.ends > 0) f.key: i
    };
  }

  static bool get envDisabled => Platform.environment['STEAM_IDLE_NO_STREAM'] == '1';

  void tick() {
    if (options()['free_live'] == true && !busy && _clock() >= nextAt && !envDisabled && !(rests?.call() ?? false)) {
      unawaited(lookNow());
    }
  }

  void optionsChanged() {
    nextAt = math.min(nextAt, math.max(_clock(), lastCheck + (options()['free_live_minutes']! as int) * 60.0));
    onChange?.call();
  }

  void close() => closed = true;

  /// The data folder or the account has changed.
  Future<void> reread() async {
    if (busy) return;
    final dir = dataDir();
    final state = await LiveState.load(dir);
    if (busy || closed || dir != dataDir()) return;
    _state = state;
    _from = dir;
    onChange?.call();
  }

  Future<void> lookNow() async {
    if (busy || closed) return;
    busy = true;
    onChange?.call();
    LiveLook? result;
    try {
      result = await look();
      error = '';
      _failed = 0;
    } catch (e) {
      error = '$e';
      _failed++;
    }
    var pause = (options()['free_live_minutes']! as int) * 60.0;
    if (_failed > 0) pause = math.max(pause, math.min(retryMax, 60.0 * math.pow(2, math.min(_failed - 1, 6))));
    nextAt = _clock() + pause;
    busy = false;
    if (closed) return;
    if (result != null) await onLook?.call(result);
    onChange?.call();
    if (result != null) await keepApps();
  }

  /// Hands the changed apps to the catalog. What fails is asked again after the next look.
  Future<void> keepApps() async {
    if (_keeping || closed) return;
    _keeping = true;
    void handOver(Map<int, Map> items) {
      takeApps?.call(items);
      _appsDue.removeAll(items.keys);
      appsKept += items.length;
    }

    bool wanted() => !closed && options()['free_live_catalog'] == true && (catalogOn?.call() ?? false);
    try {
      final known = _appsKnown;
      _appsKnown = {};
      if (!wanted()) {
        _appsDue.clear();
        return;
      }
      if (known.isNotEmpty) handOver(known);
      final todo = _appsDue.toList()..sort();
      for (var start = 0; start < todo.length; start += 200) {
        if (start > 0) await Future<void>.delayed(appsPause);
        if (!wanted() || (rests?.call() ?? false)) return;
        final part = todo.sublist(start, math.min(start + 200, todo.length));
        final answers = await fetchItems(part);
        if (!wanted()) return;
        handOver({for (final a in part) a: answers[a] ?? const {'success': 0}});
      }
    } catch (e) {
      DebugLogger.instance.warn('free', 'live catalog: $e'); // the finds are safe
    } finally {
      _keeping = false;
    }
    if (!closed) onChange?.call();
  }

  /// One visit: read the changes, ask the Store about free packages, remember the result.
  Future<LiveLook> look() async {
    final dir = dataDir();
    if (_from != dir) {
      _state = await LiveState.load(dir);
      _from = dir;
    }
    final o = options(), now = _clock(), state = _state;
    final stream = await openStream();
    final LiveNews news;
    try {
      news = await readNews(stream, state, now, () => !closed);
    } finally {
      await stream.close();
    }
    if (closed) return LiveLook();
    takePackages?.call(news);
    final offers = news.offers;
    final result = LiveLook(news.changed, offers.length);
    final waiting = {...state.waiting}..removeWhere((s, _) => news.gone.contains(s));
    final finds = {
      for (final f in state.finds.values)
        if (!news.gone.contains(f.subid)) f.subid: offers.containsKey(f.subid) ? f.endingAt(offers[f.subid]!.ends) : f
    };
    final apps = news.apps;
    final recheck = apps == null || now - state.lastRecheck >= (o['free_live_recheck_hours']! as int) * 3600.0;
    final asked = {
      for (final w in waiting.values)
        if (recheck || w.starts > 0 && w.starts <= now || w.apps.any(apps.contains)) w.subid: w,
      for (final n in offers.values)
        if (!finds.containsKey(n.subid)) n.subid: n,
    };
    final ids = {for (final w in asked.values) ...w.apps}.toList()..sort();
    final store = <int, Map>{};
    for (var start = 0; start < ids.length; start += 200) {
      if (closed) return LiveLook();
      store.addAll(await fetchItems(ids.sublist(start, math.min(start + 200, ids.length))));
    }
    for (final offer in asked.values) {
      final (verdict, find) = liveJudge(offer, store, now);
      waiting.remove(offer.subid);
      if (find != null) {
        result.fresh.add(find);
      } else if (verdict == LiveVerdict.wait && o['free_live_unreleased'] == true) {
        waiting[offer.subid] = offer;
      }
    }
    final unknown = [
      for (final f in result.fresh)
        if (f.achievements == null) f.appid
    ];
    final counts = unknown.isEmpty || count == null ? const <int, int>{} : await count!(unknown);
    for (final find in result.fresh) {
      find.achievements ??= counts[find.appid];
      finds[find.subid] = find;
    }
    final next = LiveState(
        number: news.number,
        top: news.top,
        lastCheck: now,
        lastRecheck: recheck ? now : state.lastRecheck,
        waiting: waiting,
        finds: finds)
      ..tidy(now, o['free_live_keep_days']! as int);
    if (dataDir() == dir && !closed) {
      _state = next;
      _appsKnown = store;
      _appsDue.addAll(apps ?? const {});
      if (_appsDue.length > appsMax) {
        _appsDue.removeAll((_appsDue.toList()..sort()).take(_appsDue.length - appsMax));
      }
      try {
        await SafeStore.atomicWriteJson(LiveState.file(dir).path, next.toJson());
      } catch (_) {
        // logged by SafeStore; saved again after the next look
      }
    }
    return result;
  }
}
