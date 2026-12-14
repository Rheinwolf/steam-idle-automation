import 'dart:async';
import 'dart:convert';
import 'dart:io';

/// Shared 32-slot Steam process pool (matches Steam's 32 concurrent-app limit).
class SteamSlotPool {
  SteamSlotPool({this.maxSlots = 32});

  final int maxSlots;
  final Map<int, String> _active = {};

  int get activeCount => _active.length;
  int get freeSlots => (maxSlots - _active.length).clamp(0, maxSlots);
  bool isRunning(int appid) => _active.containsKey(appid);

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
    required this.process,
    required this.stopFile,
  });

  final int appid;
  final Process process;
  final File stopFile;
}

/// Manages real native `steam_worker.exe` OS processes (1 process per Steam AppID).
class NativeWorkerManager {
  NativeWorkerManager({
    required this.pool,
    required this.onStatus,
  });

  final SteamSlotPool pool;
  final void Function(int appid, String status, String detail) onStatus;
  final Map<int, ActiveWorkerJob> _jobs = {};
  Directory? _stopDir;

  bool get hasRunning => _jobs.isNotEmpty;
  Set<int> get runningAppIds => _jobs.keys.toSet();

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
    void Function(int appid, int unlocked, int total)? onAchProgress,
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
    ];

    try {
      final proc = await Process.start(
        workerExe,
        args,
        environment: env,
        runInShell: false,
      );

      final job = ActiveWorkerJob(appid: appid, process: proc, stopFile: stopFile);
      _jobs[appid] = job;

      proc.stdout.transform(utf8.decoder).transform(const LineSplitter()).listen((line) {
        if (line.startsWith('STATUS running')) {
          onStatus(appid, 'running', achievementsOnly ? 'Achievements aktiv' : 'Steamworks aktiv');
        } else if (line.startsWith('ACH_PROGRESS ') || line.startsWith('ACH_DONE ')) {
          final parts = line.split(' ');
          if (parts.length >= 2) {
            final nums = parts[1].split('/');
            if (nums.length == 2) {
              final u = int.tryParse(nums[0]) ?? 0;
              final t = int.tryParse(nums[1]) ?? 0;
              onAchProgress?.call(appid, u, t);
            } else if (nums.length == 3) {
              final u = int.tryParse(nums[1]) ?? 0;
              final t = int.tryParse(nums[2]) ?? 0;
              onAchProgress?.call(appid, u, t);
            }
          }
        } else if (line.startsWith('ERROR ')) {
          onStatus(appid, 'error', line.substring(6));
        }
      });

      unawaited(proc.exitCode.then((code) {
        _jobs.remove(appid);
        pool.release(appid);
        try {
          if (stopFile.existsSync()) stopFile.deleteSync();
        } catch (_) {}
        onStatus(appid, code == 0 ? 'finished' : 'error', 'exit=$code');
      }));

      return true;
    } catch (e) {
      pool.release(appid);
      onStatus(appid, 'error', '$e');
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

  Future<void> stopAll() async {
    final ids = _jobs.keys.toList();
    for (final id in ids) {
      await stopGame(id);
    }
  }
}
