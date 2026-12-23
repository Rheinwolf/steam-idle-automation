import 'dart:async';
import 'dart:collection';
import 'dart:io' show HttpClient, HttpHeaders;
import 'dart:typed_data';

import 'package:flutter/material.dart';

import 'debug_log.dart';
import 'picture_finder.dart';

/// The pictures in the lists: what is on the screen first, a few downloads at a time.
///
/// v4.5.7: everything lies in the one stock of pictures (`store_pictures.db`, [stock]) that the
/// Python app and the loader for the whole store use, too; nothing is loaded twice.
///
/// Modes:
/// - `off`: a picture fetched for a list only stays in memory
/// - `owned`: those of the user's own games are kept in the stock
/// - `all`: all of them are kept
class CoverCache {
  CoverCache._();

  static final CoverCache instance = CoverCache._();

  static const String modeOff = 'off';
  static const String modeOwned = 'owned';
  static const String modeAll = 'all';

  static const int _maxConcurrent = 6;

  /// v4.1.1: games without a picture at Steam's fixed address.
  late PictureFinder finder = PictureFinder(fetch: _fetch);

  PictureStock? get stock => finder.stock;
  set stock(PictureStock? value) => finder.stock = value;

  int _ramLimit = 64 << 20, _ramSize = 0;

  /// [mb] for pictures: a quarter as files in memory, the rest for what is ready to be drawn.
  void setMemory(int mb) {
    _ramLimit = mb << 18;
    PaintingBinding.instance.imageCache
      ..maximumSize = mb * 4 // small covers need little: let the size decide, not the number
      ..maximumSizeBytes = (mb << 20) - _ramLimit;
    _trimRam();
  }

  /// Tests answer here instead of the network.
  @visibleForTesting
  PictureFetch? fetchOverride;

  String _mode = modeOwned;
  int _inFlight = 0;
  final Queue<_CoverJob> _queue = Queue<_CoverJob>();
  final LinkedHashMap<int, Uint8List> _ramBytes = LinkedHashMap<int, Uint8List>();
  final Set<int> _failed = {};

  /// Bumped whenever the user clicks "Refresh stuck images" or clears cache.
  final ValueNotifier<int> generation = ValueNotifier<int>(0);

  /// The last [generation] wants the pictures from Steam once more, not only from the stock.
  bool reload = false;

  HttpClient _client = HttpClient()
    ..connectionTimeout = const Duration(seconds: 6)
    ..maxConnectionsPerHost = _maxConcurrent;

  String get mode => _mode;
  int get failedCount => _failed.length;

  Map<String, Object> _pictureOptions = kPictureDefaults;
  String _pictureKey = '';

  /// Without [options] and [key] the picture sources stay as they are.
  void configure({required String mode, Map<String, Object>? options, String? key}) {
    if (options != null) _pictureOptions = options;
    if (key != null) _pictureKey = key;
    if (finder.configure(options: _pictureOptions, key: _pictureKey)) _failed.clear();
    _mode = const {modeOff, modeOwned, modeAll}.contains(mode) ? mode : modeOwned;
    DebugLogger.instance.debug('cover', 'configured mode=$_mode');
  }

  bool _keeps(bool isOwned) {
    if (_mode == modeAll) return true;
    if (_mode == modeOwned) return isOwned;
    return false;
  }

  Uint8List? getCachedBytesSync(int appid) => _ramBytes[appid];

  void _putRam(int appid, Uint8List bytes) {
    _ramSize += bytes.length - (_ramBytes.remove(appid)?.length ?? 0);
    _ramBytes[appid] = bytes;
    _trimRam();
  }

  void _trimRam() {
    while (_ramSize > _ramLimit && _ramBytes.isNotEmpty) {
      _ramSize -= _ramBytes.remove(_ramBytes.keys.first)!.length;
    }
  }

  void _clearRam() {
    _ramBytes.clear();
    _ramSize = 0;
  }

  Future<Uint8List?> _fromStock(int appid) async {
    final bytes = await stock?.read(appid);
    if (bytes != null) _putRam(appid, bytes);
    return bytes;
  }

  Future<Uint8List?> fetch(int appid, {required bool isOwned, bool forceRefresh = false}) async {
    if (appid <= 0) return null;
    if (!forceRefresh) {
      final have = _ramBytes[appid] ?? await _fromStock(appid);
      if (have != null || _failed.contains(appid)) return have;
    }
    final job = _CoverJob(appid, _keeps(isOwned));
    _queue.add(job);
    _pump();
    return job.done.future;
  }

  /// Retries all stuck / failed images immediately and refreshes Flutter's decoded image cache.
  Future<int> refreshStuckImages({bool forceAllVisible = false}) async {
    final retried = _failed.length;
    _failed.clear();
    finder.forgetMissing();
    if (forceAllVisible) _clearRam();
    _showAgain(reload: forceAllVisible);
    DebugLogger.instance.info(
      'cover',
      'Cover cache refreshed (cleared $retried failed entries, forceAll=$forceAllVisible, gen=${generation.value})',
    );
    return retried;
  }

  /// The stock was emptied: forget what was shown from it.
  void forget() {
    _clearRam();
    _failed.clear();
    finder.forgetAll();
    _showAgain();
  }

  void _showAgain({bool reload = false}) {
    this.reload = reload;
    try {
      PaintingBinding.instance.imageCache.clear();
      PaintingBinding.instance.imageCache.clearLiveImages();
    } catch (_) {}
    generation.value++;
  }

  void close() {
    _queue.clear();
    _client.close(force: true);
    _client = HttpClient()
      ..connectionTimeout = const Duration(seconds: 6)
      ..maxConnectionsPerHost = _maxConcurrent;
  }

  void _pump() {
    while (_inFlight < _maxConcurrent && _queue.isNotEmpty) {
      final job = _queue.removeFirst();
      if (_failed.contains(job.appid)) {
        job.done.complete(null);
        continue;
      }
      _inFlight++;
      unawaited(_download(job));
    }
  }

  Future<PictureAnswer> _fetch(Uri uri, Map<String, String> headers) async {
    final other = fetchOverride;
    if (other != null) return other(uri, headers);
    final req = await _client.getUrl(uri);
    req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation (game pictures)');
    headers.forEach(req.headers.set);
    if (headers.isNotEmpty) req.followRedirects = false; // the key only goes to the address it is for
    final resp = await req.close().timeout(const Duration(seconds: 8));
    final body = BytesBuilder(copy: false);
    await for (final chunk in resp.timeout(const Duration(seconds: 8))) {
      body.add(chunk);
      if (body.length > PictureFinder.maxBytes) throw const FormatException('too large');
    }
    return (status: resp.statusCode, body: body.takeBytes());
  }

  Future<void> _download(_CoverJob job) async {
    Uint8List? bytes;
    var gone = false;
    try {
      final answer = await _fetch(
          Uri.https('cdn.cloudflare.steamstatic.com', '/steam/apps/${job.appid}/header.jpg'), const {});
      if (answer.status == 200 && answer.body.length > 256) {
        bytes = answer.body;
      } else {
        gone = answer.status == 404 || answer.status == 200;
        DebugLogger.instance.debug('cover', 'fixed address appid=${job.appid} http=${answer.status}');
      }
    } catch (e) {
      DebugLogger.instance.debug('cover', 'error appid=${job.appid} err=$e');
    } finally {
      _inFlight--; // looking further may take a while: the next game can go on
      _pump();
    }
    try {
      if (gone) bytes = await finder.find(job.appid);
      await _deliver(job, bytes);
    } catch (e) {
      DebugLogger.instance.debug('cover', 'not saved appid=${job.appid} err=$e');
      if (!job.done.isCompleted) job.done.complete(bytes);
    }
  }

  Future<void> _deliver(_CoverJob job, Uint8List? bytes) async {
    if (bytes == null) {
      final stored = await _fromStock(job.appid); // offline, perhaps
      if (stored == null) _failed.add(job.appid);
      job.done.complete(stored);
      return;
    }
    _putRam(job.appid, bytes);
    job.done.complete(bytes);
    if (job.keep) await stock?.keep(job.appid, bytes, finder.author(job.appid));
    DebugLogger.instance.debug('cover', 'loaded appid=${job.appid} bytes=${bytes.length} kept=${job.keep}');
  }
}

class _CoverJob {
  _CoverJob(this.appid, this.keep);
  final int appid;
  final bool keep;
  final Completer<Uint8List?> done = Completer();
}

/// Drop-in safe Steam cover widget with fast scroll debounce, the shared stock of pictures,
/// and instant retry when the user clicks "Refresh stuck images".
class SteamCoverImage extends StatefulWidget {
  const SteamCoverImage({
    super.key,
    required this.appid,
    required this.width,
    required this.height,
    required this.placeholderColor,
    required this.iconColor,
    this.isOwned = true,
    this.icon = Icons.videogame_asset_rounded,
    this.borderRadius = 4,
  });

  final int appid;
  final double width;
  final double height;
  final Color placeholderColor;
  final Color iconColor;
  final bool isOwned;
  final IconData icon;
  final double borderRadius;

  @override
  State<SteamCoverImage> createState() => _SteamCoverImageState();
}

class _SteamCoverImageState extends State<SteamCoverImage> {
  Uint8List? _bytes;
  Timer? _debounce;

  @override
  void initState() {
    super.initState();
    CoverCache.instance.generation.addListener(_onCacheGenerationChanged);
    _scheduleLoad();
  }

  @override
  void didUpdateWidget(covariant SteamCoverImage oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.appid != widget.appid || oldWidget.isOwned != widget.isOwned) {
      _debounce?.cancel();
      _bytes = null;
      _scheduleLoad();
    }
  }

  void _onCacheGenerationChanged() {
    if (!mounted) return;
    _debounce?.cancel();
    setState(() {
      _bytes = null;
    });
    _scheduleLoad(forceRefresh: CoverCache.instance.reload);
  }

  void _scheduleLoad({bool forceRefresh = false}) {
    if (!forceRefresh) {
      final b = CoverCache.instance.getCachedBytesSync(widget.appid);
      if (b != null) {
        _bytes = b;
        return;
      }
    }
    _debounce = Timer(const Duration(milliseconds: 45), () async {
      final res = await CoverCache.instance.fetch(
        widget.appid,
        isOwned: widget.isOwned,
        forceRefresh: forceRefresh,
      );
      if (mounted && res != null) setState(() => _bytes = res);
    });
  }

  @override
  void dispose() {
    CoverCache.instance.generation.removeListener(_onCacheGenerationChanged);
    _debounce?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final w = widget.width;
    final h = widget.height;
    final cw = (w * 2).round().clamp(64, 460);
    Widget inner;
    if (_bytes != null) {
      inner = Image.memory(
        _bytes!,
        width: w,
        height: h,
        cacheWidth: cw,
        fit: BoxFit.cover,
        gaplessPlayback: true,
        filterQuality: FilterQuality.low,
        errorBuilder: (_, _, _) => _placeholder(w, h),
      );
    } else {
      inner = _placeholder(w, h);
    }
    return ClipRRect(
      borderRadius: BorderRadius.circular(widget.borderRadius),
      child: inner,
    );
  }

  Widget _placeholder(double w, double h) => Container(
        width: w,
        height: h,
        color: widget.placeholderColor,
        child: Icon(widget.icon, size: (h * 0.55).clamp(12, 28), color: widget.iconColor),
      );
}
