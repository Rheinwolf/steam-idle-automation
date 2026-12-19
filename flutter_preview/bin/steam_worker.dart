import 'dart:convert';
import 'dart:ffi';
import 'dart:io';
import 'dart:math' as math;

import 'package:steam_idle_preview/core/ach_schema.dart';
import 'package:steam_idle_preview/core/achievement_view.dart';

/// Standalone pure-Dart FFI Steamworks worker (`dart compile exe bin/steam_worker.dart -o steam_worker.exe`).
///
/// Supports both playtime idling and paced `ISteamUserStats` achievement unlocking
/// using only standard `dart:ffi` (zero third-party packages).

typedef _InitFlatNative = Int32 Function(Pointer<Uint8> errBuf);
typedef _InitFlatDart = int Function(Pointer<Uint8> errBuf);

typedef _InitLegacyNative = Uint8 Function();
typedef _InitLegacyDart = int Function();

typedef _VoidNative = Void Function();
typedef _VoidDart = void Function();

typedef _GetStatsNative = Pointer<Void> Function();
typedef _GetStatsDart = Pointer<Void> Function();

typedef _ReqStatsNative = Uint8 Function(Pointer<Void> self);
typedef _ReqStatsDart = int Function(Pointer<Void> self);

typedef _GetNumAchNative = Uint32 Function(Pointer<Void> self);
typedef _GetNumAchDart = int Function(Pointer<Void> self);

typedef _GetAchNameNative = Pointer<Uint8> Function(Pointer<Void> self, Uint32 idx);
typedef _GetAchNameDart = Pointer<Uint8> Function(Pointer<Void> self, int idx);

typedef _GetAchNative = Uint8 Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> outAchieved);
typedef _GetAchDart = int Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> outAchieved);

typedef _SetAchNative = Uint8 Function(Pointer<Void> self, Pointer<Uint8> name);
typedef _SetAchDart = int Function(Pointer<Void> self, Pointer<Uint8> name);

typedef _GetAchTimeNative = Uint8 Function(
    Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> outAchieved, Pointer<Uint32> outTime);
typedef _GetAchTimeDart = int Function(
    Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> outAchieved, Pointer<Uint32> outTime);

typedef _GetAttrNative = Pointer<Uint8> Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> key);
typedef _GetAttrDart = Pointer<Uint8> Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> key);

typedef _StoreStatsNative = Uint8 Function(Pointer<Void> self);
typedef _StoreStatsDart = int Function(Pointer<Void> self);

// Windows Kernel32 HeapAlloc / HeapFree for tiny 1-byte native out-param without external packages
typedef _GetProcessHeapNative = Pointer<Void> Function();
typedef _GetProcessHeapDart = Pointer<Void> Function();
typedef _HeapAllocNative = Pointer<Uint8> Function(Pointer<Void> heap, Uint32 flags, IntPtr bytes);
typedef _HeapAllocDart = Pointer<Uint8> Function(Pointer<Void> heap, int flags, int bytes);
typedef _HeapFreeNative = Int32 Function(Pointer<Void> heap, Uint32 flags, Pointer<Uint8> mem);
typedef _HeapFreeDart = int Function(Pointer<Void> heap, int flags, Pointer<Uint8> mem);

void _say(String line) {
  stdout.writeln(line);
}

Pointer<Void> _findUserStats(DynamicLibrary lib) {
  for (final sym in [
    'SteamAPI_SteamUserStats_v013',
    'SteamAPI_SteamUserStats_v012',
    'SteamAPI_SteamUserStats_v011',
    'SteamAPI_SteamUserStats_v010',
    'SteamUserStats',
  ]) {
    try {
      final fn = lib.lookupFunction<_GetStatsNative, _GetStatsDart>(sym);
      final ptr = fn();
      if (ptr != nullptr) return ptr;
    } catch (_) {}
  }
  return nullptr;
}

String _cString(Pointer<Uint8> p) {
  var len = 0;
  while (p[len] != 0 && len < 512) {
    len++;
  }
  return utf8.decode(p.asTypedList(len), allowMalformed: true);
}

Future<void> _unlockAchievements(
  DynamicLibrary lib,
  _VoidDart? runCallbacks,
  File? stopFile, {
  required int maxCount,
  required double delaySec,
  double delayMaxSec = 0,
  Map<String, double> naturalRates = const {},
  Set<String> protectedNames = const {},
}) async {
  final stats = _findUserStats(lib);
  if (stats == nullptr) {
    _say('ACH_DONE 0/0/0');
    return;
  }

  try {
    final reqStats = lib.lookupFunction<_ReqStatsNative, _ReqStatsDart>(
      'SteamAPI_ISteamUserStats_RequestCurrentStats',
    );
    reqStats(stats);
  } catch (_) {}

  // Pump callbacks briefly so Steam delivers stats from local client cache
  for (var i = 0; i < 15; i++) {
    runCallbacks?.call();
    if (stopFile != null && stopFile.existsSync()) return;
    await Future<void>.delayed(const Duration(milliseconds: 100));
  }

  _GetNumAchDart getNum;
  _GetAchNameDart getName;
  _GetAchDart getAch;
  _SetAchDart setAch;
  _StoreStatsDart storeStats;
  try {
    getNum = lib.lookupFunction<_GetNumAchNative, _GetNumAchDart>('SteamAPI_ISteamUserStats_GetNumAchievements');
    getName = lib.lookupFunction<_GetAchNameNative, _GetAchNameDart>('SteamAPI_ISteamUserStats_GetAchievementName');
    getAch = lib.lookupFunction<_GetAchNative, _GetAchDart>('SteamAPI_ISteamUserStats_GetAchievement');
    setAch = lib.lookupFunction<_SetAchNative, _SetAchDart>('SteamAPI_ISteamUserStats_SetAchievement');
    storeStats = lib.lookupFunction<_StoreStatsNative, _StoreStatsDart>('SteamAPI_ISteamUserStats_StoreStats');
  } catch (e) {
    _say('ERROR ISteamUserStats flat exports missing: $e');
    return;
  }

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
          runCallbacks?.call();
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
            runCallbacks?.call();
            waited += step;
          }
        }
      }
    }

    if (newlyUnlocked > 0) {
      storeStats(stats);
      for (var i = 0; i < 6; i++) {
        runCallbacks?.call();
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
  DynamicLibrary lib,
  _VoidDart? runCallbacks, {
  required bool listAll,
  required List<String> unlock,
  required List<String> lock,
  Set<String> protectedNames = const {},
}) async {
  final stats = _findUserStats(lib);
  if (stats == nullptr) {
    _say('STATUS error No ISteamUserStats interface found in this DLL.');
    return;
  }
  try {
    lib.lookupFunction<_ReqStatsNative, _ReqStatsDart>('SteamAPI_ISteamUserStats_RequestCurrentStats')(stats);
  } catch (_) {}
  final getNum = lib.lookupFunction<_GetNumAchNative, _GetNumAchDart>('SteamAPI_ISteamUserStats_GetNumAchievements');
  final getName = lib.lookupFunction<_GetAchNameNative, _GetAchNameDart>('SteamAPI_ISteamUserStats_GetAchievementName');
  final getAch = lib.lookupFunction<_GetAchNative, _GetAchDart>('SteamAPI_ISteamUserStats_GetAchievement');
  _GetAchTimeDart? getTime;
  _GetAttrDart? getAttr;
  try {
    getTime = lib.lookupFunction<_GetAchTimeNative, _GetAchTimeDart>(
        'SteamAPI_ISteamUserStats_GetAchievementAndUnlockTime');
  } catch (_) {}
  try {
    getAttr = lib.lookupFunction<_GetAttrNative, _GetAttrDart>('SteamAPI_ISteamUserStats_GetAchievementDisplayAttribute');
  } catch (_) {}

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
      runCallbacks?.call();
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
      final setAch = lib.lookupFunction<_SetAchNative, _SetAchDart>('SteamAPI_ISteamUserStats_SetAchievement');
      final clearAch = lib.lookupFunction<_SetAchNative, _SetAchDart>('SteamAPI_ISteamUserStats_ClearAchievement');
      final storeStats = lib.lookupFunction<_StoreStatsNative, _StoreStatsDart>('SteamAPI_ISteamUserStats_StoreStats');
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
        runCallbacks?.call();
        if (storeStats(stats) == 0) {
          await Future<void>.delayed(const Duration(milliseconds: 500));
          runCallbacks?.call();
          storeStats(stats);
        }
      }
      _say('ACH_SET_DONE $changed/$count');
      // Give Steam a moment to send the change to its servers.
      for (var i = 0; i < 20; i++) {
        runCallbacks?.call();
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

  DynamicLibrary lib;
  try {
    lib = DynamicLibrary.open(dllPath);
  } catch (e) {
    _say('ERROR failed to load Steamworks DLL: $e');
    exit(3);
  }

  var initialized = false;
  try {
    final initFlat = lib.lookupFunction<_InitFlatNative, _InitFlatDart>('SteamAPI_InitFlat');
    final rc = initFlat(nullptr);
    if (rc == 0) {
      initialized = true;
    } else {
      _say('ERROR SteamAPI_InitFlat failed (code=$rc) - is Steam running & game owned?');
      exit(4);
    }
  } catch (_) {
    try {
      final initLegacy = lib.lookupFunction<_InitLegacyNative, _InitLegacyDart>('SteamAPI_Init');
      if (initLegacy() != 0) {
        initialized = true;
      } else {
        _say('ERROR SteamAPI_Init failed - is Steam running & game owned?');
        exit(4);
      }
    } catch (e) {
      _say('ERROR neither SteamAPI_InitFlat nor SteamAPI_Init found: $e');
      exit(4);
    }
  }

  if (!initialized) exit(4);

  _VoidDart? runCallbacks;
  _VoidDart? shutdown;
  try {
    runCallbacks = lib.lookupFunction<_VoidNative, _VoidDart>('SteamAPI_RunCallbacks');
  } catch (_) {}
  try {
    shutdown = lib.lookupFunction<_VoidNative, _VoidDart>('SteamAPI_Shutdown');
  } catch (_) {}

  _say('STATUS running appid=$appid');

  final stopF = stopFile != null ? File(stopFile) : null;
  var stopped = false;

  try {
    if (listAll || unlockNames.isNotEmpty || lockNames.isNotEmpty) {
      await _manageAchievements(
        lib,
        runCallbacks,
        listAll: listAll,
        unlock: unlockNames,
        lock: lockNames,
        protectedNames: steamPath.isEmpty ? const {} : AchSchema.readProtectedSync(Directory(steamPath), appid),
      );
    } else if (achievementsOnly) {
      await _unlockAchievements(
        lib,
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
        runCallbacks?.call();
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
    try {
      shutdown?.call();
    } catch (_) {}
  }

  _say(stopped ? 'STATUS stopped' : 'STATUS done');
}
