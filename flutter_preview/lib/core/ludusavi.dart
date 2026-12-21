// v3.8.2: savegame locations from the open Ludusavi manifest – twin of
// src/steam_idle/ludusavi.py (same parser, same cache document, same portable paths, so
// both apps read each other's backups).
//
// Manifest: https://github.com/mtkennerly/ludusavi-manifest – MIT, © Matthew T. Kennerly;
// the data inside comes from PCGamingWiki (CC BY-NC-SA 3.0). It is downloaded on demand
// (ETag, mostly HTTP 304), boiled down to Steam games with files/registry keys and kept in
// the cache database as document `ludusavi_manifest` (one row per AppID).
//
// Must not import flutter (pure Dart, tested with `flutter test`).

import 'dart:convert';
import 'dart:io';

import 'cache_store.dart';

const String kLudDoc = 'ludusavi_manifest';
const String kLudManifestUrl =
    'https://raw.githubusercontent.com/mtkennerly/ludusavi-manifest/refs/heads/data/data/manifest.yaml';
const String kLudProjectUrl = 'https://github.com/mtkennerly/ludusavi-manifest';
const String kLudDataSourceUrl = 'https://www.pcgamingwiki.com/';
const String kLudLicenseText = 'Ludusavi Manifest (MIT, Matthew T. Kennerly) · data: PCGamingWiki (CC BY-NC-SA 3.0)';
const int kLudFormat = 1;
const int kLudAutoDays = 7;

const String kLudScopeLibrary = 'library';
const String kLudScopeInstalled = 'installed';
const String kLudScopeOff = 'cloud';
const List<String> kLudScopes = [kLudScopeLibrary, kLudScopeInstalled, kLudScopeOff];

const List<String> _portableOrder = [
  '<base>', '<winLocalAppDataLow>', '<winLocalAppData>', '<winAppData>', '<winDocuments>', '<winPublic>',
  '<winProgramData>', '<winDir>', '<xdgData>', '<xdgConfig>', '<root>', '<home>',
];

class LudOptions {
  LudOptions({
    this.enabled = true,
    this.scope = kLudScopeLibrary,
    this.tagSave = true,
    this.tagConfig = true,
    this.untagged = true,
    this.otherOs = false,
    this.proton = true,
    this.registry = true,
    this.includeCloud = true,
    this.maxFiles = 20000,
    this.maxMb = 4096,
    this.extraRoots = const [],
    this.url = kLudManifestUrl,
  });
  final bool enabled;
  final String scope;
  final bool tagSave, tagConfig, untagged, otherOs, proton, registry, includeCloud;
  final int maxFiles, maxMb;
  final List<String> extraRoots;
  final String url;

  /// From config.json keys `savegame_ludusavi*` (same names as the Python app).
  factory LudOptions.fromConfig(Map raw) {
    bool b(String k, bool d) => raw[k] is bool ? raw[k] as bool : d;
    return LudOptions(
      enabled: b('savegame_ludusavi', true),
      scope: Ludusavi.normalizeScope(raw['savegame_ludusavi_scope']),
      tagSave: b('savegame_ludusavi_save', true),
      tagConfig: b('savegame_ludusavi_config', true),
      untagged: b('savegame_ludusavi_untagged', true),
      otherOs: b('savegame_ludusavi_other_os', false),
      proton: b('savegame_ludusavi_proton', true),
      registry: b('savegame_ludusavi_registry', true),
      includeCloud: b('savegame_ludusavi_cloud', true),
      maxFiles: Ludusavi.normalizeInt(raw['savegame_ludusavi_max_files'], 20000, 1, 1000000),
      maxMb: Ludusavi.normalizeInt(raw['savegame_ludusavi_max_mb'], 4096, 1, 1000000),
      extraRoots: Ludusavi.normalizeRoots(raw['savegame_ludusavi_extra_roots']),
      url: Ludusavi.normalizeUrl(raw['savegame_ludusavi_url']),
    );
  }

  Map<String, Object> toConfig() => {
        'savegame_ludusavi': enabled,
        'savegame_ludusavi_scope': scope,
        'savegame_ludusavi_save': tagSave,
        'savegame_ludusavi_config': tagConfig,
        'savegame_ludusavi_untagged': untagged,
        'savegame_ludusavi_other_os': otherOs,
        'savegame_ludusavi_proton': proton,
        'savegame_ludusavi_registry': registry,
        'savegame_ludusavi_cloud': includeCloud,
        'savegame_ludusavi_max_files': maxFiles,
        'savegame_ludusavi_max_mb': maxMb,
        'savegame_ludusavi_extra_roots': extraRoots,
        'savegame_ludusavi_url': url == kLudManifestUrl ? '' : url,
      };
}

class LudContext {
  LudContext(this.os, this.home, this.values, this.roots, this.storeUserIds, {this.prefix = ''});
  final String os; // windows | linux | mac
  final String home;
  final Map<String, String> values;
  final List<String> roots;
  final List<String> storeUserIds;
  final String prefix;
}

class LudLocation {
  LudLocation(this.path, this.portable, this.kind, {this.files = 0, this.size = 0, this.tags = const []});
  final String path;
  String portable;
  final String kind; // file | dir
  final int files;
  final int size;
  final List<String> tags;
}

class LudRegistryKey {
  LudRegistryKey(this.key, [this.tags = const []]);
  final String key;
  final List<String> tags;
}

class LudFound {
  LudFound(this.appid, this.name);
  final int appid;
  String name;
  final List<LudLocation> locations = [];
  final List<LudRegistryKey> registry = [];
  int get files => locations.fold(0, (a, l) => a + l.files);
  int get size => locations.fold(0, (a, l) => a + l.size);
}

class LudFetchResult {
  LudFetchResult(this.changed, {this.games = 0, this.etag = '', this.detail = '', this.error = false});
  final bool changed;
  final int games;
  final String etag;
  final String detail;
  final bool error;
}

class Ludusavi {
  static String get _sep => Platform.pathSeparator;

  static String normalizeScope(Object? v) {
    final t = '${v ?? ''}'.trim().toLowerCase();
    return kLudScopes.contains(t) ? t : kLudScopeLibrary;
  }

  static int normalizeInt(Object? v, int def, int low, int high) {
    final n = num.tryParse('${v ?? ''}'.trim());
    if (n == null) return def;
    return n.toInt().clamp(low, high);
  }

  static String normalizeUrl(Object? v) {
    final t = '${v ?? ''}'.trim();
    return t.startsWith('https://') ? t : kLudManifestUrl;
  }

  static List<String> normalizeRoots(Object? v) {
    Iterable<Object?> items;
    if (v is String) {
      items = v.split(RegExp(r'[;\n]'));
    } else if (v is List) {
      items = v;
    } else {
      items = const [];
    }
    final out = <String>[];
    for (final i in items) {
      final t = '${i ?? ''}'.trim();
      if (t.isNotEmpty && !out.contains(t)) out.add(t);
    }
    return out;
  }

  // -- parser ----------------------------------------------------------------------------------

  static String _unquote(String text) {
    final t = text.trim();
    if (t.length >= 2 && t.startsWith('"') && t.endsWith('"')) {
      try {
        return jsonDecode(t) as String;
      } catch (_) {
        return t.substring(1, t.length - 1).replaceAll(r'\"', '"').replaceAll(r'\\', r'\');
      }
    }
    if (t.length >= 2 && t.startsWith("'") && t.endsWith("'")) {
      return t.substring(1, t.length - 1).replaceAll("''", "'");
    }
    return t;
  }

  /// `key: value` / `"quoted key": value` / `key:` → (key, raw value).
  static (String, String) splitKey(String s) {
    if (s.startsWith('"')) {
      var i = 1;
      while (i < s.length) {
        final c = s[i];
        if (c == r'\') {
          i += 2;
          continue;
        }
        if (c == '"') break;
        i++;
      }
      final end = i < s.length ? i + 1 : s.length;
      final key = _unquote(s.substring(0, end));
      var rest = s.substring(end);
      if (rest.startsWith(':')) rest = rest.substring(1);
      return (key, rest.trim());
    }
    final pos = s.indexOf(': ');
    if (pos == -1) return s.endsWith(':') ? (s.substring(0, s.length - 1), '') : (s, '');
    return (s.substring(0, pos), s.substring(pos + 2).trim());
  }

  static Object? _scalar(String raw) {
    final r = raw.trim();
    if (r == '{}' || r == '[]' || r.isEmpty) return null;
    if (r == 'true' || r == 'false') return r == 'true';
    if (RegExp(r'^-?\d+$').hasMatch(r)) return int.parse(r);
    return _unquote(r);
  }

  /// The manifest YAML → `{appid: entry}` for every Steam game with files or registry keys
  /// (entry = `{name, dirs, files: [[path, [tags], [[os, store]…]]…], registry, cloud}`).
  static Map<int, Map<String, dynamic>> parseManifest(String text) {
    final games = <int, Map<String, dynamic>>{};
    Map<String, dynamic>? cur;
    var ids = <int>[];
    var section = '', sub = '', field = '';
    List<dynamic>? item;
    List<String>? when;

    void finish() {
      final e = cur;
      if (e == null) return;
      if (ids.isEmpty || ((e['files'] as List).isEmpty && (e['registry'] as List).isEmpty)) return;
      for (final id in ids) {
        if (id > 0 && !games.containsKey(id)) games[id] = e;
      }
    }

    void setWhen(List<String> w, String k, String raw) {
      final v = _scalar(raw);
      if (k == 'os' && v is String) w[0] = v;
      if (k == 'store' && v is String) w[1] = v;
    }

    for (final line in const LineSplitter().convert(text)) {
      if (line.isEmpty || line.startsWith('---') || line.startsWith('#')) continue;
      final s = line.trimLeft();
      if (s.isEmpty || s.startsWith('#')) continue;
      final ind = line.length - s.length;
      if (ind == 0) {
        finish();
        final (name, _) = splitKey(s);
        cur = {'name': name, 'dirs': <String>[], 'files': <List<dynamic>>[], 'registry': <List<dynamic>>[], 'cloud': false};
        ids = <int>[];
        section = sub = field = '';
        item = null;
        when = null;
        continue;
      }
      final c = cur;
      if (c == null) continue;
      if (ind == 2) {
        section = splitKey(s).$1;
        sub = field = '';
        item = null;
        when = null;
        continue;
      }
      if (ind == 4) {
        final (key, raw) = splitKey(s);
        sub = key;
        field = '';
        when = null;
        if (section == 'files' || section == 'registry') {
          item = [key, <String>[], <List<String>>[]];
          (c[section] as List).add(item);
        } else if (section == 'installDir') {
          (c['dirs'] as List).add(key);
        } else if (section == 'steam' && key == 'id') {
          final v = _scalar(raw);
          if (v is int) ids.insert(0, v);
        } else if (section == 'cloud' && key == 'steam') {
          c['cloud'] = _scalar(raw) == true;
        }
        continue;
      }
      if (ind == 6) {
        if ((section == 'files' || section == 'registry') && item != null) {
          field = splitKey(s).$1;
          when = null;
        } else if (section == 'id' && sub == 'steamExtra' && s.startsWith('- ')) {
          final v = _scalar(s.substring(2));
          if (v is int) ids.add(v);
        }
        continue;
      }
      final it = item;
      if (ind == 8 && it != null && s.startsWith('- ')) {
        final body = s.substring(2);
        if (field == 'tags') {
          final v = _scalar(body);
          if (v is String) (it[1] as List).add(v);
        } else if (field == 'when') {
          final w = <String>['', ''];
          when = w;
          (it[2] as List).add(w);
          if (body.trim() != '{}' && body.trim().isNotEmpty) {
            final (k, v) = splitKey(body);
            setWhen(w, k, v);
          }
        }
        continue;
      }
      final w = when;
      if (ind == 10 && it != null && field == 'when' && w != null) {
        final (k, v) = splitKey(s);
        setWhen(w, k, v);
      }
    }
    finish();
    return games;
  }

  // -- download + cache ------------------------------------------------------------------------

  static Map<String, dynamic> toDoc(Map<int, Map<String, dynamic>> games, String etag, String url, double now) => {
        'format': kLudFormat,
        'etag': etag,
        'url': url,
        'fetched': now,
        'checked': now,
        'count': games.length,
        'games': {for (final e in games.entries) '${e.key}': e.value},
      };

  /// GET with If-None-Match → (status, etag, body).
  static Future<(int, String, String)> fetch(String url, String etag) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 30);
    try {
      final req = await client.getUrl(Uri.parse(url));
      req.headers.set('User-Agent', 'SteamIdleAutomation (savegame paths)');
      if (etag.isNotEmpty) req.headers.set('If-None-Match', etag);
      final res = await req.close().timeout(const Duration(seconds: 120));
      if (res.statusCode == 304) {
        await res.drain<void>();
        return (304, etag, '');
      }
      final body = await res.transform(utf8.decoder).join();
      return (res.statusCode, res.headers.value('etag') ?? '', body);
    } finally {
      client.close(force: true);
    }
  }

  // -- placeholders → paths --------------------------------------------------------------------

  static String currentOs() => Platform.isWindows ? 'windows' : (Platform.isMacOS ? 'mac' : 'linux');

  static String _join(List<String> parts) => parts.join(_sep);

  static LudContext systemContext(List<String> steamRoots, List<String> extraRoots,
      {int account = 0, String? os, Map<String, String>? env, String? home}) {
    final e = env ?? Platform.environment;
    final osName = os ?? currentOs();
    final h = home ?? e['USERPROFILE'] ?? e['HOME'] ?? '';
    final user = e['USERNAME'] ?? e['USER'] ?? h.split(RegExp(r'[\\/]')).where((p) => p.isNotEmpty).lastOrNull ?? '';
    final v = <String, String>{'<home>': h, '<osUserName>': user};
    if (osName == 'windows') {
      v['<winAppData>'] = e['APPDATA'] ?? _join([h, 'AppData', 'Roaming']);
      v['<winLocalAppData>'] = e['LOCALAPPDATA'] ?? _join([h, 'AppData', 'Local']);
      v['<winLocalAppDataLow>'] = _join([h, 'AppData', 'LocalLow']);
      v['<winDocuments>'] = _windowsDocuments(h);
      v['<winPublic>'] = e['PUBLIC'] ?? r'C:\Users\Public';
      v['<winProgramData>'] = e['PROGRAMDATA'] ?? r'C:\ProgramData';
      v['<winDir>'] = e['WINDIR'] ?? r'C:\Windows';
    } else {
      v['<xdgData>'] = e['XDG_DATA_HOME'] ?? _join([h, '.local', 'share']);
      v['<xdgConfig>'] = e['XDG_CONFIG_HOME'] ?? _join([h, '.config']);
    }
    final ids = account != 0 ? ['$account', '${account + 76561197960265728}'] : <String>[];
    return LudContext(osName, h, v, [...steamRoots, ...extraRoots], ids);
  }

  /// Documents, also when OneDrive moved it (registry "User Shell Folders" → Personal).
  static String _windowsDocuments(String home) {
    final def = _join([home, 'Documents']);
    if (!Platform.isWindows) return def;
    try {
      final r = Process.runSync('reg', [
        'query', r'HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders', '/v', 'Personal'
      ]);
      final m = RegExp(r'Personal\s+REG_\w+\s+(.+)').firstMatch(r.stdout.toString());
      if (m != null) {
        var p = m.group(1)!.trim();
        p = p.replaceAllMapped(RegExp(r'%([^%]+)%'), (x) => Platform.environment[x.group(1)!] ?? x.group(0)!);
        if (Directory(p).existsSync()) return p;
      }
    } catch (_) {}
    return def;
  }

  static LudContext? protonContext(String steamRoot, int appid, {int account = 0}) {
    final pfx = _join([steamRoot, 'steamapps', 'compatdata', '$appid', 'pfx']);
    if (!Directory(pfx).existsSync()) return null;
    final users = _join([pfx, 'drive_c', 'users', 'steamuser']);
    final v = {
      '<home>': users,
      '<osUserName>': 'steamuser',
      '<winAppData>': _join([users, 'AppData', 'Roaming']),
      '<winLocalAppData>': _join([users, 'AppData', 'Local']),
      '<winLocalAppDataLow>': _join([users, 'AppData', 'LocalLow']),
      '<winDocuments>': _join([users, 'Documents']),
      '<winPublic>': _join([pfx, 'drive_c', 'users', 'Public']),
      '<winProgramData>': _join([pfx, 'drive_c', 'ProgramData']),
      '<winDir>': _join([pfx, 'drive_c', 'windows']),
    };
    final ids = account != 0 ? ['$account', '${account + 76561197960265728}'] : <String>[];
    return LudContext('windows', users, v, [steamRoot], ids, prefix: pfx);
  }

  static bool wantedTags(List tags, LudOptions o) {
    if (tags.isEmpty) return o.untagged;
    return (o.tagSave && tags.contains('save')) || (o.tagConfig && tags.contains('config'));
  }

  static bool applies(List whens, String os, LudOptions o) {
    if (whens.isEmpty) return true;
    for (final w in whens) {
      final l = (w as List).map((x) => '$x').toList();
      final osOk = l[0].isEmpty || l[0] == os || o.otherOs;
      final storeOk = l.length < 2 || l[1].isEmpty || l[1] == 'steam';
      if (osOk && storeOk) return true;
    }
    return false;
  }

  static String _esc(String s) => s.replaceAllMapped(RegExp(r'[*?\[]'), (m) => '[${m[0]}]');

  static String _slash(String s) => s.replaceAll(r'\', '/');

  static List<String> _expand(String template, LudContext ctx, List<String> gameDirs, List<String> bases) {
    var pats = [_slash(template)];
    if (pats.first.contains('<storeUserId>')) {
      final ids = ctx.storeUserIds.isEmpty ? ['*'] : ctx.storeUserIds;
      pats = [for (final p in pats) for (final i in ids) p.replaceAll('<storeUserId>', i)];
    }
    for (final e in ctx.values.entries) {
      if (pats.first.contains(e.key)) pats = [for (final p in pats) p.replaceAll(e.key, _esc(_slash(e.value)))];
    }
    if (pats.first.contains('<base>')) {
      pats = [for (final p in pats) for (final b in bases) p.replaceAll('<base>', _esc(_slash(b)))];
    }
    if (pats.isNotEmpty && pats.first.contains('<root>')) {
      pats = [for (final p in pats) for (final r in ctx.roots) p.replaceAll('<root>', _esc(_slash(r)))];
    }
    if (pats.isNotEmpty && pats.first.contains('<game>')) {
      pats = [for (final p in pats) for (final g in gameDirs) p.replaceAll('<game>', _esc(g))];
    }
    return pats.where((p) => !RegExp(r'<[A-Za-z]+>').hasMatch(p)).toList();
  }

  /// (game folder names, existing `<base>` folders) for one game.
  static (List<String>, List<String>) baseDirs(int appid, Map entry, LudContext ctx, Map<int, String> installdirs) {
    final names = <String>[];
    final real = installdirs[appid] ?? '';
    if (real.isNotEmpty) names.add(real);
    for (final d in (entry['dirs'] as List? ?? const [])) {
      if (!names.contains('$d')) names.add('$d');
    }
    if (names.isEmpty && '${entry['name'] ?? ''}'.isNotEmpty) names.add('${entry['name']}');
    names.removeWhere((n) => n.trim().isEmpty || n.contains('/') || n.contains(r'\') || n == '..' || n == '.');
    final bases = <String>[];
    for (final root in ctx.roots) {
      for (final n in names) {
        for (final cand in [_join([root, 'steamapps', 'common', n]), _join([root, n])]) {
          if (Directory(cand).existsSync() && !bases.contains(cand)) bases.add(cand);
        }
      }
    }
    return (names, bases);
  }

  static RegExp _segmentRegex(String seg, bool caseInsensitive) {
    final b = StringBuffer('^');
    var i = 0;
    while (i < seg.length) {
      final c = seg[i];
      if (c == '*') {
        b.write('.*');
      } else if (c == '?') {
        b.write('.');
      } else if (c == '[') {
        final end = seg.indexOf(']', i + 1);
        if (end == -1) {
          b.write(r'\[');
        } else {
          var cls = seg.substring(i + 1, end);
          if (cls.startsWith('!')) cls = '^${cls.substring(1)}';
          b.write('[${cls.replaceAll(r'\', r'\\')}]');
          i = end;
        }
      } else {
        b.write(RegExp.escape(c));
      }
      i++;
    }
    b.write(r'$');
    return RegExp(b.toString(), caseSensitive: !caseInsensitive);
  }

  static bool _hasWild(String seg) => seg.contains(RegExp(r'[*?\[]'));

  static String _unesc(String seg) => seg.replaceAllMapped(RegExp(r'\[([*?\[])\]'), (m) => m[1]!);

  /// A small glob (`*`, `?`, `[...]`, `**`) over `/`-separated patterns.
  static List<String> glob(String pattern) {
    final p = _slash(pattern);
    final parts = p.split('/');
    String start;
    var idx = 0;
    if (p.startsWith('/')) {
      start = '/';
      idx = 1;
    } else if (RegExp(r'^[A-Za-z]:$').hasMatch(parts.first)) {
      start = '${parts.first}\\';
      idx = 1;
    } else {
      start = Directory.current.path;
    }
    final ci = Platform.isWindows || Platform.isMacOS;
    var current = <String>[start];
    for (; idx < parts.length; idx++) {
      final seg = parts[idx];
      if (seg.isEmpty || seg == '.') continue;
      final next = <String>[];
      final unescaped = _unesc(seg);
      if (seg == '**') {
        for (final c in current) {
          next.add(c);
          final d = Directory(c);
          if (!d.existsSync()) continue;
          try {
            for (final e in d.listSync(recursive: true, followLinks: false)) {
              if (e is Directory) next.add(e.path);
            }
          } on FileSystemException {
            continue;
          }
        }
      } else if (!_hasWild(seg.replaceAll(RegExp(r'\[[*?\[]\]'), ''))) {
        for (final c in current) {
          final cand = c.endsWith('/') || c.endsWith(r'\') ? '$c$unescaped' : '$c$_sep$unescaped';
          if (FileSystemEntity.typeSync(cand) != FileSystemEntityType.notFound) next.add(cand);
        }
      } else {
        final re = _segmentRegex(seg, ci);
        for (final c in current) {
          final d = Directory(c);
          if (!d.existsSync()) continue;
          try {
            for (final e in d.listSync(followLinks: false)) {
              final name = e.path.split(RegExp(r'[\\/]')).last;
              if (re.hasMatch(name)) next.add(e.path);
            }
          } on FileSystemException {
            continue;
          }
        }
      }
      current = next.toSet().toList();
      if (current.isEmpty) break;
    }
    current.sort();
    return current;
  }

  static String _norm(String p) {
    var s = p.replaceAll(r'\', '/');
    while (s.length > 1 && s.endsWith('/') && !RegExp(r'^[A-Za-z]:/$').hasMatch(s)) {
      s = s.substring(0, s.length - 1);
    }
    s = s.replaceAll(RegExp(r'/+'), '/');
    return Platform.isWindows ? s.toLowerCase() : s;
  }

  static String _native(String p) => Platform.isWindows ? p.replaceAll('/', r'\') : p;

  static (int, int) _stats(String path) {
    final type = FileSystemEntity.typeSync(path, followLinks: false);
    if (type == FileSystemEntityType.file) {
      try {
        return (1, File(path).lengthSync());
      } catch (_) {
        return (0, 0);
      }
    }
    var files = 0, size = 0;
    try {
      for (final e in Directory(path).listSync(recursive: true, followLinks: false)) {
        if (e is File) {
          files++;
          try {
            size += e.lengthSync();
          } catch (_) {}
        }
      }
    } on FileSystemException {
      // unreadable
    }
    return (files, size);
  }

  static bool _tooBroad(String path, LudContext ctx) {
    final n = _norm(path);
    final protected = <String>{
      for (final v in ctx.values.values)
        if (v.isNotEmpty) _norm(v),
      for (final r in ctx.roots) ...[_norm(r), _norm('$r/steamapps'), _norm('$r/steamapps/common')],
    };
    return protected.contains(n) || n == '/' || RegExp(r'^[a-z]:/?$', caseSensitive: false).hasMatch(n);
  }

  static String toPortable(String path, LudContext ctx, List<String> bases) {
    final norm = _slash(path);
    final values = Map<String, String>.from(ctx.values);
    if (bases.isNotEmpty) values['<base>'] = bases.first;
    for (final key in _portableOrder) {
      if (key == '<root>') {
        for (final root in ctx.roots) {
          final r = _slash(root).replaceAll(RegExp(r'/+$'), '');
          if (norm.toLowerCase().startsWith('${r.toLowerCase()}/')) return '<root>${norm.substring(r.length)}';
        }
        continue;
      }
      final val = values[key];
      if (val == null || val.isEmpty) continue;
      final v = _slash(val).replaceAll(RegExp(r'/+$'), '');
      if (norm == v || norm.toLowerCase().startsWith('${v.toLowerCase()}/')) return '$key${norm.substring(v.length)}';
    }
    return norm;
  }

  static String? fromPortable(String portable, LudContext ctx, List<String> bases) {
    final text = _slash(portable);
    final m = RegExp(r'^(<[A-Za-z]+>)(.*)$').firstMatch(text);
    if (m == null) {
      final abs = text.startsWith('/') || RegExp(r'^[A-Za-z]:/').hasMatch(text);
      return abs ? _native(text) : null;
    }
    final key = m.group(1)!, rest = m.group(2)!;
    final String val;
    if (key == '<base>') {
      val = bases.isNotEmpty ? bases.first : '';
    } else if (key == '<root>') {
      val = ctx.roots.isNotEmpty ? ctx.roots.first : '';
    } else {
      val = ctx.values[key] ?? '';
    }
    if (val.isEmpty) return null;
    return _native(_slash(val).replaceAll(RegExp(r'/+$'), '') + rest);
  }

  /// Every existing file/folder the manifest names for one game.
  static LudFound locate(int appid, Map entry, LudContext ctx, LudOptions o,
      {Map<int, String> installdirs = const {}, List<String> skip = const []}) {
    final (names, bases) = baseDirs(appid, entry, ctx, installdirs);
    final found = LudFound(appid, '${entry['name'] ?? 'App $appid'}');
    final seen = {for (final s in skip) _norm(s)};
    final locs = <LudLocation>[];
    for (final raw in (entry['files'] as List? ?? const [])) {
      if (raw is! List || raw.isEmpty) continue;
      var template = '${raw[0]}';
      final tags = raw.length > 1 ? (raw[1] as List).map((t) => '$t').toList() : <String>[];
      final whens = raw.length > 2 ? raw[2] as List : const [];
      if (template.startsWith('./') || template.startsWith('../')) continue;
      if (!wantedTags(tags, o) || !applies(whens, ctx.os, o)) continue;
      template = template.replaceAll('<storeGameId>', '$appid');
      for (final pattern in _expand(template, ctx, names, bases)) {
        for (final hit in glob(pattern)) {
          final n = _norm(hit);
          if (seen.contains(n) || seen.any((s) => n.startsWith('$s/'))) continue;
          final type = FileSystemEntity.typeSync(hit);
          if (type == FileSystemEntityType.notFound || _tooBroad(hit, ctx)) continue;
          seen.add(n);
          final kind = type == FileSystemEntityType.directory ? 'dir' : 'file';
          final (files, size) = _stats(hit);
          if (kind == 'dir' && files == 0) continue;
          locs.add(LudLocation(_native(hit), toPortable(hit, ctx, bases), kind, files: files, size: size, tags: tags));
        }
      }
    }
    if (ctx.os == 'windows' && ctx.prefix.isEmpty) {
      for (final raw in (entry['registry'] as List? ?? const [])) {
        if (raw is! List || raw.isEmpty) continue;
        final tags = raw.length > 1 ? (raw[1] as List).map((t) => '$t').toList() : <String>[];
        final whens = raw.length > 2 ? raw[2] as List : const [];
        if (wantedTags(tags, o) && applies(whens, 'windows', o)) found.registry.add(LudRegistryKey('${raw[0]}', tags));
      }
    }
    locs.sort((a, b) => a.path.length.compareTo(b.path.length));
    for (final l in locs) {
      final p = _norm(l.path);
      if (found.locations.any((x) => x.kind == 'dir' && (p == _norm(x.path) || p.startsWith('${_norm(x.path)}/')))) continue;
      found.locations.add(l);
    }
    found.locations.sort((a, b) => a.path.toLowerCase().compareTo(b.path.toLowerCase()));
    return found;
  }

  static Map<int, String> installdirsOf(List<String> steamRoots) {
    final out = <int, String>{};
    final idRe = RegExp(r'"appid"\s+"(\d+)"', caseSensitive: false);
    final dirRe = RegExp(r'"installdir"\s+"([^"]+)"', caseSensitive: false);
    for (final root in steamRoots) {
      final d = Directory(_join([root, 'steamapps']));
      if (!d.existsSync()) continue;
      try {
        for (final e in d.listSync()) {
          final name = e.path.split(RegExp(r'[\\/]')).last;
          if (e is! File || !name.startsWith('appmanifest_') || !name.endsWith('.acf')) continue;
          final text = e.readAsStringSync();
          final a = idRe.firstMatch(text), dd = dirRe.firstMatch(text);
          if (a != null && dd != null) out[int.parse(a.group(1)!)] = dd.group(1)!;
        }
      } catch (_) {
        continue;
      }
    }
    return out;
  }

  /// A recorded location → its place on this PC (null = skip), as in the Python app.
  static String? Function(Map) resolver(int appid, LudManifest? manifest,
      {List<String> steamRoots = const [], List<String> extraRoots = const [], int account = 0,
      Map<int, String> installdirs = const {}, String? os, Map<String, String>? env, String? home}) {
    final ctx = systemContext(steamRoots, extraRoots, account: account, os: os, env: env, home: home);
    final entry = manifest?.get(appid) ?? {'name': '', 'dirs': []};
    final (_, bases) = baseDirs(appid, entry, ctx, installdirs);
    return (Map loc) {
      final portable = '${loc['portable'] ?? ''}';
      if (portable.startsWith('<proton>')) {
        for (final root in steamRoots) {
          final p = protonContext(root, appid, account: account);
          if (p == null) continue;
          final (_, pb) = baseDirs(appid, entry, p, installdirs);
          final place = fromPortable(portable.substring(8), p, pb);
          if (place != null) return place;
        }
        return null;
      }
      final place = portable.isNotEmpty ? fromPortable(portable, ctx, bases) : null;
      if (place != null) return place;
      final orig = '${loc['original'] ?? ''}';
      final winPath = RegExp(r'^[A-Za-z]:[\\/]').hasMatch(orig);
      final abs = winPath || orig.startsWith('/');
      if (orig.isNotEmpty && abs && winPath == (ctx.os == 'windows')) return orig;
      return null;
    };
  }
}

/// The boiled-down manifest in the cache database (`<cache dir>/steam_cache.db`).
class LudManifest {
  LudManifest(this.cacheDir) : path = '$cacheDir${Platform.pathSeparator}$kLudDoc.json';
  final String cacheDir;
  final String path;
  Map<int, Map<String, dynamic>>? _games;
  Map<String, dynamic> _meta = {};

  void _load() {
    if (_games != null) return;
    final games = <int, Map<String, dynamic>>{};
    var meta = <String, dynamic>{};
    try {
      final doc = CacheStore.load(path);
      if (doc != null && doc['format'] == kLudFormat) {
        final g = doc['games'];
        if (g is Map) {
          for (final e in g.entries) {
            final id = int.tryParse('${e.key}');
            if (id != null && e.value is Map) games[id] = Map<String, dynamic>.from(e.value as Map);
          }
        }
        meta = {for (final e in doc.entries) if (e.key != 'games') e.key: e.value};
      }
    } catch (_) {
      // a broken cache simply means "not downloaded yet"
    }
    _games = games;
    _meta = meta;
  }

  void reload() {
    _games = null;
    _load();
  }

  int get count {
    _load();
    return _games!.length;
  }

  double get fetched {
    _load();
    return (_meta['fetched'] as num?)?.toDouble() ?? 0;
  }

  double get checked {
    _load();
    return (_meta['checked'] as num?)?.toDouble() ?? 0;
  }

  String get etag {
    _load();
    return '${_meta['etag'] ?? ''}';
  }

  Map<String, dynamic>? get(int appid) {
    _load();
    return _games![appid];
  }

  bool due({double? now, int days = kLudAutoDays}) {
    final t = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    return count == 0 || t - checked >= days * 86400;
  }

  /// Download a new manifest when there is one (ETag). Never empties a filled cache on errors.
  Future<LudFetchResult> update(String url,
      {bool force = false, double? now, Future<(int, String, String)> Function(String, String)? fetcher}) async {
    final t = now ?? DateTime.now().millisecondsSinceEpoch / 1000;
    _load();
    final tag = force || _games!.isEmpty ? '' : etag;
    (int, String, String) r;
    try {
      r = await (fetcher ?? Ludusavi.fetch)(url, tag);
    } catch (e) {
      return LudFetchResult(false, games: count, etag: tag, detail: '$e', error: true);
    }
    final (status, newEtag, body) = r;
    if (status == 304) {
      _meta['checked'] = t;
      CacheStore.save(path, {..._meta, 'games': {for (final e in _games!.entries) '${e.key}': e.value}});
      return LudFetchResult(false, games: count, etag: tag);
    }
    if (status != 200) return LudFetchResult(false, games: count, etag: tag, detail: 'HTTP $status', error: true);
    Map<int, Map<String, dynamic>> games;
    try {
      games = Ludusavi.parseManifest(body);
    } catch (e) {
      return LudFetchResult(false, games: count, etag: tag, detail: 'parse error: $e', error: true);
    }
    if (games.isEmpty) return LudFetchResult(false, games: count, etag: tag, detail: 'empty manifest', error: true);
    CacheStore.save(path, Ludusavi.toDoc(games, newEtag, url, t));
    reload();
    return LudFetchResult(true, games: games.length, etag: newEtag);
  }

  int importText(String text, {double? now}) {
    final games = Ludusavi.parseManifest(text);
    if (games.isNotEmpty) {
      CacheStore.save(path, Ludusavi.toDoc(games, '', 'file', now ?? DateTime.now().millisecondsSinceEpoch / 1000));
      reload();
    }
    return games.length;
  }

  /// Ludusavi places of `appids` on this PC (and inside Proton prefixes on Linux).
  List<LudFound> find(Iterable<int> appids, LudOptions o,
      {required List<String> steamRoots,
      Map<int, String> installdirs = const {},
      int account = 0,
      String Function(int)? names,
      List<String> skip = const [],
      void Function(int, int)? progress,
      LudContext? context}) {
    final ctx = context ?? Ludusavi.systemContext(steamRoots, o.extraRoots, account: account);
    final out = <LudFound>[];
    final ids = appids.where((a) => get(a) != null).toList();
    for (var i = 0; i < ids.length; i++) {
      final appid = ids[i];
      final entry = get(appid)!;
      final f = Ludusavi.locate(appid, entry, ctx, o, installdirs: installdirs, skip: skip);
      if (o.proton && ctx.os == 'linux') {
        for (final root in steamRoots) {
          final p = Ludusavi.protonContext(root, appid, account: account);
          if (p == null) continue;
          final more = Ludusavi.locate(appid, entry, p, o,
              installdirs: installdirs, skip: [...skip, ...f.locations.map((l) => l.path)]);
          for (final l in more.locations) {
            if (l.portable.startsWith('<')) l.portable = '<proton>${l.portable}';
          }
          f.locations.addAll(more.locations);
        }
      }
      if (names != null) {
        final label = names(appid);
        if (label.isNotEmpty && !label.startsWith('App ')) f.name = label;
      }
      if (f.locations.isNotEmpty || f.registry.isNotEmpty) out.add(f);
      if (progress != null && (i % 50 == 0 || i == ids.length - 1)) progress(i + 1, ids.length);
    }
    return out;
  }
}
