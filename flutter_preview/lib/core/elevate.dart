import 'dart:ffi';
import 'dart:io';
import 'dart:isolate';

import 'package:crypto/crypto.dart' as crypto;

import 'self_update.dart';

/// All-users installation: one Windows question instead of a Setup (v3.9.3).
///
/// Program Files is locked for normal programs, so the built-in updater used to
/// give up there. Now the program starts itself once more with admin rights
/// (`--apply-update <zip> <sha256> <version>`, no window); that helper swaps
/// the files and ends. This window stays alive meanwhile, the games keep
/// running, and the restart happens without admin rights. Same protocol as
/// the Python edition (`src/steam_idle/self_update.py`).
class ElevatedUpdate {
  ElevatedUpdate._();

  static const String applyFlag = '--apply-update';
  static const String stageZipName = '.sia-update.zip';
  static const String uninstallKey = '{7E84A2F3-4C19-4C87-A923-9E2E5F3D7A01}_is1'; // packaging/installer_flutter.iss

  // Exit codes of the helper (it has no window and nobody reads its output).
  static const int ok = 0;
  static const int badCall = 20;
  static const int checksum = 21;
  static const int failed = 22;

  // Answers of [_runAsAdmin] that are no exit codes.
  static const int declined = -1;
  static const int notStarted = -2;
  static const int timedOut = -3;

  static bool isHelperCall(List<String> args) => args.isNotEmpty && args.first == applyFlag;

  /// True for a program folder only an administrator may change.
  static bool needed(SelfUpdateCopy copy) =>
      copy.kind == SelfUpdateCopy.kindFolder && copy.folder != null && !SelfUpdate.folderWritable(copy.folder!);

  static String fileSha256(String path) => crypto.sha256.convert(File(path).readAsBytesSync()).toString();

  /// Like [SelfUpdate.install], but the swap runs with admin rights.
  /// Throws [ElevationDeclined] when the person answered Windows with "No".
  static Future<String> install(String zipPath, SelfUpdateCopy copy, String version,
      {String sha256 = '', Future<int> Function(String exe, List<String> args)? run}) async {
    final exe = copy.exe, folder = copy.folder;
    if (copy.kind != SelfUpdateCopy.kindFolder || exe == null || folder == null) {
      throw const SelfUpdateError('this copy cannot update itself');
    }
    final args = [applyFlag, zipPath, sha256.isEmpty ? fileSha256(zipPath) : sha256, version];
    // The call blocks until Windows was answered and the files are swapped: not on the window's thread.
    final code = await (run ?? runAsAdmin)(exe, args);
    switch (code) {
      case ok:
        return '$folder${Platform.pathSeparator}${SelfUpdate.appExeName}';
      case declined:
        throw const ElevationDeclined();
      case checksum:
        throw const SelfUpdateError('the update file is damaged or was changed (checksum)');
      case failed:
        throw const SelfUpdateError('the program files could not be replaced');
      default:
        throw SelfUpdateError('the update helper ended with code $code');
    }
  }

  /// The part with admin rights. It only ever changes the folder its own
  /// program file is in (never a path from the command line). The zip lies
  /// where every program of the user can write, so it is copied into the
  /// locked program folder first and the checksum is taken from that copy:
  /// what was checked is what gets unpacked.
  static int helperMain(List<String> args, {SelfUpdateCopy? copy}) {
    final me = copy ?? SelfUpdate.detectCopy();
    final folder = me.folder;
    if (args.length != 4 || me.kind != SelfUpdateCopy.kindFolder || folder == null) return badCall;
    final expected = args[2].trim().toLowerCase();
    final version = args[3];
    if (!RegExp(r'^[0-9a-f]{64}$').hasMatch(expected) || !RegExp(r'^\d{1,4}\.\d{1,4}\.\d{1,4}$').hasMatch(version)) return badCall;
    final staged = File('$folder${Platform.pathSeparator}$stageZipName');
    try {
      SelfUpdate.sweepLeftovers(folder); // the normal program may not delete here
      File(downloadedZip(args[1])).copySync(staged.path);
      if (fileSha256(staged.path) != expected) return checksum;
      SelfUpdate.install(staged.path, me);
    } catch (_) {
      return failed;
    } finally {
      try {
        staged.deleteSync();
      } catch (_) {}
    }
    if (Platform.isWindows) {
      try {
        _afterSwap(folder, version);
      } catch (_) {} // only tidying up: the new version is in place
    }
    return ok;
  }

  /// The update file as a real path in a temp or user folder: the admin rights
  /// must not be usable to open just any file. The user folders count as a
  /// whole, because another account answering Windows has another temp folder.
  static String downloadedZip(String path, {List<String>? roots}) {
    final sep = Platform.pathSeparator;
    final real = File(path).resolveSymbolicLinksSync();
    final home = Platform.environment[Platform.isWindows ? 'USERPROFILE' : 'HOME'] ?? '';
    for (final allowed in roots ?? [Directory.systemTemp.path, if (home.isNotEmpty) Directory(home).parent.path]) {
      if (!Directory(allowed).existsSync()) continue;
      final root = Directory(allowed).resolveSymbolicLinksSync();
      if (real.startsWith(root.endsWith(sep) ? root : '$root$sep') && root != sep) return real;
    }
    throw const SelfUpdateError('the update file is not in a temp or user folder');
  }

  static void _afterSwap(String folder, String version) {
    final w = _WinApi();
    // Files still in use: Windows deletes them at its next restart.
    for (final f in Directory(folder).listSync(recursive: true).whereType<File>()) {
      if (f.path.contains(SelfUpdate.oldSuffix)) w.deleteAtRestart(f.path);
    }
    // "Apps & Features" and the next Setup should know the installed version.
    const key = 'Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\$uninstallKey';
    String norm(String p) => p.replaceAll('/', '\\').replaceAll(RegExp(r'\\+$'), '').toLowerCase();
    for (final hive in const [_WinApi.hklm, _WinApi.hkcu]) {
      final where = w.regRead(hive, key, 'InstallLocation');
      if (where == null || norm(where) != norm(folder)) continue;
      final old = w.regRead(hive, key, 'DisplayVersion') ?? '';
      final name = w.regRead(hive, key, 'DisplayName') ?? '';
      w.regWrite(hive, key, 'DisplayVersion', version);
      if (old.isNotEmpty && name.endsWith(' $old')) {
        w.regWrite(hive, key, 'DisplayName', '${name.substring(0, name.length - old.length)}$version');
      }
    }
  }

  /// One command line argument, quoted the way Windows programs read it back.
  static String quoteArg(String arg) {
    if (arg.isNotEmpty && !arg.contains(RegExp(r'[\s"]'))) return arg;
    final escaped = arg
        .replaceAllMapped(RegExp(r'(\\*)"'), (m) => '${m[1]}${m[1]}\\"')
        .replaceFirstMapped(RegExp(r'(\\+)$'), (m) => '${m[1]}${m[1]}');
    return '"$escaped"';
  }

  /// Starts [exe] with admin rights (Windows asks once) and waits for its exit code.
  static Future<int> runAsAdmin(String exe, List<String> args) => Isolate.run(() => _runAsAdmin(exe, args));

  /// From the part of the registry only administrators can change, never from the environment.
  static List<String> programFiles() {
    if (!Platform.isWindows) return const [];
    final w = _WinApi();
    return [
      for (final name in const ['ProgramFilesDir', 'ProgramFilesDir (x86)'])
        ?w.regRead(_WinApi.hklm, r'SOFTWARE\Microsoft\Windows\CurrentVersion', name),
    ];
  }

  static String systemDir() => _WinApi().systemDir();

  static _WinApi? _input;

  /// Minutes since the last key or mouse movement anywhere on this PC (Windows only, else 0).
  static double awayMinutes() => Platform.isWindows ? (_input ??= _WinApi()).awayMilliseconds() / 60000 : 0;

  static int _runAsAdmin(String exe, List<String> args) =>
      _WinApi().runAsAdmin(exe, args.map(quoteArg).join(' '), File(exe).parent.path);
}

/// The person said "No" to the Windows question; nothing has changed.
class ElevationDeclined extends SelfUpdateError {
  const ElevationDeclined() : super('permission was declined');
}

/// SHELLEXECUTEINFOW
final class _ShellExecuteInfo extends Struct {
  @Uint32()
  external int cbSize;
  @Uint32()
  external int fMask;
  external Pointer<Void> hwnd;
  external Pointer<Uint16> lpVerb;
  external Pointer<Uint16> lpFile;
  external Pointer<Uint16> lpParameters;
  external Pointer<Uint16> lpDirectory;
  @Int32()
  external int nShow;
  external Pointer<Void> hInstApp;
  external Pointer<Void> lpIDList;
  external Pointer<Uint16> lpClass;
  external Pointer<Void> hkeyClass;
  @Uint32()
  external int dwHotKey;
  external Pointer<Void> hIcon;
  external Pointer<Void> hProcess;
}

class _WinApi {
  static const int hklm = 0x80000002;
  static const int hkcu = 0x80000001;
  static const int _waitMs = 15 * 60 * 1000;

  final DynamicLibrary _k32 = DynamicLibrary.open('kernel32.dll');
  final DynamicLibrary _shell = DynamicLibrary.open('shell32.dll');
  final DynamicLibrary _adv = DynamicLibrary.open('advapi32.dll');
  final DynamicLibrary _ole = DynamicLibrary.open('ole32.dll');

  late final _heap = _k32.lookupFunction<Pointer<Void> Function(), Pointer<Void> Function()>('GetProcessHeap');
  late final _heapAlloc = _k32.lookupFunction<Pointer<Uint8> Function(Pointer<Void>, Uint32, IntPtr),
      Pointer<Uint8> Function(Pointer<Void>, int, int)>('HeapAlloc');

  /// Zeroed memory. Never given back: a handful of short strings, once per update.
  Pointer<Uint8> _alloc(int bytes) => _heapAlloc(_heap(), 0x08, bytes);

  Pointer<Uint16> _str(String s) {
    final units = s.codeUnits;
    final p = _alloc((units.length + 1) * 2).cast<Uint16>();
    p.asTypedList(units.length).setAll(0, units);
    return p;
  }

  void deleteAtRestart(String path) {
    _k32.lookupFunction<Int32 Function(Pointer<Uint16>, Pointer<Uint16>, Uint32),
        int Function(Pointer<Uint16>, Pointer<Uint16>, int)>('MoveFileExW')(_str(path), nullptr, 0x4);
  }

  String systemDir() {
    final buf = _alloc(600).cast<Uint16>();
    final n = _k32.lookupFunction<Uint32 Function(Pointer<Uint16>, Uint32), int Function(Pointer<Uint16>, int)>(
        'GetSystemDirectoryW')(buf, 300);
    return String.fromCharCodes(buf.asTypedList(n));
  }

  // Asked once a second: one piece of memory for all calls.
  late final Pointer<Uint32> _lastInput = _alloc(8).cast<Uint32>()..value = 8; // LASTINPUTINFO: cbSize, dwTime
  late final _getLastInput = DynamicLibrary.open('user32.dll')
      .lookupFunction<Int32 Function(Pointer<Uint32>), int Function(Pointer<Uint32>)>('GetLastInputInfo');
  late final _tickCount = _k32.lookupFunction<Uint32 Function(), int Function()>('GetTickCount');

  int awayMilliseconds() => _getLastInput(_lastInput) == 0 ? 0 : (_tickCount() - (_lastInput + 1).value) & 0xFFFFFFFF;

  String? regRead(int hive, String key, String name) {
    final get = _adv.lookupFunction<
        Int32 Function(IntPtr, Pointer<Uint16>, Pointer<Uint16>, Uint32, Pointer<Uint32>, Pointer<Uint8>, Pointer<Uint32>),
        int Function(int, Pointer<Uint16>, Pointer<Uint16>, int, Pointer<Uint32>, Pointer<Uint8>, Pointer<Uint32>)>('RegGetValueW');
    const bytes = 4096;
    final buf = _alloc(bytes);
    final size = _alloc(4).cast<Uint32>()..value = bytes;
    if (get(hive, _str(key), _str(name), 0x2 /* RRF_RT_REG_SZ */, nullptr, buf, size) != 0) return null;
    final units = buf.cast<Uint16>().asTypedList(size.value ~/ 2);
    final end = units.indexOf(0);
    return String.fromCharCodes(end < 0 ? units : units.sublist(0, end));
  }

  void regWrite(int hive, String key, String name, String value) {
    _adv.lookupFunction<
        Int32 Function(IntPtr, Pointer<Uint16>, Pointer<Uint16>, Uint32, Pointer<Uint16>, Uint32),
        int Function(int, Pointer<Uint16>, Pointer<Uint16>, int, Pointer<Uint16>, int)>('RegSetKeyValueW')(
        hive, _str(key), _str(name), 1 /* REG_SZ */, _str(value), (value.length + 1) * 2);
  }

  /// Starts [exe] with admin rights (Windows asks once), waits, returns its exit code.
  int runAsAdmin(String exe, String params, String dir) {
    final shellExecute = _shell.lookupFunction<Int32 Function(Pointer<_ShellExecuteInfo>),
        int Function(Pointer<_ShellExecuteInfo>)>('ShellExecuteExW');
    final wait = _k32.lookupFunction<Uint32 Function(Pointer<Void>, Uint32), int Function(Pointer<Void>, int)>('WaitForSingleObject');
    final exitCodeOf = _k32.lookupFunction<Int32 Function(Pointer<Void>, Pointer<Uint32>),
        int Function(Pointer<Void>, Pointer<Uint32>)>('GetExitCodeProcess');
    final close = _k32.lookupFunction<Int32 Function(Pointer<Void>), int Function(Pointer<Void>)>('CloseHandle');
    _ole.lookupFunction<Int32 Function(Pointer<Void>, Uint32), int Function(Pointer<Void>, int)>('CoInitializeEx')(nullptr, 0x2 | 0x4);
    final info = _alloc(sizeOf<_ShellExecuteInfo>()).cast<_ShellExecuteInfo>();
    info.ref
      ..cbSize = sizeOf<_ShellExecuteInfo>()
      ..fMask = 0x40 | 0x100 // SEE_MASK_NOCLOSEPROCESS | SEE_MASK_NOASYNC
      ..lpVerb = _str('runas')
      ..lpFile = _str(exe)
      ..lpParameters = _str(params)
      ..lpDirectory = _str(dir)
      ..nShow = 0;
    if (shellExecute(info) == 0) {
      // SE_ERR_ACCESSDENIED: that is how a "No" to the Windows question arrives here.
      return info.ref.hInstApp.address == 5 ? ElevatedUpdate.declined : ElevatedUpdate.notStarted;
    }
    final process = info.ref.hProcess;
    if (process == nullptr) return ElevatedUpdate.notStarted;
    try {
      if (wait(process, _waitMs) != 0) return ElevatedUpdate.timedOut;
      final code = _alloc(4).cast<Uint32>();
      return exitCodeOf(process, code) == 0 ? ElevatedUpdate.notStarted : code.value;
    } finally {
      close(process);
    }
  }
}
