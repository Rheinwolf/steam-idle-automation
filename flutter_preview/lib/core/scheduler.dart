import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'debug_log.dart';

/// Shared 32-slot Steam process pool enforcing Steam's 32 concurrent-app limit
/// across independent Playtime (`idle`) and Achievements (`achievements`) runners.
class SteamSlotPool {
  SteamSlotPool({this.maxSlots = 32});

  final int maxSlots;
  final Map<int, String> _active = {};

  int get activeCount => _active.length;
  int get freeSlots => (maxSlots - _active.length).clamp(0, maxSlots);
  bool isRunning(int appid) => _active.containsKey(appid);
  String? ownerOf(int appid) => _active[appid];

  int activeForOwner(String owner) => _active.values.where((v) => v == owner).length;

  bool tryAcquire(int appid, String owner) {
    if (_active.containsKey(appid) || _active.length >= maxSlots) return false;
    _active[appid] = owner;
    return true;
  }

  void release(int appid) {
    _active.remove(appid);
  }
}

class ActiveWorkerJob {
  ActiveWorkerJob({
    required this.appid,
    required this.owner,
    required this.process,
    required this.stopFile,
    required this.startedAt,
  });

  final int appid;
  final String owner; // 'idle' | 'achievements'
  final Process process;
  final File stopFile;
  final DateTime startedAt;
}

/// Manages real native `steam_worker.exe` OS processes (1 process per Steam AppID).
/// Strictly isolates `idle` and `achievements` so stopping one NEVER stops the other.
class NativeWorkerManager {
  NativeWorkerManager({
    required this.pool,
    required this.onStatus,
    this.onRunEnded,
  });

  final SteamSlotPool pool;

  /// `status` is `running`, `finished` (ran its full time), `stopped` (stop
  /// file / Stop button, exit 0) or `error` (any other exit).
  final void Function(int appid, String owner, String status, String detail) onStatus;

  /// Called once per ended worker, before [onStatus], with how long it really
  /// ran – so the app can count that time even when the run ended early.
  final void Function(int appid, String owner, double elapsedSeconds)? onRunEnded;
  final Map<int, ActiveWorkerJob> _jobs = {};
  Directory? _stopDir;

  bool get hasRunning => _jobs.isNotEmpty;
  bool hasRunningForOwner(String owner) => _jobs.values.any((j) => j.owner == owner);
  int activeCountForOwner(String owner) => _jobs.values.where((j) => j.owner == owner).length;
  Set<int> runningAppIdsForOwner(String owner) =>
      _jobs.values.where((j) => j.owner == owner).map((j) => j.appid).toSet();

  static String? findWorkerExe() {
    final dir = File(Platform.resolvedExecutable).parent.path;
    final exe = File('$dir${Platform.pathSeparator}steam_worker.exe');
    return exe.existsSync() ? exe.path : null;
  }

  Future<bool> startGame({
    required int appid,
    required String dllPath,
    required double seconds,
    String owner = 'idle',
    bool achievementsOnly = false,
    int achievementsMax = 0,
    double achievementsDelay = 1.0,
    double achievementsDelayMax = 0.0,
    bool achievementsNatural = false,
    String steamPath = '',
    void Function(int appid, int unlocked, int total)? onAchProgress,
    void Function(int appid, int newlyUnlocked, int unlocked, int total, double elapsedSec)? onAchDone,
  }) async {
    final workerExe = findWorkerExe();
    if (workerExe == null) return false;
    if (!pool.tryAcquire(appid, owner)) return false;

    _stopDir ??= await Directory.systemTemp.createTemp('steam_idle_v2_');
    final stopFile = File('${_stopDir!.path}${Platform.pathSeparator}stop_$appid');
    if (await stopFile.exists()) {
      await stopFile.delete();
    }

    final env = Map<String, String>.from(Platform.environment);
    env['SteamAppId'] = '$appid';
    env.remove('SteamOverlayGameId'); // prevent Steam from creating fake "installed" leftovers

    final args = <String>[
      '--appid',
      '$appid',
      '--dll',
      dllPath,
      '--seconds',
      seconds.toStringAsFixed(0),
      '--stop-file',
      stopFile.path,
      if (achievementsOnly) '--achievements-only',
      if (achievementsOnly) ...['--achievements-max', '$achievementsMax'],
      if (achievementsOnly) ...['--achievements-delay', achievementsDelay.toStringAsFixed(2)],
      if (achievementsOnly && achievementsDelayMax > achievementsDelay)
        ...['--achievements-delay-max', achievementsDelayMax.toStringAsFixed(2)],
      if (achievementsOnly && achievementsNatural) '--achievements-natural',
      if (achievementsOnly && steamPath.isNotEmpty) ...['--steam-path', steamPath],
    ];

    try {
      final proc = await Process.start(
        workerExe,
        args,
        environment: env,
        runInShell: false,
      );
      DebugLogger.instance.debug(
        'worker',
        'spawned pid=${proc.pid} appid=$appid owner=$owner achOnly=$achievementsOnly seconds=${seconds.toStringAsFixed(0)}',
      );

      final job = ActiveWorkerJob(
        appid: appid,
        owner: owner,
        process: proc,
        stopFile: stopFile,
        startedAt: DateTime.now(),
      );
      _jobs[appid] = job;
      var sawStopped = false;

      // Use allowMalformed UTF-8 decoding so non-ASCII/Japanese/emoji game output never crashes!
      proc.stdout
          .transform(const Utf8Decoder(allowMalformed: true))
          .transform(const LineSplitter())
          .listen((line) {
        if (line.startsWith('STATUS stopped')) {
          sawStopped = true;
        } else if (line.startsWith('STATUS running')) {
          onStatus(appid, owner, 'running', achievementsOnly ? 'Achievements aktiv' : 'Steamworks aktiv');
        } else if (line.startsWith('ACH_PROGRESS ')) {
          final parts = line.split(' ');
          if (parts.length >= 2) {
            final nums = parts[1].split('/');
            if (nums.length == 2) {
              onAchProgress?.call(appid, int.tryParse(nums[0]) ?? 0, int.tryParse(nums[1]) ?? 0);
            }
          }
        } else if (line.startsWith('ACH_DONE ')) {
          final parts = line.split(' ');
          if (parts.length >= 2) {
            final nums = parts[1].split('/');
            if (nums.length == 3) {
              final elapsed = DateTime.now().difference(job.startedAt).inMilliseconds / 1000.0;
              onAchDone?.call(
                appid,
                int.tryParse(nums[0]) ?? 0,
                int.tryParse(nums[1]) ?? 0,
                int.tryParse(nums[2]) ?? 0,
                elapsed,
              );
            }
          }
        } else if (line.startsWith('ERROR ')) {
          onStatus(appid, owner, 'error', line.substring(6));
        }
      });

      unawaited(proc.exitCode.then((code) async {
        // Let the stdout listener see the last lines (STATUS stopped/done) first.
        await Future<void>.delayed(const Duration(milliseconds: 50));
        final elapsed = DateTime.now().difference(job.startedAt).inMilliseconds / 1000.0;
        final stopped = sawStopped || stopFile.existsSync();
        DebugLogger.instance.debug(
          'worker',
          'exited appid=$appid owner=$owner code=$code stopped=$stopped elapsed=${elapsed.toStringAsFixed(0)}s',
        );
        _jobs.remove(appid);
        pool.release(appid);
        try {
          if (stopFile.existsSync()) stopFile.deleteSync();
        } catch (_) {}
        try {
          onRunEnded?.call(appid, owner, elapsed);
        } catch (_) {}
        final status = code != 0 ? 'error' : (stopped ? 'stopped' : 'finished');
        onStatus(appid, owner, status, 'exit=$code');
      }));

      return true;
    } catch (e) {
      pool.release(appid);
      onStatus(appid, owner, 'error', '$e');
      return false;
    }
  }

  Future<void> stopGame(int appid) async {
    final job = _jobs[appid];
    if (job == null) return;
    try {
      await job.stopFile.writeAsString('stop');
    } catch (_) {}
    Future<void>.delayed(const Duration(seconds: 3), () {
      if (_jobs.containsKey(appid)) {
        job.process.kill();
      }
    });
  }

  /// Stops ONLY workers belonging to [owner] (`'idle'` or `'achievements'`),
  /// leaving the other mode running untouched!
  Future<void> stopOwner(String owner) async {
    final ids = _jobs.values.where((j) => j.owner == owner).map((j) => j.appid).toList();
    for (final id in ids) {
      await stopGame(id);
    }
  }

  Future<void> stopAll() async {
    final ids = _jobs.keys.toList();
    for (final id in ids) {
      await stopGame(id);
    }
  }
}
