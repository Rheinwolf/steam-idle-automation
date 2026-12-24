// Auto rules for Steam collections (v3.9.6), mirror of src/steam_idle/collection_rules.py.
//
// collections_tidy.dart writes Steam's collection file; this file decides which game goes where.
// Rules are saved in config.json as "collections_auto_rules" and shared by both programs. Facts a
// game does not have (no store page, no reviews, achievements not loaded yet) never match, not even
// a negated condition. Both programs are checked against tests/fixtures/shared/collection_rules.json.

import 'dart:async';

import 'catalog.dart';
import 'collections_tidy.dart';
import 'game_facts.dart';
import 'protondb.dart';

enum CollType { number, choice, text, flag }

const Map<String, CollType> kCollFields = {
  'kind': CollType.choice, 'genre': CollType.choice, 'tag': CollType.choice, 'cat': CollType.choice,
  'platform': CollType.choice, 'deck': CollType.choice,
  'reviews': CollType.number, 'votes': CollType.number,
  'ach_pct': CollType.number, 'ach_total': CollType.number, 'ach_left': CollType.number,
  'hours': CollType.number, 'last_days': CollType.number, 'beat': CollType.number, 'beat_pct': CollType.number,
  'year': CollType.number, 'price': CollType.number,
  'proton': CollType.choice, 'proton_total': CollType.number,
  'installed': CollType.flag, 'free_license': CollType.flag, 'f2p': CollType.flag, 'cards': CollType.flag,
  'vr': CollType.flag,
  'name': CollType.text, 'dev': CollType.text, 'pub': CollType.text, 'mine': CollType.text,
};
const Map<CollType, List<String>> kCollOps = {
  // '<|' = less than, or the game has no such number at all (no achievements, never played, no reviews …)
  CollType.number: ['>=', '<=', '=', '<|'],
  CollType.choice: ['is', 'not'],
  CollType.text: ['has', 'hasnot'],
  CollType.flag: ['yes', 'no'],
};
const Set<String> kCollStoreFields = {
  'kind', 'genre', 'tag', 'cat', 'platform', 'deck', 'reviews', 'votes', 'year', 'price', 'f2p', 'cards', 'vr',
  'dev', 'pub',
};
const Set<String> kCollAchFields = {'ach_pct', 'ach_total', 'ach_left'};
// facts that somebody else than Steam knows, one question per game
const Map<String, String> kCollExtraFields = {
  'beat': kFactBeat, 'beat_pct': kFactBeat, 'proton': kFactProton, 'proton_total': kFactProton, //
};
const Map<String, String> _extraSplits = {'beat': kFactBeat, 'proton': kFactProton};
const Map<String, String> _extraBy = {'beat_short': kFactBeat, 'beat_long': kFactBeat};
const Set<String> kCollIdFields = {'genre', 'tag', 'cat'};
const List<String> kCollKinds = ['game', 'demo', 'dlc', 'software', 'music', 'mod', 'video', 'tool', 'no_store'];
const List<String> kCollPlatforms = ['windows', 'mac', 'linux'];
const List<String> kCollDecks = ['verified', 'playable', 'unsupported', 'unknown'];
// Steam's genres are tags too; these are the ones the store calls "genre"
const Map<int, String> kCollGenres = {
  19: 'Action', 21: 'Adventure', 597: 'Casual', 492: 'Indie', 128: 'Massively Multiplayer', 699: 'Racing',
  122: 'RPG', 599: 'Simulation', 701: 'Sports', 9: 'Strategy', 113: 'Free to Play', 493: 'Early Access',
};
const List<String> kCollSplits = [
  '', 'genre', 'tag', 'reviews', 'ach', 'hours', 'kind', 'year', 'decade', 'deck', 'dev', 'beat', 'proton', //
];
const Set<String> _storeSplits = {'genre', 'tag', 'reviews', 'kind', 'year', 'decade', 'deck', 'dev'};
const List<String> kCollBy = [
  'name', 'reviews', 'votes', 'hours_most', 'hours_least', 'ach_pct', 'newest', 'oldest', 'beat_short',
  'beat_long', 'played_new', 'played_old', //
];
const Set<String> _storeBy = {'reviews', 'votes', 'newest', 'oldest'};
const int kCollMaxRules = 200;
const int kCollMaxConds = 30;

/// One rule / one condition as saved in config.json (always complete after [normalizeCollRule]).
typedef CollRule = Map<String, dynamic>;

// ready-made rules; the names come from the texts "cr_tpl_<key>"
const Map<String, CollRule> kCollTemplates = {
  'demos': {'conds': [{'f': 'kind', 'op': 'is', 'v': ['demo']}]},
  'ach100': {'conds': [{'f': 'ach_pct', 'op': '>=', 'v': 100}]},
  'ach80': {'conds': [{'f': 'ach_pct', 'op': '>=', 'v': 80}, {'f': 'ach_left', 'op': '>=', 'v': 1}]},
  'mastered': {'conds': [{'f': 'ach_pct', 'op': '>=', 'v': 85}]},
  'beaten': {'conds': [{'f': 'beat_pct', 'op': '>=', 'v': 100}]},
  'abandoned': {'conds': [
    {'f': 'last_days', 'op': '>=', 'v': 365}, {'f': 'hours', 'op': '>=', 'v': 0.1},
    {'f': 'ach_pct', 'op': '<|', 'v': 85}, {'f': 'kind', 'op': 'is', 'v': ['game']},
  ]},
  'genres': {'split': 'genre', 'min': 2, 'conds': [{'f': 'kind', 'op': 'is', 'v': ['game']}]},
  'levels': {'split': 'reviews', 'conds': [{'f': 'kind', 'op': 'is', 'v': ['game']}]},
  'gems': {'conds': [
    {'f': 'reviews', 'op': '>=', 'v': 90}, {'f': 'votes', 'op': '>=', 'v': 500},
    {'f': 'hours', 'op': '=', 'v': 0}, {'f': 'kind', 'op': 'is', 'v': ['game']},
  ]},
  'bad': {'conds': [{'f': 'reviews', 'op': '<=', 'v': 40}]},
  'coop': {'conds': [{'f': 'cat', 'op': 'is', 'v': [9, 38, 39, 48]}]},
  'deck': {'conds': [{'f': 'deck', 'op': 'is', 'v': ['verified']}]},
  'deck_short': {'conds': [
    {'f': 'deck', 'op': 'is', 'v': ['verified']}, {'f': 'beat', 'op': '<=', 'v': 10},
    {'f': 'kind', 'op': 'is', 'v': ['game']},
  ]},
  'proton': {'split': 'proton', 'conds': [{'f': 'kind', 'op': 'is', 'v': ['game']}]},
  'extras': {'split': 'kind', 'conds': [
    {'f': 'kind', 'op': 'is', 'v': ['software', 'music', 'video', 'tool', 'mod', 'dlc']},
  ]},
  'unsorted': {'conds': [{'f': 'mine', 'op': 'hasnot', 'v': ''}]},
};

// -- rules as saved ------------------------------------------------------------------------------
num? _number(Object? value) {
  if (value == null || value is bool) return null;
  final n = num.tryParse('$value'.trim().replaceAll(',', '.'));
  if (n == null || n.isNaN || n.isInfinite) return null;
  return n == n.truncate() ? n.toInt() : n;
}

int collWhole(Object? value, int low, int high, int fallback) {
  final n = _number(value);
  return n == null ? fallback : n.toInt().clamp(low, high);
}

List<int> _appids(Object? value) {
  final digits = RegExp(r'^\d+$');
  return ({
    for (final x in (value is Iterable ? value : const []))
      if (digits.hasMatch('$x') && (int.tryParse('$x') ?? 0) > 0) int.parse('$x')
  }.toList())
    ..sort();
}

String _cut(String text, int length) => text.length > length ? text.substring(0, length) : text;

/// One condition, or null when it makes no sense (unknown field, no value …).
CollRule? normalizeCollCond(Object? raw) {
  if (raw is! Map) return null;
  final name = raw['f'];
  final type = kCollFields[name];
  if (type == null) return null;
  final ops = kCollOps[type]!;
  final op = ops.contains(raw['op']) ? raw['op'] as String : ops.first;
  Object? value = raw['v'];
  switch (type) {
    case CollType.number:
      value = _number(value);
      if (value == null) return null;
    case CollType.choice:
      final items = value is Iterable ? value.toList() : [value];
      if (kCollIdFields.contains(name)) {
        value = _appids(items);
      } else {
        final allowed = {'kind': kCollKinds, 'platform': kCollPlatforms, 'deck': kCollDecks, 'proton': kProtonTiers}[name]!;
        value = [for (final v in allowed) if (items.contains(v)) v];
      }
      if ((value as List).isEmpty) return null;
    case CollType.text:
      value = _cut('${value ?? ''}'.trim(), 200);
      if ((value as String).isEmpty && name != 'mine') return null;
    case CollType.flag:
      value = null;
  }
  return {'f': name, 'op': op, 'v': value};
}

/// A complete rule with every key, or null when it has no name.
CollRule? normalizeCollRule(Object? raw) {
  if (raw is! Map) return null;
  final name = _cut('${raw['name'] ?? ''}'.trim(), 80);
  if (name.isEmpty) return null;
  final conds = raw['conds'] is List ? raw['conds'] as List : const [];
  final kept = [for (final c in conds.take(kCollMaxConds)) ?normalizeCollCond(c)];
  return {
    'name': name,
    // a rule whose conditions were all unreadable would match everything: switch it off instead
    'on': raw['on'] != false && kept.length == conds.length,
    'match': raw['match'] == 'any' ? 'any' : 'all',
    'conds': kept,
    'split': kCollSplits.contains(raw['split']) ? raw['split'] : '',
    'min': collWhole(raw['min'], 1, 9999, 1),
    'limit': collWhole(raw['limit'], 0, 99999, 0),
    'by': kCollBy.contains(raw['by']) ? raw['by'] : 'name',
    'skip': _appids(raw['skip']),
    'add': _appids(raw['add']),
  };
}

List<CollRule> normalizeAutoRules(Object? raw) =>
    [for (final x in (raw is List ? raw : const []).take(kCollMaxRules)) ?normalizeCollRule(x)];

CollRule collTemplate(String key, String name) => normalizeCollRule({...kCollTemplates[key]!, 'name': name})!;

List<CollRule> _conds(CollRule r) => (r['conds'] as List).cast<CollRule>();

/// Does any active rule look at store facts (type, genre, reviews …)?
bool collNeedsStore(Iterable<CollRule> rules) => rules.any((r) =>
    r['on'] == true &&
    (_storeSplits.contains(r['split']) ||
        ((r['limit'] as int) > 0 && _storeBy.contains(r['by'])) ||
        _conds(r).any((c) => kCollStoreFields.contains(c['f']))));

bool collNeedsAchievements(Iterable<CollRule> rules) => rules.any((r) =>
    r['on'] == true &&
    (r['split'] == 'ach' ||
        ((r['limit'] as int) > 0 && r['by'] == 'ach_pct') ||
        _conds(r).any((c) => kCollAchFields.contains(c['f']))));

/// Steam has told everything about it (an app without a store page has nothing more to tell).
bool _complete(CatalogApp? app) =>
    app != null && app.kind != null && (app.kind == kCatKindNoStore || app.dv >= kCatDetailsVersion);

// -- facts ---------------------------------------------------------------------------------------
class CollFacts {
  CollFacts({this.store = const {}, this.installed = const {}, this.mine = const {}, String Function(String)? label,
      String Function(int)? tagName, this.beat = const {}, this.proton = const {}, this.played = const {}, double? now})
      : label = label ?? ((k) => k),
        tagName = tagName ?? ((t) => '#$t'),
        now = now ?? ProtonDb.now();
  final Map<int, CatalogApp> store;
  final Set<int> installed;
  final Map<String, Set<int>> mine; // the user's own collections: name -> AppIDs
  final String Function(String key) label;
  final String Function(int id) tagName;
  Map<int, double?> beat; // playthrough hours; null = nobody knows them
  Map<int, ProtonRating> proton;
  Map<int, int> played; // last started (Unix time)
  double now;

  /// Never asked for (that is not the same as "has none").
  bool lacks(String kind, int appid) => !(kind == kFactBeat ? beat : proton).containsKey(appid);

  CatalogApp? known(int appid) => _complete(store[appid]) ? store[appid] : null;
}

/// AppIDs whose store facts are not there yet.
List<int> collMissingStore(Iterable<TidyGame> games, Map<int, CatalogApp> store) =>
    ({for (final g in games) if (!_complete(store[g.appid])) g.appid}.toList())..sort();

int collMissingAchievements(Iterable<TidyGame> games) =>
    games.where((g) => g.hasStats && g.achTotal == null).length;

/// Store facts of [appids]: from [known] where complete, the rest from Steam (no key), 200 at a time.
/// After three failures in a row it returns what it has – [collMissingStore] tells the rest.
Future<Map<int, CatalogApp>> collLoadStore(List<int> appids,
    {Map<int, CatalogApp> known = const {}, CatalogGet get = catalogHttpGet, Future<void> Function(Duration)? sleep,
    bool Function()? shouldStop, void Function(int done, int total)? onProgress}) async {
  final wait = sleep ?? Future<void>.delayed;
  final own = SteamCatalog(null); // private copy: the catalog itself belongs to its own updater
  for (final a in appids) {
    if (_complete(known[a])) own.apps[a] = known[a]!;
  }
  final todo = [for (final a in appids.toSet()) if (!own.apps.containsKey(a)) a];
  var pos = 0, failures = 0;
  while (pos < todo.length && !(shouldStop?.call() ?? false)) {
    final chunk = todo.skip(pos).take(kCatalogDetailsBatch).toList();
    final answers = <int, Map>{};
    try {
      final data = await get(catalogStoreItemsUri(chunk));
      final items = data['response'] is Map ? (data['response'] as Map)['store_items'] : null;
      for (final (i, it) in (items is List ? items : const []).indexed) {
        if (it is! Map) continue;
        var id = int.tryParse('${it['appid']}') ?? 0;
        if (id == 0) id = int.tryParse('${it['id']}') ?? 0;
        if (id == 0 && i < chunk.length) id = chunk[i];
        if (chunk.contains(id)) answers[id] = it;
      }
      // Steam names even unknown apps: nothing at all is a hiccup, not "no store page"
      if (answers.isEmpty) throw CatalogError('empty answer');
    } catch (_) {
      if (++failures >= 3) break;
      await wait(Duration(seconds: 3 * failures));
      continue;
    }
    failures = 0;
    final now = DateTime.now().millisecondsSinceEpoch / 1000;
    for (final a in chunk) {
      own.setDetails(a, answers[a] ?? const {'success': 0}, now);
    }
    pos += chunk.length;
    onProgress?.call(pos, todo.length);
    if (pos < todo.length) await wait(kCatalogDetailsDelay);
  }
  return {for (final a in appids) if (own.apps.containsKey(a)) a: own.apps[a]!};
}

// -- matching ------------------------------------------------------------------------------------
/// Unlocked share in percent; protected achievements (nobody can unlock them here) count as done.
double? collAchPercent(TidyGame g) {
  final total = g.achTotal;
  if (total == null || total <= 0) return null;
  if (g.achUnlocked + g.achProtected >= total) return 100;
  return 100 * g.achUnlocked / total;
}

/// Steam's own words for a share of positive reviews ('' = no reviews).
String collReviewLevel(CatalogApp app) {
  if (app.rvPct < 0) return '';
  if (app.rvPct >= 95 && app.rvCount >= 500) return 'overwhelming';
  if (app.rvPct >= 80) return app.rvCount >= 50 ? 'very' : 'positive';
  if (app.rvPct >= 70) return 'mostly';
  return app.rvPct >= 40 ? 'mixed' : 'negative';
}

String _deck(CatalogApp app) => const {1: 'unsupported', 2: 'playable', 3: 'verified'}[app.deck] ?? 'unknown';

int? _year(CatalogApp? app) => app == null || app.released <= 0
    ? null
    : DateTime.fromMillisecondsSinceEpoch(app.released * 1000, isUtc: true).year;

num? _numberOf(String name, TidyGame g, CatalogApp? app, CollFacts facts) {
  switch (name) {
    case 'hours':
      return g.playtimeMinutes / 60;
    case 'beat':
      return facts.beat[g.appid];
    case 'beat_pct':
      final hours = facts.beat[g.appid] ?? 0;
      return hours > 0 ? 100 * g.playtimeMinutes / 60 / hours : null;
    case 'last_days':
      final when = facts.played[g.appid];
      if (when == null) return null;
      final days = (facts.now - when) ~/ 86400;
      return days < 0 ? 0 : days;
    case 'proton_total':
      return facts.proton[g.appid]?.reports;
    case 'ach_pct':
      return collAchPercent(g);
    case 'ach_total':
      return g.achTotal;
    case 'ach_left':
      final total = g.achTotal;
      if (total == null) return null;
      final left = total - g.achUnlocked - g.achProtected;
      return left < 0 ? 0 : left;
  }
  if (app == null) return null;
  switch (name) {
    case 'reviews':
      return app.rvPct >= 0 ? app.rvPct : null;
    case 'votes':
      return app.rvCount;
    case 'year':
      return _year(app);
  }
  if (app.free) return 0; // price
  return app.price >= 0 ? app.price / 100 : null;
}

/// No number: is that certain, or is it only not known yet? (Store facts are known at this point.)
bool _hasNone(String name, TidyGame g, CollFacts facts) {
  final kind = kCollExtraFields[name];
  if (kind != null) return !facts.lacks(kind, g.appid);
  if (kCollAchFields.contains(name)) return g.achTotal == 0 || !g.hasStats;
  return kCollStoreFields.contains(name) || (name == 'last_days' && g.playtimeMinutes <= 0);
}

Set<Object> _choicesOf(String name, CatalogApp app) {
  switch (name) {
    case 'kind':
      return {app.kindName};
    case 'genre':
    case 'tag':
      return app.tags.toSet();
    case 'cat':
      return app.cats.toSet();
    case 'deck':
      return {_deck(app)};
  }
  return {
    if (app.platforms & kCatPlatformWindows != 0) 'windows',
    if (app.platforms & kCatPlatformMac != 0) 'mac',
    if (app.platforms & kCatPlatformLinux != 0) 'linux',
  };
}

bool collMatches(CollRule cond, TidyGame g, CollFacts facts) {
  final name = cond['f'] as String, op = cond['op'] as String;
  final value = cond['v'];
  final app = facts.known(g.appid);
  if (kCollStoreFields.contains(name) && app == null) return false;
  switch (kCollFields[name]!) {
    case CollType.number:
      final n = _numberOf(name, g, app, facts);
      if (n == null) return op == '<|' && _hasNone(name, g, facts);
      value as num;
      return switch (op) { '>=' => n >= value, '<|' => n < value, '<=' => n <= value, _ => n == value };
    case CollType.choice:
      if (name == 'proton') {
        final rating = facts.proton[g.appid];
        return rating != null && (value as List).contains(rating.tier) == (op == 'is');
      }
      final have = _choicesOf(name, app!);
      return (value as List).any(have.contains) == (op == 'is');
    case CollType.flag:
      final flag = switch (name) {
        'installed' => facts.installed.contains(g.appid),
        'free_license' => g.isFree,
        'f2p' => app!.free,
        'cards' => app!.cards,
        _ => app!.platforms & kCatPlatformVr != 0,
      };
      return flag == (op == 'yes');
    case CollType.text:
      final word = (value as String).toLowerCase();
      final bool found;
      if (name == 'mine') {
        // empty = in any collection of the user
        found = facts.mine.entries.any((e) => e.value.contains(g.appid) && e.key.toLowerCase().contains(word));
      } else {
        final text = name == 'name' ? g.name : name == 'dev' ? app!.dev : app!.pub;
        found = text.toLowerCase().contains(word);
      }
      return found == (op == 'has');
  }
}

/// A rule without conditions takes every game (useful together with "split").
bool collRuleMatches(CollRule rule, TidyGame g, CollFacts facts) {
  if ((rule['skip'] as List).contains(g.appid)) return false;
  final conds = _conds(rule);
  if ((rule['add'] as List).contains(g.appid) || conds.isEmpty) return true;
  return rule['match'] == 'any'
      ? conds.any((c) => collMatches(c, g, facts))
      : conds.every((c) => collMatches(c, g, facts));
}

/// Playthrough times and ProtonDB ratings that decide something but are not here: kind -> AppIDs.
///
/// ProtonDB answers one game at a time. So a game that already fails another condition is not asked
/// for. Needs the store facts first. [lacks] replaces [CollFacts.lacks].
Map<String, List<int>> collOpenFacts(Iterable<CollRule> rules, Iterable<TidyGame> games, CollFacts facts,
    [bool Function(String kind, int appid)? lacks]) {
  final open = lacks ?? facts.lacks;
  final pool = {for (final g in games) g.appid: g}.values;
  final found = {for (final k in kFactKinds) k: <int>{}};
  for (final rule in rules) {
    if (rule['on'] != true) continue;
    final conds = _conds(rule);
    final later = {_extraSplits[rule['split']], if ((rule['limit'] as int) > 0) _extraBy[rule['by']]}.nonNulls;
    if (later.isEmpty && !conds.any((c) => kCollExtraFields.containsKey(c['f']))) continue;
    for (final g in pool) {
      if ((rule['skip'] as List).contains(g.appid)) continue;
      final wants = <String>{};
      if (!(rule['add'] as List).contains(g.appid) && conds.isNotEmpty) {
        final sure = <bool>[];
        for (final c in conds) {
          final kind = kCollExtraFields[c['f']];
          kind != null && open(kind, g.appid) ? wants.add(kind) : sure.add(collMatches(c, g, facts));
        }
        if (rule['match'] == 'any') {
          if (sure.contains(true)) {
            wants.clear();
          } else if (wants.isEmpty) {
            continue;
          }
        } else if (sure.contains(false)) {
          continue;
        }
      }
      for (final kind in [...wants, ...later.where((k) => open(k, g.appid))]) {
        found[kind]!.add(g.appid);
      }
    }
  }
  return {for (final e in found.entries) e.key: e.value.toList()..sort()};
}

/// The names of the part collections a game goes into (a game can have several genres).
List<String> collSplitKeys(String split, TidyGame g, CollFacts facts) {
  if (split == 'hours') {
    final m = g.playtimeMinutes;
    return [facts.label('pt_${m <= 0 ? 'never' : m < 60 ? 'under1' : m <= 600 ? '1to10' : 'over10'}')];
  }
  if (split == 'ach') {
    final pct = collAchPercent(g);
    if (pct == null) return const [];
    return [facts.label('ach_${pct >= 100 ? '100' : pct >= 50 ? '50' : pct > 0 ? '1' : '0'}')];
  }
  if (split == 'proton') {
    final rating = facts.proton[g.appid];
    return [if (rating != null) facts.label('proton_${rating.tier}')];
  }
  if (split == 'beat') {
    final h = facts.beat[g.appid] ?? 0;
    return [if (h > 0) facts.label('beat_${h < 5 ? '5' : h < 15 ? '15' : h <= 40 ? '40' : 'more'}')];
  }
  final app = facts.known(g.appid);
  if (app == null) return const [];
  switch (split) {
    case 'genre':
      return [for (final t in app.tags) if (kCollGenres.containsKey(t)) facts.tagName(t)];
    case 'tag':
      return [if (app.tags.isNotEmpty) facts.tagName(app.tags.first)];
    case 'reviews':
      final level = collReviewLevel(app);
      return [if (level.isNotEmpty) facts.label('lvl_$level')];
    case 'kind':
      return [facts.label('kind_${kCollKinds.contains(app.kindName) ? app.kindName : 'other'}')];
    case 'deck':
      return [facts.label('deck_${_deck(app)}')];
    case 'dev':
      final first = app.dev.split(', ').first;
      return [if (first.isNotEmpty) first];
  }
  final year = _year(app);
  if (year == null) return const [];
  return [split == 'year' ? '$year' : '${year ~/ 10 * 10}–${year ~/ 10 * 10 + 9}'];
}

num? _orderValue(String by, TidyGame g, CollFacts facts) {
  switch (by) {
    case 'name':
      return 0;
    case 'hours_most':
      return -g.playtimeMinutes;
    case 'hours_least':
      return g.playtimeMinutes;
    case 'ach_pct':
      final pct = collAchPercent(g);
      return pct == null ? null : -pct;
    case 'beat_short':
    case 'beat_long':
      final h = facts.beat[g.appid] ?? 0;
      return h <= 0 ? null : by == 'beat_short' ? h : -h;
    case 'played_new':
    case 'played_old':
      final when = facts.played[g.appid];
      return when == null ? null : by == 'played_old' ? when : -when;
  }
  final app = facts.known(g.appid);
  if (app == null) return null;
  switch (by) {
    case 'reviews':
      return app.rvPct >= 0 ? -app.rvPct : null;
    case 'votes':
      return -app.rvCount;
  }
  return app.released <= 0 ? null : by == 'oldest' ? app.released : -app.released;
}

/// The collections the active rules produce, sorted by name. Equal names are joined.
List<SteamCollection> collBuildAuto(Iterable<TidyGame> games, Iterable<CollRule> rules, CollFacts facts,
    {String prefix = ''}) {
  final pool = {for (final g in games) g.appid: g}.values.toList();
  final groups = <String, Set<int>>{};
  for (final rule in rules) {
    if (rule['on'] != true) continue;
    final split = rule['split'] as String, by = rule['by'] as String;
    final limit = rule['limit'] as int;
    final parts = <String, List<TidyGame>>{};
    for (final g in pool) {
      if (!collRuleMatches(rule, g, facts)) continue;
      final names = split.isEmpty
          ? ['${rule['name']}']
          : [for (final part in collSplitKeys(split, g, facts).toSet()) '${rule['name']} – $part'];
      for (final n in names) {
        (parts[n] ??= []).add(g);
      }
    }
    parts.forEach((name, all) {
      var members = all;
      if (limit > 0) {
        members = [...all]..sort((a, b) {
            final x = _orderValue(by, a, facts), y = _orderValue(by, b, facts); // unknown values go last
            if ((x == null) != (y == null)) return x == null ? 1 : -1;
            var c = (x ?? 0).compareTo(y ?? 0);
            if (c == 0) c = a.name.toLowerCase().compareTo(b.name.toLowerCase());
            return c != 0 ? c : a.appid.compareTo(b.appid);
          });
        members = members.take(limit).toList();
      }
      if (members.length >= (rule['min'] as int)) {
        (groups[prefix + name] ??= {}).addAll(members.map((g) => g.appid));
      }
    });
  }
  return [
    for (final n in groups.keys.toList()..sort())
      SteamCollection(CollectionsTidy.ownId(n), n, groups[n]!.toList()..sort(), own: true)
  ];
}

/// Built-in and auto collections together; the same name means the same collection.
List<SteamCollection> collMerge(List<SteamCollection> a, List<SteamCollection> b) {
  final out = <String, SteamCollection>{};
  for (final c in [...a, ...b]) {
    final old = out[c.cid];
    out[c.cid] = old == null
        ? c
        : SteamCollection(c.cid, c.name, ({...old.added, ...c.added}.toList())..sort(), own: true);
  }
  return out.values.toList()..sort((x, y) => x.name.compareTo(y.name));
}
