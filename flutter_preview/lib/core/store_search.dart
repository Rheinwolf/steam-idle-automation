import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'cache_store.dart';
import 'catalog.dart';
import 'game_facts.dart';
import 'protondb.dart';

/// v3.9.2: Store search over the cached Steam catalog – same words, filters, presets and
/// sorting as `store_search.py` in the Python app.
///
/// Everything runs offline on `steam_catalog.json` (in `steam_cache.db`). Only the tag names
/// come from Steam (`IStoreService/GetTagList`, no key), once a week, into `steam_tags.json`.
const String kSsTagsFile = 'steam_tags.json';
const int kSsTagsTtlSec = 7 * 24 * 3600;
const List<String> kSsTri = ['any', 'only', 'hide'];
const List<String> kSsDeck = ['any', 'playable', 'verified'];
/// ProtonDB: this rating or better.
const List<String> kSsProton = ['any', 'native', 'platinum', 'gold', 'silver', 'bronze'];
const List<String> kSsSorts = [
  'relevance', 'appid', 'name', 'kind', 'ach', 'price', 'orig', 'discount', 'ppa', 'reviews',
  'votes', 'released', 'deck', 'beat', 'proton', 'dev', 'pub',
];
const List<String> kSsColumns = [
  'appid', 'name', 'kind', 'ach', 'price', 'orig', 'discount', 'ppa', 'reviews', 'votes',
  'released', 'platforms', 'deck', 'beat', 'proton', 'cards', 'tags', 'dev', 'pub', 'owned',
];
const List<String> kSsDefaultColumns = [
  'appid', 'name', 'kind', 'ach', 'price', 'discount', 'ppa', 'reviews', 'released', 'deck', 'beat', 'proton',
  'tags', 'owned',
];
/// Until v4.3.2; who never chose columns gets the new ones once.
const List<String> kSsOldDefaultColumns = [
  'appid', 'name', 'kind', 'ach', 'price', 'discount', 'ppa', 'reviews', 'released', 'tags', 'owned',
];
/// The kinds of the form (the table also shows 'no_store' and 'unknown').
const List<String> kSsKindChoices = ['game', 'dlc', 'demo', 'software', 'music', 'mod', 'video', 'tool'];
const List<String> kSsDoubleActions = ['store', 'steamdb', 'achievements', 'copy'];
List<String> get kSsKindKeys => [...kCatKinds.values, 'no_store', 'unknown'];

const Map<String, String> _aliases = {
  'ach': 'ach', 'achievements': 'ach', 'achievement': 'ach', 'erfolge': 'ach', 'erfolg': 'ach',
  'trophäen': 'ach', 'trophaeen': 'ach', 'trophies': 'ach', 'trophy': 'ach', 'a': 'ach',
  'price': 'price', 'preis': 'price', 'p': 'price', '€': 'price',
  'orig': 'orig', 'original': 'orig', 'listenpreis': 'orig', 'normalpreis': 'orig',
  'discount': 'discount', 'rabatt': 'discount', 'sale': 'discount', 'd': 'discount',
  'reviews': 'reviews', 'review': 'reviews', 'rating': 'reviews', 'bewertung': 'reviews',
  'bewertungen': 'reviews', 'positiv': 'reviews', 'r': 'reviews',
  'votes': 'votes', 'stimmen': 'votes', 'anzahl': 'votes', 'reviewcount': 'votes',
  'year': 'year', 'jahr': 'year', 'released': 'date', 'release': 'date', 'erschienen': 'date', 'datum': 'date',
  'ppa': 'ppa', 'proerfolg': 'ppa', 'pro_erfolg': 'ppa', 'cent_pro_erfolg': 'ppa',
  'appid': 'appid', 'id': 'appid',
  'type': 'type', 'typ': 'type', 'art': 'type', 'kind': 'type',
  'tag': 'tag', 'tags': 'tag', 'genre': 'tag',
  'cat': 'cat', 'category': 'cat', 'kategorie': 'cat', 'feature': 'cat',
  'dev': 'dev', 'developer': 'dev', 'entwickler': 'dev',
  'pub': 'pub', 'publisher': 'pub', 'verlag': 'pub', 'herausgeber': 'pub',
  'os': 'os', 'platform': 'os', 'plattform': 'os', 'system': 'os',
  'deck': 'deck', 'steamdeck': 'deck',
  'beat': 'beat', 'playthrough': 'beat', 'length': 'beat', 'durchspielzeit': 'beat', 'durchspielen': 'beat',
  'spiellänge': 'beat', 'spiellaenge': 'beat', 'hltb': 'beat',
  'proton': 'proton', 'protondb': 'proton',
  'cards': 'cards', 'karten': 'cards', 'sammelkarten': 'cards',
  'owned': 'owned', 'besitz': 'owned', 'bibliothek': 'owned', 'library': 'owned', 'mine': 'owned',
  'free': 'free', 'gratis': 'free', 'kostenlos': 'free',
  'f2p': 'f2p', 'freetoplay': 'f2p',
  'soon': 'soon', 'demnächst': 'soon', 'demnaechst': 'soon', 'comingsoon': 'soon', 'unreleased': 'soon',
  'vr': 'vr',
  'name': 'name', 'titel': 'name', 'title': 'name',
};
const Map<String, String> _kindWords = {
  'game': 'game', 'games': 'game', 'spiel': 'game', 'spiele': 'game',
  'demo': 'demo', 'demos': 'demo', 'mod': 'mod', 'mods': 'mod',
  'dlc': 'dlc', 'dlcs': 'dlc', 'zusatzinhalt': 'dlc',
  'software': 'software', 'app': 'software', 'programm': 'software', 'tool': 'tool', 'tools': 'tool',
  'video': 'video', 'videos': 'video', 'movie': 'movie', 'film': 'movie',
  'series': 'series', 'serie': 'series', 'episode': 'episode',
  'hardware': 'hardware', 'music': 'music', 'soundtrack': 'music', 'soundtracks': 'music', 'musik': 'music',
  'beta': 'beta', 'guide': 'guide', 'advertising': 'advertising',
};
const Map<String, String> _protonWords = {
  'native': 'native', 'nativ': 'native', 'platinum': 'platinum', 'platin': 'platinum', 'gold': 'gold',
  'silver': 'silver', 'silber': 'silver', 'bronze': 'bronze', 'borked': 'borked', 'kaputt': 'borked',
  'pending': 'pending', 'none': 'none', 'keine': 'none', 'unknown': 'unknown', 'unbekannt': 'unknown',
};
const Set<String> _yes = {'yes', 'ja', 'y', 'j', '1', 'true', 'on', 'an', 'only', 'nur'};
const Set<String> _no = {'no', 'nein', 'n', '0', 'false', 'off', 'aus', 'hide', 'nicht'};
final RegExp _token =
    RegExp(r'''(-?)([^\s:<>=!"]+)?\s*(>=|<=|!=|>|<|=|:)\s*("[^"]*"|\S*)|"([^"]*)"|(\S+)''');

/// Store categories everyone knows by a short word (cat:coop …).
const Map<String, int> kSsCategoryWords = {
  'single': 2, 'singleplayer': 2, 'einzelspieler': 2, 'multi': 1, 'multiplayer': 1, 'mehrspieler': 1,
  'mmo': 20, 'pvp': 49, 'onlinepvp': 36, 'coop': 9, 'koop': 9, 'onlinecoop': 38, 'onlinekoop': 38,
  'lancoop': 48, 'splitscreen': 24, 'couch': 39, 'crossplatform': 27, 'achievements': 22, 'erfolge': 22,
  'cards': 29, 'karten': 29, 'workshop': 30, 'cloud': 23, 'controller': 28, 'fullcontroller': 28,
  'partialcontroller': 18, 'vronly': 54, 'vrsupport': 31, 'inapp': 35, 'mikrotransaktionen': 35,
  'leaderboards': 25, 'stats': 15, 'remoteplay': 44, 'familysharing': 62, 'familienbibliothek': 62,
  'vac': 8, 'leveleditor': 17, 'hdr': 61, 'timeline': 63, 'captions': 13, 'commentary': 14,
};
const Map<int, String> kSsFallbackCategoryNames = {
  1: 'Multi-player', 2: 'Single-player', 8: 'Valve Anti-Cheat enabled', 9: 'Co-op', 13: 'Captions available',
  14: 'Commentary available', 15: 'Stats', 17: 'Includes level editor', 18: 'Partial Controller Support',
  20: 'MMO', 22: 'Steam Achievements', 23: 'Steam Cloud', 24: 'Shared/Split Screen', 25: 'Steam Leaderboards',
  27: 'Cross-Platform Multiplayer', 28: 'Full controller support', 29: 'Steam Trading Cards',
  30: 'Steam Workshop', 31: 'VR Support', 35: 'In-App Purchases', 36: 'Online PvP', 37: 'Shared/Split Screen PvP',
  38: 'Online Co-op', 39: 'Shared/Split Screen Co-op', 41: 'Remote Play on Phone', 42: 'Remote Play on Tablet',
  43: 'Remote Play on TV', 44: 'Remote Play Together', 47: 'LAN PvP', 48: 'LAN Co-op', 49: 'PvP',
  53: 'VR Supported', 54: 'VR Only', 61: 'HDR available', 62: 'Family Sharing', 63: 'Steam Timeline',
};

int _nowSec() => DateTime.now().millisecondsSinceEpoch ~/ 1000;

/// Loads a URL and returns the decoded JSON (map or list).
typedef SsGet = Future<Object?> Function(Uri uri);

Future<Object?> ssHttpGet(Uri uri) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
  try {
    final req = await client.getUrl(uri);
    req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) SteamIdleAutomation');
    final resp = await req.close().timeout(const Duration(seconds: 30));
    final body = await resp.transform(utf8.decoder).join();
    if (resp.statusCode != 200) throw HttpException('HTTP ${resp.statusCode}');
    return jsonDecode(body);
  } finally {
    client.close(force: true);
  }
}

/// Tag and category names from Steam, cached in `steam_tags.json` (one language at a time).
class SsTagNames {
  SsTagNames(this.path) {
    final p = path;
    if (p == null) return;
    try {
      final raw = CacheStore.load(p);
      if (raw == null) return;
      language = '${raw['language'] ?? ''}';
      fetchedAt = raw['fetched_at'] is num ? (raw['fetched_at'] as num).toDouble() : 0;
      final t = raw['tags'];
      if (t is Map) {
        t.forEach((k, v) {
          final id = int.tryParse('$k');
          if (id != null) tags[id] = '$v';
        });
      }
      final c = raw['cats'];
      if (c is Map) {
        c.forEach((k, v) {
          final id = int.tryParse('$k');
          if (id != null) cats[id] = '$v';
        });
      }
    } catch (_) {
      tags.clear();
    }
  }

  String? path;
  String language = '';
  double fetchedAt = 0;
  final Map<int, String> tags = {};
  final Map<int, String> cats = Map.of(kSsFallbackCategoryNames);

  bool isDue(String lang, {int? now}) {
    final stamp = now ?? _nowSec();
    return tags.isEmpty || language != lang || stamp - fetchedAt > kSsTagsTtlSec;
  }

  /// Ask Steam for all tag names (in [lang]) and the category names. Throws on failure.
  Future<void> refresh(String lang, {SsGet get = ssHttpGet, int? now}) async {
    final data = await get(Uri.https('api.steampowered.com', '/IStoreService/GetTagList/v1/', {'language': lang}));
    final fresh = <int, String>{};
    final list = data is Map && data['response'] is Map ? (data['response'] as Map)['tags'] : null;
    if (list is List) {
      for (final t in list) {
        if (t is Map && t['tagid'] is num && '${t['name'] ?? ''}'.isNotEmpty) {
          fresh[(t['tagid'] as num).toInt()] = '${t['name']}';
        }
      }
    }
    if (fresh.isEmpty) throw const FormatException('empty tag list');
    try {
      final c = await get(Uri.https('store.steampowered.com', '/actions/ajaxgetstorecategories'));
      if (c is List) {
        for (final x in c) {
          final id = x is Map ? int.tryParse('${x['categoryid']}') : null;
          if (id != null && '${x['name'] ?? ''}'.isNotEmpty) cats[id] = '${x['name']}';
        }
      }
    } catch (_) {
      // the built-in names are fine
    }
    tags
      ..clear()
      ..addAll(fresh);
    language = lang;
    fetchedAt = (now ?? _nowSec()).toDouble();
    save();
  }

  void save() {
    final p = path;
    if (p == null) return;
    final tk = tags.keys.toList()..sort();
    final ck = cats.keys.toList()..sort();
    CacheStore.save(p, {
      'language': language,
      'fetched_at': fetchedAt.round(),
      'tags': {for (final k in tk) '$k': tags[k]},
      'cats': {for (final k in ck) '$k': cats[k]},
    });
  }

  String tagName(int id) => tags[id] ?? '#$id';
  String catName(int id) => cats[id] ?? '#$id';
  Set<int> findTags(String word) => _find(word, tags);

  Set<int> findCats(String word) {
    final key = word.toLowerCase().replaceAll(RegExp(r'[\s\-_/]'), '');
    final hit = kSsCategoryWords[key];
    if (hit != null) return {hit};
    return _find(word, cats);
  }
}

Set<int> _find(String word, Map<int, String> names) {
  final w = word.trim().toLowerCase();
  if (w.isEmpty) return {};
  final plain = w.replaceFirst(RegExp(r'^#+'), '');
  if (plain.isNotEmpty && int.tryParse(plain) != null && !plain.startsWith('-')) return {int.parse(plain)};
  final exact = {for (final e in names.entries) if (e.value.toLowerCase() == w) e.key};
  if (exact.isNotEmpty) return exact;
  return {for (final e in names.entries) if (e.value.toLowerCase().contains(w)) e.key};
}

/// The search form. Every field is optional; null / empty / 'any' = no filter.
class SsQuery {
  SsQuery({
    this.text = '',
    List<String>? kinds,
    this.achMin,
    this.achMax,
    this.priceMin,
    this.priceMax,
    this.discountMin,
    this.ppaMax,
    this.reviewsMin,
    this.votesMin,
    this.yearFrom,
    this.yearTo,
    this.free = 'any',
    this.f2p = 'any',
    this.soon = 'any',
    this.owned = 'any',
    this.cards = 'any',
    this.vr = 'any',
    List<String>? platforms,
    this.deck = 'any',
    this.beatMin,
    this.beatMax,
    this.proton = 'any',
    List<int>? tagsAll,
    List<int>? tagsNone,
    List<int>? catsAll,
    this.dev = '',
    this.pub = '',
    this.needsDetails = false,
    this.sort = 'relevance',
    this.desc = true,
    this.limit = 0,
  })  : kinds = kinds ?? [],
        platforms = platforms ?? [],
        tagsAll = tagsAll ?? [],
        tagsNone = tagsNone ?? [],
        catsAll = catsAll ?? [];

  String text;
  List<String> kinds;
  int? achMin, achMax;
  double? priceMin, priceMax; // euros
  int? discountMin;
  double? ppaMax; // euros per achievement
  int? reviewsMin, votesMin, yearFrom, yearTo;
  String free, f2p, soon, owned, cards, vr;
  List<String> platforms;
  String deck;
  double? beatMin, beatMax; // playthrough time in hours
  String proton; // ProtonDB: this rating or better
  List<int> tagsAll, tagsNone, catsAll;
  String dev, pub;
  bool needsDetails;
  String sort;
  bool desc;
  int limit;

  /// Same keys as the Python app's `Query.to_dict()` (stored in config.json).
  Map<String, Object?> toJson() => {
    'text': text, 'kinds': kinds, 'ach_min': achMin, 'ach_max': achMax, 'price_min': priceMin,
    'price_max': priceMax, 'discount_min': discountMin, 'ppa_max': ppaMax, 'reviews_min': reviewsMin,
    'votes_min': votesMin, 'year_from': yearFrom, 'year_to': yearTo, 'free': free, 'f2p': f2p,
    'soon': soon, 'owned': owned, 'cards': cards, 'vr': vr, 'platforms': platforms, 'deck': deck,
    'beat_min': beatMin, 'beat_max': beatMax, 'proton': proton,
    'tags_all': tagsAll, 'tags_none': tagsNone, 'cats_all': catsAll, 'dev': dev, 'pub': pub,
    'needs_details': needsDetails, 'sort': sort, 'desc': desc, 'limit': limit,
  };

  static SsQuery fromJson(Object? raw) {
    final q = SsQuery();
    if (raw is! Map) return q;
    int? i(Object? v) => v == null || v == '' ? null : (v is num ? v.toInt() : int.tryParse('$v'));
    double? d(Object? v) => v == null || v == '' ? null : (v is num ? v.toDouble() : double.tryParse('$v'));
    String tri(Object? v) => kSsTri.contains(v) ? v as String : 'any';
    List<int> ids(Object? v) => [
      if (v is List)
        for (final x in v)
          if (int.tryParse('$x') != null) int.parse('$x'),
    ];
    q.text = '${raw['text'] ?? ''}';
    final kk = kSsKindKeys;
    q.kinds = [if (raw['kinds'] is List) for (final k in raw['kinds'] as List) if (kk.contains(k)) '$k'];
    q.achMin = i(raw['ach_min']);
    q.achMax = i(raw['ach_max']);
    q.priceMin = d(raw['price_min']);
    q.priceMax = d(raw['price_max']);
    q.discountMin = i(raw['discount_min']);
    q.ppaMax = d(raw['ppa_max']);
    q.reviewsMin = i(raw['reviews_min']);
    q.votesMin = i(raw['votes_min']);
    q.yearFrom = i(raw['year_from']);
    q.yearTo = i(raw['year_to']);
    q.free = tri(raw['free']);
    q.f2p = tri(raw['f2p']);
    q.soon = tri(raw['soon']);
    q.owned = tri(raw['owned']);
    q.cards = tri(raw['cards']);
    q.vr = tri(raw['vr']);
    q.platforms = [
      if (raw['platforms'] is List)
        for (final p in raw['platforms'] as List)
          if (const ['windows', 'mac', 'linux'].contains(p)) '$p',
    ];
    q.deck = kSsDeck.contains(raw['deck']) ? raw['deck'] as String : 'any';
    q.beatMin = d(raw['beat_min']);
    q.beatMax = d(raw['beat_max']);
    q.proton = kSsProton.contains(raw['proton']) ? raw['proton'] as String : 'any';
    q.tagsAll = ids(raw['tags_all']);
    q.tagsNone = ids(raw['tags_none']);
    q.catsAll = ids(raw['cats_all']);
    q.dev = '${raw['dev'] ?? ''}';
    q.pub = '${raw['pub'] ?? ''}';
    q.needsDetails = raw['needs_details'] == true;
    q.sort = kSsSorts.contains(raw['sort']) ? raw['sort'] as String : 'relevance';
    q.desc = raw.containsKey('desc') ? raw['desc'] == true : true;
    final lim = i(raw['limit']) ?? 0;
    q.limit = lim < 0 ? 0 : lim;
    return q;
  }
}

/// Ready-made searches: key -> (search line, sort, descending). Texts: `ss_preset_KEY`.
const Map<String, (String, String, bool)> kSsPresets = {
  'most_ach': ('ach>=5000', 'ach', true),
  'cheap_games': ('type:game f2p:no soon:no owned:no price>0 price<=1', 'price', false),
  'cheap_ach': ('ach>=10 price>0 owned:no soon:no', 'ppa', false),
  'free_ach': ('free:yes ach>=1 soon:no owned:no', 'ach', true),
  'giveaways': ('discount>=100 price=0 owned:no', 'name', false),
  'big_sales': ('type:game discount>=80 reviews>=80 votes>=500', 'discount', true),
  'top_rated_cheap': ('type:game reviews>=95 votes>=1000 price<=5 owned:no', 'reviews', true),
  'cards_cheap': ('cards:yes price<=2 owned:no soon:no', 'price', false),
  'deck_verified': ('type:game deck:verified reviews>=85 owned:no', 'votes', true),
  'deck_short': ('type:game deck:verified beat<=10 reviews>=80', 'reviews', true),
  'proton_platinum': ('type:game proton:platinum reviews>=85 owned:no', 'votes', true),
  'coming_soon': ('soon:yes type:game', 'votes', true),
  'owned_most_ach': ('owned:yes ach>=1', 'ach', true),
};

/// A ready-made search; the limit of [base] is kept, [cheapMax] sets the price of 'cheap_games'.
SsQuery ssPresetQuery(String key, {SsQuery? base, double? cheapMax}) {
  final (line, sort, desc) = kSsPresets[key]!;
  var text = line;
  if (key == 'cheap_games' && cheapMax != null) text = text.replaceAll('price<=1', 'price<=${_g(cheapMax)}');
  return SsQuery(text: text, sort: sort, desc: desc, limit: base?.limit ?? 0);
}

String _g(double v) => v == v.roundToDouble() ? '${v.toInt()}' : '$v';

class SsHit {
  SsHit(this.appid, this.app, this.owned, {this.beat, this.proton});
  final int appid;
  final CatalogApp app;
  final bool owned;
  final double? beat; // playthrough time in hours, null = unknown
  final ProtonRating? proton; // null = never asked for

  /// Cents per achievement (null = no price or no achievements).
  double? get ppa {
    final a = app.achievements ?? 0;
    if (app.price < 0 || a <= 0) return null;
    return app.price / a;
  }
}

class SsResult {
  SsResult(this.hits, this.total, this.searched, this.seconds, this.warnings, this.missingDetails,
      [this.openFacts = const {}]);
  final List<SsHit> hits;
  final int total; // matches before the limit
  final int searched; // apps in the catalog
  final double seconds;
  final List<String> warnings; // words of the search line that were not understood
  final int missingDetails; // apps whose search fields are not there yet
  final Map<String, List<int>> openFacts; // fact kind -> AppIDs that match otherwise, but were never asked for

  /// Apps that fit as far as anybody here knows.
  int get openCount => {for (final ids in openFacts.values) ...ids}.length;
}

typedef SsPred = bool Function(int appid, CatalogApp app, bool owned);

/// Conditions that need more than the catalog -> [kFactBeat] or [kFactProton].
final Expando<String> _factOf = Expando('fact');

SsPred _needs(String kind, SsPred pred) {
  _factOf[pred] = kind;
  return pred;
}

SsPred _protonAtLeast(String tier, GameFacts facts) {
  final low = kProtonRank[tier]!;
  return _needs(kFactProton, (i, a, o) => (facts.proton[i]?.rank ?? 0) >= low);
}

double? ssNum(String text) {
  var t = text.trim().replaceAll('€', '').replaceAll('%', '').replaceAll('ct', '').trim();
  if (','.allMatches(t).length == 1 && !t.contains('.')) t = t.replaceAll(',', '.');
  t = t.replaceAll('_', '').replaceAll("'", '');
  if (RegExp(r'^\d{1,3}(\.\d{3})+$').hasMatch(t)) t = t.replaceAll('.', ''); // 5.000 = five thousand
  if (!RegExp(r'^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$').hasMatch(t)) return null;
  return double.tryParse(t);
}

bool _compare(String op, double value, double lo, [double? hi]) {
  if (hi != null) return lo <= value && value <= hi;
  return switch (op) {
    '=' || ':' => value == lo,
    '!=' => value != lo,
    '>=' => value >= lo,
    '<=' => value <= lo,
    '>' => value > lo,
    _ => value < lo,
  };
}

int _year(int ts) => ts > 0 ? DateTime.fromMillisecondsSinceEpoch(ts * 1000, isUtc: true).year : 0;

double? _dateValue(String text) {
  DateTime? d;
  var m = RegExp(r'^(\d{4})-(\d{1,2})-(\d{1,2})$').firstMatch(text);
  if (m != null) d = DateTime.utc(int.parse(m[1]!), int.parse(m[2]!), int.parse(m[3]!));
  m ??= RegExp(r'^(\d{1,2})\.(\d{1,2})\.(\d{4})$').firstMatch(text);
  if (d == null && m != null && text.contains('.')) {
    d = DateTime.utc(int.parse(m[3]!), int.parse(m[2]!), int.parse(m[1]!));
  }
  if (d == null) {
    m = RegExp(r'^(\d{4})-(\d{1,2})$').firstMatch(text);
    if (m != null) d = DateTime.utc(int.parse(m[1]!), int.parse(m[2]!));
  }
  if (d == null) {
    m = RegExp(r'^(\d{4})$').firstMatch(text);
    if (m != null) d = DateTime.utc(int.parse(m[1]!));
  }
  if (d == null || d.month > 12) return null;
  return d.millisecondsSinceEpoch / 1000;
}

double? _numeric(String field, CatalogApp a, int appid, [GameFacts facts = const GameFacts()]) {
  switch (field) {
    case 'beat':
      return facts.beat[appid];
    case 'ach':
      return a.achievements?.toDouble();
    case 'price':
      return a.price < 0 ? null : a.price / 100;
    case 'orig':
      return a.orig < 0 && a.price < 0 ? null : (a.orig >= 0 ? a.orig : a.price) / 100;
    case 'discount':
      return a.discount.toDouble();
    case 'reviews':
      return a.rvPct < 0 ? null : a.rvPct.toDouble();
    case 'votes':
      return a.rvCount.toDouble();
    case 'year':
      return a.released > 0 ? _year(a.released).toDouble() : null;
    case 'date':
      return a.released > 0 ? a.released.toDouble() : null;
    case 'ppa':
      final n = a.achievements ?? 0;
      return a.price < 0 || n <= 0 ? null : a.price / 100 / n;
    case 'appid':
      return appid.toDouble();
  }
  return null;
}

SsPred? _boolPred(String key, bool yes) {
  final bool Function(CatalogApp, bool)? fn = switch (key) {
    'cards' => (a, o) => a.cards,
    'owned' => (a, o) => o,
    'free' => (a, o) => a.freeNow,
    'f2p' => (a, o) => a.free,
    'soon' => (a, o) => a.comingSoon == true,
    'vr' => (a, o) => a.platforms & kCatPlatformVr != 0,
    _ => null,
  };
  if (fn == null) return null;
  return (i, a, o) => fn(a, o) == yes;
}

/// The search line -> (conditions, name words, words not understood). See the Python app.
(List<SsPred>, List<String>, List<String>) ssParseText(String text,
    [SsTagNames? tags, GameFacts facts = const GameFacts()]) {
  final names = tags ?? SsTagNames(null);
  final preds = <SsPred>[];
  final words = <String>[];
  final bad = <String>[];
  for (final m in _token.allMatches(text)) {
    final neg = m[1] ?? '';
    final key = m[2];
    final op = m[3];
    final val = m[4];
    final quoted = m[5];
    final plain = m[6];
    if (quoted != null) {
      words.add(quoted.toLowerCase());
      continue;
    }
    if (plain != null) {
      if (plain.startsWith('-') && plain.length > 1) {
        final low = plain.substring(1).toLowerCase();
        preds.add((i, a, o) => !a.name.toLowerCase().contains(low));
      } else {
        words.add(plain.toLowerCase());
      }
      continue;
    }
    final fld = _aliases[(key ?? '').toLowerCase()];
    var value = (val ?? '').trim();
    if (value.length >= 2 && value.startsWith('"') && value.endsWith('"')) {
      value = value.substring(1, value.length - 1);
    }
    if (fld == null || (value.isEmpty && op != ':')) {
      bad.add(m[0]!);
      continue;
    }
    final pred = _wordPred(fld, op!, value, names, facts);
    if (pred == null) {
      bad.add(m[0]!);
      continue;
    }
    if (neg.isEmpty) {
      preds.add(pred);
    } else {
      bool turned(int i, CatalogApp a, bool o) => !pred(i, a, o);
      final kind = _factOf[pred];
      preds.add(kind == null ? turned : _needs(kind, turned));
    }
  }
  return (preds, words, bad);
}

SsPred? _wordPred(String fld0, String op, String value0, SsTagNames tags, GameFacts facts) {
  var fld = fld0;
  var value = value0;
  var low = value.toLowerCase();
  const numeric = {'ach', 'price', 'orig', 'discount', 'reviews', 'votes', 'year', 'ppa', 'appid', 'date', 'beat'};
  if (numeric.contains(fld)) {
    if ((fld == 'price' || fld == 'orig') && const {'free', 'gratis', '0'}.contains(low)) {
      low = '0';
      value = '0';
    }
    final dots = value.indexOf('..');
    final loText = dots < 0 ? value : value.substring(0, dots);
    final hiText = dots < 0 ? '' : value.substring(dots + 2);
    double? conv(String s) => fld == 'date' ? _dateValue(s) : ssNum(s);
    double? lo = loText.isNotEmpty ? conv(loText) : (hiText.isNotEmpty ? 0.0 : null);
    double? hi = hiText.isNotEmpty ? conv(hiText) : null;
    if (lo == null || (hiText.isNotEmpty && hi == null)) return null;
    if (hiText.isNotEmpty && fld == 'date' && RegExp(r'^\d{4}$').hasMatch(hiText)) {
      hi = _dateValue('$hiText-12-31') ?? hi;
    }
    final cmpOp = op == ':' && hiText.isEmpty ? '=' : op;
    if (fld == 'date' && cmpOp == '=' && RegExp(r'^\d{4}$').hasMatch(loText)) {
      fld = 'year';
      lo = double.parse(loText);
    }
    final f = fld, x = lo, y = hi;
    bool pred(int i, CatalogApp a, bool o) {
      final v = _numeric(f, a, i, facts);
      return v != null && _compare(cmpOp, v, x, y);
    }

    return f == 'beat' ? _needs(kFactBeat, pred) : pred;
  }
  switch (fld) {
    case 'name':
      return (i, a, o) => a.name.toLowerCase().contains(low);
    case 'proton':
      final tier = _protonWords[low];
      if (tier == null) return null;
      if (tier == 'unknown') return (i, a, o) => !facts.proton.containsKey(i);
      if ((kProtonRank[tier] ?? 0) > kProtonRank['borked']!) return _protonAtLeast(tier, facts);
      return _needs(kFactProton, (i, a, o) => facts.proton[i]?.tier == tier);
    case 'type':
      final kinds = {
        for (final k in low.split(','))
          if (k.trim().isNotEmpty) _kindWords[k.trim()] ?? k.trim(),
      };
      if (kinds.isEmpty || !kinds.every(kSsKindKeys.contains)) return null;
      return (i, a, o) => kinds.contains(a.kindName);
    case 'tag':
      final ids = <int>{for (final part in value.split(',')) ...tags.findTags(part)};
      if (ids.isEmpty) return null;
      return (i, a, o) => a.tags.any(ids.contains);
    case 'cat':
      final ids = <int>{for (final part in value.split(',')) ...tags.findCats(part)};
      if (ids.isEmpty) return null;
      return (i, a, o) => a.cats.any(ids.contains);
    case 'dev':
      return (i, a, o) => a.dev.toLowerCase().contains(low);
    case 'pub':
      return (i, a, o) => a.pub.toLowerCase().contains(low);
    case 'os':
      final bit = const {
        'windows': kCatPlatformWindows, 'win': kCatPlatformWindows, 'mac': kCatPlatformMac,
        'macos': kCatPlatformMac, 'osx': kCatPlatformMac, 'linux': kCatPlatformLinux,
        'steamos': kCatPlatformLinux,
      }[low];
      if (bit == null) return null;
      return (i, a, o) => a.platforms & bit != 0;
    case 'deck':
      final level = const {
        'verified': 3, 'verifiziert': 3, 'playable': 2, 'spielbar': 2, 'unsupported': 1, 'nicht': 1,
        'unknown': 0, 'unbekannt': 0,
      }[low];
      if (level == null) return null;
      if (level >= 2) return (i, a, o) => a.deck >= level;
      return (i, a, o) => a.deck == level;
  }
  if (_yes.contains(low) || (op == ':' && low.isEmpty)) return _boolPred(fld, true);
  if (_no.contains(low)) return _boolPred(fld, false);
  return null;
}

/// The filters of the search form as conditions (the search line comes on top).
List<SsPred> _formPreds(SsQuery q, GameFacts facts) {
  final preds = <SsPred>[];
  if (q.kinds.isNotEmpty) {
    final kinds = q.kinds.toSet();
    preds.add((i, a, o) => kinds.contains(a.kindName));
  }
  void rng(String f, double? lo, double? hi) {
    if (lo != null) {
      preds.add((i, a, o) {
        final v = _numeric(f, a, i);
        return v != null && v >= lo;
      });
    }
    if (hi != null) {
      preds.add((i, a, o) {
        final v = _numeric(f, a, i);
        return v != null && v <= hi;
      });
    }
  }

  rng('ach', q.achMin?.toDouble(), q.achMax?.toDouble());
  rng('price', q.priceMin, q.priceMax);
  rng('discount', q.discountMin?.toDouble(), null);
  rng('ppa', null, q.ppaMax);
  rng('reviews', q.reviewsMin?.toDouble(), null);
  rng('votes', q.votesMin?.toDouble(), null);
  rng('year', q.yearFrom?.toDouble(), q.yearTo?.toDouble());
  final low = q.beatMin ?? 0, high = q.beatMax;
  if (q.beatMin != null || high != null) {
    preds.add(_needs(kFactBeat, (i, a, o) {
      final v = facts.beat[i];
      return v != null && v >= low && (high == null || v <= high);
    }));
  }
  if (q.proton != 'any') preds.add(_protonAtLeast(q.proton, facts));
  final tri = {'free': q.free, 'f2p': q.f2p, 'soon': q.soon, 'owned': q.owned, 'cards': q.cards, 'vr': q.vr};
  tri.forEach((key, mode) {
    if (mode == 'only' || mode == 'hide') {
      final p = _boolPred(key, mode == 'only');
      if (p != null) preds.add(p);
    }
  });
  var bits = 0;
  for (final p in q.platforms) {
    bits |= switch (p) { 'windows' => kCatPlatformWindows, 'mac' => kCatPlatformMac, _ => kCatPlatformLinux };
  }
  if (bits != 0) preds.add((i, a, o) => a.platforms & bits == bits);
  if (q.deck == 'playable' || q.deck == 'verified') {
    final level = q.deck == 'verified' ? 3 : 2;
    preds.add((i, a, o) => a.deck >= level);
  }
  if (q.tagsAll.isNotEmpty) preds.add((i, a, o) => q.tagsAll.every(a.tags.contains));
  if (q.tagsNone.isNotEmpty) preds.add((i, a, o) => !a.tags.any(q.tagsNone.contains));
  if (q.catsAll.isNotEmpty) preds.add((i, a, o) => q.catsAll.every(a.cats.contains));
  final dev = q.dev.trim().toLowerCase();
  if (dev.isNotEmpty) preds.add((i, a, o) => a.dev.toLowerCase().contains(dev));
  final pub = q.pub.trim().toLowerCase();
  if (pub.isNotEmpty) preds.add((i, a, o) => a.pub.toLowerCase().contains(pub));
  if (q.needsDetails) {
    preds.add((i, a, o) => a.detailsAt > 0 && a.kind != null && a.kind != kCatKindNoStore);
  }
  return preds;
}

Object? _sortValue(String key, SsHit h) {
  final a = h.app;
  switch (key) {
    case 'appid':
      return h.appid;
    case 'name':
      return a.name.isEmpty ? null : a.name.toLowerCase();
    case 'kind':
      return a.kindName;
    case 'ach':
      return a.achievements;
    case 'price':
      return a.price < 0 ? null : a.price;
    case 'orig':
      return a.orig < 0 && a.price < 0 ? null : (a.orig >= 0 ? a.orig : a.price);
    case 'discount':
      return a.discount;
    case 'ppa':
      return h.ppa;
    case 'reviews':
      return a.rvPct < 0 ? null : a.rvPct * 100000000 + a.rvCount; // (percent, count)
    case 'votes':
      return a.rvCount == 0 ? null : a.rvCount;
    case 'released':
      return a.released == 0 ? null : a.released;
    case 'deck':
      return a.deck == 0 ? null : a.deck;
    case 'beat':
      return h.beat;
    case 'proton':
      final rank = h.proton?.rank;
      return rank == null ? null : rank * 100000000 + h.proton!.reports; // (rating, reports)
    case 'dev':
      return a.dev.isEmpty ? null : a.dev.toLowerCase();
    case 'pub':
      return a.pub.isEmpty ? null : a.pub.toLowerCase();
    case 'owned':
      return h.owned ? 1 : 0;
  }
  return null;
}

/// Sort by a column; unknown values (no price, no reviews …) always come last.
List<SsHit> ssSortHits(List<SsHit> hits, String key, bool desc) {
  if (key == 'relevance' || !(kSsSorts.contains(key) || key == 'owned')) return hits;
  final known = <(Comparable, SsHit)>[];
  final unknown = <SsHit>[];
  for (final h in hits) {
    final v = _sortValue(key, h);
    if (v == null) {
      unknown.add(h);
    } else {
      known.add((v as Comparable, h));
    }
  }
  known.sort((x, y) {
    var c = x.$1.compareTo(y.$1);
    if (c == 0) c = x.$2.appid.compareTo(y.$2.appid);
    return desc ? -c : c;
  });
  return [for (final k in known) k.$2, ...unknown];
}

/// Run a query over the whole catalog. Gives the event loop a turn every [yieldEvery] apps,
/// so a search over 280,000 apps never freezes the window; [shouldStop] drops an old search.
Future<SsResult> ssSearch(
  SteamCatalog catalog,
  SsQuery query, {
  Set<int> owned = const {},
  SsTagNames? tags,
  GameFacts facts = const GameFacts(),
  bool Function()? shouldStop,
  int yieldEvery = 20000,
}) async {
  final watch = Stopwatch()..start();
  final (linePreds, words, bad) = ssParseText(query.text, tags, facts);
  final all = [..._formPreds(query, facts), ...linePreds];
  final preds = [for (final p in all) if (_factOf[p] == null) p];
  final factPreds = [for (final p in all) if (_factOf[p] != null) p];
  final asked = {for (final p in factPreds) _factOf[p]!};
  final unasked = <String, List<(int, int)>>{};
  final numberWords = [for (final w in words) if (int.tryParse(w) != null && !w.startsWith('-')) w];
  final nameWords = [for (final w in words) if (!numberWords.contains(w)) w];
  final hits = <SsHit>[];
  var missing = 0;
  final items = catalog.apps.entries.toList(); // the update may add apps meanwhile
  for (var n = 0; n < items.length; n++) {
    if (n > 0 && n % yieldEvery == 0) {
      await Future<void>.delayed(Duration.zero);
      if (shouldStop != null && shouldStop()) break;
    }
    final appid = items[n].key;
    final app = items[n].value;
    if (numberWords.isNotEmpty || nameWords.isNotEmpty) {
      final name = app.name.toLowerCase();
      if (!numberWords.every((w) => name.contains(w) || '$appid' == w)) continue;
      if (!nameWords.every(name.contains)) continue;
    }
    final isOwned = owned.contains(appid);
    if (!preds.every((p) => p(appid, app, isOwned))) continue;
    for (final kind in asked) {
      if (!facts.knows(kind, appid)) (unasked[kind] ??= []).add((-app.rvCount, appid));
    }
    if (factPreds.every((p) => p(appid, app, isOwned))) {
      hits.add(SsHit(appid, app, isOwned, beat: facts.beat[appid], proton: facts.proton[appid]));
      if (app.kind != null && app.kind! >= 0 && app.dv < kCatDetailsVersion) missing++;
    }
  }
  var sorted = hits;
  if (query.sort == 'relevance') {
    if (words.isNotEmpty) {
      final joined = words.join(' ');
      int rank(SsHit h) {
        final n = h.app.name.toLowerCase();
        return n == joined ? 0 : (n.startsWith(joined) ? 1 : 2);
      }

      sorted.sort((x, y) {
        var c = rank(x).compareTo(rank(y));
        if (c == 0) c = y.app.rvCount.compareTo(x.app.rvCount);
        return c != 0 ? c : x.appid.compareTo(y.appid);
      });
    } else {
      sorted.sort((x, y) {
        final c = y.app.rvCount.compareTo(x.app.rvCount);
        return c != 0 ? c : x.appid.compareTo(y.appid);
      });
    }
  } else {
    sorted = ssSortHits(hits, query.sort, query.desc);
  }
  final total = sorted.length;
  final shown = query.limit > 0 && sorted.length > query.limit ? sorted.sublist(0, query.limit) : sorted;
  return SsResult(shown, total, items.length, watch.elapsedMicroseconds / 1e6, bad, missing, {
    for (final e in unasked.entries)
      e.key: [
        for (final (_, id) in e.value..sort((x, y) => x.$1 != y.$1 ? x.$1.compareTo(y.$1) : x.$2.compareTo(y.$2))) id,
      ],
  });
}

/// "12,5 h", '' = unknown.
String ssFmtBeat(double? hours, {bool comma = true}) {
  if (hours == null || hours <= 0) return '';
  final text = '${hours.toStringAsFixed(hours >= 100 ? 0 : 1)} h';
  return comma ? text.replaceAll('.', ',') : text;
}

/// (playthrough times, ProtonDB ratings) worth asking for, at most [limit] games each.
///
/// When the search filters by such a fact: the games that match everything else, the most popular
/// first. Otherwise the hits in the order of the list. [beat]: is there a key for IGDB?
(List<int>, List<int>) ssToLoad(SsResult result, GameFacts facts, int limit, bool beat) {
  List<int> pick(String kind) => (result.openFacts[kind] ?? [for (final h in result.hits) h.appid])
      .where((a) => !facts.current(kind, a))
      .take(limit)
      .toList();
  return (beat ? pick(kFactBeat) : const [], pick(kFactProton));
}

String ssFmtPrice(double? cents, {bool comma = true}) {
  if (cents == null || cents < 0) return '';
  final euros = cents / 100;
  final whole = euros.truncate();
  final frac = ((euros - whole) * 100).round();
  var w = whole, f = frac;
  if (f >= 100) {
    w += 1;
    f -= 100;
  }
  final digits = '$w';
  final sep = comma ? '\u2009' : ',';
  final buf = StringBuffer();
  for (var i = 0; i < digits.length; i++) {
    if (i > 0 && (digits.length - i) % 3 == 0) buf.write(sep);
    buf.write(digits[i]);
  }
  return '$buf${comma ? ',' : '.'}${'$f'.padLeft(2, '0')} €';
}

/// Euros per achievement: below one cent with four decimals (0.99 € / 5000 = 0.0002 €).
String ssFmtPpa(double cents, {bool comma = true}) {
  if (cents <= 0 || cents >= 1) return ssFmtPrice(cents, comma: comma);
  final text = (cents / 100).toStringAsFixed(4);
  return '${comma ? text.replaceAll('.', ',') : text} €';
}

String ssFmtDate(int ts) {
  if (ts <= 0) return '';
  final d = DateTime.fromMillisecondsSinceEpoch(ts * 1000, isUtc: true);
  String two(int v) => '$v'.padLeft(2, '0');
  return '${d.year}-${two(d.month)}-${two(d.day)}';
}

String ssPlatformsText(int bits) => [
  if (bits & kCatPlatformWindows != 0) 'Win',
  if (bits & kCatPlatformMac != 0) 'Mac',
  if (bits & kCatPlatformLinux != 0) 'Linux',
  if (bits & kCatPlatformVr != 0) 'VR',
].join(' ');

/// Every hit with all columns as CSV (";" separated, UTF-8 with BOM – opens in Excel).
String ssCsv(Iterable<SsHit> hits, {SsTagNames? tags, int tagCount = 5}) {
  final names = tags ?? SsTagNames(null);
  String cell(Object? v) {
    final s = '${v ?? ''}';
    return s.contains(RegExp(r'[;"\n\r]')) ? '"${s.replaceAll('"', '""')}"' : s;
  }

  final out = StringBuffer('\uFEFF');
  out.write('${[
    'appid', 'name', 'type', 'achievements', 'price_eur', 'original_eur', 'discount_pct',
    'eur_per_achievement', 'reviews_pct', 'reviews', 'released', 'platforms', 'steam_deck',
    'playthrough_hours', 'protondb', 'protondb_reports', 'trading_cards', 'tags', 'developer', 'publisher', 'owned', 'store_url',
  ].join(';')}\r\n');
  for (final h in hits) {
    final a = h.app;
    final ppa = h.ppa;
    out.write('${[
      h.appid, a.name, a.kindName, a.achievements ?? '',
      a.price < 0 ? '' : (a.price / 100).toStringAsFixed(2),
      a.orig < 0 ? '' : (a.orig / 100).toStringAsFixed(2),
      a.discount == 0 ? '' : a.discount,
      ppa == null ? '' : (ppa / 100).toStringAsFixed(4),
      a.rvPct < 0 ? '' : a.rvPct, a.rvCount == 0 ? '' : a.rvCount, ssFmtDate(a.released),
      ssPlatformsText(a.platforms), const {3: 'verified', 2: 'playable', 1: 'unsupported'}[a.deck] ?? '',
      h.beat?.toStringAsFixed(1) ?? '', h.proton?.tier ?? '', h.proton?.reports ?? '',
      a.cards ? 'yes' : '', a.tags.take(tagCount).map(names.tagName).join(', '), a.dev, a.pub,
      h.owned ? 'yes' : '', 'https://store.steampowered.com/app/${h.appid}/',
    ].map(cell).join(';')}\r\n');
  }
  return out.toString();
}

/// The Store-search keys of config.json, cleaned (unknown values -> the recommended ones).
class SsOptions {
  SsOptions({
    Map<String, Object?>? query,
    List<Map<String, Object?>>? presets,
    List<String>? columns,
    this.limit = 5000,
    this.factsLimit = 200,
    this.live = true,
    this.delayMs = 400,
    this.doubleAction = 'store',
    this.tagCount = 3,
    this.markOwned = true,
    this.cheapMax = 1.0,
    this.tagLanguage = '',
  })  : query = query ?? {},
        presets = presets ?? [],
        columns = columns ?? List.of(kSsDefaultColumns);

  Map<String, Object?> query;
  List<Map<String, Object?>> presets; // {"name": …, "query": {…}}
  List<String> columns;
  int limit, delayMs, tagCount;
  int factsLimit; // playthrough times / ProtonDB ratings fetched per click at most
  bool live, markOwned;
  String doubleAction, tagLanguage;
  double cheapMax;

  static SsOptions fromConfig(Map<String, dynamic> raw) {
    int clamp(String key, int d, int lo, int hi) {
      final v = raw[key];
      final n = v is num ? v.toInt() : int.tryParse('${v ?? ''}');
      return n == null ? d : (n < lo ? lo : (n > hi ? hi : n));
    }

    final o = SsOptions();
    final q = raw['store_search_query'];
    o.query = q is Map && q.isNotEmpty ? SsQuery.fromJson(q).toJson() : {};
    final ps = raw['store_search_presets'];
    if (ps is List) {
      for (final p in ps) {
        final name = p is Map ? '${p['name'] ?? ''}'.trim() : '';
        if (name.isEmpty) continue;
        o.presets.add({
          'name': name.length > 80 ? name.substring(0, 80) : name,
          'query': SsQuery.fromJson((p as Map)['query']).toJson(),
        });
        if (o.presets.length >= 100) break;
      }
    }
    final cols = raw['store_search_columns'];
    if (cols is List) {
      final c = <String>[for (final x in cols) if (kSsColumns.contains(x)) '$x'];
      if (!c.contains('name')) c.insert(0, 'name');
      final untouched = raw['store_search_columns_rev'] != 1 && c.join(' ') == kSsOldDefaultColumns.join(' ');
      o.columns = untouched ? List.of(kSsDefaultColumns) : c.toSet().toList();
    }
    o.limit = clamp('store_search_limit', 5000, 0, 1000000);
    o.factsLimit = clamp('store_search_facts_limit', 200, 10, 5000);
    o.delayMs = clamp('store_search_delay_ms', 400, 0, 5000);
    o.tagCount = clamp('store_search_tag_count', 3, 0, 20);
    o.live = raw['store_search_live'] is bool ? raw['store_search_live'] as bool : true;
    o.markOwned = raw['store_search_mark_owned'] is bool ? raw['store_search_mark_owned'] as bool : true;
    final dbl = raw['store_search_double'];
    o.doubleAction = kSsDoubleActions.contains(dbl) ? dbl as String : 'store';
    final cm = raw['store_search_cheap_max'];
    final cheap = cm is num ? cm.toDouble() : double.tryParse('${cm ?? ''}'.replaceAll(',', '.'));
    o.cheapMax = cheap == null ? 1.0 : (cheap < 0.01 ? 0.01 : (cheap > 1000 ? 1000 : cheap));
    final lang = '${raw['store_search_tag_language'] ?? ''}'.trim().toLowerCase();
    o.tagLanguage = RegExp(r'^[a-z]{0,20}$').hasMatch(lang) ? lang : '';
    return o;
  }

  Map<String, Object?> toConfig() => {
    'store_search_query': query,
    'store_search_presets': presets,
    'store_search_columns': columns,
    'store_search_columns_rev': 1, // v4.3.3: checked for the new default columns
    'store_search_facts_limit': factsLimit,
    'store_search_limit': limit,
    'store_search_live': live,
    'store_search_delay_ms': delayMs,
    'store_search_double': doubleAction,
    'store_search_tag_count': tagCount,
    'store_search_mark_owned': markOwned,
    'store_search_cheap_max': cheapMax,
    'store_search_tag_language': tagLanguage,
  };
}
