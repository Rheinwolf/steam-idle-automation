import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'debug_log.dart';
import 'handoff.dart';
import 'licence.dart';
import 'steam_paths.dart';
import 'unlock_pacing.dart';

/// Shared 32-slot Steam process pool enforcing Steam's 32 concurrent-app limit
/// across independent Playtime (`idle`) and Achievements (`achievements`) runners.
class SteamSlotPool {
  SteamSlotPool({this.maxSlots = 32});

  /// v4.4.2: fewer while the person plays a game of their own (see limit_watch.dart).
  int maxSlots;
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

  /// v4.6.0: a game that runs already has its place, even in a full pool.
  void hold(int appid, String owner) => _active.putIfAbsent(appid, () => owner);

  void release(int appid) {
    _active.remove(appid);
  }

  final Set<int> _asked = {}; // v4.1.3: games of trading cards that wait for a place

  /// Places somebody waits for in [waitForRoom] (Playtime makes room for them).
  int get asked => _asked.length;

  /// v4.1.3: with shared places Playtime fills the whole pool. It sees that somebody asks, pauses one
  /// game and leaves its place alone. Ends as soon as [appid] could start, or after [timeout].
  Future<void> waitForRoom(int appid, Duration timeout, {bool Function()? cancelled}) async {
    if (freeSlots > 0 || isRunning(appid)) return;
    final watch = Stopwatch()..start();
    _asked.add(appid);
    try {
      while (freeSlots == 0 && watch.elapsed < timeout && !(cancelled?.call() ?? false)) {
        await Future<void>.delayed(const Duration(milliseconds: 200));
      }
    } finally {
      _asked.remove(appid);
    }
  }
}

class ActiveWorkerJob {
  ActiveWorkerJob({
    required this.appid,
    required this.owner,
    required this.process,
    required this.stopFile,
    required this.startedAt,
    this.seconds = 0,
    int? pid,
    this.created = '',
  }) : pid = pid ?? process?.pid ?? 0;

  final int appid;
  final String owner; // 'idle' | 'achievements'
  /// null for a worker taken over from the previous program version (v3.6.8).
  final Process? process;
  final File stopFile;
  final DateTime startedAt;
  final double seconds;
  final int pid;
  final String created;
  String state = 'starting';
  int unlockedNow = 0;

  bool get adopted => process == null;

  void kill() {
    final p = process;
    if (p != null) {
      p.kill();
    } else if (Handoff.sameProcess(pid, created)) {
      Handoff.killPid(pid);
    }
  }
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

  /// v4.0.2: no game may start while the Steam account changes.
  bool blocked = false;

  /// `status` is `running`, `finished` (ran its full time), `stopped` (stop
  /// file / Stop button, exit 0), `no_licence` (v4.1.8: Steam refuses this game) or `error` (any other exit).
  final void Function(int appid, String owner, String status, String detail) onStatus;

  /// Called once per ended worker, before [onStatus], with how long it really
  /// ran – so the app can count that time even when the run ended early.
  final void Function(int appid, String owner, double elapsedSeconds)? onRunEnded;
  final Map<int, ActiveWorkerJob> _jobs = {};
  Directory? _stopDir;

  Iterable<ActiveWorkerJob> get jobs => _jobs.values;
  bool get hasRunning => _jobs.isNotEmpty;
  int get count => _jobs.length;
  bool hasRunningForOwner(String owner) => _jobs.values.any((j) => j.owner == owner);
  int activeCountForOwner(String owner) => _jobs.values.where((j) => j.owner == owner).length;
  Set<int> runningAppIdsForOwner(String owner) =>
      _jobs.values.where((j) => j.owner == owner).map((j) => j.appid).toSet();

  /// v4.4.8: how long the job of a game runs and how long it still will (for the phone); `null` = not running.
  Map<String, dynamic>? runOf(int appid, String owner) {
    final job = _jobs[appid];
    if (job == null || job.owner != owner) return null;
    final elapsed = DateTime.now().difference(job.startedAt).inSeconds;
    final left = job.seconds.round() - elapsed;
    return {'elapsed': elapsed, 'remaining': left > 0 ? left : 0, 'unlocked_now': job.unlockedNow};
  }

  static String? findWorkerExe() {
    final dir = File(Platform.resolvedExecutable).parent.path;
    final exe = File(SteamPaths.join([dir, SteamPaths.workerName()]));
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
    String pacing = '',
    String pacingKey = '',
    void Function(int appid, int unlocked, int total)? onAchProgress,
    void Function(int appid, int newlyUnlocked, int unlocked, int total, double elapsedSec)? onAchDone,
  }) async {
    final workerExe = findWorkerExe();
    if (blocked || workerExe == null) return false;
    if (!pool.tryAcquire(appid, owner)) return false;

    _stopDir ??= await Directory.systemTemp.createTemp('steam_idle_v2_');
    final stopFile = File('${_stopDir!.path}${Platform.pathSeparator}stop_$appid');
    if (await stopFile.exists()) {
      await stopFile.delete();
    }

    final env = Map<String, String>.from(Platform.environment);
    env['SteamAppId'] = '$appid';
    env.remove(UnlockPacing.keyEnv);
    if (pacingKey.isNotEmpty) env[UnlockPacing.keyEnv] = pacingKey;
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
      if (achievementsOnly && pacing.isNotEmpty) ...['--achievements-pacing', pacing],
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
        seconds: seconds,
        created: Handoff.pidCreated(proc.pid),
      );
      _jobs[appid] = job;
      final ctx = _LineContext(achievementsOnly, onAchProgress, onAchDone);
      _ctx[appid] = ctx;

      // Use allowMalformed UTF-8 decoding so non-ASCII/Japanese/emoji game output never crashes!
      proc.stdout
          .transform(const Utf8Decoder(allowMalformed: true))
          .transform(const LineSplitter())
          .listen((line) => _handleLine(job, ctx, line), onError: (Object _) {});

      unawaited(proc.exitCode.then((code) async {
        // Let the stdout listener see the last lines (STATUS stopped/done) first.
        await Future<void>.delayed(const Duration(milliseconds: 50));
        _ended(job, ctx, code);
      }));

      return true;
    } catch (e) {
      pool.release(appid);
      onStatus(appid, owner, 'error', '$e');
      return false;
    }
  }


  final Map<int, _LineContext> _ctx = {};

  void _handleLine(ActiveWorkerJob job, _LineContext ctx, String line) {
    final appid = job.appid;
    final owner = job.owner;
    if (line.startsWith('STATUS stopped')) {
      ctx.sawStopped = true;
    } else if (line.startsWith('STATUS done')) {
      ctx.sawDone = true;
    } else if (line.startsWith('STATUS no_licence')) {
      ctx.noLicence = true;
    } else if (line.startsWith('STATUS running')) {
      job.state = 'running';
      onStatus(appid, owner, 'running', ctx.achievementsOnly ? 'Achievements aktiv' : 'Steamworks aktiv');
    } else if (line.startsWith('ACH_PROGRESS ')) {
      final parts = line.split(' ');
      if (parts.length >= 2) {
        final nums = parts[1].split('/');
        if (nums.length == 2) {
          job.unlockedNow = int.tryParse(nums[0]) ?? job.unlockedNow;
          ctx.onAchProgress?.call(appid, int.tryParse(nums[0]) ?? 0, int.tryParse(nums[1]) ?? 0);
        }
      }
    } else if (line.startsWith('ACH_DONE ')) {
      final parts = line.split(' ');
      if (parts.length >= 2) {
        final nums = parts[1].split('/');
        if (nums.length == 3) {
          if (job.stopFile.existsSync()) {
            // Stopped half-way: only the numbers count, the game is not finished.
            ctx.onAchProgress?.call(appid, int.tryParse(nums[1]) ?? 0, int.tryParse(nums[2]) ?? 0);
            return;
          }
          final elapsed = DateTime.now().difference(job.startedAt).inMilliseconds / 1000.0;
          ctx.onAchDone?.call(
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
  }

  void _ended(ActiveWorkerJob job, _LineContext ctx, int code) {
    if (_detached && !job.adopted && _jobs[job.appid] != job) return; // handed over, the next version reports it
    final appid = job.appid;
    final owner = job.owner;
    final stopFile = job.stopFile;
    final elapsed = DateTime.now().difference(job.startedAt).inMilliseconds / 1000.0;
    final stopped = ctx.sawStopped || stopFile.existsSync();
    DebugLogger.instance.debug(
      'worker',
      'exited appid=$appid owner=$owner code=$code stopped=$stopped adopted=${job.adopted} elapsed=${elapsed.toStringAsFixed(0)}s',
    );
    if (_jobs[appid] == job) _jobs.remove(appid);
    _ctx.remove(appid);
    pool.release(appid);
    try {
      if (stopFile.existsSync()) stopFile.deleteSync();
    } catch (_) {}
    if (job.adopted) Handoff.removeWorkerFiles(stopFile.path);
    try {
      onRunEnded?.call(appid, owner, elapsed);
    } catch (_) {}
    final status = ctx.noLicence
        ? Licence.noLicence
        : code != 0
            ? 'error'
            : (stopped ? 'stopped' : 'finished');
    onStatus(appid, owner, status, 'exit=$code');
  }

  // -- v3.6.8: hand running workers over to the next program version ----------------

  /// Every running worker of [owners] gets a `.handoff` file and is returned as
  /// a record; the workers keep running, this manager forgets them.
  List<HandoffJob> detachForHandoff({Set<String> owners = const {'idle', 'achievements'}, double grace = Handoff.workerGraceSeconds}) {
    final deadline = Handoff.nowSeconds() + grace;
    final out = <HandoffJob>[];
    for (final job in _jobs.values.where((j) => owners.contains(j.owner)).toList()) {
      try {
        Handoff.writeWorkerHandoff(job.stopFile.path, deadline);
      } catch (e) {
        DebugLogger.instance.warn('update', 'could not hand over appid=${job.appid}: $e');
        continue;
      }
      out.add(HandoffJob(
        mode: job.owner,
        appid: job.appid,
        name: '',
        pid: job.pid,
        created: job.created,
        stopFile: job.stopFile.path,
        seconds: job.seconds,
        startedWall: job.startedAt.millisecondsSinceEpoch / 1000.0,
        state: job.state,
        unlockedNow: job.unlockedNow,
      ));
      _jobs.remove(job.appid);
      _ctx.remove(job.appid);
      pool.release(job.appid);
    }
    _detached = true;
    return out;
  }

  bool _detached = false;

  /// True after [detachForHandoff]: exit events of the old pipes are ignored.
  bool get detached => _detached;

  /// Takes over a worker the previous version left running. Returns false when
  /// it ended in the meantime (then [onStatus] already reported how).
  bool adopt(
    HandoffJob rec, {
    void Function(int appid, int unlocked, int total)? onAchProgress,
    void Function(int appid, int newlyUnlocked, int unlocked, int total, double elapsedSec)? onAchDone,
  }) {
    if (_jobs.containsKey(rec.appid)) return false;
    if (!Handoff.sameProcess(rec.pid, rec.created)) {
      final (lines, _) = Handoff.readOutLines(rec.stopFile);
      Handoff.removeWorkerFiles(rec.stopFile);
      if (Handoff.finalStatusIn(lines) == 'finished') onStatus(rec.appid, rec.mode, 'finished', 'update');
      return false;
    }
    Handoff.claimWorker(rec.stopFile, pid);
    pool.hold(rec.appid, rec.mode);
    final job = ActiveWorkerJob(
      appid: rec.appid,
      owner: rec.mode,
      process: null,
      stopFile: File(rec.stopFile),
      startedAt: DateTime.fromMillisecondsSinceEpoch((rec.startedWall * 1000).round()),
      seconds: rec.seconds,
      pid: rec.pid,
      created: rec.created,
    )
      ..state = rec.state
      ..unlockedNow = rec.unlockedNow;
    _jobs[rec.appid] = job;
    final ctx = _LineContext(rec.mode == 'achievements', onAchProgress, onAchDone);
    _ctx[rec.appid] = ctx;
    var offset = 0;
    Timer.periodic(const Duration(seconds: 1), (t) {
      final (lines, next) = Handoff.readOutLines(rec.stopFile, offset);
      offset = next;
      for (final l in lines) {
        _handleLine(job, ctx, l);
      }
      if (_jobs[rec.appid] != job) {
        t.cancel();
        return;
      }
      if (!Handoff.sameProcess(rec.pid, rec.created)) {
        t.cancel();
        final (rest, _) = Handoff.readOutLines(rec.stopFile, offset);
        for (final l in rest) {
          _handleLine(job, ctx, l);
        }
        _ended(job, ctx, 0);
      }
    });
    DebugLogger.instance.info('update', 'took over worker pid=${rec.pid} appid=${rec.appid} owner=${rec.mode}');
    return true;
  }

  /// [grace]: how long the worker may take to end cleanly before it is killed.
  Future<void> stopGame(int appid, {Duration grace = const Duration(seconds: 3)}) async {
    final job = _jobs[appid];
    if (job == null) return;
    try {
      await job.stopFile.writeAsString('stop');
    } catch (_) {}
    Future<void>.delayed(grace, () {
      if (_jobs[appid] == job) {
        job.kill();
      }
    });
  }

  /// Stops ONLY workers belonging to [owner] (`'idle'` or `'achievements'`),
  /// leaving the other mode running untouched!
  Future<void> stopOwner(String owner, {Duration grace = const Duration(seconds: 3)}) async {
    final ids = _jobs.values.where((j) => j.owner == owner).map((j) => j.appid).toList();
    for (final id in ids) {
      await stopGame(id, grace: grace);
    }
  }

  /// Whatever did not listen is ended the hard way (v4.4.0).
  void killAll() {
    for (final job in _jobs.values.toList()) {
      job.kill();
    }
  }

  Future<void> stopAll() async {
    final ids = _jobs.keys.toList();
    for (final id in ids) {
      await stopGame(id);
    }
  }
}

class _LineContext {
  _LineContext(this.achievementsOnly, this.onAchProgress, this.onAchDone);

  final bool achievementsOnly;
  final void Function(int appid, int unlocked, int total)? onAchProgress;
  final void Function(int appid, int newlyUnlocked, int unlocked, int total, double elapsedSec)? onAchDone;
  bool sawStopped = false;
  bool sawDone = false;
  bool noLicence = false;
}
