import 'dart:convert';
import 'dart:io';
import 'dart:typed_data' show BytesBuilder;

import 'package:path_provider/path_provider.dart';
import 'package:steam_idle_preview/core/changelog.dart' show ChangeLogs;
import 'package:steam_idle_preview/core/updater.dart' show AppUpdater;

/// What lies on this phone: the files by path, their ETags and which versions are not finished yet.
class LogCache {
  LogCache({Map<String, String>? files, Map<String, String>? tags, this.unfinished = const {}})
      : files = files ?? {}, tags = tags ?? {};
  final Map<String, String> files, tags;
  Set<String> unfinished;

  factory LogCache.fromJson(Object? j) {
    Map<String, String> texts(Object? m) => {if (m is Map) for (final e in m.entries) if (e.value is String) '${e.key}': e.value as String};
    return j is! Map
        ? LogCache()
        : LogCache(files: texts(j['files']), tags: texts(j['tags']), unfinished: {if (j['unfinished'] case final List l) for (final v in l) '$v'});
  }
  Map<String, Object> toJson() => {'files': files, 'tags': tags, 'unfinished': unfinished.toList()};

  /// The texts to show in [language], English where there is no translation.
  (Map<String, String>, bool) texts(String language) {
    final out = <String, String>{};
    var english = false;
    for (final kind in ChangeLogs.files.keys) {
      final own = files[ChangeLogs.filePath(kind, language)] ?? '', en = files[ChangeLogs.filePath(kind, 'en')] ?? '';
      if (own.isEmpty && en.isEmpty) continue;
      out[kind] = own.isEmpty ? en : own;
      if (own.isEmpty) english = true;
    }
    return (out, english);
  }
}

typedef LogAnswer = ({int code, String tag, String body});

/// Fetches the change log from GitHub (v4.6.8). Nothing about the user or the PC is sent along.
/// Reading and showing it is shared with the PC app ([ChangeLogs]); this is only the copy on the phone.
class LogLoader {
  LogLoader({this.file, Future<LogAnswer> Function(String url, String tag)? fetch}) : _fetch = fetch ?? _web;
  File? file;
  final Future<LogAnswer> Function(String url, String tag) _fetch;

  /// Tests put their own here.
  static LogLoader Function() create = LogLoader.new;

  Future<File?> _place() async {
    try {
      return file ??= File('${(await getApplicationSupportDirectory()).path}/changelog.json');
    } on Object {
      return null; // then it is loaded again next time
    }
  }

  Future<LogCache> stored() async {
    try {
      return LogCache.fromJson(jsonDecode(await (await _place())!.readAsString()));
    } on Object {
      return LogCache();
    }
  }

  /// The newest texts. The second value: at least one file could not be fetched; what was there stays.
  Future<(LogCache, bool)> load(String language, {required bool others}) async {
    final cache = await stored();
    var offline = false;
    for (final kind in ChangeLogs.files.keys) {
      if (!others && kind != ChangeLogs.shared && kind != 'mobile') continue;
      for (final path in {ChangeLogs.filePath(kind, language), ChangeLogs.filePath(kind, 'en')}) {
        try {
          final got = await _fetch('https://raw.githubusercontent.com/${AppUpdater.repo}/main/$path',
              cache.files.containsKey(path) ? cache.tags[path] ?? '' : '');
          if (got.code == 404) {
            cache.files.remove(path);
            cache.tags.remove(path);
            continue; // no translation: the English one
          }
          if (got.code == 200) {
            cache.files[path] = got.body;
            cache.tags[path] = got.tag;
          } else if (got.code != 304) {
            offline = true;
          }
        } on Object {
          offline = true;
        }
        break;
      }
    }
    if (!offline) {
      try {
        // A "pre-release" on GitHub is still being built. Without an answer the marks stay as they were.
        final got = await _fetch('https://api.github.com/repos/${AppUpdater.repo}/releases?per_page=20', '');
        if (got.code == 200) {
          cache.unfinished = {
            for (final r in jsonDecode(got.body) as List)
              if (r is Map && r['prerelease'] == true) '${r['tag_name']}'.replaceFirst(RegExp('^v'), ''),
          };
        }
      } on Object {
        // no marks
      }
    }
    try {
      await (await _place())!.writeAsString(jsonEncode(cache.toJson()), flush: true);
    } on Object {
      // only loaded again next time
    }
    return (cache, offline);
  }

  static Future<LogAnswer> _web(String url, String tag) async {
    const wait = Duration(seconds: 12);
    final http = HttpClient()..connectionTimeout = wait;
    try {
      final req = await http.getUrl(Uri.parse(url));
      if (tag.isNotEmpty) req.headers.set(HttpHeaders.ifNoneMatchHeader, tag);
      final resp = await req.close().timeout(wait);
      final bytes = BytesBuilder(copy: false);
      await for (final chunk in resp.timeout(wait)) {
        bytes.add(chunk);
        if (bytes.length > ChangeLogs.maxBytes) throw const HttpException('change log too large');
      }
      return (code: resp.statusCode, tag: resp.headers.value(HttpHeaders.etagHeader) ?? '', body: utf8.decode(bytes.takeBytes(), allowMalformed: true));
    } finally {
      http.close(force: true);
    }
  }
}
