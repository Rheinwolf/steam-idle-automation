import 'dart:convert';
import 'dart:ffi';
import 'dart:io';

/// Hand running idle workers over to the next program version (v3.6.8).
///
/// Same files as the Python edition (`src/steam_idle/handoff.py`):
/// * `<stop file>.handoff` – `{"deadline": <unix s>, "parent": 0|pid, "v": 1}`;
///   while it exists the worker also writes every line to `<stop file>.out`.
/// * `update_handoff_flutter.json` in the data folder – one entry per running
///   worker plus the modes that were running.
///
/// Like a relay race: the baton (the running game) is never put down, the next
/// runner only has to take it within the exchange zone.
class Handoff {
  Handoff._();

  static const int fileVersion = 1;
  static const double workerGraceSeconds = 300;
  static const double maxAgeSeconds = 600;

  static String handoffPath(String stopFile) => '$stopFile.handoff';
  static String outPath(String stopFile) => '$stopFile.out';
  static String appFile(String dataDir) => '$dataDir${Platform.pathSeparator}update_handoff_flutter.json';

  static double nowSeconds() => DateTime.now().millisecondsSinceEpoch / 1000.0;

  // -- processes ---------------------------------------------------------------

  static bool pidAlive(int pid) {
    if (pid <= 0) return false;
    if (Platform.isWindows) {
      final h = _Win.open(pid);
      if (h == nullptr) return false;
      try {
        return _Win.stillActive(h);
      } finally {
        _Win.close(h);
      }
    }
    try {
      final stat = File('/proc/$pid/stat').readAsStringSync();
      final state = stat.substring(stat.lastIndexOf(')') + 1).trim().split(' ').first;
      return state != 'Z' && state != 'X';
    } catch (_) {
      return false;
    }
  }

  /// Stamp of when [pid] was started ('' when unknown): guards against reused ids.
  static String pidCreated(int pid) {
    if (pid <= 0) return '';
    if (Platform.isWindows) {
      final h = _Win.open(pid);
      if (h == nullptr) return '';
      try {
        return _Win.created(h);
      } finally {
        _Win.close(h);
      }
    }
    try {
      final stat = File('/proc/$pid/stat').readAsStringSync();
      return stat.substring(stat.lastIndexOf(')') + 1).trim().split(' ')[19];
    } catch (_) {
      return '';
    }
  }

  static bool sameProcess(int pid, String created) {
    if (!pidAlive(pid)) return false;
    if (created.isEmpty) return true;
    final now = pidCreated(pid);
    return now.isEmpty || now == created;
  }

  static void killPid(int pid) {
    try {
      Process.killPid(pid);
    } catch (_) {}
  }

  // -- worker files -----------------------------------------------------------------

  static void writeWorkerHandoff(String stopFile, double deadline, {int parent = 0}) {
    final path = handoffPath(stopFile);
    final tmp = File('$path.tmp');
    tmp.writeAsStringSync(jsonEncode({'deadline': (deadline * 10).round() / 10, 'parent': parent, 'v': fileVersion}),
        flush: true);
    tmp.renameSync(path);
  }

  static Map<String, dynamic>? readWorkerHandoff(String stopFile) {
    try {
      final data = jsonDecode(File(handoffPath(stopFile)).readAsStringSync());
      return data is Map<String, dynamic> ? data : null;
    } catch (_) {
      return null;
    }
  }

  static bool claimWorker(String stopFile, int newParent) {
    final info = readWorkerHandoff(stopFile) ?? const {};
    final deadline = (info['deadline'] as num?)?.toDouble() ?? 0.0;
    try {
      writeWorkerHandoff(stopFile, deadline, parent: newParent);
      return true;
    } catch (_) {
      return false;
    }
  }

  /// New complete lines of `<stop file>.out` from byte [offset] on.
  static (List<String>, int) readOutLines(String stopFile, [int offset = 0]) {
    final f = File(outPath(stopFile));
    try {
      final raf = f.openSync();
      try {
        final len = raf.lengthSync();
        if (len <= offset) return (const [], offset);
        raf.setPositionSync(offset);
        final bytes = raf.readSync(len - offset);
        final end = bytes.lastIndexOf(10);
        if (end < 0) return (const [], offset);
        final text = utf8.decode(bytes.sublist(0, end), allowMalformed: true);
        return (text.split('\n').map((l) => l.replaceAll('\r', '')).toList(), offset + end + 1);
      } finally {
        raf.closeSync();
      }
    } catch (_) {
      return (const [], offset);
    }
  }

  /// `finished` / `stopped` / `error` when the worker reported its end.
  static String? finalStatusIn(Iterable<String> lines) {
    String? result;
    for (final line in lines) {
      final i = line.indexOf('STATUS ');
      if (i < 0) continue;
      final word = line.substring(i + 7).trim().split(' ').first;
      if (word == 'done' || word == 'finished') result = 'finished';
      if (word == 'stopped' || word == 'error') result = word;
    }
    return result;
  }

  static void removeWorkerFiles(String stopFile) {
    for (final p in [handoffPath(stopFile), outPath(stopFile)]) {
      try {
        File(p).deleteSync();
      } catch (_) {}
    }
  }

  // -- app file ------------------------------------------------------------------------

  static void saveApp(String path, HandoffData data) {
    final jobs = [...data.jobs]..sort((a, b) => a.mode == b.mode ? a.appid.compareTo(b.appid) : a.mode.compareTo(b.mode));
    final body = {
      'created': (data.created * 10).round() / 10,
      'edition': data.edition,
      if (data.extra.isNotEmpty) 'extra': data.extra,
      'jobs': [for (final j in jobs) j.toJson()],
      'modes': (data.modes.toSet().toList()..sort()),
      'old_pid': data.oldPid,
      'v': fileVersion,
      'version_from': data.versionFrom,
    };
    final f = File(path);
    f.parent.createSync(recursive: true);
    final tmp = File('$path.tmp');
    tmp.writeAsStringSync('${const JsonEncoder.withIndent('  ').convert(body)}\n', flush: true);
    tmp.renameSync(path);
  }

  /// Reads (and by default removes) the hand-over of the previous version.
  static HandoffData? loadApp(String path, {String edition = 'flutter', double? now, bool consume = true}) {
    Object? raw;
    try {
      raw = jsonDecode(File(path).readAsStringSync());
    } catch (_) {
      return null;
    }
    if (consume) {
      try {
        File(path).deleteSync();
      } catch (_) {}
    }
    if (raw is! Map<String, dynamic> || raw['edition'] != edition) return null;
    final created = (raw['created'] as num?)?.toDouble() ?? 0.0;
    final age = (now ?? nowSeconds()) - created;
    // the file holds tenths of a second, maybe rounded up: read at once, it is a blink "from the future"
    if (age < -0.1 || age > maxAgeSeconds) return null;
    final jobs = <HandoffJob>[];
    for (final j in (raw['jobs'] as List? ?? const [])) {
      if (j is Map<String, dynamic>) {
        final job = HandoffJob.fromJson(j);
        if (job != null) jobs.add(job);
      }
    }
    return HandoffData(
      edition: edition,
      oldPid: (raw['old_pid'] as num?)?.toInt() ?? 0,
      created: created,
      versionFrom: '${raw['version_from'] ?? ''}',
      jobs: jobs,
      modes: [for (final m in (raw['modes'] as List? ?? const [])) '$m'],
      extra: raw['extra'] is Map<String, dynamic> ? raw['extra'] as Map<String, dynamic> : const {},
    );
  }
}

class HandoffJob {
  HandoffJob({
    required this.mode,
    required this.appid,
    required this.name,
    required this.pid,
    required this.created,
    required this.stopFile,
    required this.seconds,
    required this.startedWall,
    this.state = 'running',
    this.unlockedNow = 0,
    this.playtimeMinutes = 0,
  });

  /// `idle` | `achievements` (the worker manager's owner).
  final String mode;
  final int appid;
  final String name;
  final int pid;
  final String created;
  final String stopFile;
  final double seconds;
  final double startedWall;
  final String state;
  final int unlockedNow;

  /// Playtime of the game when this run started (so the next version counts the run correctly).
  final double playtimeMinutes;

  HandoffJob withInfo({String? name, double? playtimeMinutes}) => HandoffJob(
        mode: mode,
        appid: appid,
        name: name ?? this.name,
        pid: pid,
        created: created,
        stopFile: stopFile,
        seconds: seconds,
        startedWall: startedWall,
        state: state,
        unlockedNow: unlockedNow,
        playtimeMinutes: playtimeMinutes ?? this.playtimeMinutes,
      );

  Map<String, dynamic> toJson() => {
        'appid': appid,
        'created': created,
        'mode': mode,
        'name': name,
        'pid': pid,
        'playtime_minutes': playtimeMinutes.round(),
        'seconds': seconds,
        'started_wall': (startedWall * 10).round() / 10,
        'state': state,
        'stop_file': stopFile,
        'unlocked_now': unlockedNow,
      };

  static HandoffJob? fromJson(Map<String, dynamic> j) {
    try {
      return HandoffJob(
        mode: j['mode'] as String,
        appid: (j['appid'] as num).toInt(),
        name: '${j['name'] ?? ''}',
        pid: (j['pid'] as num).toInt(),
        created: '${j['created'] ?? ''}',
        stopFile: j['stop_file'] as String,
        seconds: (j['seconds'] as num?)?.toDouble() ?? 0,
        startedWall: (j['started_wall'] as num?)?.toDouble() ?? 0,
        state: '${j['state'] ?? 'running'}',
        unlockedNow: (j['unlocked_now'] as num?)?.toInt() ?? 0,
        playtimeMinutes: (j['playtime_minutes'] as num?)?.toDouble() ?? 0,
      );
    } catch (_) {
      return null;
    }
  }
}

/// v4.2.3: what the next program needs to carry on with Free Packages.
class FreeNote {
  const FreeNote({this.until, this.reason = '', this.claimed = 0});

  /// End of the running wait for Steam's limit; `null` = start adding at once.
  final DateTime? until;
  final String reason;
  final int claimed;

  Map<String, dynamic> toJson() => {
        'claimed': claimed,
        'reason': reason,
        'until': until == null ? 0 : until!.millisecondsSinceEpoch / 1000,
      };

  /// `null` if the previous version was not adding packages.
  static FreeNote? read(Map<String, dynamic> extra, {DateTime? now}) {
    final raw = extra['free'];
    if (raw is! Map) return null;
    final until = raw['until'], claimed = raw['claimed'], start = now ?? DateTime.now();
    DateTime? end;
    if (until is num && until.isFinite && until > 0 && until < 1e11) {
      end = DateTime.fromMillisecondsSinceEpoch((until * 1000).round());
      // longer than a day is nonsense (or the clock was changed)
      if (!end.isAfter(start) || end.difference(start) > const Duration(hours: 24)) end = null;
    }
    return FreeNote(until: end, reason: end == null ? '' : '${raw['reason'] ?? ''}', claimed: claimed is int ? claimed : 0);
  }
}

class HandoffData {
  HandoffData({
    required this.edition,
    required this.oldPid,
    required this.created,
    required this.versionFrom,
    List<HandoffJob>? jobs,
    List<String>? modes,
    this.extra = const {},
  })  : jobs = jobs ?? [],
        modes = modes ?? [];

  final String edition;
  final int oldPid;
  final double created;
  final String versionFrom;

  /// How the window looked (v4.2.0): `auto`, `page`, `window` = tray | minimized | behind | front;
  /// `free` (v4.2.3): see [FreeNote], if packages were being added.
  final Map<String, dynamic> extra;
  List<HandoffJob> jobs;
  final List<String> modes;

  List<HandoffJob> jobsFor(String mode) => jobs.where((j) => j.mode == mode).toList();

  /// v4.1.0: games still running per mode ("playtime" / "achievements"), shown as "being
  /// taken over" until the library is loaded. The workers call playtime "idle".
  Map<String, int> takeoverCounts({bool Function(int pid, String created) alive = Handoff.sameProcess}) {
    final out = <String, int>{};
    for (final j in jobs) {
      final mode = j.mode == 'achievements' ? 'achievements' : 'playtime';
      if ((mode == 'playtime' && j.seconds <= 0) || !alive(j.pid, j.created)) continue;
      out[mode] = (out[mode] ?? 0) + 1;
    }
    return out;
  }
}

typedef _OpenNative = Pointer<Void> Function(Uint32 access, Int32 inherit, Uint32 pid);
typedef _OpenDart = Pointer<Void> Function(int access, int inherit, int pid);
typedef _CloseNative = Int32 Function(Pointer<Void> h);
typedef _CloseDart = int Function(Pointer<Void> h);
typedef _ExitCodeNative = Int32 Function(Pointer<Void> h, Pointer<Uint32> code);
typedef _ExitCodeDart = int Function(Pointer<Void> h, Pointer<Uint32> code);
typedef _TimesNative = Int32 Function(Pointer<Void> h, Pointer<Uint64> a, Pointer<Uint64> b, Pointer<Uint64> c, Pointer<Uint64> d);
typedef _TimesDart = int Function(Pointer<Void> h, Pointer<Uint64> a, Pointer<Uint64> b, Pointer<Uint64> c, Pointer<Uint64> d);
typedef _HeapNative = Pointer<Void> Function();
typedef _HeapAllocNative = Pointer<Uint64> Function(Pointer<Void> heap, Uint32 flags, IntPtr bytes);
typedef _HeapAllocDart = Pointer<Uint64> Function(Pointer<Void> heap, int flags, int bytes);
typedef _HeapFreeNative = Int32 Function(Pointer<Void> heap, Uint32 flags, Pointer<Uint64> mem);
typedef _HeapFreeDart = int Function(Pointer<Void> heap, int flags, Pointer<Uint64> mem);

/// The few kernel32 calls the hand-over needs (Windows only).
class _Win {
  static final DynamicLibrary _k32 = DynamicLibrary.open('kernel32.dll');
  static final _open = _k32.lookupFunction<_OpenNative, _OpenDart>('OpenProcess');
  static final _close = _k32.lookupFunction<_CloseNative, _CloseDart>('CloseHandle');
  static final _exitCode = _k32.lookupFunction<_ExitCodeNative, _ExitCodeDart>('GetExitCodeProcess');
  static final _times = _k32.lookupFunction<_TimesNative, _TimesDart>('GetProcessTimes');
  static final _heap = _k32.lookupFunction<_HeapNative, _HeapNative>('GetProcessHeap');
  static final _alloc = _k32.lookupFunction<_HeapAllocNative, _HeapAllocDart>('HeapAlloc');
  static final _free = _k32.lookupFunction<_HeapFreeNative, _HeapFreeDart>('HeapFree');

  static Pointer<Void> open(int pid) => _open(0x1000, 0, pid); // PROCESS_QUERY_LIMITED_INFORMATION
  static void close(Pointer<Void> h) => _close(h);

  static bool stillActive(Pointer<Void> h) {
    final mem = _alloc(_heap(), 0x08, 8);
    try {
      if (_exitCode(h, mem.cast<Uint32>()) == 0) return false;
      return mem.cast<Uint32>().value == 259; // STILL_ACTIVE
    } finally {
      _free(_heap(), 0, mem);
    }
  }

  static String created(Pointer<Void> h) {
    final mem = _alloc(_heap(), 0x08, 32);
    try {
      if (_times(h, mem, mem + 1, mem + 2, mem + 3) == 0) return '';
      return '${mem.value}';
    } finally {
      _free(_heap(), 0, mem);
    }
  }
}
