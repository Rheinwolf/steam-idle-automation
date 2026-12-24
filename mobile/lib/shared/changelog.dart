import 'dart:convert';

/// Where the project lies on GitHub.
const String kRepo = 'Rheinwolf/steam-idle-automation';

/// Compares version numbers like `4.7.1` or `v4.7.1`.
class Versions {
  Versions._();
  static final _number = RegExp(r'(\d+)\.(\d+)(?:\.(\d+))?');

  static List<int> parse(String text) {
    final m = _number.firstMatch(text);
    return m == null ? const [0, 0, 0] : [int.parse(m.group(1)!), int.parse(m.group(2)!), int.parse(m.group(3) ?? '0')];
  }

  static int compare(String one, String other) {
    final a = parse(one), b = parse(other);
    for (var i = 0; i < 3; i++) {
      if (a[i] != b[i]) return a[i] - b[i];
    }
    return 0;
  }

  static bool isNewer(String latest, String current) => compare(latest, current) > 0;
}

/// One version. [parts] = (program, Markdown text); empty: nothing changed in what is shown.
class LogEntry {
  const LogEntry(this.version, [this.date = '', this.parts = const []]);
  final String version;
  final String date;
  final List<(String, String)> parts;
}

/// Reads the change logs of the project (`CHANGELOG*.md` and their translations).
///
/// Same rules as `src/steam_idle/changelog.py`, both are checked against `tests/fixtures/shared/changelog.json`.
class ChangeLogs {
  ChangeLogs._();

  static const shared = 'shared';
  static const files = {
    shared: 'CHANGELOG.md',
    'python': 'CHANGELOG-Python.md',
    'flutter': 'CHANGELOG-Flutter.md',
    'mobile': 'CHANGELOG-Mobile.md',
  };

  /// Who a part concerns, '' = says nothing; [t] looks up `app_desktop` and `app_phone`.
  static String title(String kind, String version, String Function(String key) t) {
    final desktop = t('app_desktop'), phone = t('app_phone');
    return switch (kind) {
      'python' => '🖥️ $desktop',
      'flutter' => '🎯 $desktop (Flutter)',
      'mobile' => '📱 $phone',
      _ => Versions.isNewer(version, '4.7.0') ? '✨ $desktop + $phone' : '',
    };
  }
  static const languages = [
    'de', 'fr', 'es', 'it', 'pt-BR', 'nl', 'pl', 'ru', 'uk', 'tr', 'ja', 'zh-CN', 'zh-TW', 'ko', 'ar', 'hi', //
  ];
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
      {String own = 'mobile', bool others = false, bool tests = false}) {
    final logs = {for (final kind in files.keys) kind: parse(texts[kind] ?? '')};
    final shown = [shared, own, if (others) ...files.keys.where((k) => k != shared && k != own)];
    final versions = {
      for (final log in logs.values)
        for (final v in log.keys)
          if (!Versions.isNewer(v, upto)) v,
    }.toList()
      ..sort((a, b) => Versions.compare(b, a));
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

  /// Every word of the search is somewhere in this version.
  static bool matches(LogEntry e, String words) {
    final text = [e.version, e.date, for (final p in e.parts) p.$2].join(' ').toLowerCase();
    return words.toLowerCase().split(RegExp(r'\s+')).every(text.contains);
  }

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
