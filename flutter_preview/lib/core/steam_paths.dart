import 'dart:io';

/// Where Steam and its files live on Windows, Linux and macOS (mirrors Python
/// `library.find_steam_folder` and `steamworks.dll_names`).
class SteamPaths {
  SteamPaths._();

  /// 'windows', 'linux' or 'macos' (overridable in tests through [os]).
  static String get currentOs => Platform.isWindows ? 'windows' : (Platform.isMacOS ? 'macos' : 'linux');

  /// Joins path parts with the separator of the running system.
  static String join(List<String> parts) => parts.join(Platform.pathSeparator);

  /// The user's home folder.
  static String home([Map<String, String>? env]) {
    final e = env ?? Platform.environment;
    return e['USERPROFILE'] ?? e['HOME'] ?? '';
  }

  /// Standard Steam folders, most likely first. [custom] (the setting) comes first.
  static List<String> steamDirCandidates(String custom, {String? os, String? home}) {
    final o = os ?? currentOs;
    final h = home ?? SteamPaths.home();
    String j(List<String> p) => p.join(o == 'windows' ? r'\' : '/');
    return <String>[
      if (custom.trim().isNotEmpty) custom.trim(),
      if (o == 'windows') ...[
        r'C:\Program Files (x86)\Steam',
        r'C:\Program Files\Steam',
        for (final d in 'DEFG'.split('')) ...['$d:\\Program Files (x86)\\Steam', '$d:\\Steam'],
      ] else if (o == 'macos') ...[
        j([h, 'Library', 'Application Support', 'Steam']),
      ] else ...[
        j([h, '.steam', 'steam']),
        j([h, '.local', 'share', 'Steam']),
        j([h, '.steam', 'root']),
        j([h, '.var', 'app', 'com.valvesoftware.Steam', '.local', 'share', 'Steam']),
        j([h, '.var', 'app', 'com.valvesoftware.Steam', '.steam', 'steam']),
        j([h, 'snap', 'steam', 'common', '.local', 'share', 'Steam']),
        j([h, 'snap', 'steam', 'common', '.steam', 'steam']),
      ],
    ];
  }

  /// The first candidate that exists (with a `steamapps` folder, except for the
  /// setting, which is trusted as typed like before), or null.
  static Future<Directory?> findSteamDir(String custom) async {
    final list = steamDirCandidates(custom);
    for (var i = 0; i < list.length; i++) {
      final d = Directory(list[i]);
      if (!await d.exists()) continue;
      final isCustom = custom.trim().isNotEmpty && i == 0;
      if (isCustom || Platform.isWindows || await Directory(join([d.path, 'steamapps'])).exists()) return d;
    }
    return null;
  }

  /// File name of a game's Steamworks library on this system.
  static String steamApiName({String? os}) {
    switch (os ?? currentOs) {
      case 'windows':
        return 'steam_api64.dll';
      case 'macos':
        return 'libsteam_api.dylib';
      default:
        return 'libsteam_api.so';
    }
  }

  /// Steam's own client library below the Steam folder (used when no game ships one).
  static List<String> steamClientCandidates(String steamDir, {String? os, String? home}) {
    final o = os ?? currentOs;
    final h = home ?? SteamPaths.home();
    String j(List<String> p) => p.join(o == 'windows' ? r'\' : '/');
    switch (o) {
      case 'windows':
        return [j([steamDir, 'steamclient64.dll'])];
      case 'macos':
        return [j([steamDir, 'Steam.AppBundle', 'Steam', 'Contents', 'MacOS', 'steamclient.dylib'])];
      default:
        return [j([steamDir, 'linux64', 'steamclient.so']), j([h, '.steam', 'sdk64', 'steamclient.so'])];
    }
  }

  /// Name of the per-game background program next to the app.
  static String workerName({String? os}) => (os ?? currentOs) == 'windows' ? 'steam_worker.exe' : 'steam_worker';

  /// Turns a path read from a VDF file (`C:\\Games` escaped) into a normal path.
  static String vdfPath(String raw) => raw.replaceAll(r'\\', r'\');
}
