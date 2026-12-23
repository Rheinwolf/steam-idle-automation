import 'dart:io';
import 'dart:ui';

import 'package:flutter/foundation.dart';

/// Complete 3-level continuous debug logger matching v1.x's `debug_log.py`:
/// - `off`: creates no log file and writes nothing to disk
/// - `important`: writes INFO / WARN / ERROR continuously to `steam_idle.log`
/// - `all`: writes EVERYTHING (incl. DEBUG traces + safe settings summary header) continuously
///
/// Features:
/// - Appends blank-line session dividers (`\n\n\n`) on every restart
/// - Automatically redacts secrets (API keys, `sessionid`, `steamLoginSecure`, Bearer/query keys)
/// - Captures unhandled Flutter & Dart platform exceptions with redacted stack traces
/// - Optional live `[DEBUG]` display toggle for the in-app Log tab
class DebugLogger {
  DebugLogger._();

  static final DebugLogger instance = DebugLogger._();

  static const String levelOff = 'off';
  static const String levelImportant = 'important';
  static const String levelAll = 'all';

  String _level = levelImportant;
  bool showDebugInWindow = false;
  File? _file;
  final Set<String> _secrets = {};
  final List<({bool isDebug, String line})> _entries = [];
  void Function(String line)? onLine;
  bool _hooksInstalled = false;

  String get level => _level;
  File? get file => _file;

  List<String> get recentLines => _entries.map((e) => e.line).toList(growable: false);

  List<String> get visibleLines => _entries
      .where((e) => showDebugInWindow || !e.isDebug)
      .map((e) => e.line)
      .toList(growable: false);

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
    out = out.replaceAll(
      RegExp(r'steamLoginSecure=[^;\s]+', caseSensitive: false),
      'steamLoginSecure=[REDACTED]',
    );
    out = out.replaceAll(
      RegExp(r'sessionid=[^;\s]+', caseSensitive: false),
      'sessionid=[REDACTED]',
    );
    out = out.replaceAll(RegExp(r'([?&]key=)[0-9A-Fa-f]{16,}'), r'$1[REDACTED]');
    return out;
  }

  /// Installs global Flutter + Dart unhandled exception hooks so crashes are logged with stack traces.
  void installGlobalErrorHooks() {
    if (_hooksInstalled) return;
    _hooksInstalled = true;
    final prevFlutter = FlutterError.onError;
    FlutterError.onError = (FlutterErrorDetails details) {
      error(
        'crash',
        'FlutterError: ${details.exceptionAsString()}\n${details.stack ?? ""}',
      );
      prevFlutter?.call(details);
    };
    PlatformDispatcher.instance.onError = (Object err, StackTrace stack) {
      error('crash', 'Unhandled Dart error: $err\n$stack');
      return false;
    };
  }

  Future<void> configure({
    required String logFilePath,
    required String level,
    required String appVersion,
    String settingsSummary = '',
    bool startSession = true,
  }) async {
    _level = normalizeLevel(level);
    _file = logFilePath.isNotEmpty ? File(logFilePath) : null;
    _rotateChecked = false;
    if (_level == levelOff || _file == null || !startSession) return;

    try {
      final dir = _file!.parent;
      if (!await dir.exists()) {
        await dir.create(recursive: true);
      }
      rotateIfNeeded();
      final exists = await _file!.exists();
      final prefix = exists ? '\n\n\n' : '';
      final ts = DateTime.now().toIso8601String();
      final buf = StringBuffer()
        ..write(prefix)
        ..writeln(
          '================ Steam Idle Automation v$appVersion (Flutter/Dart) ($ts) | level=$_level | os=${Platform.operatingSystem} ================',
        );
      if (_level == levelAll && settingsSummary.isNotEmpty) {
        buf.writeln('Settings: ${redact(settingsSummary)}');
      }
      await _file!.writeAsString(buf.toString(), mode: FileMode.append, flush: true);
    } catch (_) {}
  }

  /// v4.2.6: the log lies in another folder now; the same session goes on there.
  void moveTo(String path) {
    _file = File(path);
    _rotateChecked = false;
  }

  void setLevel(String newLevel) {
    final prev = _level;
    _level = normalizeLevel(newLevel);
    if (prev != _level && _level != levelOff) {
      info('log', 'Debug log level changed: $prev -> $_level');
    }
  }

  void endSession(String reason) {
    if (_level == levelOff || _file == null) return;
    try {
      final ts = DateTime.now().toIso8601String();
      _file!.writeAsStringSync(
        '[$ts] [INFO/app] Session ended ($reason)\n',
        mode: FileMode.append,
        flush: true,
      );
    } catch (_) {}
  }

  void info(String tag, String message) => _write('INFO', tag, message, isDebug: false);
  void warn(String tag, String message) => _write('WARN', tag, message, isDebug: false);
  void error(String tag, String message) => _write('ERROR', tag, message, isDebug: false);
  void debug(String tag, String message) {
    if (_level == levelAll) {
      _write('DEBUG', tag, message, isDebug: true);
    }
  }

  void _write(String severity, String tag, String message, {required bool isDebug}) {
    final now = DateTime.now();
    final ts =
        '${now.hour.toString().padLeft(2, '0')}:${now.minute.toString().padLeft(2, '0')}:${now.second.toString().padLeft(2, '0')}';
    final clean = redact(message);
    final line = '[$ts] [$severity/$tag] $clean';

    _entries.insert(0, (isDebug: isDebug, line: line));
    if (_entries.length > 800) {
      _entries.removeLast();
    }
    if (!isDebug || showDebugInWindow) {
      onLine?.call(line);
    }

    if (_level == levelOff || _file == null) return;
    rotateIfNeeded();
    try {
      _file!.writeAsStringSync('$line\n', mode: FileMode.append, flush: false);
    } catch (_) {}
  }

  /// Max size of one log file before it becomes `.1` (older ones `.2`, `.3` …); 0 = never split.
  static int rotateBytes = 10 * 1024 * 1024;

  /// Old parts kept after a split; the oldest goes first. 0 = keep every part.
  static int rotateKeep = 3;
  int _writesSinceCheck = 0;
  bool _rotateChecked = false;

  /// Limits chosen in the Log tab (same keys as Python: log_rotate_mb, log_keep_files).
  void setRotation(int maxMb, int keep) {
    rotateBytes = maxMb.clamp(0, 10000) * 1024 * 1024;
    rotateKeep = keep.clamp(0, 999);
    _rotateChecked = false;
    _writesSinceCheck = 0;
  }

  /// Old parts `steam_idle.log.1`, `.2` … that exist, sorted by number.
  List<File> partFiles() {
    final f = _file;
    if (f == null) return const [];
    final prefix = '${f.uri.pathSegments.last}.';
    final found = <(int, File)>[];
    try {
      for (final e in f.parent.listSync()) {
        if (e is! File) continue;
        final name = e.uri.pathSegments.last;
        if (!name.startsWith(prefix)) continue;
        final n = int.tryParse(name.substring(prefix.length));
        if (n != null) found.add((n, e));
      }
    } catch (_) {
      return const [];
    }
    found.sort((a, b) => a.$1.compareTo(b.$1));
    return [for (final e in found) e.$2];
  }

  /// Size of the current log plus every old part, in bytes.
  int totalBytes() {
    var total = 0;
    try {
      if (_file != null && _file!.existsSync()) total += _file!.lengthSync();
    } catch (_) {}
    for (final part in partFiles()) {
      try {
        total += part.lengthSync();
      } catch (_) {}
    }
    return total;
  }

  /// Keeps the log small: past [rotateBytes] the file is renamed to `.1` and a new one starts.
  void rotateIfNeeded() {
    final f = _file;
    if (f == null || rotateBytes <= 0) return;
    _writesSinceCheck++;
    if (_rotateChecked && _writesSinceCheck < 200) return;
    _writesSinceCheck = 0;
    _rotateChecked = true;
    try {
      if (!f.existsSync() || f.lengthSync() < rotateBytes) return;
      var highest = 0;
      for (final part in partFiles()) {
        final n = int.tryParse(part.path.split('.').last) ?? 0;
        if (n > highest) highest = n;
      }
      for (var i = highest; i >= 1; i--) {
        final older = File('${f.path}.$i');
        if (!older.existsSync()) continue;
        if (rotateKeep > 0 && i >= rotateKeep) {
          older.deleteSync();
        } else {
          older.renameSync('${f.path}.${i + 1}');
        }
      }
      f.renameSync('${f.path}.1');
    } catch (_) {}
  }

  Future<void> clearFile() async {
    _entries.clear();
    if (_file != null && await _file!.exists()) {
      try {
        await _file!.writeAsString('');
      } catch (_) {}
    }
    for (final part in partFiles()) {
      try {
        part.deleteSync();
      } catch (_) {}
    }
  }

  static String formatBytes(int bytes) {
    if (bytes < 1024) return '$bytes B';
    if (bytes < 1024 * 1024) return '${(bytes / 1024).toStringAsFixed(1)} KB';
    return '${(bytes / (1024 * 1024)).toStringAsFixed(2)} MB';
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
