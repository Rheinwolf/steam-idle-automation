import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'elevate.dart';
import 'self_update.dart';
import 'updater.dart';

/// One question instead of one per update: the all-users installation updates itself (v4.2.0).
///
/// Same protocol as `src/steam_idle/update_permission.py`, where the reasons are written down. A
/// task in the Windows Task Scheduler runs this program as `--update-task` with system rights. It
/// takes no input at all, asks GitHub itself, takes only the newest finished release with its
/// SHA-256 checksum and only changes the folder its own program file is in. It only exists for a
/// copy inside Program Files; signed-in people may start it, only administrators may change it.
class UpdatePermission {
  UpdatePermission._();

  static const String taskName = r'\Steam Idle Automation\Update Flutter'; // packaging/installer_flutter.iss deletes it
  static const String setFlag = '--update-permission'; // on | off, with admin rights
  static const String taskFlag = '--update-task'; // what the task runs
  static const String resultName = '.sia-update-result.json';
  static const String taskXmlName = '.sia-update-task.xml';
  static const int nothingNew = 30;
  static const Duration wait = Duration(minutes: 20);
  // Administrators and Windows itself: everything. Signed-in people: read and start.
  static const String security = 'D:P(A;;FA;;;BA)(A;;FA;;;SY)(A;;GRGX;;;IU)';

  static bool isCall(List<String> args) => args.isNotEmpty && (args.first == setFlag || args.first == taskFlag);

  static Future<int> main(List<String> args, String version) async =>
      args.first == taskFlag ? await taskMain(version) : await setMain(args.sublist(1));

  // -- where it is allowed ---------------------------------------------------------------------
  static bool protected(SelfUpdateCopy copy, {List<String>? roots}) {
    final folder = copy.folder;
    if (copy.kind != SelfUpdateCopy.kindFolder || folder == null || copy.exe == null) return false;
    String real(String p) {
      final r = Directory(p).resolveSymbolicLinksSync();
      return Platform.isWindows ? r.toLowerCase() : r;
    }

    try {
      final here = real(folder);
      return (roots ?? ElevatedUpdate.programFiles())
          .any((r) => r.isNotEmpty && Directory(r).existsSync() && here.startsWith('${real(r)}${Platform.pathSeparator}'));
    } on FileSystemException {
      return false;
    }
  }

  static Future<(int, String)> _schtasks(List<String> args) async {
    final res = await Process.run('${ElevatedUpdate.systemDir()}\\schtasks.exe', args, stdoutEncoding: null, stderrEncoding: null);
    return (res.exitCode, _decode(res.stdout as List<int>));
  }

  static String _decode(List<int> raw) {
    if (raw.length > 1 && raw[0] == 0xFF && raw[1] == 0xFE) {
      return String.fromCharCodes([for (var i = 2; i + 1 < raw.length; i += 2) raw[i] | raw[i + 1] << 8]);
    }
    return systemEncoding.decode(raw).replaceAll('\x00', '');
  }

  // -- the window's side ---------------------------------------------------------------------------
  /// Is the task there, and does it start this copy?
  static Future<bool> granted(SelfUpdateCopy copy, {Future<(int, String)> Function(List<String>)? run}) async {
    final exe = copy.exe;
    if (exe == null || (run == null && !Platform.isWindows)) return false;
    try {
      final (code, xml) = await (run ?? _schtasks)(['/Query', '/TN', taskName, '/XML']);
      return code == 0 && xml.toLowerCase().contains(_xml(exe).toLowerCase());
    } catch (_) {
      return false;
    }
  }

  /// Give or take back the permission; Windows asks once. Throws when nothing has changed.
  static Future<void> ask(bool on, SelfUpdateCopy copy) async {
    if (copy.exe == null || !protected(copy)) throw const SelfUpdateError('this copy does not need the permission');
    final code = await ElevatedUpdate.runAsAdmin(copy.exe!, [setFlag, on ? 'on' : 'off']);
    if (code == ElevatedUpdate.declined) throw const ElevationDeclined();
    if (code != ElevatedUpdate.ok) throw SelfUpdateError('Windows did not accept the task (code $code)');
  }

  static Map<String, dynamic> readResult(String folder) {
    try {
      final data = jsonDecode(File('$folder${Platform.pathSeparator}$resultName').readAsStringSync());
      return data is Map<String, dynamic> ? data : const {};
    } catch (_) {
      return const {};
    }
  }

  /// Let the task put the newest version in place; returns the program file to start.
  static Future<String> install(SelfUpdateCopy copy, String version,
      {Future<bool> Function()? start, Duration poll = const Duration(milliseconds: 500), Duration limit = wait}) async {
    final folder = copy.folder!;
    final before = jsonEncode(readResult(folder));
    if (!await (start ?? () async => (await _schtasks(['/Run', '/TN', taskName])).$1 == 0)()) {
      throw const SelfUpdateError('Windows did not start the update task');
    }
    final watch = Stopwatch()..start();
    var result = readResult(folder);
    while (result.isEmpty || jsonEncode(result) == before) {
      if (watch.elapsed > limit) throw const SelfUpdateError('the update task did not finish in time');
      await Future<void>.delayed(poll);
      result = readResult(folder);
    }
    if (result['code'] != ElevatedUpdate.ok) {
      throw SelfUpdateError('the update task ended with code ${result['code']} (${result['detail'] ?? '-'})');
    }
    if (AppUpdater.isNewer(version, '${result['version']}')) {
      throw SelfUpdateError('the update task installed ${result['version']} instead of $version');
    }
    return '$folder${Platform.pathSeparator}${SelfUpdate.appExeName}';
  }

  // -- the side with admin rights ---------------------------------------------------------------------
  static String _xml(String s) => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');

  static String taskXml(String exe) => '''<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>Installs new versions of Steam Idle Automation (Flutter) in this program folder. Started by the program, see its settings.</Description>
    <URI>${_xml(taskName)}</URI>
    <SecurityDescriptor>$security</SecurityDescriptor>
  </RegistrationInfo>
  <Principals><Principal id="Author"><UserId>S-1-5-18</UserId><RunLevel>HighestAvailable</RunLevel></Principal></Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <AllowStartOnDemand>true</AllowStartOnDemand>
    <ExecutionTimeLimit>PT20M</ExecutionTimeLimit>
  </Settings>
  <Actions Context="Author"><Exec><Command>${_xml(exe)}</Command><Arguments>$taskFlag</Arguments></Exec></Actions>
</Task>
''';

  /// `on` or `off` → exit code.
  static Future<int> setMain(List<String> args,
      {SelfUpdateCopy? copy, List<String>? roots, Future<(int, String)> Function(List<String>)? run}) async {
    final me = copy ?? SelfUpdate.detectCopy(), call = run ?? _schtasks;
    final exe = me.exe, folder = me.folder;
    if (args.length != 1 || !const ['on', 'off'].contains(args.first) || exe == null || folder == null) return ElevatedUpdate.badCall;
    try {
      if (args.first == 'off') {
        return (await call(['/Delete', '/TN', taskName, '/F'])).$1 == 0 ? ElevatedUpdate.ok : ElevatedUpdate.failed;
      }
      if (!protected(me, roots: roots)) return ElevatedUpdate.badCall;
      final file = File('$folder${Platform.pathSeparator}$taskXmlName'); // in the locked folder: nobody can change it on the way
      try {
        file.writeAsBytesSync(Uint16List.fromList([0xFEFF, ...taskXml(exe).codeUnits]).buffer.asUint8List(), flush: true);
        return (await call(['/Create', '/TN', taskName, '/XML', file.path, '/F'])).$1 == 0 ? ElevatedUpdate.ok : ElevatedUpdate.failed;
      } finally {
        if (file.existsSync()) file.deleteSync();
      }
    } catch (_) {
      return ElevatedUpdate.failed;
    }
  }

  /// The task itself: newest finished release, checked, swapped in; the answer goes into the result file.
  static Future<int> taskMain(String current,
      {SelfUpdateCopy? copy,
      List<String>? roots,
      Future<UpdateLook> Function(bool Function(UpdateInfo) hasFile)? look,
      Future<String> Function(String url, String name, String sha256)? get,
      int Function(List<String> args, {SelfUpdateCopy? copy}) helper = ElevatedUpdate.helperMain}) async {
    final me = copy ?? SelfUpdate.detectCopy(), folder = me.folder;
    if (!protected(me, roots: roots) || folder == null) return ElevatedUpdate.badCall;
    var code = ElevatedUpdate.failed;
    var version = '', detail = '';
    bool checked(UpdateInfo r) => r.digests.containsKey(r.assetFor('Update')?.$1);
    try {
      final offer = (await (look ?? (has) => AppUpdater.look(current, has))(checked)).offer;
      if (offer == null) {
        code = nothingNew;
      } else {
        final (name, url) = offer.assetFor('Update')!;
        final digest = offer.digests[name]!;
        version = offer.version;
        final path = await (get ?? (u, n, d) => AppUpdater.download(u, n, sha256: d))(url, name, digest);
        try {
          code = helper([ElevatedUpdate.applyFlag, path, digest, version], copy: me);
        } finally {
          File(path).parent.deleteSync(recursive: true);
        }
      }
    } catch (e) {
      final text = '$e'.replaceAll(RegExp(r'\s+'), ' ');
      detail = text.length > 300 ? text.substring(0, 300) : text; // the window tells about it
    }
    final target = '$folder${Platform.pathSeparator}$resultName';
    File('$target.part')
      ..writeAsStringSync(
          jsonEncode({'code': code, 'detail': detail, 'time': DateTime.now().millisecondsSinceEpoch / 1000, 'version': version}),
          flush: true)
      ..renameSync(target);
    return code;
  }
}
