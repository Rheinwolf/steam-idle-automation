import 'dart:async';
import 'dart:convert';
import 'dart:ffi';
import 'dart:io';
import 'dart:math' as math;

import 'package:steam_idle_preview/core/ach_schema.dart';
import 'package:steam_idle_preview/core/achievement_view.dart';
import 'package:steam_idle_preview/core/steam_ffi.dart';

/// Standalone pure-Dart FFI Steamworks worker (`dart compile exe bin/steam_worker.dart -o steam_worker.exe`).
///
/// Supports both playtime idling and paced `ISteamUserStats` achievement unlocking
/// using only standard `dart:ffi` (zero third-party packages).

// Windows Kernel32 HeapAlloc / HeapFree for tiny 1-byte native out-param without external packages
typedef _GetProcessHeapNative = Pointer<Void> Function();
typedef _GetProcessHeapDart = Pointer<Void> Function();
typedef _HeapAllocNative = Pointer<Uint8> Function(Pointer<Void> heap, Uint32 flags, IntPtr bytes);
typedef _HeapAllocDart = Pointer<Uint8> Function(Pointer<Void> heap, int flags, int bytes);
typedef _HeapFreeNative = Int32 Function(Pointer<Void> heap, Uint32 flags, Pointer<Uint8> mem);
typedef _HeapFreeDart = int Function(Pointer<Void> heap, int flags, Pointer<Uint8> mem);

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

  // Allocate 1-byte native bool flag on Windows process heap
  final k32 = DynamicLibrary.open('kernel32.dll');
  final getHeap = k32.lookupFunction<_GetProcessHeapNative, _GetProcessHeapDart>('GetProcessHeap');
  final heapAlloc = k32.lookupFunction<_HeapAllocNative, _HeapAllocDart>('HeapAlloc');
  final heapFree = k32.lookupFunction<_HeapFreeNative, _HeapFreeDart>('HeapFree');
  final heap = getHeap();
  final outFlag = heapAlloc(heap, 0x08, 4); // HEAP_ZERO_MEMORY

  var alreadyUnlocked = 0;
  var newlyUnlocked = 0;
  var protectedSkipped = 0;

  try {
    final lockedPtrs = <Pointer<Uint8>>[];
    for (var i = 0; i < total; i++) {
      final namePtr = getName(stats, i);
      if (namePtr == nullptr) continue;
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
    heapFree(heap, 0, outFlag);
  }

  _say('ACH_DONE $newlyUnlocked/${alreadyUnlocked + newlyUnlocked}/$total');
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

  final k32 = DynamicLibrary.open('kernel32.dll');
  final heap = k32.lookupFunction<_GetProcessHeapNative, _GetProcessHeapDart>('GetProcessHeap')();
  final heapAlloc = k32.lookupFunction<_HeapAllocNative, _HeapAllocDart>('HeapAlloc');
  final heapFree = k32.lookupFunction<_HeapFreeNative, _HeapFreeDart>('HeapFree');
  final allocated = <Pointer<Uint8>>[];
  Pointer<Uint8> cstr(String text) {
    final bytes = utf8.encode(text);
    final p = heapAlloc(heap, 0x08, bytes.length + 1);
    p.asTypedList(bytes.length).setAll(0, bytes);
    allocated.add(p);
    return p;
  }

  final flag = heapAlloc(heap, 0x08, 8);
  allocated.add(flag);
  final stamp = heapAlloc(heap, 0x08, 8);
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
      heapFree(heap, 0, p);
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
  var steamPath = '';
  var listAll = false;
  var unlockNames = <String>[];
  var lockNames = <String>[];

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
    } else if (a == '--achievements-natural') {
      achNatural = true;
    } else if (a == '--list-achievements') {
      listAll = true;
    } else if (a == '--unlock' && i + 1 < args.length) {
      unlockNames = splitNames(args[++i]);
    } else if (a == '--lock' && i + 1 < args.length) {
      lockNames = splitNames(args[++i]);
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
    _say('ERROR $e');
    exit(4);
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
    if (listAll || unlockNames.isNotEmpty || lockNames.isNotEmpty) {
      await _manageAchievements(
        session.stats(),
        runCallbacks,
        listAll: listAll,
        unlock: unlockNames,
        lock: lockNames,
        protectedNames: steamPath.isEmpty ? const {} : AchSchema.readProtectedSync(Directory(steamPath), appid),
      );
    } else if (achievementsOnly) {
      await _unlockAchievements(
        session.stats(),
        runCallbacks,
        stopF,
        maxCount: achMax,
        delaySec: achDelay,
        delayMaxSec: achDelayMax,
        naturalRates: achNatural ? await AchievementView.fetchGlobalPercentages(appid) : const {},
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
