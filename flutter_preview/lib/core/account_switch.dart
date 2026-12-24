import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'beat_times.dart';
import 'debug_log.dart';
import 'family.dart' show kFamilyDefaults;
import 'playlists.dart' show kPlaylistKeys;
import 'safe_store.dart';
import 'steam_paths.dart';
import 'slot_share.dart';
import 'unlock_pacing.dart';

/// Switch between your own Steam accounts without ever touching a password (checklist K, v4.0.2).
///
/// The Dart twin of `src/steam_idle/account_switch.py`: same order, same rules, same files in
/// `<data folder>/accounts`, so both apps can switch and follow each other. Only two plain switches
/// decide who signs in next, and only those change: `config/loginusers.vdf` and `AutoLoginUser`
/// (registry on Windows, `registry.vdf` elsewhere). Passwords and login tokens are never read.
///
/// `tests/fixtures/shared/account_switch.json` pins the file edits and key lists for both apps.
const int kSteamId64Base = 76561197960265728;
const String kSteamRegKey = r'HKCU\Software\Valve\Steam';

const String kAccLists = 'lists', kAccFree = 'free', kAccTargets = 'targets', kAccLibrary = 'library';
const List<String> kAccParts = [kAccLists, kAccFree, kAccTargets, kAccLibrary];
const List<String> kAccAfter = ['none', 'same', 'last'];
const List<String> kAccSteps = ['closing', 'backup', 'writing', 'profile', 'starting', 'waiting'];

/// key: (recommended, lowest, highest)
const Map<String, (int, int, int)> kAccLimits = {
  'account_shutdown_seconds': (60, 10, 600),
  'account_login_seconds': (120, 10, 900),
  'account_backup_keep': (10, 0, 200),
};
const List<String> kAccOn = ['account_confirm', 'account_start_steam', 'account_silent', 'account_go_online'];
const List<String> kAccOff = ['account_force_close', 'account_allow_unsaved', 'account_show_login'];

const Map<String, List<String>> kAccPartFiles = {
  kAccLists: ['done.json', 'achievements_done.json'],
  kAccFree: ['claimed_free.json', 'free_watch.json'],
};
const Set<String> _listFiles = {'done.json', 'achievements_done.json'};

/// Always switched: sharing them would claim or look up things for the wrong account.
const List<String> kAccLoginKeys = ['api_key', 'free_sessionid', 'free_steam_login_secure'];
final Map<String, List<String>> kAccPartKeys = {
  kAccTargets: [
    'hours_per_game', 'max_parallel', 'skip_above_hours', 'playtime_order', 'target_mode', //
    'price_source', 'price_goal', 'price_max_hours', 'unlock_achievements', 'achievements_max_parallel',
    'achievements_max', 'achievements_delay_seconds', 'achievements_delay_max_seconds', 'achievements_natural',
    'achievements_order', ...kPaceDefaults.keys,
    ...kBeatDefaults.keys.where((k) => !kBeatNoTarget.contains(k)),
    ...kShareDefaults.keys, ...kPlaylistKeys,
  ],
  kAccLibrary: [
    'excluded', 'extra_appids', 'name_filter', 'include_games', 'include_free', 'include_apps', //
    'include_extra', 'collections_auto_rules', ...kFamilyDefaults.keys,
  ],
};

/// Every `account_*` value of config.json, cleaned up.
class AccOptions {
  AccOptions._(this._v);

  factory AccOptions.fromConfig(Map<String, dynamic> raw) {
    final v = <String, dynamic>{
      for (final k in kAccOn) k: raw[k] != false,
      for (final k in kAccOff) k: raw[k] == true,
    };
    kAccLimits.forEach((k, l) {
      final n = raw[k] is num ? raw[k] as num : num.tryParse('${raw[k]}'.trim());
      v[k] = n == null || !n.isFinite ? l.$1 : n.toInt().clamp(l.$2, l.$3);
    });
    v['account_after'] = kAccAfter.contains(raw['account_after']) ? raw['account_after'] : 'none';
    final parts = raw['account_parts'];
    v['account_parts'] = [
      for (final p in kAccParts)
        if (parts is! List || parts.contains(p)) p,
    ];
    return AccOptions._(v);
  }

  static final AccOptions defaults = AccOptions.fromConfig(const {});

  final Map<String, dynamic> _v;

  Map<String, dynamic> toConfig() => Map.of(_v);
  AccOptions patched(Map<String, dynamic> patch) => AccOptions.fromConfig({..._v, ...patch});
  bool on(String key) => _v[key] == true;
  int number(String key) => _v[key] as int;
  String get after => _v['account_after'] as String;
  List<String> get parts => (_v['account_parts'] as List).cast<String>();
}

class AccException implements Exception {
  const AccException(this.code, [this.detail = '']);
  final String code;
  final String detail;
  @override
  String toString() => detail.isEmpty ? code : '$code: $detail';
}

// -- text VDF, edited in place ---------------------------------------------------
// Files are handled as latin-1 text, one character per byte: whatever we do not
// understand is written back unchanged. Values are decoded as UTF-8 when read.
final RegExp _token = RegExp(r'"((?:[^"\\]|\\[\s\S])*)("|\\?$)|([{}])|//[^\n]*|([^\s"{}]+)');

class VdfNode {
  VdfNode(this.key, {this.value = '', this.valueStart = 0, this.valueEnd = 0, this.children});
  final String key;
  final String value;
  final int valueStart; // first character of the value token (pairs only)
  final int valueEnd;
  int close = 0; // position of "}"
  final List<VdfNode>? children;

  VdfNode? child(String name) {
    for (final c in children ?? const <VdfNode>[]) {
      if (c.key.toLowerCase() == name.toLowerCase()) return c;
    }
    return null;
  }

  String? text(String name) {
    final c = child(name);
    return c == null || c.children != null ? null : c.value;
  }
}

String _word(String raw) => utf8.decode(
    latin1.encode(raw.replaceAllMapped(RegExp(r'\\([\s\S])'), (m) => const {'n': '\n', 't': '\t'}[m[1]] ?? m[1]!)),
    allowMalformed: true);

String _quote(String value) =>
    '"${latin1.decode(utf8.encode(value)).replaceAll(r'\', r'\\').replaceAll('"', r'\"')}"';

/// Throws [FormatException] when braces or pairs do not match up.
VdfNode parseVdf(String text) {
  final root = VdfNode('', children: [])..close = text.length;
  final stack = [root];
  String? pending;
  for (final m in _token.allMatches(text)) {
    if (m[0]!.startsWith('//')) continue;
    if (m[1] != null && m[2] != '"') throw const FormatException('unclosed quote');
    if (m[3] == '{') {
      if (pending == null) throw const FormatException('block without a name');
      final node = VdfNode(pending, children: []);
      stack.last.children!.add(node);
      stack.add(node);
      pending = null;
    } else if (m[3] == '}') {
      if (pending != null || stack.length == 1) throw const FormatException('unexpected }');
      stack.removeLast().close = m.start;
    } else {
      final word = _word(m[1] ?? m[4]!);
      if (pending == null) {
        pending = word;
      } else {
        stack.last.children!.add(VdfNode(pending, value: word, valueStart: m.start, valueEnd: m.end));
        pending = null;
      }
    }
  }
  if (pending != null || stack.length != 1) throw const FormatException('file ends too early');
  return root;
}

typedef _Edit = (int, int, String);

List<_Edit> _setValues(String text, VdfNode block, Map<String, String> values) {
  final edits = <_Edit>[];
  final missing = <MapEntry<String, String>>[];
  for (final e in values.entries) {
    final node = block.child(e.key);
    if (node == null) {
      missing.add(e);
    } else if (node.children == null && node.value != e.value) {
      edits.add((node.valueStart, node.valueEnd, _quote(e.value)));
    }
  }
  if (missing.isNotEmpty) {
    final newline = text.contains('\r\n') ? '\r\n' : '\n';
    var line = block.close == 0 ? 0 : text.lastIndexOf('\n', block.close - 1) + 1;
    var indent = text.substring(line, block.close);
    if (indent.trim().isNotEmpty) {
      line = block.close; // "}" shares its line with something else
      indent = '';
    }
    edits.add((line, line, [for (final e in missing) '$indent\t${_quote(e.key)}\t\t${_quote(e.value)}$newline'].join()));
  }
  return edits;
}

String _apply(String text, List<_Edit> edits) {
  var out = text;
  for (final (start, end, value) in [...edits]..sort((a, b) => b.$1.compareTo(a.$1))) {
    out = out.replaceRange(start, end, value);
  }
  return out;
}

String _readText(String path) => latin1.decode(File(path).readAsBytesSync());

void _writeText(String path, String text) {
  final tmp = File('$path.sia$pid.tmp');
  try {
    tmp.writeAsBytesSync(latin1.encode(text), flush: true);
    tmp.renameSync(path);
  } finally {
    if (tmp.existsSync()) tmp.deleteSync();
  }
}

// -- the accounts Steam remembers --------------------------------------------------
class SteamAccount {
  const SteamAccount(this.steamId,
      {this.login = '', this.persona = '', this.saved = false, this.mostRecent = false, this.timestamp = 0});
  final String steamId;
  final String login; // the name used to sign in: private, hidden by default
  final String persona; // the name friends see
  final bool saved; // Steam remembers the login
  final bool mostRecent;
  final int timestamp;

  int get accountId => int.parse(steamId) - kSteamId64Base;
  String get name => persona.isEmpty ? steamId : persona;
}

bool validSteamId(String? value) => RegExp(r'^7656119\d{10}$').hasMatch(value ?? '') && !value!.contains('\n');

VdfNode _users(String text) {
  final users = parseVdf(text).child('users');
  if (users?.children == null) throw const FormatException('no users block');
  return users!;
}

/// The accounts in `loginusers.vdf` ([text] as latin-1), the most recent one first.
List<SteamAccount> parseAccounts(String text) => [
      for (final n in _users(text).children!)
        if (n.children != null && validSteamId(n.key))
          SteamAccount(n.key,
              login: n.text('AccountName') ?? '',
              persona: n.text('PersonaName') ?? '',
              saved: n.text('RememberPassword') == '1',
              mostRecent: n.text('MostRecent') == '1',
              timestamp: int.tryParse(n.text('Timestamp') ?? '') ?? 0),
    ]..sort((a, b) {
        if (a.mostRecent != b.mostRecent) return a.mostRecent ? -1 : 1;
        final t = b.timestamp.compareTo(a.timestamp);
        return t != 0 ? t : a.steamId.compareTo(b.steamId);
      });

String loginusersFile(String steam) => SteamPaths.join([steam, 'config', 'loginusers.vdf']);

/// Never throws: no Steam, no file or an unreadable one is an empty list.
List<SteamAccount> readAccounts(String? steam) {
  if (steam == null || !File(loginusersFile(steam)).existsSync()) return const [];
  try {
    return parseAccounts(_readText(loginusersFile(steam)));
  } catch (e) {
    DebugLogger.instance.warn('accounts', 'loginusers.vdf could not be read: ${e.runtimeType}');
    return const [];
  }
}

/// `loginusers.vdf` with [steamId] as the account that signs in next.
String selectAccount(String text, String steamId, {bool goOnline = true}) {
  final users = _users(text);
  if (users.child(steamId) == null) throw const FormatException('account not in the list');
  final edits = <_Edit>[];
  for (final n in users.children!) {
    if (n.children == null) continue;
    if (n.key == steamId) {
      edits.addAll(_setValues(text, n, {
        'MostRecent': '1',
        'AllowAutoLogin': '1',
        if (goOnline && n.child('WantsOfflineMode') != null) 'WantsOfflineMode': '0',
      }));
    } else if (n.child('MostRecent') != null) {
      edits.addAll(_setValues(text, n, {'MostRecent': '0'}));
    }
  }
  return _apply(text, edits);
}

// -- the AutoLoginUser switch --------------------------------------------------------
abstract class AutoLogin {
  static const names = ['AutoLoginUser', 'RememberPassword'];
  Future<Map<String, Object?>> read();
  Future<void> write(Map<String, Object?> values);

  /// Account number of whoever is signed in now, 0 = nobody, null = cannot tell.
  Future<int?> signedIn();
}

/// `HKCU\Software\Valve\Steam`: `AutoLoginUser` (text) and `RememberPassword` (number).
class WindowsAutoLogin implements AutoLogin {
  static String? parseQuery(String output, String name) {
    final m = RegExp('^\\s*${RegExp.escape(name)}\\s+REG_\\w+[ \\t]*(.*?)\\s*\$', multiLine: true, caseSensitive: false)
        .firstMatch(output);
    return m?[1];
  }

  Future<String?> _value(String key, String name) async {
    final r = await Process.run('reg', ['query', key, '/v', name]);
    return r.exitCode == 0 ? parseQuery('${r.stdout}', name) : null;
  }

  @override
  Future<Map<String, Object?>> read() async {
    if ((await Process.run('reg', ['query', kSteamRegKey])).exitCode != 0) {
      throw const FileSystemException('Steam is not in the registry');
    }
    final remember = await _value(kSteamRegKey, 'RememberPassword');
    return {
      'AutoLoginUser': await _value(kSteamRegKey, 'AutoLoginUser'),
      'RememberPassword': remember == null ? null : int.tryParse(remember),
    };
  }

  @override
  Future<void> write(Map<String, Object?> values) async {
    for (final name in AutoLogin.names) {
      final value = values[name];
      if (value == null) {
        if (await _value(kSteamRegKey, name) == null) continue;
        await _reg(['delete', kSteamRegKey, '/v', name, '/f']);
      } else {
        final type = name == 'RememberPassword' ? 'REG_DWORD' : 'REG_SZ';
        await _reg(['add', kSteamRegKey, '/v', name, '/t', type, '/d', '$value', '/f']);
      }
    }
  }

  Future<void> _reg(List<String> args) async {
    final r = await Process.run('reg', args);
    if (r.exitCode != 0) throw FileSystemException('reg ${args.first} failed: ${'${r.stderr}'.trim()}');
  }

  @override
  Future<int?> signedIn() async {
    final v = await _value('$kSteamRegKey\\ActiveProcess', 'ActiveUser');
    return v == null ? null : int.tryParse(v);
  }
}

/// The same switch in `registry.vdf` (Linux, macOS).
class VdfAutoLogin implements AutoLogin {
  VdfAutoLogin(this.path);
  final String? path;

  VdfNode _block(String text) {
    VdfNode? node = parseVdf(text);
    for (final key in const ['Registry', 'HKCU', 'Software', 'Valve', 'Steam']) {
      node = node?.child(key);
    }
    if (node?.children == null) throw const FormatException('no Steam section in registry.vdf');
    return node!;
  }

  String get _file => path ?? (throw const FileSystemException('registry.vdf not found'));

  @override
  Future<Map<String, Object?>> read() async {
    final block = _block(_readText(_file));
    return {for (final n in AutoLogin.names) n: block.text(n)};
  }

  @override
  Future<void> write(Map<String, Object?> values) async {
    final text = _readText(_file);
    _writeText(_file, _apply(text, _setValues(text, _block(text), {
      for (final n in AutoLogin.names)
        if (values[n] != null) n: '${values[n]}',
    })));
  }

  @override
  Future<int?> signedIn() async => null; // Steam does not publish it here
}

/// The `registry.vdf` that belongs to this Steam folder (native, Flatpak or Snap).
String? registryVdf(String steam, {String? home, String? os}) {
  final h = home ?? SteamPaths.home();
  final String path;
  if ((os ?? SteamPaths.currentOs) == 'macos') {
    path = '$steam/registry.vdf';
  } else {
    final root = steam.contains('com.valvesoftware.Steam')
        ? '$h/.var/app/com.valvesoftware.Steam'
        : steam.contains('/snap/')
            ? '$h/snap/steam/common'
            : h;
    path = '$root/.steam/registry.vdf';
  }
  return File(path).existsSync() ? path : null;
}

// -- closing and starting Steam --------------------------------------------------------
class SteamClient {
  SteamClient(this.steam)
      : autoLogin = Platform.isWindows ? WindowsAutoLogin() : VdfAutoLogin(registryVdf(steam));

  final String steam;
  AutoLogin autoLogin;

  Future<bool> running() async {
    try {
      if (Platform.isWindows) {
        final r = await Process.run('tasklist', ['/FI', 'IMAGENAME eq steam.exe', '/NH']);
        return r.exitCode != 0 || '${r.stdout}'.toLowerCase().contains('steam.exe');
      }
      return (await Process.run('pgrep', ['-x', Platform.isMacOS ? 'steam_osx' : 'steam'])).exitCode == 0;
    } catch (_) {
      return true; // when in doubt nothing is changed
    }
  }

  Future<List<String>?> _command() async {
    if (Platform.isWindows) {
      final exe = '$steam\\steam.exe';
      return File(exe).existsSync() ? [exe] : null;
    }
    if (Platform.isMacOS) {
      final found = ['/Applications/Steam.app', '${SteamPaths.home()}/Applications/Steam.app']
          .any((p) => Directory(p).existsSync());
      return found ? ['open', '-g', '-a', 'Steam', '--args'] : null;
    }
    Future<String?> which(String name) async {
      final r = await Process.run('which', [name]);
      return r.exitCode == 0 ? '${r.stdout}'.trim() : null;
    }

    final flatpak = await which('flatpak');
    final viaFlatpak = flatpak == null ? null : [flatpak, 'run', 'com.valvesoftware.Steam'];
    if (steam.contains('com.valvesoftware.Steam') && viaFlatpak != null) return viaFlatpak;
    final native = await which('steam');
    return native != null ? [native] : viaFlatpak;
  }

  Future<bool> available() async => await _command() != null;

  Future<void> _spawn(List<String> extra) async {
    final command = await _command();
    if (command == null) throw const FileSystemException('Steam program not found');
    await Process.start(command.first, [...command.skip(1), ...extra], mode: ProcessStartMode.detached);
  }

  Future<void> close() async {
    if (Platform.isMacOS) {
      await Process.run('osascript', ['-e', 'tell application "Steam" to quit']);
    } else {
      await _spawn(['-shutdown']);
    }
  }

  Future<void> kill() async {
    if (Platform.isWindows) {
      await Process.run('taskkill', ['/F', '/IM', 'steam.exe']);
    } else {
      await Process.run('pkill', ['-x', Platform.isMacOS ? 'steam_osx' : 'steam']);
    }
  }

  Future<void> start({bool silent = true}) => _spawn([if (silent) '-silent']);
}

// -- backup of the two switches ----------------------------------------------------------
/// Copies both switches into `<folder>/<date>`. Contains no password and no login token.
Future<String> saveBackup(String folder, String loginusers, AutoLogin autoLogin, {int keep = 10, DateTime? now}) async {
  final t = now ?? DateTime.now();
  String two(int n) => n.toString().padLeft(2, '0');
  final stamp = '${t.year}-${two(t.month)}-${two(t.day)}_${two(t.hour)}-${two(t.minute)}-${two(t.second)}';
  var target = Directory(SteamPaths.join([folder, stamp]));
  for (var n = 2; target.existsSync(); n++) {
    target = Directory(SteamPaths.join([folder, '${stamp}_$n']));
  }
  target.createSync(recursive: true);
  final copy = SteamPaths.join([target.path, 'loginusers.vdf']);
  final text = _readText(loginusers);
  final values = await autoLogin.read();
  _writeText(copy, text);
  await SafeStore.atomicWriteJson(SteamPaths.join([target.path, 'auto_login.json']), values, keepBackup: false);
  if (_readText(copy) != text) throw const FileSystemException('backup differs from the original');
  if (keep > 0) {
    final named = RegExp(r'^\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d(_\d+)?$');
    final old = [
      for (final d in Directory(folder).listSync().whereType<Directory>())
        if (named.hasMatch(d.path.split(RegExp(r'[\\/]')).last) && d.path != target.path) d,
    ]..sort((a, b) => a.path.compareTo(b.path));
    for (final d in old.take(old.length + 1 > keep ? old.length + 1 - keep : 0)) {
      for (final name in const ['loginusers.vdf', 'auto_login.json']) {
        final f = File(SteamPaths.join([d.path, name]));
        if (f.existsSync()) f.deleteSync();
      }
      try {
        d.deleteSync(); // stays when somebody put a file of their own into it
      } on FileSystemException {
        // Not empty.
      }
    }
  }
  return target.path;
}

Future<void> restoreBackup(String backup, String loginusers, AutoLogin autoLogin) async {
  _writeText(loginusers, _readText(SteamPaths.join([backup, 'loginusers.vdf'])));
  final values = jsonDecode(File(SteamPaths.join([backup, 'auto_login.json'])).readAsStringSync()) as Map;
  await autoLogin.write(values.cast<String, Object?>());
}

// -- lists and settings per account --------------------------------------------------------
/// `<data folder>/accounts`: one folder per account plus `index.json` (whose lists are laid out now).
///
/// The active account keeps using the normal files, so everything else works as before.
/// `pending.json` makes a swap survive a crash: [recover] finishes it.
class ProfileStore {
  ProfileStore(this.data) : root = SteamPaths.join([data, 'accounts']);

  final String data;
  final String root;

  static const loginProfile = 'steam_login_profile';

  String get _index => SteamPaths.join([root, 'index.json']);
  String get _journal => SteamPaths.join([root, 'pending.json']);
  String get _config => SteamPaths.join([data, 'config.json']);
  String get backups => SteamPaths.join([root, 'steam_backup']);
  bool get busy => File(_journal).existsSync();

  String folder(String steamId) {
    if (!validSteamId(steamId)) throw const FormatException('not a SteamID64');
    return SteamPaths.join([root, steamId]);
  }

  static Future<Map<String, dynamic>> _map(String path) async =>
      ((await SafeStore.readJson(path, fallback: const <String, dynamic>{}, expect: (v) => v is Map)) as Map)
          .cast<String, dynamic>();

  Future<String> active() async {
    final value = '${(await _map(_index))['active']}';
    return validSteamId(value) ? value : '';
  }

  Future<void> setActive(String steamId) async {
    folder(steamId);
    await SafeStore.atomicWriteJson(_index, {'active': steamId}, keepBackup: false);
  }

  Future<List<String>> lastModes(String steamId) async {
    if (!validSteamId(steamId)) return const [];
    final modes = (await _map(SteamPaths.join([folder(steamId), 'settings.json'])))['modes'];
    return modes is List ? [for (final m in modes) '$m'] : const [];
  }

  static List<String> _files(List<String> parts) =>
      [for (final p in kAccParts) if (parts.contains(p)) ...?kAccPartFiles[p]];
  static List<String> keysOf(List<String> parts) => _keys(parts);
  static List<String> _keys(List<String> parts) =>
      [...kAccLoginKeys, for (final p in kAccParts) if (parts.contains(p)) ...?kAccPartKeys[p]];

  /// Puts [old] away and lays out [target]. The caller has saved its settings before and loads
  /// them again afterwards. [old] empty = nobody known yet: the lists now belong to [target].
  Future<void> swap(String old, String target, {List<String> parts = kAccParts, List<String> modes = const []}) async {
    folder(target);
    if (old == target || old.isEmpty) {
      await SafeStore.withLock(_config, () async {
        final config = await _map(_config);
        if (config['steam_id'] != target) {
          await SafeStore.atomicWriteJson(_config, {...config, 'steam_id': target});
        }
      });
      await setActive(target);
      return;
    }
    final wanted = [for (final p in kAccParts) if (parts.contains(p)) p];
    final journal = <String, dynamic>{'old': old, 'new': target, 'parts': wanted, 'stored': false};
    Future<void> note() => SafeStore.atomicWriteJson(_journal, journal, keepBackup: false);
    await note();
    try {
      await _store(old, wanted, modes);
    } catch (_) {
      File(_journal).deleteSync(); // nothing in use was changed yet
      rethrow;
    }
    journal['stored'] = true;
    await note();
    try {
      await _finish(journal);
    } catch (_) {
      // Lay the old account out again from the copies just made. Should that fail as
      // well, the note stays and [recover] does it on the next start.
      journal['old'] = target;
      journal['new'] = old;
      await note();
      await _finish(journal);
      rethrow;
    }
  }

  /// Finishes a switch that a crash interrupted. True when something was done.
  Future<bool> recover() async {
    if (!busy) return false;
    final journal = await _map(_journal);
    if (journal['stored'] != true || !validSteamId('${journal['new']}')) {
      File(_journal).deleteSync();
      return false;
    }
    await _finish(journal);
    return true;
  }

  Future<Object?> _list(String path, String name) => _listFiles.contains(name)
      ? SafeStore.readJson(path, fallback: const <Object?>[], expect: (v) => v is List)
      : SafeStore.readJson(path, fallback: const <String, dynamic>{}, expect: (v) => v is Map);

  Future<void> _store(String old, List<String> parts, List<String> modes) async {
    final dir = folder(old);
    for (final name in _files(parts)) {
      await SafeStore.atomicWriteJson(SteamPaths.join([dir, name]), await _list(SteamPaths.join([data, name]), name));
    }
    final config = await _map(_config);
    await SafeStore.atomicWriteJson(SteamPaths.join([dir, 'settings.json']), {
      'modes': modes,
      'settings': {for (final k in _keys(parts)) if (config.containsKey(k)) k: config[k]},
    });
  }

  Future<void> _finish(Map<String, dynamic> journal) async {
    final target = '${journal['new']}';
    final noted = journal['parts'];
    final parts = [for (final p in kAccParts) if (noted is List && noted.contains(p)) p];
    await _moveLoginProfile('${journal['old']}', target);
    final dir = folder(target);
    for (final name in _files(parts)) {
      final source = SteamPaths.join([dir, name]);
      final value = File(source).existsSync()
          ? await _list(source, name)
          : _listFiles.contains(name)
              ? const <Object?>[]
              : const <String, dynamic>{};
      final path = SteamPaths.join([data, name]);
      await SafeStore.withLock(path, () async {
        await SafeStore.atomicWriteJson(path, value, keepBackup: false);
        // the rolling backup still holds the other account's list
        final bak = File('$path${SafeStore.backupSuffix}');
        if (bak.existsSync()) bak.deleteSync();
      });
    }
    final saved = (await _map(SteamPaths.join([dir, 'settings.json'])))['settings'];
    final values = saved is Map ? saved.cast<String, dynamic>() : const <String, dynamic>{};
    await SafeStore.withLock(_config, () async {
      final config = Map<String, dynamic>.of(await _map(_config));
      for (final k in kAccLoginKeys) {
        config[k] = values[k] ?? ''; // never inherit somebody else's login
      }
      for (final k in _keys(parts)) {
        if (values.containsKey(k)) config[k] = values[k]; // a new account starts with the current values
      }
      config['steam_id'] = target;
      await SafeStore.atomicWriteJson(_config, config);
    });
    await setActive(target);
    File(_journal).deleteSync();
  }

  /// The Mini-Browser's own Steam login belongs to one account as well.
  Future<void> _moveLoginProfile(String old, String target) async {
    final current = Directory(SteamPaths.join([data, loginProfile]));
    final stored = Directory(SteamPaths.join([folder(target), loginProfile]));
    final marker = SteamPaths.join([root, 'login_profile.json']);
    final note = await _map(marker);
    if (note['owner'] == target) return; // already moved before a crash
    if (note['away_for'] != target) {
      if (current.existsSync()) {
        final home = folder(old);
        Directory(home).createSync(recursive: true);
        var away = SteamPaths.join([home, loginProfile]);
        for (var n = 2; Directory(away).existsSync(); n++) {
          away = SteamPaths.join([home, '${loginProfile}_$n']); // never overwrite, never delete
        }
        await _rename(current, away);
      }
      await SafeStore.atomicWriteJson(marker, {'away_for': target}, keepBackup: false);
    }
    if (stored.existsSync() && !current.existsSync()) await _rename(stored, current.path);
    await SafeStore.atomicWriteJson(marker, {'owner': target}, keepBackup: false);
  }

  /// A browser that just closed may hold its files for a moment.
  static Future<void> _rename(Directory source, String target) async {
    for (var attempt = 0;; attempt++) {
      try {
        source.renameSync(target);
        return;
      } on FileSystemException {
        if (attempt >= 9) rethrow;
        await Future<void>.delayed(const Duration(milliseconds: 300));
      }
    }
  }
}

// -- the switch -------------------------------------------------------------------------------
class AccOutcome {
  AccOutcome(this.code, {this.account, this.detail = ''});

  /// ok, unconfirmed, other_signed_in, not_started: switched. Everything else: not switched.
  String code;
  SteamAccount? account;
  String detail;
  int signedIn = 0;
  String backup = '';
  final List<String> steps = [];

  bool get switched => const {'ok', 'unconfirmed', 'other_signed_in', 'not_started'}.contains(code);
}

class AccountSwitcher {
  AccountSwitcher(this.steam, String dataDir, this.options, {SteamClient? client, Future<void> Function(Duration)? sleep})
      : store = ProfileStore(dataDir),
        client = client ?? SteamClient(steam),
        _sleep = sleep ?? Future<void>.delayed;

  final String steam;
  final AccOptions options;
  final ProfileStore store;
  final SteamClient client;
  final Future<void> Function(Duration) _sleep;

  Future<bool> _wait(Future<bool> Function() done, int seconds) async {
    for (var tries = seconds * 2;; tries--) {
      if (await done()) return true;
      if (tries <= 0) return false;
      await _sleep(const Duration(milliseconds: 500));
    }
  }

  /// Idle workers must be stopped before. Never throws.
  Future<AccOutcome> switchTo(String steamId,
      {String old = '', List<String> modes = const [], void Function(String step)? onStep}) async {
    final out = AccOutcome('unknown_account');
    try {
      await _run(out, steamId, old, modes, (s) {
        out.steps.add(s);
        onStep?.call(s);
      });
    } on AccException catch (e) {
      out.code = e.code;
      out.detail = e.detail;
    }
    DebugLogger.instance.info('accounts', 'switch: ${out.code}${out.detail.isEmpty ? '' : ' (${out.detail})'}');
    return out;
  }

  Future<void> _run(
      AccOutcome out, String steamId, String old, List<String> modes, void Function(String) step) async {
    final users = loginusersFile(steam);
    _pick(out, steamId);
    if (!await client.available()) throw const AccException('steam_not_found');
    final wasRunning = await client.running();
    if (wasRunning) {
      step('closing');
      await _close();
    }
    try {
      _pick(out, steamId); // Steam rewrote the file while closing
      step('backup');
      try {
        out.backup = await saveBackup(store.backups, users, client.autoLogin, keep: options.number('account_backup_keep'));
      } catch (e) {
        throw AccException('backup_failed', '$e');
      }
      step('writing');
      await _write(out, users);
      step('profile');
      try {
        await store.swap(old, steamId, parts: options.parts, modes: modes);
      } catch (e) {
        await _undo(out, users);
        throw AccException('profile_failed', '$e');
      }
    } on AccException {
      if (wasRunning) await _startQuietly(); // back to how it was
      rethrow;
    }
    if (!options.on('account_start_steam')) {
      out.code = 'not_started';
      return;
    }
    step('starting');
    final started = DateTime.now().millisecondsSinceEpoch ~/ 1000;
    try {
      await client.start(silent: options.on('account_silent'));
    } catch (e) {
      out.code = 'not_started';
      out.detail = '$e';
      return;
    }
    step('waiting');
    // Who really signed in? Somebody else can win through Steam's account chooser.
    Future<int> read() async {
      final number = await client.autoLogin.signedIn();
      if (number != null) return number;
      // not Windows: Steam notes the time of the sign-in in its list
      final recent = readAccounts(steam).where((a) => a.mostRecent);
      return recent.isNotEmpty && recent.first.timestamp >= started ? recent.first.accountId : 0;
    }

    final wanted = out.account!.accountId;
    await _wait(() async => await read() == wanted, options.number('account_login_seconds'));
    out.signedIn = await read();
    out.code = out.signedIn == wanted ? 'ok' : (out.signedIn != 0 ? 'other_signed_in' : 'unconfirmed');
  }

  void _pick(AccOutcome out, String steamId) {
    final found = readAccounts(steam).where((a) => a.steamId == steamId);
    if (found.isEmpty) throw const AccException('unknown_account');
    final account = found.first;
    if (account.login.isEmpty || !(account.saved || options.on('account_allow_unsaved'))) {
      throw const AccException('no_saved_login');
    }
    out.account = account;
  }

  Future<void> _close() async {
    var closed = false;
    try {
      await client.close();
      closed = await _wait(() async => !await client.running(), options.number('account_shutdown_seconds'));
      if (!closed && options.on('account_force_close')) {
        DebugLogger.instance.warn('accounts', 'Steam did not close in time and is ended (option)');
        await client.kill();
        closed = await _wait(() async => !await client.running(), 15);
      }
    } catch (e) {
      throw AccException('still_running', '$e');
    }
    if (!closed) throw const AccException('still_running');
    await _sleep(const Duration(seconds: 1)); // let Steam's helpers finish writing
  }

  Future<void> _write(AccOutcome out, String users) async {
    final account = out.account!;
    try {
      _writeText(users, selectAccount(_readText(users), account.steamId, goOnline: options.on('account_go_online')));
      await client.autoLogin.write({'AutoLoginUser': account.login, 'RememberPassword': 1});
      final now = parseAccounts(_readText(users)).where((a) => a.mostRecent);
      if (now.isEmpty ||
          now.first.steamId != account.steamId ||
          (await client.autoLogin.read())['AutoLoginUser'] != account.login) {
        throw const FileSystemException('the change did not stick');
      }
    } catch (e) {
      await _undo(out, users);
      throw AccException('write_failed', '$e');
    }
  }

  Future<void> _undo(AccOutcome out, String users) async {
    try {
      await restoreBackup(out.backup, users, client.autoLogin);
    } catch (e) {
      throw AccException('restore_failed', '$e – ${out.backup}');
    }
  }

  Future<void> _startQuietly() async {
    try {
      if (!await client.running()) await client.start(silent: options.on('account_silent'));
    } catch (e) {
      DebugLogger.instance.warn('accounts', 'Steam could not be started again: $e');
    }
  }
}
