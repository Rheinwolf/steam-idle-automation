import 'dart:async';
import 'dart:collection';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/material.dart';

import 'debug_log.dart';
import 'cache_dir.dart';
import 'picture_finder.dart';

class CoverCacheStats {
  const CoverCacheStats({
    required this.fileCount,
    required this.totalBytes,
    required this.failedCount,
    required this.dirPath,
  });

  final int fileCount;
  final int totalBytes;
  final int failedCount;
  final String dirPath;

  String get sizeLabel {
    if (totalBytes < 1024) return '$totalBytes B';
    if (totalBytes < 1024 * 1024) return '${(totalBytes / 1024).toStringAsFixed(1)} KB';
    return '${(totalBytes / (1024 * 1024)).toStringAsFixed(2)} MB';
  }
}

/// Crash-safe, concurrency-limited Steam header cover cache stored under
/// `Documents/Steam Idle Automation/cover_cache/`.
///
/// Modes:
/// - `off`: never writes images to disk (ephemeral RAM-only)
/// - `owned`: persists covers on disk for the user's owned library games only
/// - `all`: persists covers on disk for both owned games and Free Packages
class CoverCache {
  CoverCache._();

  static final CoverCache instance = CoverCache._();

  static const String modeOff = 'off';
  static const String modeOwned = 'owned';
  static const String modeAll = 'all';

  static const int _maxConcurrent = 6;

  /// v4.1.1: games without a picture at Steam's fixed address.
  late PictureFinder finder = PictureFinder(fetch: _fetch);

  /// v4.1.7: the pictures of the whole store, when they were loaded in advance.
  Future<Uint8List?> Function(int appid)? archive;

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
  Directory? _cacheDir;
  int _inFlight = 0;
  final Queue<_CoverJob> _queue = Queue<_CoverJob>();
  final Map<int, File?> _diskResolved = {};
  final LinkedHashMap<int, Uint8List> _ramBytes = LinkedHashMap<int, Uint8List>();
  final Set<int> _failed = {};

  /// Bumped whenever the user clicks "Refresh stuck images" or clears cache.
  final ValueNotifier<int> generation = ValueNotifier<int>(0);

  HttpClient _client = HttpClient()
    ..connectionTimeout = const Duration(seconds: 6)
    ..maxConnectionsPerHost = _maxConcurrent;

  String get mode => _mode;
  int get failedCount => _failed.length;

  Map<String, Object> _pictureOptions = kPictureDefaults;
  String _pictureKey = '';

  /// Without [options] and [key] the picture sources stay as they are.
  void configure({required String dataDir, required String mode, Map<String, Object>? options, String? key}) {
    final normalized = (mode == modeOff || mode == modeOwned || mode == modeAll) ? mode : modeOwned;
    final newDirPath = dataDir.isNotEmpty
        ? '${CacheDir.of(dataDir)}${Platform.pathSeparator}cover_cache'
        : '${Directory.systemTemp.path}${Platform.pathSeparator}steam_idle_v2_covers';
    final changedDir = _cacheDir?.path != newDirPath;
    if (options != null) _pictureOptions = options;
    if (key != null) _pictureKey = key;
    if (finder.configure(options: _pictureOptions, key: _pictureKey, folder: newDirPath)) _failed.clear();
    _mode = normalized;
    _cacheDir = Directory(newDirPath);
    if (changedDir) {
      _diskResolved.clear();
    }
    DebugLogger.instance.debug('cover', 'configured mode=$_mode dir=$newDirPath');
  }

  bool _shouldPersistToDisk(bool isOwned) {
    if (_mode == modeAll) return true;
    if (_mode == modeOwned) return isOwned;
    return false;
  }

  Future<Directory> _ensureDir() async {
    _cacheDir ??= Directory(
      '${Directory.systemTemp.path}${Platform.pathSeparator}steam_idle_v2_covers',
    );
    if (!await _cacheDir!.exists()) {
      await _cacheDir!.create(recursive: true);
    }
    return _cacheDir!;
  }

  File? getCachedFileSync(int appid) => _diskResolved[appid];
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

  Future<Uint8List?> _fromArchive(int appid) async {
    final bytes = await archive?.call(appid);
    if (bytes != null) _putRam(appid, bytes);
    return bytes;
  }

  Future<({File? file, Uint8List? bytes})> fetch(
    int appid, {
    required bool isOwned,
    bool forceRefresh = false,
  }) async {
    if (appid <= 0) return (file: null, bytes: null);
    if (!forceRefresh && _failed.contains(appid)) return (file: null, bytes: await _fromArchive(appid));

    if (!forceRefresh) {
      final cachedFile = _diskResolved[appid];
      if (cachedFile != null) return (file: cachedFile, bytes: null);
      final ram = _ramBytes[appid];
      if (ram != null) return (file: null, bytes: ram);
    }

    final persist = _shouldPersistToDisk(isOwned);
    File? diskFile;
    if (persist) {
      final dir = await _ensureDir();
      diskFile = File('${dir.path}${Platform.pathSeparator}$appid.jpg');
      if (!forceRefresh && await diskFile.exists()) {
        final len = await diskFile.length();
        if (len > 256) {
          _diskResolved[appid] = diskFile;
          return (file: diskFile, bytes: null);
        }
      }
    }
    if (!forceRefresh) {
      final stored = await _fromArchive(appid);
      if (stored != null) return (file: null, bytes: stored);
    }

    final completer = Completer<({File? file, Uint8List? bytes})>();
    _queue.add(_CoverJob(
      appid: appid,
      diskFile: diskFile,
      persist: persist,
      completer: completer,
    ));
    _pump();
    return completer.future;
  }

  /// Retries all stuck / failed images immediately and refreshes Flutter's decoded image cache.
  Future<int> refreshStuckImages({bool forceAllVisible = false}) async {
    final retried = _failed.length;
    _failed.clear();
    finder.forgetMissing();
    if (forceAllVisible) {
      _clearRam();
      _diskResolved.clear();
    }
    try {
      PaintingBinding.instance.imageCache.clear();
      PaintingBinding.instance.imageCache.clearLiveImages();
    } catch (_) {}
    generation.value++;
    DebugLogger.instance.info(
      'cover',
      'Cover cache refreshed (cleared $retried failed entries, forceAll=$forceAllVisible, gen=${generation.value})',
    );
    return retried;
  }

  /// Deletes all `.jpg` files inside the `cover_cache` folder and resets memory maps.
  Future<CoverCacheStats> clearDiskCache() async {
    var removedFiles = 0;
    var removedBytes = 0;
    final dir = _cacheDir;
    if (dir != null && await dir.exists()) {
      await for (final entity in dir.list(followLinks: false)) {
        if (entity is! File) continue;
        try {
          final size = await entity.length();
          await entity.delete();
          if (!entity.path.endsWith('.jpg')) continue; // the notes of the finder
          removedBytes += size;
          removedFiles++;
        } catch (_) {}
      }
    }
    _diskResolved.clear();
    _clearRam();
    _failed.clear();
    finder.forgetAll();
    try {
      PaintingBinding.instance.imageCache.clear();
      PaintingBinding.instance.imageCache.clearLiveImages();
    } catch (_) {}
    generation.value++;
    DebugLogger.instance.info('cover', 'Cleared disk cover cache: $removedFiles files ($removedBytes B)');
    return CoverCacheStats(
      fileCount: removedFiles,
      totalBytes: removedBytes,
      failedCount: 0,
      dirPath: dir?.path ?? '',
    );
  }

  Future<CoverCacheStats> stats() async {
    final dir = _cacheDir;
    var count = 0;
    var bytes = 0;
    if (dir != null && await dir.exists()) {
      try {
        await for (final entity in dir.list(followLinks: false)) {
          if (entity is File && entity.path.endsWith('.jpg')) {
            count++;
            bytes += await entity.length();
          }
        }
      } catch (_) {}
    }
    return CoverCacheStats(
      fileCount: count,
      totalBytes: bytes,
      failedCount: _failed.length,
      dirPath: dir?.path ?? '',
    );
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
        job.completer.complete((file: null, bytes: null));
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
      if (!job.completer.isCompleted) job.completer.complete((file: null, bytes: bytes));
    }
  }

  Future<void> _deliver(_CoverJob job, Uint8List? bytes) async {
    if (bytes == null) {
      final stored = await _fromArchive(job.appid); // offline, perhaps
      if (stored == null) _failed.add(job.appid);
      job.completer.complete((file: null, bytes: stored));
      return;
    }
    if (job.persist && job.diskFile != null) {
      await job.diskFile!.writeAsBytes(bytes, flush: false);
      _diskResolved[job.appid] = job.diskFile!;
      job.completer.complete((file: job.diskFile!, bytes: null));
    } else {
      _putRam(job.appid, bytes);
      job.completer.complete((file: null, bytes: bytes));
    }
    DebugLogger.instance.debug('cover', 'loaded appid=${job.appid} bytes=${bytes.length} persisted=${job.persist}');
  }
}

class _CoverJob {
  _CoverJob({
    required this.appid,
    required this.diskFile,
    required this.persist,
    required this.completer,
  });

  final int appid;
  final File? diskFile;
  final bool persist;
  final Completer<({File? file, Uint8List? bytes})> completer;
}

/// Drop-in safe Steam cover widget with fast scroll debounce, Documents disk cache,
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
  File? _file;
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
      _file = null;
      _bytes = null;
      _scheduleLoad();
    }
  }

  void _onCacheGenerationChanged() {
    if (!mounted) return;
    _debounce?.cancel();
    setState(() {
      _file = null;
      _bytes = null;
    });
    _scheduleLoad(forceRefresh: true);
  }

  void _scheduleLoad({bool forceRefresh = false}) {
    if (!forceRefresh) {
      final f = CoverCache.instance.getCachedFileSync(widget.appid);
      if (f != null) {
        _file = f;
        return;
      }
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
      if (mounted && (res.file != null || res.bytes != null)) {
        setState(() {
          _file = res.file;
          _bytes = res.bytes;
        });
      }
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
    if (_file != null) {
      inner = Image.file(
        _file!,
        width: w,
        height: h,
        cacheWidth: cw,
        fit: BoxFit.cover,
        gaplessPlayback: true,
        filterQuality: FilterQuality.low,
        errorBuilder: (_, _, _) => _placeholder(w, h),
      );
    } else if (_bytes != null) {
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
