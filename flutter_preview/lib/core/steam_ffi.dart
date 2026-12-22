import 'dart:convert';
import 'dart:ffi';
import 'dart:io';

/// Steam connection for the Dart worker (`bin/steam_worker.dart`), mirrors
/// Python `steamworks.py` + `steamclient.py`.
///
/// Two ways in:
/// * a game's `steam_api64.dll` (flat `SteamAPI_*` exports), or
/// * Steam's own `steamclient64.dll` (#17, like Steam Achievement Manager):
///   it only exports `CreateInterface`, everything else is a C++ interface,
///   so methods are called through their virtual-table slot. We always ask
///   for the same interface versions, which fixes the slot numbers.

typedef _InitFlatNative = Int32 Function(Pointer<Uint8> errBuf);
typedef _InitFlatDart = int Function(Pointer<Uint8> errBuf);
typedef _InitLegacyNative = Uint8 Function();
typedef _InitLegacyDart = int Function();
typedef _VoidNative = Void Function();
typedef VoidDart = void Function();
typedef _GetStatsNative = Pointer<Void> Function();
typedef _GetStatsDart = Pointer<Void> Function();

typedef _BoolSelfNative = Uint8 Function(Pointer<Void> self);
typedef BoolSelfDart = int Function(Pointer<Void> self);
typedef _GetNumAchNative = Uint32 Function(Pointer<Void> self);
typedef GetNumAchDart = int Function(Pointer<Void> self);
typedef _GetAchNameNative = Pointer<Uint8> Function(Pointer<Void> self, Uint32 idx);
typedef GetAchNameDart = Pointer<Uint8> Function(Pointer<Void> self, int idx);
typedef _GetAchNative = Uint8 Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> outAchieved);
typedef GetAchDart = int Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> outAchieved);
typedef _SetAchNative = Uint8 Function(Pointer<Void> self, Pointer<Uint8> name);
typedef SetAchDart = int Function(Pointer<Void> self, Pointer<Uint8> name);
typedef _GetAchTimeNative = Uint8 Function(
    Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> outAchieved, Pointer<Uint32> outTime);
typedef GetAchTimeDart = int Function(
    Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> outAchieved, Pointer<Uint32> outTime);
typedef _GetAttrNative = Pointer<Uint8> Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> key);
typedef GetAttrDart = Pointer<Uint8> Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Uint8> key);

// stats (stats editor, B)
typedef _GetStatIntNative = Uint8 Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Int32> out);
typedef GetStatIntDart = int Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Int32> out);
typedef _GetStatFloatNative = Uint8 Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Float> out);
typedef GetStatFloatDart = int Function(Pointer<Void> self, Pointer<Uint8> name, Pointer<Float> out);
typedef _SetStatIntNative = Uint8 Function(Pointer<Void> self, Pointer<Uint8> name, Int32 value);
typedef SetStatIntDart = int Function(Pointer<Void> self, Pointer<Uint8> name, int value);
typedef _SetStatFloatNative = Uint8 Function(Pointer<Void> self, Pointer<Uint8> name, Float value);
typedef SetStatFloatDart = int Function(Pointer<Void> self, Pointer<Uint8> name, double value);
typedef _ResetAllNative = Uint8 Function(Pointer<Void> self, Uint8 achievementsToo);
typedef ResetAllDart = int Function(Pointer<Void> self, int achievementsToo);

// steamclient exports + ISteamClient017 methods
typedef _CreateInterfaceNative = Pointer<Void> Function(Pointer<Uint8> name, Pointer<Int32> code);
typedef _CreateInterfaceDart = Pointer<Void> Function(Pointer<Uint8> name, Pointer<Int32> code);
typedef _PipeNative = Int32 Function(Pointer<Void> self);
typedef _PipeDart = int Function(Pointer<Void> self);
typedef _ReleasePipeNative = Uint8 Function(Pointer<Void> self, Int32 pipe);
typedef _ReleasePipeDart = int Function(Pointer<Void> self, int pipe);
typedef _ConnectNative = Int32 Function(Pointer<Void> self, Int32 pipe);
typedef _ConnectDart = int Function(Pointer<Void> self, int pipe);
typedef _ReleaseUserNative = Void Function(Pointer<Void> self, Int32 pipe, Int32 user);
typedef _ReleaseUserDart = void Function(Pointer<Void> self, int pipe, int user);
typedef _GetUserStatsNative = Pointer<Void> Function(Pointer<Void> self, Int32 user, Int32 pipe, Pointer<Uint8> ver);
typedef _GetUserStatsDart = Pointer<Void> Function(Pointer<Void> self, int user, int pipe, Pointer<Uint8> ver);
typedef _BGetCallbackNative = Uint8 Function(Int32 pipe, Pointer<Uint8> msg, Pointer<Int32> call);
typedef _BGetCallbackDart = int Function(int pipe, Pointer<Uint8> msg, Pointer<Int32> call);
typedef _FreeCallbackNative = Uint8 Function(Int32 pipe);
typedef _FreeCallbackDart = int Function(int pipe);

// native memory without package:ffi
typedef _GetProcessHeapNative = Pointer<Void> Function();
typedef _HeapAllocNative = Pointer<Uint8> Function(Pointer<Void> heap, Uint32 flags, IntPtr bytes);
typedef _HeapAllocDart = Pointer<Uint8> Function(Pointer<Void> heap, int flags, int bytes);
typedef _HeapFreeNative = Int32 Function(Pointer<Void> heap, Uint32 flags, Pointer<Uint8> mem);
typedef _HeapFreeDart = int Function(Pointer<Void> heap, int flags, Pointer<Uint8> mem);
typedef _CallocNative = Pointer<Uint8> Function(IntPtr count, IntPtr size);
typedef _CallocDart = Pointer<Uint8> Function(int count, int size);
typedef _FreeNative = Void Function(Pointer<Uint8> mem);
typedef _FreeDart = void Function(Pointer<Uint8> mem);
typedef _SetDllDirNative = Int32 Function(Pointer<Uint16> path);
typedef _SetDllDirDart = int Function(Pointer<Uint16> path);

/// Zeroed native memory (HeapAlloc on Windows, calloc elsewhere).
class NativeMem {
  NativeMem._();

  static Pointer<Uint8> alloc(int bytes) {
    if (Platform.isWindows) {
      final k32 = DynamicLibrary.open('kernel32.dll');
      final heap = k32.lookupFunction<_GetProcessHeapNative, _GetStatsDart>('GetProcessHeap')();
      return k32.lookupFunction<_HeapAllocNative, _HeapAllocDart>('HeapAlloc')(heap, 0x08, bytes);
    }
    return DynamicLibrary.process().lookupFunction<_CallocNative, _CallocDart>('calloc')(1, bytes);
  }

  static void free(Pointer<Uint8> p) {
    if (p == nullptr) return;
    if (Platform.isWindows) {
      final k32 = DynamicLibrary.open('kernel32.dll');
      final heap = k32.lookupFunction<_GetProcessHeapNative, _GetStatsDart>('GetProcessHeap')();
      k32.lookupFunction<_HeapFreeNative, _HeapFreeDart>('HeapFree')(heap, 0, p);
      return;
    }
    DynamicLibrary.process().lookupFunction<_FreeNative, _FreeDart>('free')(p);
  }

  static Pointer<Uint8> cString(String text) {
    final bytes = utf8.encode(text);
    final p = alloc(bytes.length + 1);
    p.asTypedList(bytes.length).setAll(0, bytes);
    return p;
  }
}

/// The ISteamUserStats methods the worker needs, however they were found.
class SteamStats {
  SteamStats({
    required this.self,
    required this.getNum,
    required this.getName,
    required this.getAch,
    required this.setAch,
    required this.clearAch,
    required this.storeStats,
    this.request,
    this.getTime,
    this.getAttr,
    this.getStatInt,
    this.getStatFloat,
    this.setStatInt,
    this.setStatFloat,
    this.resetAll,
  });

  final Pointer<Void> self;
  final BoolSelfDart? request;
  final GetNumAchDart getNum;
  final GetAchNameDart getName;
  final GetAchDart getAch;
  final SetAchDart setAch;
  final SetAchDart clearAch;
  final BoolSelfDart storeStats;
  final GetAchTimeDart? getTime;
  final GetAttrDart? getAttr;
  final GetStatIntDart? getStatInt;
  final GetStatFloatDart? getStatFloat;
  final SetStatIntDart? setStatInt;
  final SetStatFloatDart? setStatFloat;
  final ResetAllDart? resetAll;
}

/// True when [path] names Steam's own client library rather than a game's steam_api.
bool isSteamClientLibrary(String path) {
  final name = path.replaceAll('\\', '/').split('/').last.toLowerCase();
  return const {'steamclient64.dll', 'steamclient.dll', 'steamclient.so', 'steamclient.dylib'}.contains(name);
}

/// One connected Steam session for exactly one AppID (`SteamAppId` must be set).
abstract class SteamSession {
  /// Opens [path] as steamclient or steam_api library depending on its file name.
  static SteamSession open(String path) =>
      isSteamClientLibrary(path) ? SteamClientSession._(path) : FlatSteamSession._(path);

  /// Connects; returns the method that worked or throws [SteamFfiError].
  String init();
  void runCallbacks();
  void shutdown();

  /// The user-stats interface, or null when this library has none.
  SteamStats? stats();
}

class SteamFfiError implements Exception {
  SteamFfiError(this.message);
  final String message;
  @override
  String toString() => message;
}

/// A game's steam_api64.dll with the flat `SteamAPI_*` exports.
class FlatSteamSession extends SteamSession {
  FlatSteamSession._(String path) : lib = DynamicLibrary.open(path);
  final DynamicLibrary lib;
  VoidDart? _callbacks;
  VoidDart? _shutdown;

  @override
  String init() {
    String method;
    if (lib.providesSymbol('SteamAPI_InitFlat')) {
      final rc = lib.lookupFunction<_InitFlatNative, _InitFlatDart>('SteamAPI_InitFlat')(nullptr);
      if (rc != 0) throw SteamFfiError('SteamAPI_InitFlat failed (code=$rc) - is Steam running & game owned?');
      method = 'SteamAPI_InitFlat';
    } else if (lib.providesSymbol('SteamAPI_Init')) {
      if (lib.lookupFunction<_InitLegacyNative, _InitLegacyDart>('SteamAPI_Init')() == 0) {
        throw SteamFfiError('SteamAPI_Init failed - is Steam running & game owned?');
      }
      method = 'SteamAPI_Init';
    } else {
      throw SteamFfiError('neither SteamAPI_InitFlat nor SteamAPI_Init found');
    }
    if (lib.providesSymbol('SteamAPI_RunCallbacks')) {
      _callbacks = lib.lookupFunction<_VoidNative, VoidDart>('SteamAPI_RunCallbacks');
    }
    if (lib.providesSymbol('SteamAPI_Shutdown')) {
      _shutdown = lib.lookupFunction<_VoidNative, VoidDart>('SteamAPI_Shutdown');
    }
    return method;
  }

  @override
  void runCallbacks() => _callbacks?.call();

  @override
  void shutdown() {
    try {
      _shutdown?.call();
    } catch (_) {}
  }

  @override
  SteamStats? stats() {
    var self = nullptr.cast<Void>();
    for (final sym in const [
      'SteamAPI_SteamUserStats_v013',
      'SteamAPI_SteamUserStats_v012',
      'SteamAPI_SteamUserStats_v011',
      'SteamAPI_SteamUserStats_v010',
      'SteamUserStats',
    ]) {
      if (!lib.providesSymbol(sym)) continue;
      final ptr = lib.lookupFunction<_GetStatsNative, _GetStatsDart>(sym)();
      if (ptr != nullptr) {
        self = ptr;
        break;
      }
    }
    if (self == nullptr) return null;
    const p = 'SteamAPI_ISteamUserStats_';
    bool has(String m) => lib.providesSymbol('$p$m');
    if (!has('GetNumAchievements') || !has('GetAchievementName') || !has('GetAchievement') ||
        !has('SetAchievement') || !has('ClearAchievement') || !has('StoreStats')) {
      return null;
    }
    return SteamStats(
      self: self,
      request: has('RequestCurrentStats')
          ? lib.lookupFunction<_BoolSelfNative, BoolSelfDart>('${p}RequestCurrentStats')
          : null,
      getNum: lib.lookupFunction<_GetNumAchNative, GetNumAchDart>('${p}GetNumAchievements'),
      getName: lib.lookupFunction<_GetAchNameNative, GetAchNameDart>('${p}GetAchievementName'),
      getAch: lib.lookupFunction<_GetAchNative, GetAchDart>('${p}GetAchievement'),
      setAch: lib.lookupFunction<_SetAchNative, SetAchDart>('${p}SetAchievement'),
      clearAch: lib.lookupFunction<_SetAchNative, SetAchDart>('${p}ClearAchievement'),
      storeStats: lib.lookupFunction<_BoolSelfNative, BoolSelfDart>('${p}StoreStats'),
      getTime: has('GetAchievementAndUnlockTime')
          ? lib.lookupFunction<_GetAchTimeNative, GetAchTimeDart>('${p}GetAchievementAndUnlockTime')
          : null,
      getAttr: has('GetAchievementDisplayAttribute')
          ? lib.lookupFunction<_GetAttrNative, GetAttrDart>('${p}GetAchievementDisplayAttribute')
          : null,
      // SDKs before 1.49 exported the overloads as GetStat (int32) / GetStat0 (float)
      getStatInt: has('GetStatInt32')
          ? lib.lookupFunction<_GetStatIntNative, GetStatIntDart>('${p}GetStatInt32')
          : (has('GetStat') ? lib.lookupFunction<_GetStatIntNative, GetStatIntDart>('${p}GetStat') : null),
      getStatFloat: has('GetStatFloat')
          ? lib.lookupFunction<_GetStatFloatNative, GetStatFloatDart>('${p}GetStatFloat')
          : (has('GetStat0') ? lib.lookupFunction<_GetStatFloatNative, GetStatFloatDart>('${p}GetStat0') : null),
      setStatInt: has('SetStatInt32')
          ? lib.lookupFunction<_SetStatIntNative, SetStatIntDart>('${p}SetStatInt32')
          : (has('SetStat') ? lib.lookupFunction<_SetStatIntNative, SetStatIntDart>('${p}SetStat') : null),
      setStatFloat: has('SetStatFloat')
          ? lib.lookupFunction<_SetStatFloatNative, SetStatFloatDart>('${p}SetStatFloat')
          : (has('SetStat0') ? lib.lookupFunction<_SetStatFloatNative, SetStatFloatDart>('${p}SetStat0') : null),
      resetAll: has('ResetAllStats') ? lib.lookupFunction<_ResetAllNative, ResetAllDart>('${p}ResetAllStats') : null,
    );
  }
}

/// Steam's own steamclient64.dll (#17). Slot numbers: SteamClient017 and
/// STEAMUSERSTATS_INTERFACE_VERSION012 – same table as Python `steamclient.py`.
class SteamClientSession extends SteamSession {
  SteamClientSession._(String path) : lib = _openWithItsFolder(path);

  static const clientVersion = 'SteamClient017';
  static const userStatsVersion = 'STEAMUSERSTATS_INTERFACE_VERSION012';
  static const slotCreatePipe = 0, slotReleasePipe = 1, slotConnect = 2, slotReleaseUser = 4, slotUser = 5, slotUserStats = 13;
  static const userVersions = ['SteamUser023', 'SteamUser021', 'SteamUser020'];
  static const slotRequest = 0, slotGetAch = 6, slotSetAch = 7, slotClearAch = 8, slotGetTime = 9;
  static const slotStore = 10, slotGetAttr = 12, slotGetNum = 14, slotGetName = 15, slotResetAll = 21;

  /// GetStat/SetStat overloads: MSVC puts overloaded virtual methods in reverse order
  /// (float before int32, like Steam Achievement Manager on Windows); GCC/Clang keep
  /// the header order (int32 first). Same table as Python `steamclient.py`.
  static int get slotGetStatInt => Platform.isWindows ? 2 : 1;
  static int get slotGetStatFloat => Platform.isWindows ? 1 : 2;
  static int get slotSetStatInt => Platform.isWindows ? 4 : 3;
  static int get slotSetStatFloat => Platform.isWindows ? 3 : 4;

  final DynamicLibrary lib;
  Pointer<Void> _client = nullptr;
  int _pipe = 0;
  int _user = 0;
  Pointer<Uint8> _msg = nullptr;
  Pointer<Int32> _call = nullptr;

  static DynamicLibrary _openWithItsFolder(String path) {
    if (Platform.isWindows) {
      // steamclient64.dll loads tier0_s64.dll & co. from its own folder
      final folder = File(path).parent.path;
      final units = [...folder.codeUnits, 0];
      final buf = NativeMem.alloc(units.length * 2).cast<Uint16>();
      buf.asTypedList(units.length).setAll(0, units);
      try {
        DynamicLibrary.open('kernel32.dll').lookupFunction<_SetDllDirNative, _SetDllDirDart>('SetDllDirectoryW')(buf);
      } finally {
        NativeMem.free(buf.cast());
      }
    }
    return DynamicLibrary.open(path);
  }

  /// Address of virtual method [slot] of the C++ object [obj].
  static Pointer<Void> _slot(Pointer<Void> obj, int slot) {
    final vtable = obj.cast<Pointer<Pointer<Void>>>().value;
    if (vtable == nullptr) throw SteamFfiError('Steam returned an interface without a method table.');
    return vtable[slot];
  }

  @override
  String init() {
    if (!lib.providesSymbol('CreateInterface')) {
      throw SteamFfiError('no CreateInterface export - not a Steam client library?');
    }
    final name = NativeMem.cString(clientVersion);
    try {
      _client = lib.lookupFunction<_CreateInterfaceNative, _CreateInterfaceDart>('CreateInterface')(
          name, nullptr);
    } finally {
      NativeMem.free(name);
    }
    if (_client == nullptr) throw SteamFfiError('Steam refused $clientVersion');
    _pipe = _slot(_client, slotCreatePipe).cast<NativeFunction<_PipeNative>>().asFunction<_PipeDart>()(_client);
    if (_pipe == 0) throw SteamFfiError('CreateSteamPipe failed - is the Steam client running?');
    _user = _slot(_client, slotConnect)
        .cast<NativeFunction<_ConnectNative>>()
        .asFunction<_ConnectDart>()(_client, _pipe);
    if (_user == 0) {
      _releasePipe();
      throw SteamFfiError('ConnectToGlobalUser failed - is Steam running and logged in?');
    }
    _msg = NativeMem.alloc(32);
    _call = NativeMem.alloc(8).cast<Int32>();
    return 'steamclient';
  }

  /// Somebody is signed in *and* Steam is connected (`ISteamUser::BLoggedOn`). Without an AppID connecting also
  /// works while nobody is signed in, so the plain connection proves nothing.
  bool loggedOn() {
    if (_client == nullptr || _user == 0) return false;
    final getUser =
        _slot(_client, slotUser).cast<NativeFunction<_GetUserStatsNative>>().asFunction<_GetUserStatsDart>();
    for (final version in userVersions) {
      final ver = NativeMem.cString(version);
      final Pointer<Void> self;
      try {
        self = getUser(_client, _user, _pipe, ver);
      } finally {
        NativeMem.free(ver);
      }
      if (self != nullptr) {
        return _slot(self, 1).cast<NativeFunction<_BoolSelfNative>>().asFunction<BoolSelfDart>()(self) != 0;
      }
    }
    return false;
  }

  void _releasePipe() {
    if (_pipe == 0) return;
    _slot(_client, slotReleasePipe)
        .cast<NativeFunction<_ReleasePipeNative>>()
        .asFunction<_ReleasePipeDart>()(_client, _pipe);
    _pipe = 0;
  }

  @override
  void runCallbacks() {
    if (_pipe == 0 || _msg == nullptr) return;
    if (!lib.providesSymbol('Steam_BGetCallback') || !lib.providesSymbol('Steam_FreeLastCallback')) return;
    final get = lib.lookupFunction<_BGetCallbackNative, _BGetCallbackDart>('Steam_BGetCallback');
    final free = lib.lookupFunction<_FreeCallbackNative, _FreeCallbackDart>('Steam_FreeLastCallback');
    for (var i = 0; i < 64 && get(_pipe, _msg, _call) != 0; i++) {
      free(_pipe);
    }
  }

  @override
  void shutdown() {
    try {
      if (_client != nullptr && _user != 0) {
        _slot(_client, slotReleaseUser)
            .cast<NativeFunction<_ReleaseUserNative>>()
            .asFunction<_ReleaseUserDart>()(_client, _pipe, _user);
      }
      if (_client != nullptr) _releasePipe();
    } catch (_) {
    } finally {
      _user = 0;
      NativeMem.free(_msg);
      NativeMem.free(_call.cast());
      _msg = nullptr;
      _call = nullptr;
    }
  }

  @override
  SteamStats? stats() {
    if (_client == nullptr || _user == 0) return null;
    final ver = NativeMem.cString(userStatsVersion);
    Pointer<Void> self;
    try {
      self = _slot(_client, slotUserStats)
          .cast<NativeFunction<_GetUserStatsNative>>()
          .asFunction<_GetUserStatsDart>()(_client, _user, _pipe, ver);
    } finally {
      NativeMem.free(ver);
    }
    if (self == nullptr) return null;
    return SteamStats(
      self: self,
      request: _slot(self, slotRequest).cast<NativeFunction<_BoolSelfNative>>().asFunction<BoolSelfDart>(),
      getNum: _slot(self, slotGetNum).cast<NativeFunction<_GetNumAchNative>>().asFunction<GetNumAchDart>(),
      getName: _slot(self, slotGetName).cast<NativeFunction<_GetAchNameNative>>().asFunction<GetAchNameDart>(),
      getAch: _slot(self, slotGetAch).cast<NativeFunction<_GetAchNative>>().asFunction<GetAchDart>(),
      setAch: _slot(self, slotSetAch).cast<NativeFunction<_SetAchNative>>().asFunction<SetAchDart>(),
      clearAch: _slot(self, slotClearAch).cast<NativeFunction<_SetAchNative>>().asFunction<SetAchDart>(),
      storeStats: _slot(self, slotStore).cast<NativeFunction<_BoolSelfNative>>().asFunction<BoolSelfDart>(),
      getTime: _slot(self, slotGetTime).cast<NativeFunction<_GetAchTimeNative>>().asFunction<GetAchTimeDart>(),
      getAttr: _slot(self, slotGetAttr).cast<NativeFunction<_GetAttrNative>>().asFunction<GetAttrDart>(),
      getStatInt:
          _slot(self, slotGetStatInt).cast<NativeFunction<_GetStatIntNative>>().asFunction<GetStatIntDart>(),
      getStatFloat:
          _slot(self, slotGetStatFloat).cast<NativeFunction<_GetStatFloatNative>>().asFunction<GetStatFloatDart>(),
      setStatInt:
          _slot(self, slotSetStatInt).cast<NativeFunction<_SetStatIntNative>>().asFunction<SetStatIntDart>(),
      setStatFloat:
          _slot(self, slotSetStatFloat).cast<NativeFunction<_SetStatFloatNative>>().asFunction<SetStatFloatDart>(),
      resetAll: _slot(self, slotResetAll).cast<NativeFunction<_ResetAllNative>>().asFunction<ResetAllDart>(),
    );
  }
}
