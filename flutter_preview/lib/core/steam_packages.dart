import 'dart:async';
import 'dart:convert';
import 'dart:math' as math;

import 'package:flutter/foundation.dart';

import 'bundles.dart';
import 'cache_manager.dart';
import 'cache_store.dart';
import 'debug_log.dart';
import 'event_helper.dart' show EvHttp;
import 'free_live.dart';
import 'steam_stream.dart';

/// Every package of Steam in `steam_cache.db` (v4.6.2) – same document (`steam_packages`), same options and
/// same rules as `steam_packages.py` in the Python app, where they are explained.
///
/// Phases: `listed` (the Store's own list), `bundles`, `shop` (every package number at the Store) and `hidden`
/// (every number at Steam's product database). After every question the place is written down; Steam's list of
/// changes keeps the catalog fresh afterwards. The document is never read as a whole.
const String kPkFile = '$kCachePackages.json';
const String kPkShop = 'shop', kPkHidden = 'hidden'; // the two maps
const String kPkListed = 'listed', kPkBundles = 'bundles'; // the other two phases
const List<String> kPkScopes = ['hidden', 'all', 'store'];
const Map<String, List<String>> kPkPhases = {
  'store': [kPkListed, kPkBundles],
  'all': [kPkListed, kPkBundles, kPkShop],
  'hidden': [kPkListed, kPkBundles, kPkShop, kPkHidden],
};
const String kPkFull = 'full', kPkQuick = 'quick';
const Map<String, int> _guess = {kPkListed: 4000, kPkBundles: 117000, kPkShop: 2000000, kPkHidden: 2000000};
const int _emptyKnown = 4, _emptyBlind = 50; // empty questions in a row = the end
const int _lastNumber = 20000000, _dueMax = 60000, _maxFailures = 6;
const double _autoHours = 24, _firstDelay = 60, _retrySeconds = 1800;

/// default, lowest, highest
const Map<String, (int, int, int)> kPkLimits = {
  'pkgs_minutes': (5, 1, 1440),
  'pkgs_full_days': (30, 1, 365),
  'pkgs_recent': (100000, 0, 1000000),
  'pkgs_pause_ms': (500, 250, 10000),
};
const Map<String, bool> kPkSwitches = {'pkgs_on': false, 'pkgs_paused': false, 'pkgs_stream': true, 'pkgs_single': false};

/// The checked `pkgs_*` options; whatever makes no sense becomes the recommended value.
Map<String, Object> packageOptions(Map raw) {
  final out = <String, Object>{};
  kPkLimits.forEach((key, limit) {
    final v = raw[key], n = v is num ? v : num.tryParse('${v ?? ''}'.trim());
    out[key] = n == null || !n.isFinite ? limit.$1 : n.toInt().clamp(limit.$2, limit.$3);
  });
  kPkSwitches.forEach((key, start) => out[key] = raw[key] is bool ? raw[key] as bool : start);
  out['pkgs_scope'] = kPkScopes.contains(raw['pkgs_scope']) ? raw['pkgs_scope'] as String : kPkScopes.first;
  return out;
}

// -- one package ---------------------------------------------------------------------------------------
String? _keyOf(Map item) {
  final kind = const {1: kSub, 2: kBundle}[bdInt(item['item_type'], -1)], number = bdInt(item['id']);
  return kind == null || number <= 0 ? null : '$kind:$number';
}

String _nameOf(Map item) {
  final name = '${item['name'] ?? ''}'.trim();
  return name.length > 200 ? name.substring(0, 200) : name;
}

/// Key and row of whatever the Store shows, free and unpriced ones too (price 0 and -1).
(String, List<Object>)? pkShopRow(Object? item) {
  if (item is! Map || bdInt(item['success']) != 1 || item['visible'] == false) return null;
  final pack = BdPack.parse(item);
  if (pack != null) return (pack.key, pack.toRow());
  final key = _keyOf(item);
  if (key == null) return null;
  final option = item['best_purchase_option'] is Map ? item['best_purchase_option'] as Map : const {};
  final price = item['is_free'] == true ? 0 : bdInt(option['final_price_in_cents'], -1);
  final apps = {
    for (final a in item['included_appids'] is List ? item['included_appids'] as List : const [])
      if (bdInt(a) > 0) bdInt(a),
  }.toList()
    ..sort();
  // the last entry marks it as nothing for the pack search: no price, no game inside, or a parcel by post
  return (key, [_nameOf(item), price, math.max(0, price), 0, bdInt(option['included_game_count']), apps, 0, 0, -1, 0, 0, 1]);
}

List<Object> pkHiddenRow(Map package, [String name = '']) {
  final apps = package['appids'] is Map ? package['appids'] as Map : const {};
  final ids = {for (final v in apps.values) if (bdInt(v) > 0) bdInt(v)}.toList()..sort();
  return [name, ids, bdInt(package['billingtype'], -1), bdInt(package['licensetype'], -1), bdInt(package['status'], -1)];
}

int _number(String key) => bdInt(key.substring(key.lastIndexOf(':') + 1));
double _stamp(Map head, String key) => head[key] is num ? (head[key] as num).toDouble() : 0;

// -- what the pack search gets ---------------------------------------------------------------------------
/// The stock of the pack search: this catalog once its bundles are complete, before that the own list.
/// [ownPath] = `store_bundles.json`, [path] = `steam_packages.json`.
Future<BdShelf> pkShelf(String ownPath, String path, Map<String, Object> options) =>
    BdShelf.born(() => CacheStore.inBackground(_shelfReader(ownPath, path, options['pkgs_on'] == true, options['pkgs_single'] == true)));

BdShelf Function() _shelfReader(String ownPath, String path, bool on, bool single) => () {
      final old = BdShelf.load(ownPath);
      if (!on) return old;
      final head = CacheStore.loadHead(path), ready = _stamp(head, 'bundles_at'), full = _stamp(head, 'full');
      if (ready == 0) return old;
      final shelf = BdShelf()
        ..kept = true
        ..full = full
        ..fetched = _stamp(head, 't') > 0 ? _stamp(head, 't') : ready;
      if (full == 0) shelf.packs.addAll(old.packs); // the first walk is not through: what the old list has stays
      for (final (key, text) in CacheStore.rowsOf(path, kPkShop)) {
        final row = jsonDecode(text) as List;
        if (row.length != 11 || (row[4] as num) < (single ? 1 : 2)) continue;
        final pack = BdPack.fromRow(key, row);
        if (pack != null) shelf.packs[key] = pack;
      }
      return shelf;
    };

// -- what the settings show ------------------------------------------------------------------------------
abstract final class PkState {
  static const off = 'off', idle = 'idle', running = 'running', live = 'live', paused = 'paused', waiting = 'waiting';
}

class PkStatus {
  const PkStatus({
    this.state = PkState.off,
    this.walk = '',
    this.phase = '',
    this.done = 0,
    this.total = 0,
    this.seconds = 0,
    this.bundles = 0,
    this.subs = 0,
    this.hidden = 0,
    this.exist = 0,
    this.waiting = 0,
    this.live = 0,
    this.liveAt = 0,
    this.updated = 0,
    this.full = 0,
    this.error = '',
    this.until = 0,
  });

  final String state, walk, phase, error;
  final int done, total; // questions of this walk
  final int bundles, subs, hidden, exist, waiting, live;
  final double seconds, liveAt, updated, full, until;

  bool get some => bundles + subs + hidden > 0;
}

/// The keys and counts, read beside the window.
Map<String, int> Function() _counter(String path) => () {
      final n = {'bundles': 0, 'subs': 0};
      for (final (key, _) in CacheStore.rowsOf(path, kPkShop, values: false)) {
        final kind = key.startsWith(kBundle) ? 'bundles' : 'subs';
        n[kind] = n[kind]! + 1;
      }
      return {...n, 'hidden': CacheStore.countRows(path, kPkHidden)};
    };

List<int> Function() _numbers(String path, String kind) => () => [
      for (final (key, _) in CacheStore.rowsOf(path, kPkShop, values: false))
        if (key.startsWith('$kind:')) _number(key),
    ]..sort();

class _Plan {
  const _Plan(this.known, this.first, this.size, this.end);
  final List<int> known; // numbers to ask for one by one
  final int first, size, end; // the range after them, and where its end should be
}

/// One worker. The owner calls [tick] once a second.
class PackageCatalog extends ChangeNotifier {
  PackageCatalog({
    required this.path,
    required this.options,
    required this.save,
    this.rule,
    this.freeLiveMinutes,
    this.language,
    this.http = bdHttp,
    this.openStream = SteamStream.open,
    Future<void> Function(Duration)? pause,
    double Function()? clock,
  }) : _clock = clock ?? (() => DateTime.now().millisecondsSinceEpoch / 1000.0) {
    _rest = pause ?? _sleep;
    _retryAt = _lookAt = _clock() + _firstDelay;
  }

  final String Function() path;
  final Map<String, Object> Function() options;
  final void Function(Map<String, Object> patch) save;
  final CacheRule Function()? rule;

  /// How often Free Packages looks at the list of changes; null = it does not.
  final int? Function()? freeLiveMinutes;
  final String Function()? language;
  final EvHttp http;
  final Future<ChangeSource> Function() openStream;
  final double Function() _clock;
  late final Future<void> Function(Duration) _rest;

  PkStatus status = const PkStatus();
  bool held = false; // "Stop everything": nothing starts by itself
  Map<int, Map<String, Object>?> _due = {}; // changed packages and what the product database says
  Map<String, Object?> _head = {};
  String? _path; // the file the head belongs to
  int _gen = 0;
  bool _stop = false, _closed = false;
  Future<void>? _work;
  String? _wanted;
  Completer<void>? _nap;
  double _retryAt = 0, _lookAt = 0;
  (bool, bool)? _search;

  bool _is(String key) => options()[key] == true;
  int _int(String key) => options()[key]! as int;
  String get _scope => options()['pkgs_scope']! as String;
  (bool, bool) get _searched => (_is('pkgs_on'), _is('pkgs_single'));

  bool get running => _work != null;

  /// The work that runs now (tests).
  Future<void> get done => _work ?? Future.value();
  bool get wantsStream => _is('pkgs_on') && _is('pkgs_stream') && !_closed;

  void _tell() {
    if (!_closed) notifyListeners();
  }

  void _readHead() {
    _path = path();
    _head = CacheStore.loadHead(_path!);
    final due = _head['due'];
    for (final n in due is List ? due : const []) {
      if (bdInt(n) > 0) _due.putIfAbsent(bdInt(n), () => null);
    }
  }

  void _show(String state, {int? done, int? total, double seconds = 0, String error = '', double until = 0, int renewed = 0}) {
    final n = _head['n'] is Map ? _head['n'] as Map : const {}, blocks = _head['blocks'];
    status = PkStatus(
      state: state,
      walk: '${_head['walk'] ?? ''}',
      phase: '${_head['phase'] ?? ''}',
      done: done ?? status.done,
      total: total ?? status.total,
      seconds: seconds,
      bundles: bdInt(n['bundles']),
      subs: bdInt(n['subs']),
      hidden: bdInt(n['hidden']),
      exist: blocks is List ? blocks.fold(0, (sum, b) => sum + bdInt(b)) : 0,
      waiting: _due.length,
      live: status.live + renewed,
      liveAt: _stamp(_head, 'live_at'),
      updated: _stamp(_head, 't'),
      full: _stamp(_head, 'full'),
      error: error,
      until: until,
    );
    _tell();
  }

  String _restState([String error = '']) => !_is('pkgs_on')
      ? PkState.off
      : _is('pkgs_paused')
          ? PkState.paused
          : error.isNotEmpty
              ? PkState.waiting
              : PkState.idle;

  /// How far it came last time.
  void lookUp() {
    if (running || _closed) return;
    try {
      if (_path != path()) _readHead();
    } catch (e) {
      DebugLogger.instance.warn('packages', '$e');
      return;
    }
    _show(_restState(status.error), error: status.error, until: status.until);
  }

  // -- buttons ------------------------------------------------------------------------------------------
  /// By hand: switches the catalog on, goes on with an unfinished walk or begins a new one.
  bool start({bool full = false}) {
    if (!_is('pkgs_on') || _is('pkgs_paused')) save({'pkgs_on': true, 'pkgs_paused': false});
    held = false;
    if (_begin(full ? kPkFull : '')) return true;
    if (status.state == PkState.live || _stop) _wanted = full ? kPkFull : ''; // right after what is ending now
    return false;
  }

  /// Stops until somebody presses start; the place is kept.
  void pause() {
    save({'pkgs_paused': true});
    halt();
    if (!running) _show(PkState.paused);
  }

  /// Ends what runs now.
  void halt() {
    _stop = true;
    _wanted = null;
    _wake();
  }

  void optionsChanged() {
    if (!_is('pkgs_on') || _is('pkgs_paused')) halt();
    _retryAt = math.min(_retryAt, _clock());
    _lookAt = math.min(_lookAt, _clock() + _int('pkgs_minutes') * 60);
    final now = _searched;
    if (_search != null && _search != now) BdShelf.forget();
    _search = now;
    lookUp();
  }

  /// The cache is being emptied: nothing that still runs may write into it, and it does not begin again by
  /// itself a minute later.
  void forget() {
    if (_is('pkgs_on') && !_is('pkgs_paused')) save({'pkgs_paused': true});
    _gen++;
    _due = {};
    halt();
    _path = null;
    _head = {};
    status = PkStatus(state: _is('pkgs_on') ? PkState.paused : PkState.off);
    _retryAt = _clock() + _firstDelay;
    BdShelf.forget();
    _tell();
  }

  /// Ends the work and waits for it.
  Future<void> close() async {
    _closed = true;
    halt();
    await done.timeout(const Duration(seconds: 3), onTimeout: () {});
  }

  @override
  void dispose() {
    _closed = true;
    halt();
    super.dispose();
  }

  void _wake() {
    final nap = _nap;
    if (nap != null && !nap.isCompleted) nap.complete();
  }

  Future<void> _sleep(Duration time) async {
    if (_stop) return;
    final nap = _nap = Completer<void>(), timer = Timer(time, _wake);
    await nap.future;
    timer.cancel();
  }

  // -- the stream ---------------------------------------------------------------------------------------
  /// Steam's list of changes names these packages. [lost]: there were more than it remembers.
  void take(Set<int> numbers, Map<int, Map<String, Object>> details, {bool lost = false}) {
    if (!wantsStream) return;
    for (final n in numbers) {
      _due[n] = details[n];
    }
    final due = _due.keys.toList()..sort();
    if (due.length > _dueMax) {
      due.take(due.length - _dueMax).forEach(_due.remove);
      due.removeRange(0, due.length - _dueMax);
      lost = true;
    }
    if (due.isNotEmpty || lost) {
      try {
        if (_path != path()) _readHead();
        _write(const {}, head: {'due': due, if (lost) 'gap': true});
      } catch (e) {
        DebugLogger.instance.warn('packages', 'stream: $e');
      }
    }
    if (due.isNotEmpty && status.error.isEmpty) _retryAt = math.min(_retryAt, _clock());
    if (!running) _show(_restState(status.error), error: status.error, until: status.until);
  }

  /// The own look at the list of changes, for when Free Packages does not listen.
  Future<void> _look() async {
    final stream = await openStream();
    final LiveNews news;
    try {
      news = await readNews(
          stream, LiveState(number: bdInt(_head['number']), top: bdInt(_head['top'])), _clock(), () => !_stop);
    } finally {
      await stream.close();
    }
    if (_stop) return;
    _write(const {}, head: {'number': news.number});
    take(news.packages, news.details, lost: news.lost);
  }

  // -- the clock ------------------------------------------------------------------------------------------
  void tick() {
    if (_closed) return;
    if (!_is('pkgs_on') || _is('pkgs_paused') || held) {
      if (running && !_stop) halt();
      return;
    }
    if (running) return;
    final wanted = _wanted;
    if (wanted != null) {
      _wanted = null;
      _begin(wanted);
    } else if (_clock() >= _retryAt || ownLookDue()) {
      _begin(null);
    }
  }

  @visibleForTesting
  bool ownLookDue() {
    final other = freeLiveMinutes?.call();
    return _is('pkgs_stream') &&
        !(other != null && other <= _int('pkgs_minutes')) &&
        _clock() >= _lookAt &&
        !LiveFinder.envDisabled;
  }

  /// Which walk is due by itself.
  @visibleForTesting
  String nextWalk(Map<String, Object?> head, double now) {
    if (const [kPkFull, kPkQuick].contains(head['walk'])) return head['walk']! as String;
    if (_stamp(head, 'full') == 0 || head['scope'] != _scope && head['scope'] != kPkScopes.first) return kPkFull;
    final by = rule?.call() ?? const CacheRule();
    if (by.unit == kCacheUnitNever) return '';
    if (now - _stamp(head, 'full') >= _int('pkgs_full_days') * 86400) return kPkFull;
    final span = cacheIntervalSeconds(kCachePackages, by) ?? _autoHours * 3600;
    return head['gap'] == true || now - _stamp(head, 't') >= span ? kPkQuick : '';
  }

  /// null = whatever is due, '' = by hand (go on, or a short walk), [kPkFull] = from the first number.
  bool _begin(String? walk) {
    if (_closed || running) return false;
    _stop = false;
    _work = _run(walk, _gen).whenComplete(() {
      _work = null;
      _tell();
    });
    return true;
  }

  // -- the work ---------------------------------------------------------------------------------------------
  Future<void> _run(String? asked, int gen) async {
    var error = '';
    await Future<void>.value(); // never inside the caller's build
    try {
      if (_path != path()) _readHead();
      final now = _clock();
      final String walk;
      if (asked == null) {
        walk = now >= _retryAt ? nextWalk(_head, now) : '';
      } else {
        final open = '${_head['walk'] ?? ''}';
        walk = asked.isNotEmpty ? asked : open.isNotEmpty ? open : _stamp(_head, 'full') > 0 ? kPkQuick : kPkFull;
      }
      if (asked == null && walk.isEmpty && ownLookDue()) {
        _lookAt = now + _int('pkgs_minutes') * 60;
        await _look();
      }
      if (walk.isNotEmpty) {
        await _walk(walk, gen, restart: asked == kPkFull);
      } else if (_due.isNotEmpty) {
        _show(PkState.live);
        await _drain(gen);
      }
    } catch (e) {
      error = '$e';
      DebugLogger.instance.warn('packages', error);
    }
    _retryAt = _clock() + (error.isEmpty ? 60 : _retrySeconds);
    if (gen != _gen) {
      _path = null;
      return;
    }
    _show(_restState(error), error: error, until: error.isEmpty ? 0 : _retryAt);
  }

  void _write(Map<String, Map<String, Object?>> parts,
      {Map<String, Iterable<String>> gone = const {}, Map<String, Object?> head = const {}, int? gen}) {
    if (gen != null && gen != _gen) return; // never after the cache was emptied
    _head.addAll(head);
    CacheStore.writeRows(_path ?? path(), parts, gone: gone, head: {'version': 1, ...head});
  }

  /// One question with patience; null = stopped meanwhile.
  Future<T?> _ask<T>(Future<T> Function() work) async {
    for (var failures = 1; !_stop; failures++) {
      try {
        return await work();
      } on Exception catch (e) {
        if (failures >= _maxFailures) rethrow;
        final text = '$e';
        await _rest(Duration(seconds: text.contains('429') || text.contains('403') ? math.min(300, 60 * failures) : 5 * failures));
      }
    }
    return null;
  }

  String get _lang => language?.call() ?? 'english';
  Map<String, Object?> _entries(String part, Iterable<String> keys) =>
      CacheStore.loadEntries(_path ?? path(), part, keys) ?? const {};
  static bool _same(Object? a, Object? b) => a != null && CacheStore.dumps(a) == CacheStore.dumps(b);

  /// Write down what the Store said about these numbers. Returns how many it shows.
  int _keepShop(List<Map> items, int gen, Map<String, Object?> head, [Map<int, Map<String, Object>?> details = const {}]) {
    final shown = {for (final (key, row) in items.map(pkShopRow).nonNulls) key: row};
    final names = {for (final i in items) if (_keyOf(i) != null) _keyOf(i)!: _nameOf(i)};
    final had = _entries(kPkShop, names.keys), dark = _entries(kPkHidden, names.keys);
    final hidden = <String, List<Object?>>{};
    for (final MapEntry(:key, value: said) in names.entries) {
      if (shown.containsKey(key)) continue;
      final package = key.startsWith(kSub) ? details[_number(key)] : null;
      final old = had[key] as List?;
      final before = dark[key] as List? ?? (old == null ? null : [old[0], old[5], -1, -1, -1]);
      final name = said.isNotEmpty ? said : '${before?[0] ?? ''}';
      if (package != null) {
        final row = hidden[key] = pkHiddenRow(package, name);
        if ((row[1] as List).isEmpty && before != null) row[1] = before[1];
      } else if (before != null || name.isNotEmpty) {
        hidden[key] = [name, ...?before?.skip(1), if (before == null) ...[const <int>[], -1, -1, -1]];
      }
    }
    final lost = [for (final k in had.keys) if (!shown.containsKey(k)) k];
    final back = [for (final k in shown.keys) if (dark.containsKey(k)) k];
    head['n'] = _count(
        fresh: shown.keys.where((k) => !had.containsKey(k)),
        lost: lost,
        hidden: hidden.keys.where((k) => !dark.containsKey(k)).length - back.length);
    _write({
      kPkShop: {for (final e in shown.entries) if (!_same(had[e.key], e.value)) e.key: e.value},
      kPkHidden: {for (final e in hidden.entries) if (!_same(dark[e.key], e.value)) e.key: e.value},
    }, gone: {kPkShop: lost, kPkHidden: back}, head: head, gen: gen);
    return shown.length;
  }

  Map<String, int> _count({Iterable<String> fresh = const [], Iterable<String> lost = const [], int hidden = 0}) {
    final old = _head['n'] is Map ? _head['n'] as Map : const {};
    int bundles(Iterable<String> keys) => keys.where((k) => k.startsWith(kBundle)).length;
    final b = bundles(fresh) - bundles(lost), all = fresh.length - lost.length;
    return {
      'bundles': math.max(0, bdInt(old['bundles']) + b),
      'subs': math.max(0, bdInt(old['subs']) + all - b),
      'hidden': math.max(0, bdInt(old['hidden']) + hidden),
    };
  }

  Future<List<Map>> _fetch(String kind, List<int> numbers) => bdFetchItems(
      [for (final i in numbers) {kind == kBundle ? 'bundleid' : 'packageid': i}], http: http, language: _lang);

  /// Ask the Store about the packages the stream named.
  Future<void> _drain(int gen) async {
    var asked = 0;
    while (_due.isNotEmpty && !_stop && gen == _gen) {
      final numbers = _due.keys.toList()..sort();
      final part = {for (final i in numbers.skip(math.max(0, numbers.length - kBdBatch))) i: _due[i]}; // the newest first
      final items = await _ask(() => _fetch(kSub, [...part.keys]));
      if (items == null || gen != _gen) break;
      _due.removeWhere((n, seen) => part.containsKey(n) && identical(part[n], seen)); // else it changed once more
      _keepShop(
          items,
          gen,
          {
            'due': _due.keys.toList()..sort(),
            'live_at': _clock(),
            'top': part.keys.fold<int>(bdInt(_head['top']), math.max),
          },
          _scope == kPkScopes.first ? part : const {});
      asked += part.length;
      _show(status.state, done: status.done, total: status.total, seconds: status.seconds, renewed: part.length);
      await _rest(Duration(milliseconds: _int('pkgs_pause_ms')));
    }
    if (asked == 0) return;
    DebugLogger.instance.info('packages', 'stream: $asked packages renewed');
    if (_stamp(_head, 'bundles_at') > 0) BdShelf.forget(); // the pack search reads this list already
  }

  // -- walking through the numbers -----------------------------------------------------------------------------
  Future<_Plan> _plan(String phase, String walk) async {
    final top = bdInt(_head['top']), size = phase == kPkHidden ? kStreamBatch : kBdBatch;
    final kind = phase == kPkBundles ? kBundle : kSub;
    final known = phase == kPkBundles || phase == kPkShop
        ? await CacheStore.inBackground(_numbers(_path ?? path(), kind))
        : const <int>[];
    final end = math.max(known.isEmpty ? 0 : known.last, phase == kPkBundles ? 0 : top);
    if (walk == kPkFull || phase != kPkBundles && end == 0) return _Plan(const [], 1, size, end);
    final recent = _int('pkgs_recent') ~/ (phase == kPkBundles ? 10 : 1);
    final first = (math.max(1, end + 1 - recent) - 1) ~/ size * size + 1;
    return _Plan([for (final i in known) if (i < first) i], first, size, end);
  }

  /// About how many questions are left in a phase.
  Future<int> _questions(String phase, String walk, int pos) async {
    final guess = _guess[phase]!;
    if (phase == kPkListed) return math.max(0, guess - pos) ~/ kBdPage;
    final p = await _plan(phase, walk);
    final far = math.max(p.end, p.end == 0 || walk == kPkFull && phase == kPkBundles ? guess : 0) + _emptyKnown * p.size;
    return p.known.where((i) => i > pos).length ~/ p.size + math.max(0, far - math.max(p.first - 1, pos)) ~/ p.size + 1;
  }

  /// `(numbers, are they part of the range)`, going on behind [pos].
  Iterable<(List<int>, bool)> _steps(_Plan p, int pos) sync* {
    final left = [for (final i in p.known) if (i > pos) i];
    for (var i = 0; i < left.length; i += p.size) {
      yield (left.sublist(i, math.min(i + p.size, left.length)), false);
    }
    for (var start = math.max(p.first, pos ~/ p.size * p.size + 1); start <= _lastNumber; start += p.size) {
      yield ([for (var i = start; i < start + p.size; i++) i], true);
    }
  }

  /// The newest package number, from the list of changes. Without it the walk feels its way to the end.
  Future<void> _findTop() async {
    try {
      final stream = await openStream();
      try {
        final newest = (await stream.changes(1)).number;
        final named = (await stream.changes(math.max(1, newest - 5000))).packages;
        _head['top'] = named.fold<int>(bdInt(_head['top']), math.max);
      } finally {
        await stream.close();
      }
    } on Exception catch (e) {
      DebugLogger.instance.warn('packages', 'newest number: $e');
    }
  }

  Future<void> _walk(String walk, int gen, {required bool restart}) async {
    final phases = kPkPhases[_scope]!, scope = _scope;
    if (!LiveFinder.envDisabled) await _findTop();
    final n = await CacheStore.inBackground(_counter(_path ?? path()));
    if (gen != _gen) return;
    final head = <String, Object?>{'walk': walk, 'top': bdInt(_head['top']), 'n': n};
    if (restart || _head['walk'] != walk || !phases.contains(_head['phase'])) {
      head.addAll({
        'phase': phases.first,
        'pos': 0,
        'began': _clock(),
        'scope': walk == kPkQuick ? _head['scope'] ?? scope : scope,
      });
    }
    // both maps exist from the start: asking for entries of a missing one reads the whole document
    _write({kPkShop: {}, kPkHidden: {}}, head: head, gen: gen);
    final at = phases.indexOf(_head['phase']! as String), ahead = <String, int>{};
    for (final (i, phase) in phases.indexed.skip(at)) {
      ahead[phase] = await _questions(phase, walk, i == at ? bdInt(_head['pos']) : 0);
    }
    DebugLogger.instance.info('packages', '$walk walk from ${_head['phase']} ${_head['pos']}');
    var asked = 0, last = _clock();
    final speed = <double>[];
    int left() => ahead.values.fold(0, (a, b) => a + b);
    void moved(String phase) {
      final now = _clock();
      speed.add(now - last);
      if (speed.length > 50) speed.removeAt(0);
      last = now;
      asked++;
      ahead[phase] = math.max(1, ahead[phase]! - 1);
      _show(PkState.running,
          done: asked, total: asked + left(), seconds: left() * speed.fold(0.0, (a, b) => a + b) / speed.length);
    }

    _show(PkState.running, done: 0, total: left());
    for (final (i, phase) in phases.indexed.skip(at)) {
      if (!await _phase(phase, walk, gen, () => moved(phase))) return; // stopped; the place is written down
      ahead.remove(phase);
      _write(const {}, gen: gen, head: {
        'pos': 0,
        'phase': i + 1 < phases.length ? phases[i + 1] : '',
        if (phase == kPkBundles) 'bundles_at': _clock(),
      });
      BdShelf.forget(); // an open pack search reads the new state
    }
    final now = _clock();
    _write(const {}, gen: gen, head: {
      'walk': '',
      't': now,
      'gap': false,
      if (walk == kPkFull) ...{'full': now, 'scope': scope},
    });
    DebugLogger.instance.info('packages', '$walk walk done: ${_head['n']}');
  }

  /// One pass through the numbers of a phase. False when it was stopped.
  Future<bool> _phase(String phase, String walk, int gen, void Function() moved) async {
    Duration wait() => Duration(milliseconds: _int('pkgs_pause_ms'));
    var pos = bdInt(_head['pos']);
    if (phase == kPkListed) {
      while (true) {
        final page = await _ask(() => bdFetchPackages(pos, http: http, language: _lang));
        if (page == null || gen != _gen) return false;
        pos += kBdPage;
        _keepShop(page.$1, gen, {'pos': pos});
        moved();
        if (pos >= page.$2 || page.$1.isEmpty) return true;
        await _rest(wait());
      }
    }
    final plan = await _plan(phase, walk);
    final stopAfter = phase == kPkBundles ? kBdEmptyStop : plan.end > 0 ? _emptyKnown : _emptyBlind;
    var empty = 0;
    ChangeSource? stream;
    Future<(List<Map<String, Object>>, int)> database(List<int> numbers) async {
      final line = stream ??= await openStream();
      try {
        return await line.packages(numbers, () => true).first;
      } on Exception {
        stream = null;
        await line.close();
        rethrow;
      }
    }

    try {
      for (final (numbers, ranged) in _steps(plan, pos)) {
        if (_due.isNotEmpty && phase != kPkHidden) await _drain(gen); // the stream goes first
        final int found;
        if (phase == kPkHidden) {
          final answer = await _ask(() => database(numbers));
          if (answer == null || gen != _gen) return false;
          found = answer.$2;
          _keepHidden(answer.$1, numbers, found, gen);
        } else {
          final items = await _ask(() => _fetch(phase == kPkBundles ? kBundle : kSub, numbers));
          if (items == null || gen != _gen) return false;
          found = _keepShop(items, gen, {'pos': numbers.last});
        }
        moved();
        empty = found > 0 || !ranged || numbers.first <= plan.end ? 0 : empty + 1;
        if (empty >= stopAfter) return true;
        await _rest(phase == kPkHidden ? wait() ~/ 4 : wait());
      }
      return true;
    } finally {
      await stream?.close();
    }
  }

  void _keepHidden(List<Map<String, Object>> found, List<int> numbers, int exist, int gen) {
    final packages = {for (final p in found) if (bdInt(p['packageid']) > 0) '$kSub:${bdInt(p['packageid'])}': p};
    final shown = _entries(kPkShop, packages.keys), dark = _entries(kPkHidden, packages.keys);
    final rows = <String, List<Object?>>{};
    for (final MapEntry(:key, value: package) in packages.entries) {
      if (shown.containsKey(key)) continue;
      final before = dark[key] as List?;
      final row = rows[key] = pkHiddenRow(package, '${before?[0] ?? ''}');
      if ((row[1] as List).isEmpty && before != null) row[1] = before[1];
    }
    final old = _head['blocks'], at = (numbers.first - 1) ~/ kStreamBatch;
    final blocks = [for (final b in old is List ? old : const []) bdInt(b)];
    while (blocks.length <= at) {
      blocks.add(0);
    }
    blocks[at] = exist;
    while (blocks.isNotEmpty && blocks.last == 0) {
      blocks.removeLast();
    }
    _write({
      kPkHidden: {for (final e in rows.entries) if (!_same(dark[e.key], e.value)) e.key: e.value},
    }, gen: gen, head: {
      'pos': numbers.last,
      'blocks': blocks,
      'n': _count(hidden: rows.keys.where((k) => !dark.containsKey(k)).length),
      if (exist > 0) 'top': packages.keys.map(_number).fold<int>(bdInt(_head['top']), math.max),
    });
  }
}
