import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'cache_store.dart';
import 'debug_log.dart';
import 'updater.dart';

/// One version. [parts] = (program, Markdown text); empty: nothing changed in what is shown.
class LogEntry {
  const LogEntry(this.version, [this.date = '', this.parts = const []]);
  final String version;
  final String date;
  final List<(String, String)> parts;
}

/// What the window shows. [english]: at least one text has no translation; [offline]: GitHub was not reachable.
class ChangeLog {
  const ChangeLog({this.entries = const [], this.english = false, this.offline = false});
  final List<LogEntry> entries;
  final bool english;
  final bool offline;
}

/// Reads one address: the HTTP status and the text. Throws without a connection.
typedef LogFetch = Future<(int, String)> Function(String url);

/// The change log inside the program (v4.1.4): every version, in the language of the program.
///
/// The change logs lie translated in the repository (`docs/i18n/<language>/CHANGELOG*.md`). They are
/// read from the tag of the version in question, kept in the cache folder (shared with the Python app)
/// and put together here. Same rules as `src/steam_idle/changelog.py`, both are checked against
/// `tests/fixtures/shared/changelog.json`.
class ChangeLogs {
  ChangeLogs._();

  static const shared = 'shared';
  static const own = 'flutter';
  static const files = {
    shared: 'CHANGELOG.md',
    'python': 'CHANGELOG-Python.md',
    'flutter': 'CHANGELOG-Flutter.md',
    'mobile': 'CHANGELOG-Mobile.md',
  };
  static const names = {'python': '🐍 Python', 'flutter': '🎯 Flutter', 'mobile': '📱 Android + iPhone'};
  static const languages = [
    'de', 'fr', 'es', 'it', 'pt-BR', 'nl', 'pl', 'ru', 'uk', 'tr', 'ja', 'zh-CN', 'zh-TW', 'ko', 'ar', 'hi', //
  ];
  static const cacheFile = 'changelog_cache.json';
  static const maxBytes = 4 * 1024 * 1024;

  static final _head = RegExp(r'^## \[(\d{1,9}\.\d{1,9}\.\d{1,9})\](.*)$');
  static final _date = RegExp(r'\d{4}-\d{2}-\d{2}');
  static final _tests = RegExp(r'^- \*\*[^*]{1,30}\*\*\s*[:：]?\s*\+\d'); // "- **Tests:** +22 (`test/…`)"
  static final _link = RegExp(r'\[([^\]]+)\]\(([^)\s]+)\)');
  static final _inline = RegExp(r'\*\*(.+?)\*\*|`([^`]+)`|\*([^*\s][^*]*)\*');
  static final _heading = RegExp(r'^(#{1,6}) +(.*)$');
  static final _item = RegExp(r'^\s*[-*] +(.*)$');

  static String filePath(String kind, String language) =>
      languages.contains(language) ? 'docs/i18n/$language/${files[kind]}' : files[kind]!;

  static String url(String version, String path) =>
      'https://raw.githubusercontent.com/${AppUpdater.repo}/v$version/$path';

  // -- read ----------------------------------------------------------------------------------
  /// `version -> (date, text)` of one change log.
  static Map<String, (String, String)> parse(String text) {
    final out = <String, (String, String)>{};
    var version = '', date = '';
    var lines = <String>[];
    for (final line in [...const LineSplitter().convert(text), '## [0.0.0]']) {
      final head = _head.firstMatch(line);
      if (head == null) {
        lines.add(line);
        continue;
      }
      if (version.isNotEmpty) out.putIfAbsent(version, () => (date, lines.join('\n').trim()));
      version = head.group(1)!;
      date = _date.firstMatch(head.group(2)!)?.group(0) ?? '';
      lines = [];
    }
    return out;
  }

  /// Without the sentence that only points to the shared log and, unless wanted, without the test lines.
  static String tidy(String text, {bool tests = false}) => const LineSplitter()
      .convert(text)
      .where((l) =>
          !(l.contains('](CHANGELOG.md)') && !l.startsWith(RegExp('[-# ]'))) && (tests || !_tests.hasMatch(l)))
      .join('\n')
      .trim()
      .replaceAllMapped(_link, (m) => m.group(2)!.startsWith('https://') ? m.group(0)! : m.group(1)!);

  /// All versions up to [upto], newest first. A version that only changed another program stays in, without text.
  static List<LogEntry> build(Map<String, String> texts, String upto,
      {String own = own, bool others = false, bool tests = false}) {
    final logs = {for (final kind in files.keys) kind: parse(texts[kind] ?? '')};
    final shown = [shared, own, if (others) ...files.keys.where((k) => k != shared && k != own)];
    final versions = {
      for (final log in logs.values)
        for (final v in log.keys)
          if (!AppUpdater.isNewer(v, upto)) v,
    }.toList()
      ..sort((a, b) => AppUpdater.compare(b, a));
    return [
      for (final v in versions)
        LogEntry(
          v,
          logs.values.map((log) => log[v]?.$1 ?? '').firstWhere((d) => d.isNotEmpty, orElse: () => ''),
          [
            for (final kind in shown)
              if (tidy(logs[kind]![v]?.$2 ?? '', tests: tests) case final text when text.isNotEmpty) (kind, text),
          ],
        ),
    ];
  }

  /// Adds versions the files do not have (offline copy) from the English release texts.
  static List<LogEntry> withReleases(List<LogEntry> entries, List<UpdateInfo> releases, String upto) {
    final known = {for (final e in entries) e.version};
    return [
      ...entries,
      for (final r in releases)
        if (!known.contains(r.version) && r.notes.isNotEmpty && !AppUpdater.isNewer(r.version, upto))
          LogEntry(r.version, r.published.split('T').first, [(shared, tidy(r.notes))]),
    ]..sort((a, b) => AppUpdater.compare(b.version, a.version));
  }

  /// How far the window reaches: up to the newest version there is, also one that is still being built.
  static String newest(Iterable<UpdateInfo> releases, String upto) =>
      releases.fold(upto, (best, r) => AppUpdater.isNewer(r.version, best) ? r.version : best);

  /// What stands behind a version: new, installed, and "(Preview)" as long as it is not finished (v4.6.3).
  static String mark(String version, Iterable<UpdateInfo> releases, String installed, String Function(String key) t) {
    final word = AppUpdater.isNewer(version, installed)
        ? t('upd_log_is_new')
        : version == installed
            ? t('upd_log_installed')
            : '';
    final waits = releases.any((r) => r.version == version && r.unfinished);
    final all = [if (word.isNotEmpty) word, if (waits) '(${t('upd_log_preview')})'].join(' ');
    return all.isEmpty ? '' : '  ·  $all';
  }

  // -- load ----------------------------------------------------------------------------------
  static Future<(int, String)> _fetch(String url) async {
    final http = HttpClient()..connectionTimeout = const Duration(seconds: 12);
    try {
      final req = await http.getUrl(Uri.parse(url));
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter');
      final resp = await req.close().timeout(const Duration(seconds: 12));
      final bytes = BytesBuilder(copy: false);
      await for (final chunk in resp.timeout(const Duration(seconds: 12))) {
        bytes.add(chunk);
        if (bytes.length > maxBytes) throw const HttpException('change log too large');
      }
      return (resp.statusCode, resp.statusCode == 200 ? utf8.decode(bytes.takeBytes()) : '');
    } finally {
      http.close(force: true);
    }
  }

  static String _language(Map<String, Object> options, String appLanguage) {
    final wish = '${options['update_log_language'] ?? ''}';
    return wish.isEmpty ? appLanguage : wish;
  }

  /// v4.5.6: puts the whole change log into the cache now, not only when somebody opens it.
  static Future<void> keep(Map<String, Object> options, String version, String appLanguage, String cachePath,
      {LogFetch? fetch}) async {
    try {
      await load(version, _language(options, appLanguage), cachePath, fetch: fetch);
    } catch (e) {
      DebugLogger.instance.warn('update', 'change log not kept: $e');
    }
  }

  /// The texts in `steam_cache.db` (an old `changelog_cache.json` is taken over once). No version: "Refresh" in the
  /// cache table marked them old, they are still good to read.
  static (String, Map<String, String>) _readCache(String cachePath) {
    Map<String, dynamic> data = const {};
    try {
      data = CacheStore.load(cachePath) ?? const {};
    } catch (e) {
      DebugLogger.instance.warn('update', 'change log not read from the cache: $e');
    }
    return (
      data['fetched'] == 0 ? '' : '${data['version'] ?? ''}',
      {
        if (data['files'] case final Map m)
          for (final e in m.entries)
            if (e.value is String) '${e.key}': e.value as String,
      },
    );
  }

  /// What the cache holds, at once and without the internet; null: nothing yet.
  static Future<ChangeLog?> stored(Map<String, Object> options, String version, String appLanguage, String cachePath,
      {List<UpdateInfo> releases = const []}) async {
    final (_, old) = _readCache(cachePath);
    final language = _language(options, appLanguage), texts = <String, String>{};
    for (final kind in files.keys) {
      final text = [old[filePath(kind, language)], old[filePath(kind, 'en')]]
          .whereType<String>()
          .where((t) => t.isNotEmpty)
          .firstOrNull;
      if (text != null) texts[kind] = text;
    }
    if (texts.isEmpty) return null;
    return _log(options, version, language, (texts: texts, english: false, offline: false), releases);
  }

  /// The four change logs as of [version]: from the cache, else from GitHub.
  static Future<({Map<String, String> texts, bool english, bool offline})> load(
      String version, String language, String cachePath,
      {LogFetch? fetch}) async {
    final (oldVersion, old) = _readCache(cachePath);
    // Newer files hold the older versions too.
    final current = oldVersion.isNotEmpty && !AppUpdater.isNewer(version, oldVersion);
    final kept = current ? Map.of(old) : <String, String>{};
    final texts = <String, String>{};
    var english = false, offline = false, changed = !current;
    for (final kind in files.keys) {
      final wanted = filePath(kind, language);
      for (final path in {wanted, filePath(kind, 'en')}) {
        if (!kept.containsKey(path) && !offline) {
          try {
            final (status, text) = await (fetch ?? _fetch)(url(version, path));
            if (status == 200) {
              kept[path] = text;
              changed = true;
            } else {
              DebugLogger.instance.info('update', 'change log $path of v$version: HTTP $status');
              if (status == 404) {
                kept[path] = ''; // there is none in this version: do not ask again
                changed = true;
              }
            }
          } catch (e) {
            DebugLogger.instance.warn('update', 'change log not loaded: $e');
            offline = true;
          }
        }
        final text = kept[path] ?? (offline ? old[path] : null);
        if (text != null && text.isNotEmpty) {
          texts[kind] = text;
          english = english || path != wanted;
          break;
        }
      }
    }
    if (!offline && kept.isNotEmpty && changed) {
      try {
        CacheStore.save(cachePath, {
          'version': current ? oldVersion : version,
          'files': kept,
          'fetched': DateTime.now().millisecondsSinceEpoch ~/ 1000,
        });
      } catch (e) {
        DebugLogger.instance.warn('update', 'change log not kept: $e'); // only loaded again next time
      }
    }
    return (texts: texts, english: english, offline: offline);
  }

  /// Everything the window shows, with the person's options.
  static Future<ChangeLog> read(Map<String, Object> options, String version, String appLanguage, String cachePath,
      {List<UpdateInfo> releases = const [], LogFetch? fetch}) async {
    final language = _language(options, appLanguage);
    return _log(options, version, language, await load(version, language, cachePath, fetch: fetch), releases);
  }

  static ChangeLog _log(Map<String, Object> options, String version, String language,
      ({Map<String, String> texts, bool english, bool offline}) got, List<UpdateInfo> releases) {
    final entries = build(got.texts, version,
        others: options['update_log_others'] == true, tests: options['update_log_tests'] == true);
    final full = withReleases(entries, releases, version);
    return ChangeLog(
        entries: full,
        english: got.english || (full.length > entries.length && languages.contains(language)),
        offline: got.offline);
  }

  // -- show ----------------------------------------------------------------------------------
  /// Every word of the search is somewhere in this version.
  static bool matches(LogEntry e, String words) {
    final text = [e.version, e.date, for (final p in e.parts) p.$2].join(' ').toLowerCase();
    return words.toLowerCase().split(RegExp(r'\s+')).every(text.contains);
  }

  /// The versions one below the other; [nothing] = text for a version without changes here.
  static String markdown(Iterable<LogEntry> entries, String nothing) => [
        for (final e in entries) ...[
          '## v${e.version}${e.date.isEmpty ? '' : ' · ${e.date}'}',
          for (final (kind, text) in e.parts) ...[
            if (kind != shared) '### ${names[kind]}',
            text.replaceAll(RegExp(r'^#{1,6} ', multiLine: true), '#### '),
          ],
          if (e.parts.isEmpty) nothing,
        ],
      ].join('\n\n');

  /// Markdown as `(kind, [(text, style)])`: `h2` version, `h3` program, `h4` heading, `li` item, `p` text;
  /// style: `''`, `b`, `code`, `i`.
  static List<(String, List<(String, String)>)> lines(String text) {
    final out = <(String, List<(String, String)>)>[];
    for (final raw in const LineSplitter().convert(text)) {
      final line = raw.replaceAllMapped(_link, (m) => m.group(1)!).trimRight();
      if (line.trim().isEmpty) continue;
      final head = _heading.firstMatch(line), item = _item.firstMatch(line);
      final kind = head != null ? 'h${head.group(1)!.length.clamp(2, 4)}' : (item != null ? 'li' : 'p');
      final body = head?.group(2) ?? item?.group(1) ?? line.trim();
      final spans = <(String, String)>[];
      var pos = 0;
      for (final m in _inline.allMatches(body)) {
        if (m.start > pos) spans.add((body.substring(pos, m.start), ''));
        spans.add((
          m.group(1) ?? m.group(2) ?? m.group(3)!,
          m.group(1) != null ? 'b' : (m.group(2) != null ? 'code' : 'i'),
        ));
        pos = m.end;
      }
      if (pos < body.length) spans.add((body.substring(pos), ''));
      out.add((kind, spans));
    }
    return out;
  }
}
