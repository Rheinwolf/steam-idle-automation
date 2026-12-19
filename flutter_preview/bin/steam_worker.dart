import 'dart:convert';
import 'dart:ffi';
import 'dart:io';

import 'package:steam_idle_preview/core/ach_schema.dart';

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
          final ms = (delaySec * 1000).round();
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

Future<void> main(List<String> args) async {
  int? appid;
  String? dllPath;
  var seconds = 43200.0;
  String? stopFile;
  var achievementsOnly = false;
  var achMax = 0;
  var achDelay = 1.0;
  var steamPath = '';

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
    if (achievementsOnly) {
      await _unlockAchievements(
        lib,
        runCallbacks,
        stopF,
        maxCount: achMax,
        delaySec: achDelay,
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
