import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'debug_log.dart';

/// Hear about a new version at once instead of asking again and again (v4.2.9).
///
/// Same as `src/steam_idle/update_push.py`: an open line to the free service ntfy (no account), where
/// the release run rings as soon as the files are attached. Anybody could ring there, so a ring is
/// only a number that makes the program look at GitHub, as it always does. `UpdateWatch` decides
/// what it is worth and keeps looking now and then.
const String kPushUrl = 'https://ntfy.sh/steam-idle-automation-releases-x7q4m2/json'; // the same topic as in release.yml
final RegExp _number = RegExp(r'^[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}$');

/// `(event, time of the server, version)` of one line; `('', 0, '')` if it is not understood.
(String, int, String) readPush(String line) {
  Object? data;
  try {
    data = jsonDecode(line);
  } on FormatException {
    return ('', 0, '');
  }
  if (data is! Map) return ('', 0, '');
  final event = data['event'], at = data['time'], text = data['message'];
  if (event is! String || at is! int || at <= 0) return ('', 0, '');
  final version = event == 'message' && text is String ? text.trim() : '';
  return (event, at, _number.hasMatch(version) ? version : '');
}

/// One per window. [want] switches it on and off, [take] hands the last ring over.
class PushLine {
  PushLine({DateTime Function()? clock, Future<Stream<List<int>>> Function(Uri)? connect, Future<void> Function(Duration)? sleep})
      : _clock = clock ?? DateTime.now,
        _connect = connect,
        _sleep = sleep ?? Future<void>.delayed;

  static const Duration silence = Duration(seconds: 120); // ntfy sends a sign of life every 45 seconds
  static const Duration kept = Duration(hours: 11); // ntfy keeps a message for 12 hours; a shorter gap misses nothing
  static const int waitFirst = 10, waitMost = 900; // seconds
  static const int maxLine = 8192;

  final DateTime Function() _clock;
  final Future<Stream<List<int>>> Function(Uri)? _connect;
  final Future<void> Function(Duration) _sleep;
  final Random _random = Random();

  bool open = false;

  /// Since then no ring can have been missed.
  DateTime? covered;
  Object? _run; // the loop that may speak; an older one falls silent
  HttpClient? _client;
  DateTime? _heard;
  String _news = '';
  int _since = 0;

  void want(bool on) {
    if (on == (_run != null)) return;
    open = false;
    covered = _heard = null;
    _news = '';
    _since = 0;
    _client?.close(force: true);
    _client = null;
    final run = _run = on ? Object() : null;
    if (run != null) unawaited(_work(run));
  }

  String take() {
    final news = _news;
    _news = '';
    return news;
  }

  Future<void> _work(Object run) async {
    var wait = waitFirst;
    while (identical(_run, run)) {
      final watch = Stopwatch()..start();
      var why = 'closed';
      try {
        await _listen(run);
      } catch (e) {
        why = '$e'; // no internet, ntfy is busy …: try again later
      }
      if (!identical(_run, run)) return;
      if (open) DebugLogger.instance.info('update', 'push: the line is down ($why), trying again');
      open = false;
      wait = watch.elapsed > silence ? waitFirst : min(wait * 2, waitMost);
      await _sleep(Duration(milliseconds: (wait * 1000 * (0.5 + _random.nextDouble() / 2)).round()));
    }
  }

  Future<void> _listen(Object run) async {
    final url = Uri.parse(_since > 0 ? '$kPushUrl?since=$_since' : kPushUrl);
    final bytes = await (_connect ?? _get)(url);
    var line = <int>[];
    await for (final chunk in bytes.timeout(silence)) {
      if (!identical(_run, run)) return;
      for (final byte in chunk) {
        if (byte != 10) {
          line.add(byte);
          if (line.length > maxLine) throw const FormatException('line too long');
          continue;
        }
        hear(utf8.decode(line, allowMalformed: true));
        line = <int>[];
      }
    }
  }

  Future<Stream<List<int>>> _get(Uri url) async {
    _client?.close(force: true);
    final client = _client = HttpClient()..connectionTimeout = const Duration(seconds: 30);
    final req = await client.getUrl(url);
    req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter');
    final resp = await req.close().timeout(silence);
    if (resp.statusCode != 200) {
      client.close(force: true);
      throw HttpException('HTTP ${resp.statusCode}');
    }
    return resp;
  }

  void hear(String line) {
    final (event, at, version) = readPush(line);
    if (event.isEmpty) return;
    final now = _clock();
    if (!open) {
      final gap = _heard == null ? null : now.difference(_heard!);
      if (covered == null || gap == null || gap.isNegative || gap >= kept) covered = now;
      open = true;
      DebugLogger.instance.info('update', 'push: the line to ntfy.sh is open');
    }
    _heard = now;
    _since = max(_since, at);
    if (version.isNotEmpty) {
      DebugLogger.instance.info('update', 'push: v$version is out');
      _news = version;
    }
  }
}
