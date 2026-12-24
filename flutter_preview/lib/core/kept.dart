import 'dart:math' as math;

import 'cache_dir.dart';
import 'cache_manager.dart';
import 'cache_store.dart';
import 'debug_log.dart';
import 'game_mods.dart';
import 'kept_texts.dart';
import 'l10n.dart';
import 'market.dart';
import 'wishlist.dart';

String keptT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kKeptDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// "from the cache (3 h old)".
String keptAge(double fetched) => keptT('kept_from', {'age': cacheAgeText(fetched)});

/// v4.5.7: what Steam and GitHub said last, kept in `steam_cache.db` for the next start – the twin of
/// `src/steam_idle/kept.py`; both are checked with `tests/fixtures/shared/kept.json`.
///
/// Shown at once, refreshed by the rules of the cache overview, deleted there. No sign-in, cookie or key is
/// ever written here. What belongs to an account carries its Steam ID and is ignored for any other one.
class Kept {
  Kept._();

  static const int version = 1;
  static const String library = 'library_cache', wishlist = 'wishlist_cache', inventory = 'inventory_cache', mods = 'mod_releases';
  static const double inventoryHours = 6, modsHours = 12; // "automatic"

  static double _now(double? now) => ((now ?? DateTime.now().millisecondsSinceEpoch / 1000) * 1000).round() / 1000;

  static double number(Object? v) => v is num ? v.toDouble() : 0;

  /// The document, or an empty one: a broken cache is only a slower start.
  static Map<String, dynamic> _read(String folder, String doc) {
    final raw = CacheStore.load('$folder/$doc.json');
    return raw != null && raw['version'] == version ? raw : const {};
  }

  static bool _write(String folder, String doc, Map<String, Object?> payload) {
    try {
      CacheStore.save('$folder/$doc.json', {'version': version, ...payload});
      return true;
    } catch (e) {
      DebugLogger.instance.warn('cache', '$doc not saved: ${e.runtimeType}');
      return false;
    }
  }

  /// How old the answer may be by the rule of the cache overview.
  static double hoursFor(Map<dynamic, dynamic> rules, String doc, double automatic) {
    final age = cacheMaxAge(cacheRuleFor(rules, doc), doc);
    return age == null ? automatic : age / 3600;
  }

  static bool isYoung(double fetched, double hours, [double? now]) {
    final age = _now(now) - fetched;
    return age >= 0 && age < hours * 3600;
  }

  // -- library -----------------------------------------------------------------------------------
  static (List<KeptGame>, double) loadLibrary(String folder, String steamId) {
    final raw = _read(folder, library);
    final games = raw['games'];
    if (steamId.isEmpty || raw['steam_id'] != steamId || games is! Map) return (const [], 0);
    return (
      [
        for (final e in games.entries)
          if ((int.tryParse('${e.key}'), e.value) case (final int id, final Map<dynamic, dynamic> g)) KeptGame.fromJson(id, g),
      ],
      number(raw['fetched'])
    );
  }

  /// The achievements are counted later than the hours are read: until then the last count stands.
  static bool saveLibrary(String folder, String steamId, Iterable<KeptGame> games, [double? now]) {
    final rows = games.toList();
    if (rows.isEmpty || steamId.isEmpty) return false;
    final last = {for (final g in loadLibrary(folder, steamId).$1) if (g.total != null) g.appid: g};
    return _write(folder, library, {
      'steam_id': steamId,
      'fetched': _now(now),
      'games': {for (final g in rows) '${g.appid}': g.withCountOf(last[g.appid]).toJson()},
    });
  }

  /// Achievement counts that came in after [saveLibrary].
  static bool saveCounts(String folder, String steamId, Map<int, (int, int)> counts) {
    final (games, fetched) = loadLibrary(folder, steamId);
    if (games.isEmpty || counts.isEmpty) return false;
    return _write(folder, library, {
      'steam_id': steamId,
      'fetched': fetched,
      'games': {for (final g in games) '${g.appid}': g.counted(counts[g.appid]).toJson()},
    });
  }

  // -- wishlist ----------------------------------------------------------------------------------
  static bool saveWishlist(String folder, String steamId, Iterable<WishItem> items, [double? now]) => _write(folder, wishlist, {
        'steam_id': steamId,
        'fetched': _now(now),
        'items': {
          for (final i in items)
            '${i.appid}': _filled({
              'name': i.name,
              'final_cents': i.finalCents,
              'original_cents': i.originalCents,
              'discount_pct': i.discountPct,
              'final_text': i.finalText,
              'original_text': i.originalText,
              'is_free': i.isFree,
              'discount_end': i.discountEnd,
              'priority': i.priority,
              'date_added': i.dateAdded,
            }),
        },
      });

  static (List<WishItem>, double) loadWishlist(String folder, String steamId) {
    final raw = _read(folder, wishlist);
    final items = raw['items'];
    if (steamId.isEmpty || raw['steam_id'] != steamId || items is! Map) return (const [], 0);
    final out = <WishItem>[];
    for (final e in items.entries) {
      final id = int.tryParse('${e.key}');
      final i = e.value;
      if (id == null || i is! Map) continue;
      try {
        out.add(WishItem(id,
            name: i['name'] ?? '',
            finalCents: i['final_cents'],
            originalCents: i['original_cents'],
            discountPct: i['discount_pct'] ?? 0,
            finalText: i['final_text'] ?? '',
            originalText: i['original_text'] ?? '',
            isFree: i['is_free'] ?? false,
            discountEnd: i['discount_end'] ?? 0,
            priority: i['priority'] ?? 0,
            dateAdded: i['date_added'] ?? 0));
      } on TypeError {
        continue;
      }
    }
    return (out, number(raw['fetched']));
  }

  // -- newest versions of the mods ---------------------------------------------------------------
  static bool saveMod(String folder, String id, ModRelease r, [double? now]) {
    final known = _read(folder, mods)['releases'];
    return _write(folder, mods, {
      'releases': {
        if (known is Map) ...known,
        id: {'version': r.version, 'name': r.name, 'url': r.url, 'sha256': r.sha256, 'page': r.page, 'fetched': _now(now)},
      },
    });
  }

  /// The kept release, or `null` when there is none or it is too old.
  static ModRelease? loadMod(String folder, String id, double hours, [double? now]) {
    final known = _read(folder, mods)['releases'];
    final r = known is Map ? known[id] : null;
    if (r is! Map || !isYoung(number(r['fetched']), hours, now)) return null;
    try {
      return ModRelease(r['version'], r['name'], r['url'], r['sha256'], r['page']);
    } on TypeError {
      return null;
    }
  }

  /// The newest release for the display: GitHub is only asked when the kept answer is too old. An installation
  /// asks GitHub itself, so that name and checksum are the ones of this moment.
  static Future<ModRelease> latestMod(Map<String, dynamic> mod, Map<dynamic, dynamic> rules,
      {Future<ModRelease> Function(Map<String, dynamic> mod) fetch = GameMods.fetchLatest, String? folder}) async {
    final dir = folder ?? CacheDir.of(), id = '${mod['id']}';
    final known = loadMod(dir, id, hoursFor(rules, mods, modsHours));
    if (known != null) return known;
    final fresh = await fetch(mod);
    saveMod(dir, id, fresh);
    return fresh;
  }
}

/// One game as `library_cache` keeps it.
class KeptGame {
  const KeptGame(this.appid, this.name,
      {this.minutes = 0,
      this.recent = 0,
      this.kind = 'game',
      this.stats = true,
      this.unlocked = 0,
      this.total,
      this.protected = 0});

  factory KeptGame.fromJson(int appid, Map<dynamic, dynamic> g) {
    int whole(String key) => Kept.number(g[key]).toInt();
    return KeptGame(appid, '${g['name'] ?? ''}'.isEmpty ? 'App $appid' : '${g['name']}',
        minutes: whole('minutes'),
        recent: whole('recent'),
        kind: '${g['kind'] ?? 'game'}',
        stats: g['stats'] != false,
        unlocked: whole('unlocked'),
        total: g['total'] == null ? null : whole('total'),
        protected: whole('protected'));
  }

  final int appid;
  final String name;
  final int minutes, recent;
  final String kind; // game, free, app, extra or family
  final bool stats;
  final int unlocked;
  final int? total; // null = not counted yet
  final int protected;

  KeptGame counted((int, int)? count) => count == null
      ? this
      : KeptGame(appid, name,
          minutes: minutes,
          recent: recent,
          kind: kind,
          stats: stats,
          unlocked: count.$1,
          total: count.$2,
          protected: protected);

  KeptGame withCountOf(KeptGame? was) {
    final n = was?.total;
    if (was == null || total != null || n == null) return this;
    return KeptGame(appid, name,
        minutes: minutes,
        recent: recent,
        kind: kind,
        stats: stats,
        unlocked: math.max(unlocked, was.unlocked),
        total: n,
        protected: math.max(protected, was.protected));
  }

  Map<String, Object?> toJson() => {
        'name': name,
        'kind': kind,
        'minutes': minutes,
        'recent': recent,
        'stats': stats,
        'unlocked': unlocked,
        'total': total,
        'protected': protected,
      };
}

/// Without the fields that say nothing (like Python's `_plain`).
Map<String, Object?> _filled(Map<String, Object?> row) => {
      for (final e in row.entries)
        if (e.value != null && e.value != 0 && e.value != '' && e.value != false) e.key: e.value,
    };

/// Inventory, badges, own listings and booster packs of one account, the market's and the inventory's lists.
class KeptShelf {
  KeptShelf(this.steamId, this.folder);

  final String steamId;
  final String folder;

  bool get usable => RegExp(r'^\d+$').hasMatch(steamId);

  Map<dynamic, dynamic> _lists() {
    final raw = usable ? Kept._read(folder, Kept.inventory) : const <String, dynamic>{};
    final lists = raw['steam_id'] == steamId ? raw['lists'] : null;
    return lists is Map ? lists : const {};
  }

  /// The rows of [name] and when Steam said so.
  (List<T>, double) list<T>(String name, T Function(Map<dynamic, dynamic> row) read) {
    final part = _lists()[name];
    final rows = part is Map ? part['rows'] : null;
    if (rows is! List) return (const [], 0);
    final out = <T>[];
    for (final r in rows) {
      if (r is! Map) continue;
      try {
        out.add(read(r));
      } on TypeError {
        continue; // one broken row is one row less
      }
    }
    return (out, Kept.number((part as Map)['fetched']));
  }

  bool put(Map<String, List<Map<String, Object?>>> lists, [double? now]) =>
      usable &&
      Kept._write(folder, Kept.inventory, {
        'steam_id': steamId,
        'lists': {
          ..._lists(),
          for (final e in lists.entries) e.key: {'fetched': Kept._now(now), 'rows': e.value},
        },
      });

  static MarketItem item(Map<dynamic, dynamic> r) {
    final gem = r['gem_type'];
    return MarketItem(
        hashName: r['hash_name'],
        name: r['name'],
        game: r['game'] ?? '',
        gameAppid: r['game_appid'] ?? 0,
        kind: r['kind'] ?? 'other',
        marketable: r['marketable'] ?? false,
        tradable: r['tradable'] ?? false,
        assets: List<String>.from(r['assets'] ?? const []),
        count: r['count'] ?? 0,
        gameFee: (r['game_fee'] as num?)?.toDouble(),
        gemType: gem is List && gem.length == 3 ? (gem[0] as int, gem[1] as int, gem[2] as int) : (0, 0, 0),
        note: r['note'] ?? '',
        app: r['app'] ?? kSteamApp,
        context: r['context'] ?? kSteamContext,
        type: r['type'] ?? '');
  }

  static Map<String, Object?> itemRow(MarketItem i) => {
        'hash_name': i.hashName,
        'name': i.name,
        ..._filled({
          'game': i.game,
          'game_appid': i.gameAppid,
          'marketable': i.marketable,
          'tradable': i.tradable,
          'count': i.count,
          'note': i.note,
          'type': i.type,
        }),
        if (i.kind != 'other') 'kind': i.kind,
        if (i.assets.isNotEmpty) 'assets': i.assets,
        if (i.gameFee != null) 'game_fee': i.gameFee,
        if (i.gemType != (0, 0, 0)) 'gem_type': [i.gemType.$1, i.gemType.$2, i.gemType.$3],
        if (i.app != kSteamApp) 'app': i.app,
        if (i.context != kSteamContext) 'context': i.context,
      };

  static MarketBadge badge(Map<dynamic, dynamic> r) => MarketBadge(r['appid'], r['name'],
      foil: r['foil'] ?? false,
      level: r['level'] ?? 0,
      have: r['have'] ?? 0,
      total: r['total'] ?? 0,
      ready: r['ready'] ?? false,
      drops: r['drops'] ?? 0);

  static Map<String, Object?> badgeRow(MarketBadge b) => {
        'appid': b.appid,
        'name': b.name,
        ..._filled({'foil': b.foil, 'level': b.level, 'have': b.have, 'total': b.total, 'ready': b.ready, 'drops': b.drops}),
      };

  static MarketListing listing(Map<dynamic, dynamic> r) =>
      MarketListing(r['listing_id'], r['name'], r['game'], r['price'], r['net'],
          created: (r['created'] as num? ?? 0).toDouble(),
          waiting: r['waiting'] ?? false,
          hashName: r['hash_name'] ?? '',
          held: r['held'] ?? false,
          currency: r['currency'] ?? 0,
          gamePart: r['game_part'] ?? 0);

  static Map<String, Object?> listingRow(MarketListing x) => {
        'listing_id': x.id,
        'name': x.name,
        'game': x.game,
        'price': x.price,
        'net': x.net,
        ..._filled({
          'created': x.created,
          'waiting': x.waiting,
          'hash_name': x.hashName,
          'held': x.held,
          'currency': x.currency,
          'game_part': x.gamePart,
        }),
      };

  static MarketBooster booster(Map<dynamic, dynamic> r) => MarketBooster(r['appid'], r['name'],
      series: r['series'] ?? 1, gems: r['gems'] ?? 0, ready: r['ready'] ?? true, when: r['when'] ?? '');

  static Map<String, Object?> boosterRow(MarketBooster b) => {
        'appid': b.appid,
        'name': b.name,
        if (b.series != 1) 'series': b.series,
        if (!b.ready) 'ready': false,
        ..._filled({'gems': b.gems, 'when': b.when}),
      };
}
