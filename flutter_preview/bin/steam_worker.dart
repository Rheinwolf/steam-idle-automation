import 'dart:async';
import 'dart:convert';
import 'dart:ffi';
import 'dart:io';
import 'dart:math' as math;

// v3.7.4: relative imports on purpose, so flutter_preview/worker can build this file
// without the app's packages (sqlite3 build hooks block `dart compile exe`).
// ignore_for_file: avoid_relative_lib_imports
import '../lib/core/ach_schema.dart';
import '../lib/core/achievement_view.dart';
import '../lib/core/stats_editor.dart';
import '../lib/core/steam_ffi.dart';
import '../lib/core/unlock_pacing.dart';

/// Standalone pure-Dart FFI Steamworks worker (`dart compile exe bin/steam_worker.dart -o steam_worker.exe`).
///
/// Supports both playtime idling and paced `ISteamUserStats` achievement unlocking
/// using only standard `dart:ffi` (zero third-party packages).


// v3.6.8: when the app hands this worker over to its next version, "<stop file>.handoff"
// exists and every line is also appended to "<stop file>.out" (the pipe to the old
// window is gone then). Same files as the Python edition (src/steam_idle/handoff.py).
String? _handoffPath;
String? _outPath;
var _stdoutBroken = false;

void _say(String line) {
  final h = _handoffPath;
  final o = _outPath;
  if (h != null && o != null && File(h).existsSync()) {
    try {
      File(o).writeAsStringSync('$line\n', mode: FileMode.append, flush: true);
    } catch (_) {}
  }
  if (_stdoutBroken) return;
  try {
    stdout.writeln(line);
  } catch (_) {
    _stdoutBroken = true;
  }
}

String _cString(Pointer<Uint8> p) {
  var len = 0;
  while (p[len] != 0 && len < 512) {
    len++;
  }
  return utf8.decode(p.asTypedList(len), allowMalformed: true);
}

Future<void> _unlockAchievements(
  SteamStats? api,
  VoidDart runCallbacks,
  File? stopFile, {
  required int maxCount,
  required double delaySec,
  double delayMaxSec = 0,
  Map<String, double> naturalRates = const {},
  Set<String> protectedNames = const {},
  Future<List<PaceStep>> Function(List<String> locked, List<String> names)? planner,
}) async {
  if (api == null) {
    _say('ACH_DONE 0/0/0');
    return;
  }
  final stats = api.self;
  try {
    api.request?.call(stats);
  } catch (_) {}

  // Pump callbacks briefly so Steam delivers stats from local client cache
  for (var i = 0; i < 15; i++) {
    runCallbacks();
    if (stopFile != null && stopFile.existsSync()) return;
    await Future<void>.delayed(const Duration(milliseconds: 100));
  }

  final getNum = api.getNum;
  final getName = api.getName;
  final getAch = api.getAch;
  final setAch = api.setAch;
  final storeStats = api.storeStats;

  final total = getNum(stats);
  if (total == 0) {
    _say('ACH_DONE 0/0/0');
    return;
  }

  // Zeroed native bool flag (works on Windows, Linux and macOS)
  final outFlag = NativeMem.alloc(4);

  var alreadyUnlocked = 0;
  var newlyUnlocked = 0;
  var protectedSkipped = 0;

  try {
    final lockedPtrs = <Pointer<Uint8>>[];
    final possible = <String>[]; // everything a client may unlock, done or not
    for (var i = 0; i < total; i++) {
      final namePtr = getName(stats, i);
      if (namePtr == nullptr) continue;
      if (planner != null) {
        final name = _cString(namePtr);
        if (!protectedNames.contains(name)) possible.add(name);
      }
      outFlag[0] = 0;
      final ok = getAch(stats, namePtr, outFlag);
      if (ok != 0 && outFlag[0] != 0) {
        alreadyUnlocked++;
      } else if (protectedNames.isNotEmpty && protectedNames.contains(_cString(namePtr))) {
        // Server-only achievement: Steam ignores a client unlock, so do not try.
        protectedSkipped++;
      } else {
        lockedPtrs.add(namePtr);
      }
    }
    if (protectedSkipped > 0) _say('ACH_PROTECTED $protectedSkipped');
    if (naturalRates.isNotEmpty) {
      final ordered = AchievementView.naturalOrder(lockedPtrs.map(_cString).toList(), naturalRates);
      final byName = {for (final p in lockedPtrs) _cString(p): p};
      lockedPtrs
        ..clear()
        ..addAll(ordered.map((n) => byName[n]!));
    }
    final rnd = math.Random();

    _say('ACH_PROGRESS $alreadyUnlocked/$total');

    // v3.9.7 playthrough pace: wait first, then unlock and store each one on its own.
    if (planner != null) {
      final byName = {for (final p in lockedPtrs) _cString(p): p};
      var plan = await planner(byName.keys.toList(), possible);
      if (maxCount > 0) plan = plan.take(maxCount).toList();
      _say('LOG playthrough pace: ${plan.length} achievement(s), '
          'about ${(plan.fold<double>(0, (a, s) => a + s.$2) / 60).round()} min');
      final watch = Stopwatch();
      for (final (name, wait) in plan) {
        final ptr = byName[name];
        if (ptr == null) continue;
        watch
          ..reset()
          ..start();
        while (watch.elapsedMilliseconds < wait * 1000) {
          if (stopFile != null && stopFile.existsSync()) break;
          await Future<void>.delayed(const Duration(milliseconds: 200));
          runCallbacks();
        }
        if (stopFile != null && stopFile.existsSync()) break;
        if (setAch(stats, ptr) != 0) {
          newlyUnlocked++;
          storeStats(stats);
          runCallbacks();
          _say('ACH_PROGRESS ${alreadyUnlocked + newlyUnlocked}/$total');
        }
      }
      lockedPtrs.clear();
    }

    for (final namePtr in lockedPtrs) {
      if (stopFile != null && stopFile.existsSync()) break;
      if (maxCount > 0 && newlyUnlocked >= maxCount) break;

      if (setAch(stats, namePtr) != 0) {
        newlyUnlocked++;
        if (delaySec > 0) {
          storeStats(stats);
          runCallbacks();
        }
        _say('ACH_PROGRESS ${alreadyUnlocked + newlyUnlocked}/$total');
        if (delaySec > 0) {
          final pause = delayMaxSec > delaySec ? delaySec + rnd.nextDouble() * (delayMaxSec - delaySec) : delaySec;
          final ms = (pause * 1000).round();
          var waited = 0;
          while (waited < ms) {
            if (stopFile != null && stopFile.existsSync()) break;
            final step = (ms - waited).clamp(1, 200);
            await Future<void>.delayed(Duration(milliseconds: step));
            runCallbacks();
            waited += step;
          }
        }
      }
    }

    if (newlyUnlocked > 0) {
      storeStats(stats);
      for (var i = 0; i < 6; i++) {
        runCallbacks();
        await Future<void>.delayed(const Duration(milliseconds: 120));
      }
    }
  } finally {
    NativeMem.free(outFlag);
  }

  _say('ACH_DONE $newlyUnlocked/${alreadyUnlocked + newlyUnlocked}/$total');
}

/// The planner for a pace mode (`--achievements-pacing`), or null for the manual pause.
Future<List<PaceStep>> Function(List<String>, List<String>)? _pacingPlanner(String text, int appid) {
  final options = UnlockPacing.decode(text);
  if (text.isEmpty || !UnlockPacing.isActive(options)) return null;
  return (locked, names) async {
    Map<String, int>? times;
    if (UnlockPacing.isFriend(options)) {
      try {
        times = await UnlockPacing.fetchFriendTimes(
            Platform.environment[UnlockPacing.keyEnv] ?? '', '${options['ach_pace_friend']}', appid);
        _say('LOG playthrough pace: ${times.length} unlock time(s) read from the profile');
      } on FriendError catch (e) {
        _say('LOG playthrough pace: profile not usable for this game (${e.code})');
      }
    }
    final rates = await AchievementView.fetchGlobalPercentages(appid);
    return UnlockPacing.buildPlan(locked, names, rates, options, friendTimes: times);
  };
}

/// Achievement view (#11): list every achievement (`ACH_ITEM <json>`) and/or
/// unlock and lock exactly the named ones (`ACH_SET <result> <name>`).
/// Same lines as the Python worker; read by lib/core/achievement_view.dart.
Future<void> _manageAchievements(
  SteamStats? api,
  VoidDart runCallbacks, {
  required bool listAll,
  required List<String> unlock,
  required List<String> lock,
  Set<String> protectedNames = const {},
}) async {
  if (api == null) {
    _say('STATUS error No ISteamUserStats interface found in this DLL.');
    return;
  }
  final stats = api.self;
  try {
    api.request?.call(stats);
  } catch (_) {}
  final getNum = api.getNum;
  final getName = api.getName;
  final getAch = api.getAch;
  final getTime = api.getTime;
  final getAttr = api.getAttr;

  final allocated = <Pointer<Uint8>>[];
  Pointer<Uint8> cstr(String text) {
    final bytes = utf8.encode(text);
    final p = NativeMem.alloc(bytes.length + 1);
    p.asTypedList(bytes.length).setAll(0, bytes);
    allocated.add(p);
    return p;
  }

  final flag = NativeMem.alloc(8);
  allocated.add(flag);
  final stamp = NativeMem.alloc(8);
  allocated.add(stamp);
  try {
    // Wait until Steam has delivered the user's stats (first achievement readable).
    var total = 0;
    for (var i = 0; i < 75; i++) {
      runCallbacks();
      total = getNum(stats);
      if (total > 0) {
        final first = getName(stats, 0);
        if (first != nullptr && getAch(stats, first, flag) != 0) break;
      }
      await Future<void>.delayed(const Duration(milliseconds: 200));
    }
    final names = <String>[];
    for (var i = 0; i < total; i++) {
      final p = getName(stats, i);
      if (p != nullptr) names.add(_cString(p));
    }
    final keyName = cstr('name');
    final keyDesc = cstr('desc');
    final keyHidden = cstr('hidden');
    String attr(Pointer<Uint8> name, Pointer<Uint8> key) {
      if (getAttr == null) return '';
      final p = getAttr(stats, name, key);
      return p == nullptr ? '' : _cString(p);
    }

    if (listAll) {
      for (final api in names) {
        final n = cstr(api);
        flag[0] = 0;
        stamp.cast<Uint32>()[0] = 0;
        if (getTime != null) {
          getTime(stats, n, flag, stamp.cast<Uint32>());
        } else {
          getAch(stats, n, flag);
        }
        final achieved = flag[0] != 0;
        final display = attr(n, keyName);
        _say('ACH_ITEM ${jsonEncode({
              'name': api,
              'display': display.isEmpty ? api : display,
              'desc': attr(n, keyDesc),
              'hidden': attr(n, keyHidden) == '1',
              'achieved': achieved,
              'unlocktime': achieved ? stamp.cast<Uint32>()[0] : 0,
              'protected': protectedNames.contains(api),
            })}');
      }
      _say('ACH_LIST_DONE ${names.length}');
    }

    if (unlock.isNotEmpty || lock.isNotEmpty) {
      final setAch = api.setAch;
      final clearAch = api.clearAch;
      final storeStats = api.storeStats;
      final known = names.toSet();
      var changed = 0;
      var count = 0;
      for (final (want, list) in [(true, unlock), (false, lock)]) {
        for (final api in list) {
          count++;
          String result;
          if (!known.contains(api)) {
            result = 'unknown';
          } else if (protectedNames.contains(api)) {
            result = 'protected';
          } else {
            final n = cstr(api);
            flag[0] = 0;
            if (getAch(stats, n, flag) != 0 && (flag[0] != 0) == want) {
              result = 'unchanged';
            } else if ((want ? setAch(stats, n) : clearAch(stats, n)) != 0) {
              changed++;
              result = want ? 'unlocked' : 'locked';
            } else {
              result = 'failed';
            }
          }
          _say('ACH_SET $result $api');
        }
      }
      if (changed > 0) {
        runCallbacks();
        if (storeStats(stats) == 0) {
          await Future<void>.delayed(const Duration(milliseconds: 500));
          runCallbacks();
          storeStats(stats);
        }
      }
      _say('ACH_SET_DONE $changed/$count');
      // Give Steam a moment to send the change to its servers.
      for (var i = 0; i < 20; i++) {
        runCallbacks();
        await Future<void>.delayed(const Duration(milliseconds: 250));
      }
    }
  } finally {
    for (final p in allocated) {
      NativeMem.free(p);
    }
  }
}

/// Stats editor (B): reset / set / list numeric stats (`STAT_*` lines, same as the Python worker).
Future<void> _manageStats(
  SteamStats? api,
  VoidDart runCallbacks, {
  required int appid,
  required String steamPath,
  required bool listAll,
  required List<(String, String, double)> changes,
  required bool reset,
  required bool resetAchievements,
  required double saveWait,
}) async {
  if (api == null) {
    _say('STATUS error No ISteamUserStats interface found in this DLL.');
    return;
  }
  final stats = api.self;
  try {
    api.request?.call(stats);
  } catch (_) {}
  final allocated = <Pointer<Uint8>>[];
  Pointer<Uint8> cstr(String text) {
    final bytes = utf8.encode(text);
    final p = NativeMem.alloc(bytes.length + 1);
    p.asTypedList(bytes.length).setAll(0, bytes);
    allocated.add(p);
    return p;
  }

  final buf = NativeMem.alloc(8);
  allocated.add(buf);
  double? read(String name, String kind) {
    final n = cstr(name);
    if (kind == kStatInt) {
      final f = api.getStatInt;
      if (f == null) return null;
      buf.cast<Int32>()[0] = 0;
      return f(stats, n, buf.cast<Int32>()) != 0 ? buf.cast<Int32>()[0].toDouble() : null;
    }
    final f = api.getStatFloat;
    if (f == null) return null;
    buf.cast<Float>()[0] = 0;
    return f(stats, n, buf.cast<Float>()) != 0 ? buf.cast<Float>()[0] : null;
  }

  Future<void> store() async {
    runCallbacks();
    if (api.storeStats(stats) == 0) {
      await Future<void>.delayed(const Duration(milliseconds: 500));
      runCallbacks();
      api.storeStats(stats);
    }
    runCallbacks();
  }

  try {
    final defs = listAll ? (steamPath.isEmpty ? <StatDef>[] : StatsEditor.readSchemaSync(Directory(steamPath), appid))
        : <StatDef>[];
    // Wait until Steam has delivered the user's stats (first stat or achievement readable).
    final probe = changes.isNotEmpty ? (changes.first.$1, changes.first.$2)
        : (defs.isNotEmpty ? (defs.first.name, defs.first.kind == kStatInt ? kStatInt : kStatFloat) : null);
    for (var i = 0; i < 75; i++) {
      runCallbacks();
      if (probe != null ? read(probe.$1, probe.$2) != null : api.getNum(stats) > 0) break;
      await Future<void>.delayed(const Duration(milliseconds: 200));
    }
    var changed = false;
    if (reset) {
      final f = api.resetAll;
      final ok = f != null && f(stats, resetAchievements ? 1 : 0) != 0;
      if (ok) await store();
      _say('STAT_RESET ${ok ? 'ok' : 'failed'}');
      changed = changed || ok;
    }
    if (changes.isNotEmpty) {
      var count = 0;
      for (final (name, kind, value) in changes) {
        final current = read(name, kind);
        String result;
        if (current != null && (kind == kStatInt ? current.toInt() == value.toInt() : (current - value).abs() < 1e-9)) {
          result = 'unchanged';
        } else {
          final n = cstr(name);
          final ok = kind == kStatInt
              ? (api.setStatInt?.call(stats, n, value.toInt()) ?? 0) != 0
              : (api.setStatFloat?.call(stats, n, value) ?? 0) != 0;
          result = ok ? 'set' : 'failed';
          if (ok) count++;
        }
        _say('STAT_SET $result $name');
      }
      if (count > 0) await store();
      _say('STAT_SET_DONE $count/${changes.length}');
      changed = changed || count > 0;
    }
    if (listAll) {
      for (final d in defs) {
        final v = read(d.name, d.kind == kStatInt ? kStatInt : kStatFloat);
        _say('STAT_ITEM ${jsonEncode({
              'name': d.name,
              'display': d.display,
              'kind': d.kind,
              'value': v,
              'ok': v != null,
              'default': d.defaultValue,
              'min': d.min,
              'max': d.max,
              'max_change': d.maxChange,
              'increment_only': d.incrementOnly,
              'protected': d.protectedStat,
            })}');
      }
      _say('STAT_LIST_DONE ${defs.length}');
    }
    if (changed) {
      // Give Steam time to send the change to its servers.
      final end = DateTime.now().add(Duration(milliseconds: (saveWait * 1000).round()));
      while (DateTime.now().isBefore(end)) {
        runCallbacks();
        await Future<void>.delayed(const Duration(milliseconds: 250));
      }
    }
  } finally {
    for (final p in allocated) {
      NativeMem.free(p);
    }
  }
}

List<String> splitNames(String text) {
  final out = <String>[];
  for (final part in text.split(',')) {
    final name = part.trim();
    if (name.isNotEmpty && !out.contains(name)) out.add(name);
  }
  return out;
}

Future<void> main(List<String> args) async {
  // A closed pipe (the window closed for an update) must never end the run.
  unawaited(stdout.done.catchError((Object _) {
    _stdoutBroken = true;
  }));
  await runZonedGuarded(() => _main(args), (Object error, StackTrace _) {
    if (error is StdoutException || error is SocketException || error is FileSystemException) {
      _stdoutBroken = true;
      return;
    }
    _stdoutBroken = true;
    exitCode = 1;
  });
}

/// Is it this game Steam turns away, and not every program (v4.1.8)?
///
/// `ConnectToGlobalUser` fails for both. A second process without an AppID gets through when Steam is online and
/// somebody is signed in. Offline mode stays an ordinary error: Steam knows too little then.
Future<bool> _refused(Object error, String dllPath) async {
  if (!'$error'.contains('ConnectToGlobalUser')) return false;
  final script = Platform.script.toFilePath();
  final env = Map.of(Platform.environment)
    ..removeWhere((k, _) => const {'steamappid', 'steamgameid', 'steamoverlaygameid'}.contains(k.toLowerCase()));
  Process? child;
  try {
    child = await Process.start(
      Platform.resolvedExecutable,
      [if (script.endsWith('.dart') || script.endsWith('.dill')) script, '--appid', '480', '--probe', '--dll', dllPath],
      environment: env,
      includeParentEnvironment: false,
    );
    unawaited(child.stdout.drain<void>());
    unawaited(child.stderr.drain<void>());
    return await child.exitCode.timeout(const Duration(seconds: 30)) == 0;
  } catch (_) {
    child?.kill();
    return false;
  }
}

Future<void> _main(List<String> args) async {
  int? appid;
  String? dllPath;
  var seconds = 43200.0;
  String? stopFile;
  var achievementsOnly = false;
  var achMax = 0;
  var achDelay = 1.0;
  var achDelayMax = 0.0;
  var achNatural = false;
  var achPacing = '';
  var steamPath = '';
  var listAll = false;
  var unlockNames = <String>[];
  var lockNames = <String>[];
  var allowProtected = false;
  var listStats = false;
  final statChanges = <(String, String, double)>[];
  var resetStats = false;
  var resetAchievements = false;
  var saveWait = 5.0;
  var probe = false;

  for (var i = 0; i < args.length; i++) {
    final a = args[i];
    if (a == '--appid' && i + 1 < args.length) {
      appid = int.tryParse(args[++i]);
    } else if (a == '--dll' && i + 1 < args.length) {
      dllPath = args[++i];
    } else if (a == '--seconds' && i + 1 < args.length) {
      seconds = double.tryParse(args[++i]) ?? 43200.0;
    } else if (a == '--stop-file' && i + 1 < args.length) {
      stopFile = args[++i];
    } else if (a == '--achievements-only') {
      achievementsOnly = true;
    } else if (a == '--achievements-max' && i + 1 < args.length) {
      achMax = int.tryParse(args[++i]) ?? 0;
    } else if (a == '--achievements-delay' && i + 1 < args.length) {
      achDelay = double.tryParse(args[++i]) ?? 1.0;
    } else if (a == '--steam-path' && i + 1 < args.length) {
      steamPath = args[++i];
    } else if (a == '--achievements-delay-max' && i + 1 < args.length) {
      achDelayMax = double.tryParse(args[++i]) ?? 0.0;
    } else if (a == '--achievements-pacing' && i + 1 < args.length) {
      achPacing = args[++i];
    } else if (a == '--achievements-natural') {
      achNatural = true;
    } else if (a == '--list-achievements') {
      listAll = true;
    } else if (a == '--unlock' && i + 1 < args.length) {
      unlockNames = splitNames(args[++i]);
    } else if (a == '--lock' && i + 1 < args.length) {
      lockNames = splitNames(args[++i]);
    } else if (a == '--allow-protected') {
      allowProtected = true;
    } else if (a == '--list-stats') {
      listStats = true;
    } else if (a == '--set-stat' && i + 1 < args.length) {
      final parsed = StatsEditor.parseSetStat(args[++i]);
      if (parsed == null) {
        _say('ERROR --set-stat expects NAME=i:123 or NAME=f:1.5');
        exit(2);
      }
      statChanges.add(parsed);
    } else if (a == '--reset-stats') {
      resetStats = true;
    } else if (a == '--reset-achievements-too') {
      resetAchievements = true;
    } else if (a == '--save-wait' && i + 1 < args.length) {
      saveWait = double.tryParse(args[++i]) ?? 5.0;
    } else if (a == '--probe') {
      probe = true;
    }
  }

  if (appid == null || dllPath == null || !File(dllPath).existsSync()) {
    _say('ERROR missing --appid or valid --dll');
    exit(2);
  }

  SteamSession session;
  try {
    session = SteamSession.open(dllPath);
  } catch (e) {
    _say('ERROR failed to load Steamworks DLL: $e');
    exit(3);
  }

  String method;
  try {
    method = session.init();
  } catch (e) {
    if (probe || !await _refused(e, dllPath)) {
      _say('ERROR $e');
      exit(4);
    }
    // Steam may have been busy signing in a moment ago, so the game gets one more chance.
    await Future<void>.delayed(const Duration(seconds: 2));
    try {
      session = SteamSession.open(dllPath);
      method = session.init();
    } catch (_) {
      _say('STATUS no_licence appid=$appid Steam is signed in, but this account has no licence for this game');
      exit(6);
    }
  }
  if (probe) {
    final online = session is SteamClientSession && session.loggedOn();
    session.shutdown();
    _say(online ? 'STATUS probe ok' : 'ERROR Steam is not signed in');
    exit(online ? 0 : 4);
  }
  final VoidDart runCallbacks = session.runCallbacks;

  _say('LOG connected via $method (${dllPath.replaceAll('\\', '/').split('/').last})');
  _say('STATUS running appid=$appid');

  final stopF = stopFile != null ? File(stopFile) : null;
  var stopped = false;
  if (stopFile != null) {
    _handoffPath = '$stopFile.handoff';
    _outPath = '$stopFile.out';
  }

  try {
    if (listStats || statChanges.isNotEmpty || resetStats) {
      await _manageStats(
        session.stats(),
        runCallbacks,
        appid: appid,
        steamPath: steamPath,
        listAll: listStats,
        changes: statChanges,
        reset: resetStats,
        resetAchievements: resetAchievements,
        saveWait: saveWait,
      );
    } else if (listAll || unlockNames.isNotEmpty || lockNames.isNotEmpty) {
      await _manageAchievements(
        session.stats(),
        runCallbacks,
        listAll: listAll,
        unlock: unlockNames,
        lock: lockNames,
        protectedNames: steamPath.isEmpty || allowProtected
            ? const {}
            : AchSchema.readProtectedSync(Directory(steamPath), appid),
      );
    } else if (achievementsOnly) {
      final planner = _pacingPlanner(achPacing, appid);
      await _unlockAchievements(
        session.stats(),
        runCallbacks,
        stopF,
        maxCount: achMax,
        delaySec: achDelay,
        delayMaxSec: achDelayMax,
        planner: planner,
        naturalRates: achNatural && planner == null ? await AchievementView.fetchGlobalPercentages(appid) : const {},
        protectedNames: steamPath.isEmpty ? const {} : AchSchema.readProtectedSync(Directory(steamPath), appid),
      );
      if (stopF != null && stopF.existsSync()) stopped = true;
    } else {
      final sw = Stopwatch()..start();
      while (true) {
        runCallbacks();
        if (stopF != null && stopF.existsSync()) {
          stopped = true;
          break;
        }
        if (seconds > 0 && sw.elapsedMilliseconds >= (seconds * 1000).round()) {
          break;
        }
        await Future<void>.delayed(const Duration(milliseconds: 500));
      }
    }
  } finally {
    session.shutdown();
  }

  _say(stopped ? 'STATUS stopped' : 'STATUS done');
}
