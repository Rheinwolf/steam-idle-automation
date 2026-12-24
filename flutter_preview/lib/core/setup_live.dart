import 'dart:convert';
import 'dart:ffi';
import 'dart:io';

import 'debug_log.dart';
import 'handoff.dart';
import 'self_update.dart';

/// Let the Setup update a running program without stopping the games (v4.1.6).
///
/// Same conversation as in the Python edition (`src/steam_idle/setup_live.py`, which explains it);
/// the other side is `packaging/close_running.isi` (Windows) and `packaging/linux_setup.py`.
/// In short, like a pit stop with the engine running: the window shows the sign `Live-<pid>`, the
/// Setup leaves a request, the program answers `Heard-…`, lets go of its games, closes its window and
/// shows `Ready-…`. When the request is gone again, the program starts whatever version is there now.
class SetupRequest {
  const SetupRequest(this.pid, this.token, [this.version = '']);

  /// The Setup.
  final int pid;

  /// New for every request.
  final String token;
  final String version;

  static final RegExp _token = RegExp(r'^[0-9A-Za-z]{8,64}$');

  static SetupRequest? read(String path) {
    try {
      var text = File(path).readAsStringSync();
      if (text.startsWith('\uFEFF')) text = text.substring(1);
      final data = jsonDecode(text) as Map<String, dynamic>;
      final pid = (data['pid'] as num).toInt();
      final token = data['token'] as String;
      if (pid <= 0 || !_token.hasMatch(token)) return null;
      final version = '${data['version'] ?? ''}';
      return SetupRequest(pid, token, version.length > 20 ? version.substring(0, 20) : version);
    } catch (_) {
      return null;
    }
  }
}

/// How the program shows a sign, and where it finds a request.
abstract class SetupSigns {
  String get requestFile;
  Object show(String name);
  void hide(Object handle);

  /// Only a program folder can be updated by a Setup (no Portable exe, no source code).
  static SetupSigns? of(SelfUpdateCopy copy) {
    final folder = copy.folder;
    if (copy.kind != SelfUpdateCopy.kindFolder || folder == null) return null;
    if (Platform.isWindows) return WindowsSigns(folder);
    return Platform.isLinux ? FileSigns(folder) : null;
  }
}

/// Named mutexes: visible to a Setup with admin rights, gone when the program is gone.
class WindowsSigns implements SetupSigns {
  WindowsSigns(String folder) : requestFile = '$folder\\${SetupLive.requestName}';

  @override
  final String requestFile;

  @override
  Object show(String name) {
    final handle = _Kernel.createMutex('Global\\Sia$name');
    if (handle == nullptr) throw FileSystemException('CreateMutex failed', name);
    return handle;
  }

  @override
  void hide(Object handle) => _Kernel.close(handle as Pointer<Void>);
}

/// Linux: empty files next to the program folder, only for this user.
class FileSigns implements SetupSigns {
  FileSigns(String folder) : dir = '$folder${SetupLive.liveDirSuffix}';

  final String dir;

  @override
  String get requestFile => '$dir/request.json';

  @override
  Object show(String name) {
    final d = Directory(dir);
    if (!d.existsSync()) {
      d.createSync(recursive: true);
      Process.runSync('chmod', ['700', dir]);
    }
    return File('$dir/$name')..writeAsStringSync('');
  }

  @override
  void hide(Object handle) {
    for (final remove in [(handle as File).deleteSync, Directory(dir).deleteSync]) {
      try {
        remove(); // the folder only goes when it is empty
      } catch (_) {}
    }
  }
}

class SetupLive {
  SetupLive({SelfUpdateCopy? copy, SetupSigns? signs, bool Function(int pid)? gone})
      : copy = copy ?? SelfUpdate.detectCopy(),
        _gone = gone ?? processGone {
    _signs = signs ?? SetupSigns.of(this.copy);
  }

  static const String requestName = '.sia-setup-request.json';
  static const String liveDirSuffix = '.sia-live';
  static const Duration poll = Duration(seconds: 1);
  static const Duration step = Duration(milliseconds: 300);
  static const Duration renewEvery = Duration(seconds: 30);
  static const int waitMinutes = 10;
  static const int minWait = 1;
  static const int maxWait = 60;
  static const int startTries = 10;

  final SelfUpdateCopy copy;
  final bool Function(int pid) _gone;
  SetupSigns? _signs;
  Object? _live;
  Object? _heard;
  String _seen = '';

  /// The Setup that is being served right now.
  SetupRequest? request;

  static int clampWait(Object? value) {
    final n = value is num ? value.toInt() : int.tryParse('$value') ?? waitMinutes;
    return n.clamp(minWait, maxWait);
  }

  /// Has the Setup ended? One that runs with admin rights may refuse to answer: then it is there.
  static bool processGone(int pid) => Platform.isWindows ? _Kernel.gone(pid) : !Handoff.pidAlive(pid);

  /// Called every [poll]. A new request, answered by the caller with [standBy] or [refuse], or null.
  SetupRequest? tick(bool enabled) {
    final signs = _signs;
    if (signs == null || request != null) return null;
    if (!enabled) {
      close();
      return null;
    }
    try {
      _live ??= signs.show('Live-$pid');
      final asked = SetupRequest.read(signs.requestFile);
      if (asked == null || asked.token == _seen || _gone(asked.pid)) return null;
      _seen = asked.token;
      _heard = signs.show('Heard-$pid-${asked.token}');
      DebugLogger.instance.info('update', 'a Setup (process ${asked.pid}, v${asked.version}) wants to replace the files');
      return request = asked;
    } catch (e) {
      DebugLogger.instance.warn('update', 'a Setup cannot reach this window: $e');
      close();
      _signs = null;
      return null;
    }
  }

  /// Busy with something that must not be interrupted: the Setup then asks the user as before.
  void refuse() {
    _hide(_heard);
    _heard = null;
    request = null;
  }

  void close() {
    _hide(_live);
    _live = null;
  }

  void _hide(Object? handle) {
    if (handle != null) _signs?.hide(handle);
  }

  /// Everything is closed: waits until the Setup is done and returns why the wait ended.
  Future<String> standBy(String baton, {Object? minutes = waitMinutes, Duration step = step}) async {
    final asked = request;
    final signs = _signs;
    if (asked == null || signs == null) return 'no request';
    Object? ready;
    var why = '';
    try {
      renew(baton);
      ready = signs.show('Ready-$pid-${asked.token}');
      final waited = Stopwatch()..start();
      var renewed = Duration.zero;
      final longest = Duration(minutes: clampWait(minutes));
      while (why.isEmpty) {
        if (FileSystemEntity.typeSync(signs.requestFile) == FileSystemEntityType.notFound) {
          why = 'the Setup is done';
        } else if (_gone(asked.pid)) {
          why = 'the Setup ended early';
        } else if (waited.elapsed >= longest) {
          why = 'the longest wait is over';
        } else {
          if (waited.elapsed - renewed >= renewEvery) {
            renew(baton);
            renewed = waited.elapsed;
          }
          await Future<void>.delayed(step);
        }
      }
    } catch (e) {
      why = 'could not wait for the Setup: $e';
    }
    renew(baton);
    _hide(ready);
    refuse();
    close();
    DebugLogger.instance.info('update', 'starting again: $why');
    return why;
  }

  /// Starts the version that is in the folder now; a virus scanner may hold the new exe for a moment.
  Future<void> startAgain({Future<void> Function(String exe, List<String> args) launch = SelfUpdate.launch}) async {
    final exe = copy.exe;
    if (exe == null) throw const SelfUpdateError('the program file is unknown');
    for (var left = startTries - 1;; left--) {
      try {
        return await launch(exe, SelfUpdate.restartArgs(pid));
      } catch (_) {
        if (left <= 0) rethrow;
        await Future<void>.delayed(const Duration(seconds: 1));
      }
    }
  }

  /// The hand-over and the waiting games get new time (they expire after 10 and 5 minutes).
  static void renew(String baton) {
    final data = Handoff.loadApp(baton, consume: false);
    if (data == null) return;
    final now = Handoff.nowSeconds();
    try {
      Handoff.saveApp(
        baton,
        HandoffData(
            edition: data.edition,
            oldPid: data.oldPid,
            created: (now * 10).floorToDouble() / 10, // a time in the future does not count
            versionFrom: data.versionFrom,
            jobs: data.jobs,
            modes: data.modes),
      );
    } catch (e) {
      DebugLogger.instance.warn('update', 'hand-over file not renewed: $e');
    }
    for (final job in data.jobs) {
      if (!Handoff.sameProcess(job.pid, job.created)) continue;
      try {
        Handoff.writeWorkerHandoff(job.stopFile, now + Handoff.workerGraceSeconds);
      } catch (e) {
        DebugLogger.instance.warn('update', '[${job.appid}] not renewed: $e');
      }
    }
  }
}

class _Kernel {
  static final DynamicLibrary _k32 = DynamicLibrary.open('kernel32.dll');
  static final _create = _k32.lookupFunction<Pointer<Void> Function(Pointer<Void>, Int32, Pointer<Uint16>),
      Pointer<Void> Function(Pointer<Void>, int, Pointer<Uint16>)>('CreateMutexW');
  static final _open = _k32.lookupFunction<Pointer<Void> Function(Uint32, Int32, Uint32),
      Pointer<Void> Function(int, int, int)>('OpenProcess', isLeaf: true);
  static final _lastError = _k32.lookupFunction<Uint32 Function(), int Function()>('GetLastError', isLeaf: true);
  static final _close =
      _k32.lookupFunction<Int32 Function(Pointer<Void>), int Function(Pointer<Void>)>('CloseHandle');
  static final _heap = _k32.lookupFunction<Pointer<Void> Function(), Pointer<Void> Function()>('GetProcessHeap');
  static final _alloc = _k32.lookupFunction<Pointer<Uint8> Function(Pointer<Void>, Uint32, IntPtr),
      Pointer<Uint8> Function(Pointer<Void>, int, int)>('HeapAlloc');
  static final _free = _k32.lookupFunction<Int32 Function(Pointer<Void>, Uint32, Pointer<Uint8>),
      int Function(Pointer<Void>, int, Pointer<Uint8>)>('HeapFree');

  static Pointer<Void> createMutex(String name) {
    final units = name.codeUnits;
    final mem = _alloc(_heap(), 0x08, (units.length + 1) * 2); // zeroed
    try {
      mem.cast<Uint16>().asTypedList(units.length).setAll(0, units);
      return _create(nullptr, 0, mem.cast<Uint16>());
    } finally {
      _free(_heap(), 0, mem);
    }
  }

  static void close(Pointer<Void> handle) => _close(handle);

  static bool gone(int pid) {
    _lastError(); // looked up beforehand, so that nothing gets between the two calls below
    final handle = _open(0x1000, 0, pid); // PROCESS_QUERY_LIMITED_INFORMATION
    if (handle == nullptr) return _lastError() == 87; // ERROR_INVALID_PARAMETER: no such process
    _close(handle);
    return !Handoff.pidAlive(pid);
  }
}
