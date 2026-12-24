// Optional library tidy-up (checklist item D), mirror of src/steam_idle/collections_tidy.py.
//
// Builds extra Steam collections from rules the user picks and writes them into
// <Steam>/userdata/<account>/config/cloudstorage/cloud-storage-namespace-1.json.
// Only collections whose id starts with "uc-sia" are ever written or removed, so the
// user's own collections and sorting stay untouched. Steam must be closed; every
// write first copies the three files to <data>/collections_backup/<stamp>/.

import 'dart:convert';
import 'dart:io';

import 'package:crypto/crypto.dart' as crypto;

import 'storage.dart';
import 'cache_store.dart';
import 'cache_dir.dart';

typedef JsonGet = Future<Object?> Function(Uri url);

class SteamCollection {
  SteamCollection(this.cid, this.name, this.added, {this.own = false});
  final String cid;
  final String name;
  final List<int> added;
  final bool own;
}

class CollectionPlan {
  CollectionPlan(this.write, this.delete, [this.same = const []]);
  final List<SteamCollection> write;
  final List<String> delete;
  final List<SteamCollection> same; // already in Steam exactly like this (v3.9.6)
}

/// The facts about one game the rules need.
class TidyGame {
  TidyGame(this.appid,
      {this.name = '', this.playtimeMinutes = 0, this.isFree = false, this.isFamily = false, this.isApp = false, bool? achDone,
      this.achTotal, this.achUnlocked = 0, this.achProtected = 0, this.hasStats = true})
      : achDone = achDone ?? (achTotal != null && achTotal > 0 && achUnlocked + achProtected >= achTotal);
  final int appid;
  final String name;
  final int? achTotal; // null = not loaded yet, 0 = none
  final int achUnlocked;
  final int achProtected; // server-only achievements a client cannot unlock
  final bool hasStats;
  final double playtimeMinutes;
  final bool isFree;
  final bool isFamily; // borrowed from the Steam family
  final bool isApp;
  final bool achDone;
}

class CollectionsTidy {
  static const nsFile = 'cloud-storage-namespace-1.json';
  static const modifiedFile = 'cloud-storage-namespace-1.modified.json';
  static const namespacesFile = 'cloud-storage-namespaces.json';
  static const keyPrefix = 'user-collections.';
  static const ownIdPrefix = 'uc-sia';
  static const defaultPrefix = 'SIA · ';
  static const backupDir = 'collections_backup';
  static const tagsCache = 'store_tags_cache.json';
  static const tagsTtl = 30 * 86400;
  static const batch = 50;
  static const ruleTag = 'tag', rulePlaytime = 'playtime', ruleInstalled = 'installed', ruleKind = 'kind', ruleDone = 'done';
  static const rules = [ruleTag, rulePlaytime, ruleInstalled, ruleKind, ruleDone];
  static String get _sep => Platform.pathSeparator;

  static List<String> normalizeRules(Object? value) {
    final items = value is Iterable ? value.map((e) => '$e').toSet() : <String>{};
    return [for (final r in rules) if (items.contains(r)) r];
  }

  static String normalizePrefix(Object? value) {
    final text = value == null ? defaultPrefix : '$value';
    return text.length > 40 ? text.substring(0, 40) : text;
  }

  static String cloudDir(String steam, int account) =>
      [steam, 'userdata', '$account', 'config', 'cloudstorage'].join(_sep);

  static String ownId(String name) => ownIdPrefix + crypto.sha1.convert(utf8.encode(name)).toString().substring(0, 10);

  static bool isOwn(String cid) => cid.startsWith(ownIdPrefix);

  static Future<Object?> _readJson(String path) async {
    try {
      return jsonDecode(await File(path).readAsString());
    } catch (_) {
      return null;
    }
  }

  static Future<List<SteamCollection>> read(String folder) async {
    final out = <SteamCollection>[];
    final data = await _readJson('$folder$_sep$nsFile');
    if (data is! List) return out;
    for (final pair in data) {
      if (pair is! List || pair.length != 2 || pair[1] is! Map) continue;
      final key = '${pair[0]}';
      final entry = pair[1] as Map;
      if (!key.startsWith(keyPrefix) || entry['is_deleted'] == true) continue;
      Object? value;
      try {
        value = jsonDecode('${entry['value'] ?? '{}'}');
      } catch (_) {
        continue;
      }
      if (value is! Map) continue;
      final cid = key.substring(keyPrefix.length);
      final added = <int>[
        for (final a in (value['added'] is List ? value['added'] as List : const []))
          if (int.tryParse('$a') != null) int.parse('$a')
      ];
      out.add(SteamCollection(cid, '${value['name'] ?? cid}', added, own: isOwn(cid)));
    }
    return out;
  }

  static String _bucket(double minutes) {
    if (minutes <= 0) return 'never';
    if (minutes < 60) return 'under1';
    if (minutes <= 600) return '1to10';
    return 'over10';
  }

  static List<SteamCollection> build(Iterable<TidyGame> games, Iterable<String> chosen,
      {String prefix = defaultPrefix, Set<int> installed = const {}, Map<int, String> tags = const {},
      String Function(String key)? labels, int minSize = 2}) {
    final label = labels ?? (String k) => k;
    final r = chosen.toSet();
    final groups = <String, Set<int>>{};
    void put(String name, int appid) => groups.putIfAbsent(prefix + name, () => <int>{}).add(appid);
    for (final g in games) {
      final tag = tags[g.appid];
      if (r.contains(ruleTag) && tag != null && tag.isNotEmpty) put(tag, g.appid);
      if (r.contains(rulePlaytime) && !g.isApp) put(label('pt_${_bucket(g.playtimeMinutes)}'), g.appid);
      if (r.contains(ruleInstalled) && installed.contains(g.appid)) put(label('installed'), g.appid);
      if (r.contains(ruleKind)) {
        if (g.isFree) {
          put(label('kind_free'), g.appid);
        } else if (g.isFamily) {
          put(label('kind_family'), g.appid);
        } else if (g.isApp) {
          put(label('kind_app'), g.appid);
        }
      }
      if (r.contains(ruleDone) && g.achDone) put(label('done'), g.appid);
    }
    final names = groups.keys.toList()..sort();
    return [
      for (final n in names)
        if (groups[n]!.length >= minSize) SteamCollection(ownId(n), n, groups[n]!.toList()..sort(), own: true)
    ];
  }

  /// Only what really changes is written, so Steam has little to sync.
  static CollectionPlan plan(List<SteamCollection> existing, List<SteamCollection> wanted) {
    final keep = {for (final c in wanted) c.cid};
    final now = {for (final c in existing) if (c.own) c.cid: c};
    bool same(SteamCollection c) {
      final old = now[c.cid];
      return old != null && old.name == c.name && change(old, c) == (0, 0);
    }

    return CollectionPlan(
        [for (final c in wanted) if (!same(c)) c],
        [for (final c in existing) if (c.own && !keep.contains(c.cid)) c.cid]..sort(),
        [for (final c in wanted) if (same(c)) c]);
  }

  /// (games that come in, games that go out) between the collection in Steam and the wanted one.
  static (int, int) change(SteamCollection? old, SteamCollection? next) {
    final a = {...?old?.added}, b = {...?next?.added};
    return (b.difference(a).length, a.difference(b).length);
  }

  static String _stamp(DateTime d) {
    String two(int n) => n.toString().padLeft(2, '0');
    return '${d.year}${two(d.month)}${two(d.day)}-${two(d.hour)}${two(d.minute)}${two(d.second)}';
  }

  static Future<String> backup(String folder, String destRoot, {DateTime? now}) async {
    final stamp = _stamp(now ?? DateTime.now());
    var target = [destRoot, backupDir, stamp].join(_sep);
    var i = 2;
    while (await Directory(target).exists()) {
      target = [destRoot, backupDir, '$stamp-$i'].join(_sep);
      i++;
    }
    await Directory(target).create(recursive: true);
    for (final name in [nsFile, modifiedFile, namespacesFile]) {
      final f = File('$folder$_sep$name');
      if (await f.exists()) await f.copy('$target$_sep$name');
    }
    final before = await File('$folder$_sep$nsFile').readAsBytes();
    final copy = await File('$target$_sep$nsFile').readAsBytes();
    if (base64Encode(before) != base64Encode(copy)) {
      throw FileSystemException('backup is not identical to the original', target); // callers then write nothing
    }
    return target;
  }

  static Future<List<String>> listBackups(String destRoot) async {
    final base = Directory('$destRoot$_sep$backupDir');
    if (!await base.exists()) return [];
    final out = <String>[];
    await for (final e in base.list()) {
      if (e is Directory && await File('${e.path}$_sep$nsFile').exists()) out.add(e.path);
    }
    out.sort((a, b) => b.compareTo(a));
    return out;
  }

  static Future<int> restore(String backupPath, String folder) async {
    var n = 0;
    for (final name in [nsFile, modifiedFile, namespacesFile]) {
      final f = File('$backupPath$_sep$name');
      if (await f.exists()) {
        await f.copy('$folder$_sep$name');
        n++;
      }
    }
    return n;
  }

  static Future<String> _nsVersion(String folder) async {
    final rows = await _readJson('$folder$_sep$namespacesFile');
    if (rows is List) {
      for (final row in rows) {
        if (row is List && row.length == 2 && '${row[0]}' == '1') return '${row[1]}';
      }
    }
    return '0';
  }

  /// Writes own collections into Steam's file; returns (written, deleted).
  static Future<(int, int)> apply(String folder, CollectionPlan p, {DateTime? now}) async {
    final ts = ((now ?? DateTime.now()).millisecondsSinceEpoch / 1000).floor();
    final path = '$folder$_sep$nsFile';
    final data = await _readJson(path);
    if (data is! List) throw FileSystemException('missing or unreadable', path);
    final version = await _nsVersion(folder);
    final index = <String, int>{};
    for (var i = 0; i < data.length; i++) {
      final pair = data[i];
      if (pair is List && pair.length == 2) index['${pair[0]}'] = i;
    }
    final changed = <String>[];
    for (final c in p.write) {
      final key = keyPrefix + c.cid;
      final entry = {
        'key': key,
        'timestamp': ts,
        'value': jsonEncode({'id': c.cid, 'name': c.name, 'added': c.added, 'removed': []}),
        'version': version,
        'conflictResolutionMethod': 'custom',
        'strMethodId': 'union-collections',
      };
      if (index.containsKey(key)) {
        data[index[key]!] = [key, entry];
      } else {
        data.add([key, entry]);
      }
      changed.add(key);
    }
    for (final cid in p.delete) {
      if (!isOwn(cid)) continue; // never delete the user's collections
      final key = keyPrefix + cid;
      if (index.containsKey(key)) {
        data[index[key]!] = [key, {'key': key, 'timestamp': ts, 'is_deleted': true, 'version': version}];
        changed.add(key);
      }
    }
    final tmp = File('$path.sia-tmp');
    await tmp.writeAsString(jsonEncode(data));
    await tmp.rename(path);
    final modPath = '$folder$_sep$modifiedFile';
    final mod = await _readJson(modPath);
    final modified = mod is List ? mod.map((e) => '$e').toList() : <String>[];
    for (final k in changed) {
      if (!modified.contains(k)) modified.add(k);
    }
    await File(modPath).writeAsString(jsonEncode(modified));
    return (p.write.length, p.delete.length);
  }

  /// AppIDs with an appmanifest in any Steam library.
  static Future<Set<int>> installedAppIds(String steam) async {
    final out = <int>{};
    for (final lib in await StorageScan.libraryFolders(steam)) {
      final dir = Directory('$lib${_sep}steamapps');
      if (!await dir.exists()) continue;
      try {
        await for (final e in dir.list()) {
          final name = e.path.split(RegExp(r'[\\/]')).last;
          final m = RegExp(r'^appmanifest_(\d+)\.acf$').firstMatch(name);
          if (m != null) out.add(int.parse(m.group(1)!));
        }
      } catch (_) {}
    }
    return out;
  }

  // -- store tags (rule "tag") ----------------------------------------------
  static Future<Object?> _httpJson(Uri url) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await client.getUrl(url);
      req.headers.set('User-Agent', 'SteamIdleAutomation (collections)');
      final resp = await req.close().timeout(const Duration(seconds: 25));
      return jsonDecode(await resp.transform(utf8.decoder).join());
    } finally {
      client.close(force: true);
    }
  }

  static Future<Map<int, String>> fetchTagNames(String language, {JsonGet? get}) async {
    try {
      final data = await (get ?? _httpJson)(
          Uri.https('api.steampowered.com', '/IStoreService/GetTagList/v1/', {'language': language}));
      final tags = (data is Map && data['response'] is Map) ? (data['response'] as Map)['tags'] : null;
      return {
        for (final t in (tags is List ? tags : const []))
          if (t is Map && t['tagid'] != null && t['name'] != null) int.parse('${t['tagid']}'): '${t['name']}'
      };
    } catch (_) {
      return {};
    }
  }

  static Future<Map<int, int>> fetchMainTags(List<int> appids, {JsonGet? get, Future<void> Function()? pause}) async {
    final out = <int, int>{};
    for (var i = 0; i < appids.length; i += batch) {
      final chunk = appids.sublist(i, (i + batch).clamp(0, appids.length));
      final body = {
        'ids': [for (final a in chunk) {'appid': a}],
        'context': {'language': 'english', 'country_code': 'US'},
        'data_request': {'include_tag_count': 1},
      };
      try {
        final data = await (get ?? _httpJson)(Uri.https(
            'api.steampowered.com', '/IStoreBrowseService/GetItems/v1/', {'input_json': jsonEncode(body)}));
        final items = (data is Map && data['response'] is Map) ? (data['response'] as Map)['store_items'] : null;
        for (final it in (items is List ? items : const [])) {
          if (it is! Map || it['appid'] == null) continue;
          final ids = it['tagids'] is List
              ? it['tagids'] as List
              : [for (final t in (it['tags'] is List ? it['tags'] as List : const [])) if (t is Map) t['tagid']];
          if (ids.isNotEmpty && ids.first != null) out[int.parse('${it['appid']}')] = int.parse('${ids.first}');
        }
      } catch (_) {}
      if (i + batch < appids.length) await (pause ?? () => Future.delayed(const Duration(milliseconds: 400)))();
    }
    return out;
  }

  /// AppID -> main tag name with a 30-day cache (same file as the Python app).
  static Future<Map<int, String>> mainTags(List<int> appids, String dataDir, String language,
      {JsonGet? get, Future<void> Function()? pause, double? now}) async {
    final t = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    final path = CacheDir.file(dataDir, tagsCache);
    final raw = CacheStore.load(path); // v3.7.4: steam_cache.db
    final cache = raw == null ? <String, dynamic>{} : Map<String, dynamic>.from(raw);
    final apps = cache['apps'] is Map ? cache['apps'] as Map : const {};
    final fresh = <int, List<num>>{};
    apps.forEach((k, v) {
      if (v is List && v.length == 2 && v[1] is num && t - (v[1] as num) < tagsTtl && int.tryParse('$k') != null) {
        fresh[int.parse('$k')] = [v[0] as num, v[1] as num];
      }
    });
    final missing = [for (final a in appids) if (!fresh.containsKey(a)) a];
    if (missing.isNotEmpty) {
      final got = await fetchMainTags(missing, get: get, pause: pause);
      got.forEach((a, tid) => fresh[a] = [tid, t]);
      if (got.isNotEmpty) {
        for (final a in missing) {
          fresh.putIfAbsent(a, () => [0, t]);
        }
      }
    }
    var names = cache['lang'] == language && cache['names'] is Map
        ? Map<String, dynamic>.from(cache['names'] as Map)
        : <String, dynamic>{};
    final namesTime = cache['names_time'] is num ? (cache['names_time'] as num).toDouble() : 0.0;
    if (names.isEmpty || t - namesTime > tagsTtl) {
      final got = await fetchTagNames(language, get: get);
      if (got.isNotEmpty) {
        names = {for (final e in got.entries) '${e.key}': e.value};
        cache['names_time'] = t;
      }
    }
    cache['apps'] = {for (final e in fresh.entries) '${e.key}': e.value};
    cache['names'] = names;
    cache['lang'] = language;
    try {
      CacheStore.save(path, cache);
    } catch (_) {
      // Tag cache only (logged by SafeStore).
    }
    return {
      for (final a in appids)
        if (fresh[a] != null && fresh[a]![0] != 0 && names['${fresh[a]![0].toInt()}'] != null)
          a: '${names['${fresh[a]![0].toInt()}']}'
    };
  }
}
