import 'dart:async';
import 'dart:collection';
import 'dart:convert';
import 'dart:typed_data';

import 'debug_log.dart';

/// Settings and defaults, the same keys as in `src/steam_idle/pictures.py`.
const Map<String, Object> kPictureDefaults = {
  'pic_library': true, // only used by the Python window: the lists here always show pictures
  'pic_steam_lookup': true,
  'pic_sgdb': true,
  'pic_sgdb_style': 'any',
  'pic_sgdb_humor': false,
  'pic_sgdb_nsfw': false,
  'pic_retry_days': 14,
};
const kPictureStyles = ['any', 'alternate', 'blurred', 'white_logo', 'material', 'no_logo'];
const kSteamGridDbKeyPage = 'https://www.steamgriddb.com/profile/preferences/api';

/// One answer from the network: the HTTP status and the content.
typedef PictureAnswer = ({int status, Uint8List body});
typedef PictureFetch = Future<PictureAnswer> Function(Uri uri, Map<String, String> headers);

/// The question could not be answered (network, limit). Says nothing about the picture.
class PictureQuestionFailed implements Exception {
  const PictureQuestionFailed(this.reason, {this.badKey = false});
  final String reason;
  final bool badKey;
  @override
  String toString() => reason;
}

/// v4.5.7: the one stock of pictures (`store_pictures.db`) as the lists use it, see `StorePictures`.
abstract interface class PictureStock {
  Future<Uint8List?> read(int appid);

  /// [author] only for pictures from SteamGridDB. Replaces what was noted about the game.
  Future<void> keep(int appid, Uint8List body, [String? author]);
  Future<Map<int, Map<String, Object>>> notes();
  int get notesVersion;
  Future<void> writeNotes(Map<int, Map<String, Object>> fresh);
  Future<void> forgetMissing();
}

/// v4.1.1: where a game's picture comes from when Steam's fixed address has none.
///
/// Steam's store details know the address of newer games (no key, up to 100 games per
/// question). What is still missing then is looked for at SteamGridDB, only with the
/// user's own key, one game after the other with a pause: its terms allow personal use
/// and forbid heavy load and passing pictures on. What was found is noted next to the
/// pictures in `store_pictures.db`, shared with the Python app.
class PictureFinder {
  PictureFinder({required this.fetch, DateTime Function()? clock, this.pause = const Duration(milliseconds: 500)})
      : _clock = clock ?? DateTime.now;

  final PictureFetch fetch;
  final Duration pause;
  final DateTime Function() _clock;

  static const notesFile = 'pictures.json'; // before v4.5.7, taken over once
  static const maxBytes = 5 * 1024 * 1024;
  static const _batchSize = 100;
  static const _waitingMax = 60; // while scrolling through a long list only the newest wishes count
  static const _offlinePause = Duration(minutes: 5);

  Map<String, Object> _options = kPictureDefaults;
  String _key = '';
  PictureStock? stock;
  Map<int, Map<String, Object>> _notes = {};
  (PictureStock?, int)? _read;
  bool keyRefused = false;
  DateTime? _sgdbFrom;

  static Map<String, Object> normalize(Map<String, dynamic> raw) => {
        for (final MapEntry(:key, :value) in kPictureDefaults.entries)
          key: switch (value) {
            bool() => raw[key] is bool ? raw[key] as bool : value,
            int() => (num.tryParse('${raw[key]}')?.toInt() ?? value).clamp(1, 365),
            _ => kPictureStyles.contains(raw[key]) ? raw[key] as String : value,
          },
      };

  static bool isPicture(List<int> b) =>
      b.length > 256 &&
      b.length <= maxBytes &&
      (b[0] == 0xff && b[1] == 0xd8 && b[2] == 0xff ||
          b[0] == 0x89 && b[1] == 0x50 && b[2] == 0x4e && b[3] == 0x47);

  /// Returns true when misses from before may be found now.
  bool configure({required Map<String, Object> options, required String key}) {
    final before = _places;
    if (key.trim() != _key) {
      _key = key.trim();
      keyRefused = false;
      _sgdbFrom = null;
    }
    _options = normalize(options);
    return before != _places;
  }

  bool get usesSteamGridDb => _options['pic_sgdb'] == true && _key.isNotEmpty && !keyRefused;

  /// Which places a "nobody has one" is about; with a new key or switch it no longer counts.
  String get _places {
    String bit(String k) => _options[k] == true ? '1' : '0';
    return '${_options['pic_steam_lookup'] == true ? 's' : ''}'
        '${usesSteamGridDb ? 'g:${_options['pic_sgdb_style']}:${bit('pic_sgdb_humor')}${bit('pic_sgdb_nsfw')}' : ''}';
  }

  // -- notes ----------------------------------------------------------------------------
  /// The notes stay in memory; read again when the stock is another one or has changed by itself.
  Future<void> _load() async {
    final from = stock, now = (from, from?.notesVersion ?? 0);
    if (from == null || _read == now) return;
    _read = now;
    try {
      _notes = await from.notes();
    } catch (e) {
      DebugLogger.instance.debug('cover', 'notes not read: $e'); // then the games are simply asked again
    }
  }

  void _write(Map<int, Map<String, Object>> fresh) {
    _notes.addAll(fresh);
    unawaited(stock?.writeNotes(fresh).catchError((Object e) {
      DebugLogger.instance.debug('cover', 'notes not saved: $e');
    }));
  }

  /// False while it is known that nobody has a picture of this game.
  bool worthAsking(int appid) {
    final note = _notes[appid];
    if (note == null || note['src'] != 'none' || note['at'] != _places) return true;
    final asked = note['t'];
    final age = asked is num ? _clock().millisecondsSinceEpoch ~/ 1000 - asked : -1;
    return age < 0 || age >= (_options['pic_retry_days']! as int) * 86400;
  }

  /// Who made the picture; null = it is not from SteamGridDB.
  String? author(int appid) => _notes[appid]?['src'] == 'sgdb' ? '${_notes[appid]!['by'] ?? ''}' : null;

  int get fromSteamGridDb => _notes.values.where((n) => n['src'] == 'sgdb').length;
  int get withoutPicture => _notes.values.where((n) => n['src'] == 'none').length;

  void forgetMissing() {
    keyRefused = false;
    _sgdbFrom = null;
    _notes.removeWhere((_, n) => n['src'] == 'none');
    unawaited(stock?.forgetMissing().catchError((Object e) {
      DebugLogger.instance.debug('cover', 'notes not forgotten: $e');
    }));
  }

  void forgetAll() => _notes = {}; // the stock was emptied

  // -- questions --------------------------------------------------------------------------
  Future<Uint8List?> _get(Uri uri, [Map<String, String> headers = const {}]) async {
    final PictureAnswer answer;
    try {
      answer = await fetch(uri, headers);
    } catch (e) {
      throw PictureQuestionFailed('${e.runtimeType}');
    }
    if (answer.status == 200) return answer.body;
    if (const {400, 404, 410}.contains(answer.status)) return null;
    throw PictureQuestionFailed('HTTP ${answer.status}',
        badKey: headers.isNotEmpty && const {401, 403}.contains(answer.status));
  }

  static dynamic _json(Uint8List? body) {
    if (body == null) return null;
    try {
      return jsonDecode(utf8.decode(body));
    } catch (_) {
      throw const PictureQuestionFailed('unreadable answer');
    }
  }

  Future<Uint8List?> _picture(Uri uri) async {
    final body = await _get(uri);
    return body != null && isPicture(body) ? body : null;
  }

  /// Where Steam keeps the wide picture of these games today; games without one are left out.
  Future<Map<int, Uri>> steamAddresses(List<int> appids) async {
    final ask = jsonEncode({
      'ids': [for (final a in appids) {'appid': a}],
      'context': {'language': 'english', 'country_code': 'US'},
      'data_request': {'include_assets': true},
    });
    final data = _json(await _get(Uri.https('api.steampowered.com', '/IStoreBrowseService/GetItems/v1/', {'input_json': ask})));
    final out = <int, Uri>{};
    final response = data is Map ? data['response'] : null;
    final items = response is Map ? response['store_items'] : null;
    for (final item in items is List ? items : const []) {
      if (item is! Map || item['assets'] is! Map) continue;
      final assets = item['assets'] as Map;
      final name = assets['header'] ?? assets['main_capsule'], pattern = assets['asset_url_format'];
      final appid = item['appid'] ?? item['id'];
      if (appid is! int || name is! String || pattern is! String || !pattern.contains(r'${FILENAME}')) continue;
      final uri = Uri.tryParse(
          'https://shared.steamstatic.com/store_item_assets/${pattern.replaceAll(r'${FILENAME}', name)}');
      if (uri != null) out[appid] = uri;
    }
    return out;
  }

  static bool isSteamGridDb(Uri uri) =>
      uri.scheme == 'https' && (uri.host == 'steamgriddb.com' || uri.host.endsWith('.steamgriddb.com'));

  /// Address and author of the best rated picture; its small version is enough here.
  Future<(Uri, String)?> steamGridDbChoice(int appid) async {
    final style = _options['pic_sgdb_style']! as String;
    final data = _json(await _get(
      Uri.https('www.steamgriddb.com', '/api/v2/grids/steam/$appid', {
        'dimensions': '460x215,920x430',
        'mimes': 'image/png,image/jpeg',
        'types': 'static',
        'epilepsy': 'false',
        'nsfw': _options['pic_sgdb_nsfw'] == true ? 'any' : 'false',
        'humor': _options['pic_sgdb_humor'] == true ? 'any' : 'false',
        if (style != 'any') 'styles': style,
      }),
      {'Authorization': 'Bearer $_key'},
    ));
    final rows = data is Map ? data['data'] : null;
    for (final row in rows is List ? rows : const []) {
      if (row is! Map) continue;
      for (final address in [row['thumb'], row['url']]) {
        final uri = address is String ? Uri.tryParse(address) : null;
        if (uri == null || !isSteamGridDb(uri)) continue;
        final author = row['author'];
        final name = author is Map ? '${author['name'] ?? ''}' : '';
        return (uri, name.length > 80 ? name.substring(0, 80) : name);
      }
    }
    return null;
  }

  // -- looking ------------------------------------------------------------------------------
  final Map<int, Completer<Uint8List?>> _wanted = {};
  final ListQueue<int> _late = ListQueue();
  Timer? _collect;
  bool _sgdbBusy = false;

  /// A picture for a game that has none at the fixed address, or `null`.
  Future<Uint8List?> find(int appid) async {
    await _load();
    if (!worthAsking(appid)) return null;
    final known = _wanted[appid];
    if (known != null) return known.future;
    final wish = _wanted[appid] = Completer<Uint8List?>();
    _asking.add(appid);
    _collect ??= Timer(const Duration(milliseconds: 60), _askSteam); // one question for all visible games
    return wish.future;
  }

  final List<int> _asking = [];

  void _finish(int appid, Uint8List? picture) => _wanted.remove(appid)?.complete(picture);

  void _nobody(Iterable<int> appids) {
    final t = _clock().millisecondsSinceEpoch ~/ 1000;
    _write({for (final a in appids) a: {'src': 'none', 't': t, 'at': _places}});
    for (final a in appids) {
      _finish(a, null);
    }
  }

  Future<void> _askSteam() async {
    _collect = null;
    final batch = _asking.take(_batchSize).toList();
    _asking.removeRange(0, batch.length);
    if (_asking.isNotEmpty) _collect = Timer(Duration.zero, _askSteam);
    final missing = <int>[];
    try {
      final places = _options['pic_steam_lookup'] == true ? await steamAddresses(batch) : const <int, Uri>{};
      await Future.wait([
        for (final appid in batch)
          () async {
            final uri = places[appid];
            try {
              final picture = uri == null ? null : await _picture(uri);
              if (picture == null) {
                missing.add(appid);
              } else {
                _notes.remove(appid); // the stock forgets it with the new picture
                _finish(appid, picture);
              }
            } on PictureQuestionFailed {
              _finish(appid, null);
            }
          }(),
      ]);
    } on PictureQuestionFailed catch (e) {
      DebugLogger.instance.debug('cover', 'Steam details: $e');
      for (final a in batch) {
        _finish(a, null);
      }
      return;
    }
    if (missing.isEmpty) return;
    if (!usesSteamGridDb) return _nobody(missing);
    _late.addAll(missing);
    while (_late.length > _waitingMax) {
      _finish(_late.removeFirst(), null);
    }
    unawaited(_askSteamGridDb());
  }

  Future<void> _askSteamGridDb() async {
    if (_sgdbBusy) return;
    _sgdbBusy = true;
    try {
      while (_late.isNotEmpty) {
        final appid = _late.removeLast(); // newest first: that is what is on the screen
        final from = _sgdbFrom;
        if (!usesSteamGridDb || from != null && _clock().isBefore(from)) {
          _finish(appid, null);
          continue;
        }
        try {
          final choice = await steamGridDbChoice(appid);
          final picture = choice == null ? null : await _picture(choice.$1);
          if (picture == null) {
            _nobody([appid]);
          } else {
            _notes[appid] = {'src': 'sgdb', 'by': choice!.$2}; // goes into the stock with the picture
            _finish(appid, picture);
          }
        } on PictureQuestionFailed catch (e) {
          if (e.badKey) {
            keyRefused = true;
          } else {
            _sgdbFrom = _clock().add(_offlinePause);
          }
          DebugLogger.instance.info('cover', 'SteamGridDB: $e');
          _finish(appid, null);
        }
        if (_late.isNotEmpty) await Future<void>.delayed(pause);
      }
    } finally {
      _sgdbBusy = false;
    }
  }
}
