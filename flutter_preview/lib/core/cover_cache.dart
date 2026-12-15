import 'dart:async';
import 'dart:collection';
import 'dart:io';

import 'package:flutter/material.dart';

/// Crash-safe, concurrency-limited, disk-backed Steam header cover loader.
///
/// Prevents hundreds of simultaneous TLS connections and image decodes when
/// scrolling rapidly through 500+ games or 60,000+ Free Packages.
class CoverCache {
  CoverCache._();

  static final CoverCache instance = CoverCache._();

  static const int _maxConcurrent = 6;
  int _inFlight = 0;
  final Queue<_CoverJob> _queue = Queue<_CoverJob>();
  final Map<int, File?> _memoryResolved = {};
  final Set<int> _failed = {};
  Directory? _cacheDir;
  final HttpClient _client = HttpClient()
    ..connectionTimeout = const Duration(seconds: 6)
    ..maxConnectionsPerHost = _maxConcurrent;

  Future<Directory> _ensureDir() async {
    if (_cacheDir != null) return _cacheDir!;
    final dir = Directory('${Directory.systemTemp.path}${Platform.pathSeparator}steam_idle_v2_covers');
    if (!await dir.exists()) {
      await dir.create(recursive: true);
    }
    _cacheDir = dir;
    return dir;
  }

  File? getCachedSync(int appid) => _memoryResolved[appid];

  void close() {
    _queue.clear();
    _client.close(force: true);
  }

  Future<File?> fetch(int appid) async {
    if (appid <= 0 || _failed.contains(appid)) return null;
    if (_memoryResolved.containsKey(appid)) return _memoryResolved[appid];

    final dir = await _ensureDir();
    final file = File('${dir.path}${Platform.pathSeparator}$appid.jpg');
    if (await file.exists()) {
      final len = await file.length();
      if (len > 256) {
        _memoryResolved[appid] = file;
        return file;
      }
    }

    final completer = Completer<File?>();
    _queue.add(_CoverJob(appid: appid, file: file, completer: completer));
    _pump();
    return completer.future;
  }

  void _pump() {
    while (_inFlight < _maxConcurrent && _queue.isNotEmpty) {
      final job = _queue.removeFirst();
      if (_memoryResolved.containsKey(job.appid)) {
        job.completer.complete(_memoryResolved[job.appid]);
        continue;
      }
      if (_failed.contains(job.appid)) {
        job.completer.complete(null);
        continue;
      }
      _inFlight++;
      unawaited(_download(job));
    }
  }

  Future<void> _download(_CoverJob job) async {
    try {
      final uri = Uri.https(
        'cdn.cloudflare.steamstatic.com',
        '/steam/apps/${job.appid}/header.jpg',
      );
      final req = await _client.getUrl(uri);
      final resp = await req.close().timeout(const Duration(seconds: 8));
      if (resp.statusCode == 200) {
        final bytes = await resp.fold<List<int>>(<int>[], (acc, chunk) {
          acc.addAll(chunk);
          return acc;
        });
        if (bytes.length > 256) {
          await job.file.writeAsBytes(bytes, flush: false);
          _memoryResolved[job.appid] = job.file;
          job.completer.complete(job.file);
          return;
        }
      } else {
        await resp.drain<void>();
      }
      _failed.add(job.appid);
      job.completer.complete(null);
    } catch (_) {
      _failed.add(job.appid);
      if (!job.completer.isCompleted) {
        job.completer.complete(null);
      }
    } finally {
      _inFlight--;
      _pump();
    }
  }
}

class _CoverJob {
  _CoverJob({required this.appid, required this.file, required this.completer});

  final int appid;
  final File file;
  final Completer<File?> completer;
}

/// Drop-in safe Steam cover widget with fast scroll debounce & disk caching.
class SteamCoverImage extends StatefulWidget {
  const SteamCoverImage({
    super.key,
    required this.appid,
    required this.width,
    required this.height,
    required this.placeholderColor,
    required this.iconColor,
    this.icon = Icons.videogame_asset_rounded,
    this.borderRadius = 4,
  });

  final int appid;
  final double width;
  final double height;
  final Color placeholderColor;
  final Color iconColor;
  final IconData icon;
  final double borderRadius;

  @override
  State<SteamCoverImage> createState() => _SteamCoverImageState();
}

class _SteamCoverImageState extends State<SteamCoverImage> {
  File? _file;
  Timer? _debounce;

  @override
  void initState() {
    super.initState();
    _scheduleLoad();
  }

  @override
  void didUpdateWidget(covariant SteamCoverImage oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.appid != widget.appid) {
      _debounce?.cancel();
      _file = null;
      _scheduleLoad();
    }
  }

  void _scheduleLoad() {
    final cached = CoverCache.instance.getCachedSync(widget.appid);
    if (cached != null) {
      _file = cached;
      return;
    }
    // Short 45ms debounce skips transient rows while flinging through 500+ items
    _debounce = Timer(const Duration(milliseconds: 45), () async {
      final f = await CoverCache.instance.fetch(widget.appid);
      if (mounted && f != null) {
        setState(() => _file = f);
      }
    });
  }

  @override
  void dispose() {
    _debounce?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final w = widget.width;
    final h = widget.height;
    return ClipRRect(
      borderRadius: BorderRadius.circular(widget.borderRadius),
      child: _file != null
          ? Image.file(
              _file!,
              width: w,
              height: h,
              cacheWidth: (w * 2).round().clamp(64, 460),
              fit: BoxFit.cover,
              gaplessPlayback: true,
              filterQuality: FilterQuality.low,
              errorBuilder: (_, _, _) => _placeholder(w, h),
            )
          : _placeholder(w, h),
    );
  }

  Widget _placeholder(double w, double h) => Container(
        width: w,
        height: h,
        color: widget.placeholderColor,
        child: Icon(widget.icon, size: (h * 0.55).clamp(12, 28), color: widget.iconColor),
      );
}
