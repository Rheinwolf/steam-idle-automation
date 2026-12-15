import 'dart:io';

/// 3-level continuous debug logger matching v1.2.1's `debug_log.py`:
/// - `off`: writes nothing to disk
/// - `important`: writes INFO / WARN / ERROR continuously to `steam_idle.log`
/// - `all`: writes EVERYTHING incl. DEBUG traces continuously to `steam_idle.log`
///
/// Appends blank-line session dividers on every restart and automatically redacts
/// registered secrets (API keys, `sessionid`, `steamLoginSecure`).
class DebugLogger {
  DebugLogger._();

  static final DebugLogger instance = DebugLogger._();

  static const String levelOff = 'off';
  static const String levelImportant = 'important';
  static const String levelAll = 'all';

  String _level = levelImportant;
  File? _file;
  final Set<String> _secrets = {};
  final List<String> _recentLines = [];
  void Function(String line)? onLine;

  String get level => _level;
  File? get file => _file;
  List<String> get recentLines => List.unmodifiable(_recentLines);

  static String normalizeLevel(String? raw) {
    final s = (raw ?? '').trim().toLowerCase();
    if (s == levelOff || s == levelImportant || s == levelAll) return s;
    return levelImportant;
  }

  void setSecrets(Iterable<String> values) {
    _secrets.clear();
    for (final v in values) {
      final t = v.trim();
      if (t.length >= 6) _secrets.add(t);
    }
  }

  String redact(String text) {
    var out = text;
    for (final s in _secrets) {
      out = out.replaceAll(s, '[REDACTED]');
    }
    // Pattern-based safeguard for Steam Web API keys & cookie tokens
    out = out.replaceAll(RegExp(r'steamLoginSecure=[^;\s]+', caseSensitive: false), 'steamLoginSecure=[REDACTED]');
    out = out.replaceAll(RegExp(r'sessionid=[^;\s]+', caseSensitive: false), 'sessionid=[REDACTED]');
    out = out.replaceAll(RegExp(r'([?&]key=)[0-9A-Fa-f]{16,}'), r'$1[REDACTED]');
    return out;
  }

  Future<void> configure({
    required String logFilePath,
    required String level,
    required String appVersion,
    bool startSession = true,
  }) async {
    _level = normalizeLevel(level);
    _file = logFilePath.isNotEmpty ? File(logFilePath) : null;
    if (_level == levelOff || _file == null || !startSession) return;

    try {
      final dir = _file!.parent;
      if (!await dir.exists()) {
        await dir.create(recursive: true);
      }
      final exists = await _file!.exists();
      final prefix = exists ? '\n\n\n' : '';
      final ts = DateTime.now().toIso8601String();
      final header =
          '$prefix================ Steam Idle Automation v$appVersion ($ts) | level=$_level ================\n';
      await _file!.writeAsString(header, mode: FileMode.append, flush: true);
    } catch (_) {}
  }

  void setLevel(String newLevel) {
    _level = normalizeLevel(newLevel);
  }

  void info(String tag, String message) => _write('INFO', tag, message);
  void warn(String tag, String message) => _write('WARN', tag, message);
  void error(String tag, String message) => _write('ERROR', tag, message);
  void debug(String tag, String message) {
    if (_level == levelAll) {
      _write('DEBUG', tag, message);
    }
  }

  void _write(String severity, String tag, String message) {
    final now = DateTime.now();
    final ts =
        '${now.hour.toString().padLeft(2, '0')}:${now.minute.toString().padLeft(2, '0')}:${now.second.toString().padLeft(2, '0')}';
    final clean = redact(message);
    final line = '[$ts] [$severity/$tag] $clean';

    _recentLines.insert(0, line);
    if (_recentLines.length > 600) {
      _recentLines.removeLast();
    }
    onLine?.call(line);

    if (_level == levelOff || _file == null) return;
    try {
      _file!.writeAsStringSync('$line\n', mode: FileMode.append, flush: false);
    } catch (_) {}
  }

  Future<void> clearFile() async {
    _recentLines.clear();
    if (_file != null && await _file!.exists()) {
      try {
        await _file!.writeAsString('');
      } catch (_) {}
    }
  }

  Future<String> fileSizeLabel() async {
    if (_file == null || !await _file!.exists()) return '0 B';
    try {
      final bytes = await _file!.length();
      if (bytes < 1024) return '$bytes B';
      if (bytes < 1024 * 1024) return '${(bytes / 1024).toStringAsFixed(1)} KB';
      return '${(bytes / (1024 * 1024)).toStringAsFixed(2)} MB';
    } catch (_) {
      return '0 B';
    }
  }
}
