import 'dart:async';
import 'dart:io';

import 'package:steam_idle_preview/core/relay_letter.dart';

/// The phone's line to the letter box (v4.7.7): the box rings when the PC has news, and says when the PC's own
/// line goes or comes back. It never says what the news are; the phone fetches them sealed, as always.
class RoadLine {
  RoadLine._(this._ws) {
    _sub = _ws.listen((word) {
      _heard = true;
      if (word is! String || word == 'pong') return;
      _words.add(word);
      _wake?.call();
    }, onDone: _over, onError: (Object _) => _over(), cancelOnError: true);
    _beat = Timer.periodic(beat, (_) {
      if (!_heard && _asked) return close(); // the last "ping" got no answer: the line is dead
      _asked = true;
      _heard = false;
      _ws.add('ping');
    });
  }

  final WebSocket _ws;
  final List<String> _words = [];
  late final StreamSubscription<dynamic> _sub;
  late final Timer _beat;
  void Function()? _wake;
  bool closed = false, _heard = true, _asked = false;

  /// Often enough that no router forgets the line, seldom enough for the battery.
  static const beat = Duration(minutes: 4);

  /// `null` = the box is of an older version and knows no such line. Throws [RelayError].
  static Future<RoadLine?> open(RelayWay way) async {
    try {
      final url = '${way.url.replaceFirst('http', 'ws')}/phone';
      final ws = await WebSocket.connect(url, headers: {'Authorization': 'Bearer ${way.access}'}).timeout(const Duration(seconds: 20));
      return RoadLine._(ws);
    } on WebSocketException catch (e) {
      if (e.httpStatusCode == 404) return null;
      throw RelayError('net', '${e.httpStatusCode}');
    } on Object catch (e) {
      throw RelayError('net', '${e.runtimeType}');
    }
  }

  /// The next word (`ring`, `pc:0`, `pc:1`), `null` = none within [patience] or the line is gone ([closed]).
  /// Words that came meanwhile count as one, the last.
  Future<String?> next(Duration patience, {Future<void>? orUntil}) async {
    if (_words.isEmpty && !closed) {
      final done = Completer<void>();
      void go() => done.isCompleted ? null : done.complete();
      _wake = go;
      final timer = Timer(patience, go);
      unawaited(orUntil?.then((_) => go()));
      await done.future;
      timer.cancel();
      _wake = null;
    }
    if (_words.isEmpty) return null;
    final last = _words.last;
    _words.clear();
    return last;
  }

  void _over() {
    closed = true;
    _beat.cancel();
    _wake?.call();
  }

  void close() {
    if (closed) return;
    _over();
    unawaited(_sub.cancel());
    unawaited(_ws.close().catchError((Object _) {}));
  }
}
