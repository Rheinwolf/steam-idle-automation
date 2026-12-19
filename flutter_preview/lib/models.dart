import 'dart:convert';
import 'dart:io';

enum NavTab { playtime, achievements, freePackages, stats, logs, settings }

enum GameRunState { running, queued, done, excluded }

class PreviewGame {
  PreviewGame({
    required this.appid,
    required this.name,
    required this.playtimeMinutes,
    required this.targetMinutes,
    required this.achUnlocked,
    required this.achTotal,
    this.state = GameRunState.queued,
    this.isFree = false,
    this.justAddedRealtime = false,
    this.achCheckedProtected = false,
    this.achProtected = 0,
  });

  final int appid;
  final String name;
  double playtimeMinutes;
  double targetMinutes;
  int achUnlocked;
  int achTotal;
  GameRunState state;
  final bool isFree;
  bool justAddedRealtime;
  bool achCheckedProtected;

  /// Server-only achievements a client cannot unlock (from Steam's schema cache).
  int achProtected;

  String get headerUrl =>
      'https://cdn.cloudflare.steamstatic.com/steam/apps/$appid/header.jpg';

  double get playtimeProgress =>
      targetMinutes <= 0 ? 1.0 : (playtimeMinutes / targetMinutes).clamp(0.0, 1.0);

  double get achProgress {
    if (achTotal < 0) return 0.0;
    return achTotal == 0 ? 1.0 : (achUnlocked / achTotal).clamp(0.0, 1.0);
  }

  String get achLabel {
    if (achTotal < 0) return 'offen (?)';
    if (achTotal == 0) return '—';
    if (achProtected > 0 && achUnlocked < achTotal) return '$achUnlocked / $achTotal  (🔒 $achProtected)';
    return '$achUnlocked / $achTotal';
  }

  /// Open achievements a client can still unlock (protected ones do not count).
  bool get hasOpenAchievements => achTotal < 0 || (achTotal > 0 && achUnlocked + achProtected < achTotal);
}

enum FreePkgState { waiting, claiming, claimed, cooldown, skipped }

class PreviewFreePackage {
  PreviewFreePackage({
    required this.appid,
    required this.subid,
    required this.name,
    required this.achievements,
    required this.isDemo,
    this.itemType = 'game',
    this.hasTradingCards = false,
    this.state = FreePkgState.waiting,
    this.detail = 'Bereit zum Hinzufügen',
  });

  final int appid;
  final int subid;
  final String name;
  int achievements;
  final bool isDemo;
  /// 'game' | 'demo' | 'dlc' | 'software' | 'soundtrack' | 'mod' | 'unknown'
  final String itemType;
  final bool hasTradingCards;
  FreePkgState state;
  String detail;

  String get normalizedType {
    final t = itemType.trim().toLowerCase();
    if (isDemo || t == 'demo') return 'demo';
    if (t == 'dlc' || t == 'downloadable content') return 'dlc';
    if (t == 'software' || t == 'application' || t == 'tool') return 'software';
    if (t == 'soundtrack' || t == 'music') return 'soundtrack';
    if (t == 'mod') return 'mod';
    if (t == 'game' || t == 'games') return 'game';
    final lower = name.toLowerCase();
    if (lower.contains(' demo')) return 'demo';
    if (lower.contains(' soundtrack') || lower.contains(' ost')) return 'soundtrack';
    if (lower.contains(' dlc') || lower.contains(' pack') || lower.contains(' expansion')) return 'dlc';
    return 'game';
  }

  String get headerUrl =>
      'https://cdn.cloudflare.steamstatic.com/steam/apps/$appid/header.jpg';
}

List<PreviewGame> buildDemoGames() {
  return [
    PreviewGame(
      appid: 1091500,
      name: 'Cyberpunk 2077',
      playtimeMinutes: 465,
      targetMinutes: 720,
      achUnlocked: 41,
      achTotal: 57,
      state: GameRunState.running,
    ),
    PreviewGame(
      appid: 367520,
      name: 'Hollow Knight',
      playtimeMinutes: 610,
      targetMinutes: 720,
      achUnlocked: 52,
      achTotal: 63,
      state: GameRunState.running,
    ),
    PreviewGame(
      appid: 1145360,
      name: 'Hades',
      playtimeMinutes: 720,
      targetMinutes: 720,
      achUnlocked: 49,
      achTotal: 49,
      state: GameRunState.done,
    ),
    PreviewGame(
      appid: 413150,
      name: 'Stardew Valley',
      playtimeMinutes: 280,
      targetMinutes: 720,
      achUnlocked: 29,
      achTotal: 49,
      state: GameRunState.queued,
    ),
    PreviewGame(
      appid: 620,
      name: 'Portal 2',
      playtimeMinutes: 195,
      targetMinutes: 720,
      achUnlocked: 34,
      achTotal: 51,
      state: GameRunState.queued,
    ),
    PreviewGame(
      appid: 292030,
      name: 'The Witcher 3: Wild Hunt',
      playtimeMinutes: 540,
      targetMinutes: 720,
      achUnlocked: 62,
      achTotal: 78,
      state: GameRunState.queued,
    ),
    PreviewGame(
      appid: 105600,
      name: 'Terraria',
      playtimeMinutes: 110,
      targetMinutes: 720,
      achUnlocked: 88,
      achTotal: 115,
      state: GameRunState.queued,
    ),
    PreviewGame(
      appid: 730,
      name: 'Counter-Strike 2',
      playtimeMinutes: 1420,
      targetMinutes: 720,
      achUnlocked: 1,
      achTotal: 1,
      state: GameRunState.excluded,
    ),
    PreviewGame(
      appid: 1245620,
      name: 'ELDEN RING',
      playtimeMinutes: 330,
      targetMinutes: 720,
      achUnlocked: 28,
      achTotal: 42,
      state: GameRunState.queued,
    ),
    PreviewGame(
      appid: 504230,
      name: 'Celeste',
      playtimeMinutes: 720,
      targetMinutes: 720,
      achUnlocked: 32,
      achTotal: 32,
      state: GameRunState.done,
    ),
  ];
}

List<PreviewFreePackage> buildDemoFreePackages() {
  return [
    PreviewFreePackage(
      appid: 230410,
      subid: 41201,
      name: 'Warframe',
      achievements: 193,
      isDemo: false,
      detail: 'Top-Treffer • 193 Achievements',
    ),
    PreviewFreePackage(
      appid: 238960,
      subid: 34912,
      name: 'Path of Exile',
      achievements: 127,
      isDemo: false,
      detail: 'Hohe Priorität • 127 Achievements',
    ),
    PreviewFreePackage(
      appid: 444090,
      subid: 98112,
      name: 'Paladins',
      achievements: 58,
      isDemo: false,
      detail: 'Bereit zum Hinzufügen',
    ),
    PreviewFreePackage(
      appid: 1599340,
      subid: 681203,
      name: 'Lost Ark',
      achievements: 156,
      isDemo: false,
      detail: 'Bereit zum Hinzufügen',
    ),
    PreviewFreePackage(
      appid: 304930,
      subid: 47291,
      name: 'Unturned',
      achievements: 76,
      isDemo: false,
      detail: 'Bereit zum Hinzufügen',
    ),
    PreviewFreePackage(
      appid: 1085660,
      subid: 415802,
      name: 'Destiny 2',
      achievements: 23,
      isDemo: false,
      detail: 'Bereit zum Hinzufügen',
    ),
    PreviewFreePackage(
      appid: 1281930,
      subid: 482910,
      name: 'tModLoader',
      achievements: 0,
      isDemo: false,
      detail: 'Ohne Achievements',
    ),
    PreviewFreePackage(
      appid: 2499860,
      subid: 901221,
      name: 'Indie Adventure Demo',
      achievements: 0,
      isDemo: true,
      detail: 'Demo-Paket',
    ),
    PreviewFreePackage(
      appid: 1810120,
      subid: 604111,
      name: 'Easy Quiz – Region Locked Sample',
      achievements: 100,
      isDemo: false,
      state: FreePkgState.skipped,
      detail: '3× von Steam abgelehnt (Auto-Skip)',
    ),
  ];
}

/// Optional read-only reader for the user's real locally installed Steam games.
/// Never modifies any file in Documents or Steam!
Future<List<PreviewGame>> readLocalSteamGamesReadOnly() async {
  final candidates = <String>[
    r'C:\Program Files (x86)\Steam',
    r'C:\Program Files\Steam',
  ];

  // Check if user configured a custom Steam path in Documents\Steam Idle Automation\config.json
  final userProfile = Platform.environment['USERPROFILE'];
  if (userProfile != null && userProfile.isNotEmpty) {
    final cfgFile = File('$userProfile\\Documents\\Steam Idle Automation\\config.json');
    if (await cfgFile.exists()) {
      try {
        final data = jsonDecode(await cfgFile.readAsString());
        if (data is Map && data['steam_path'] is String && (data['steam_path'] as String).isNotEmpty) {
          candidates.insert(0, data['steam_path'] as String);
        }
      } catch (_) {}
    }
  }

  Directory? steamDir;
  for (final path in candidates) {
    final d = Directory(path);
    if (await d.exists()) {
      steamDir = d;
      break;
    }
  }
  if (steamDir == null) return [];

  final libraryDirs = <Directory>[Directory('${steamDir.path}\\steamapps')];
  final libVdf = File('${steamDir.path}\\steamapps\\libraryfolders.vdf');
  if (await libVdf.exists()) {
    try {
      final text = await libVdf.readAsString();
      final pathRe = RegExp(r'"path"\s+"([^"]+)"');
      for (final m in pathRe.allMatches(text)) {
        final raw = m.group(1)!.replaceAll(r'\\', r'\');
        final sa = Directory('$raw\\steamapps');
        if (await sa.exists()) {
          libraryDirs.add(sa);
        }
      }
    } catch (_) {}
  }

  final seen = <int>{};
  final result = <PreviewGame>[];
  final appidRe = RegExp(r'"appid"\s+"(\d+)"');
  final nameRe = RegExp(r'"name"\s+"([^"]+)"');

  for (final dir in libraryDirs) {
    if (!await dir.exists()) continue;
    await for (final entity in dir.list(followLinks: false)) {
      if (entity is! File) continue;
      final base = entity.uri.pathSegments.isEmpty ? '' : entity.uri.pathSegments.last;
      if (!base.startsWith('appmanifest_') || !base.endsWith('.acf')) continue;
      try {
        final txt = await entity.readAsString();
        final am = appidRe.firstMatch(txt);
        final nm = nameRe.firstMatch(txt);
        if (am == null || nm == null) continue;
        final appid = int.tryParse(am.group(1)!);
        if (appid == null || appid <= 0 || seen.contains(appid)) continue;
        final name = nm.group(1)!;
        if (name.toLowerCase().contains('redistributable') || name.toLowerCase().contains('steamworks')) {
          continue;
        }
        seen.add(appid);
        result.add(PreviewGame(
          appid: appid,
          name: name,
          playtimeMinutes: (appid % 420).toDouble(),
          targetMinutes: 720,
          achUnlocked: appid % 18,
          achTotal: 25 + (appid % 40),
          state: result.length < 2 ? GameRunState.running : GameRunState.queued,
        ));
      } catch (_) {}
    }
  }

  result.sort((a, b) => a.name.toLowerCase().compareTo(b.name.toLowerCase()));
  return result;
}
