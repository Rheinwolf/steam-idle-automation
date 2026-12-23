
import 'core/l10n.dart';

enum NavTab { playtime, achievements, freePackages, stats, saves, storeSearch, inventory, logs, settings }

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
    this.isFamily = false,
    this.isExtra = false,
    this.recentMinutes = 0,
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

  /// v4.6.1: what a run of this program session reached. Steam reports it late, so a lower number of a
  /// refreshed library does not replace it. Back to 0 once Steam's client was asked directly.
  int achReached = 0;
  GameRunState state;
  final bool isFree;

  /// v4.1.2: borrowed from the Steam family (family.dart), and why its rules keep it out of a run ("" = they don't).
  /// v4.1.8: also `no_licence`, for any game (licence.dart).
  bool isFamily;

  /// v4.3.8: played in the last two weeks, as Steam says.
  final double recentMinutes;
  String ptHold = '';

  /// v4.5.1: the filters of the settings hide it, it is only here because a playlist names it.
  bool onlyPlaylist = false;

  /// v4.5.1: only known from an installed manifest or added by hand, not from the owned games (may be a tool).
  bool isExtra;
  String achHold = '';

  /// Waiting for a playtime place, or in one.
  bool get isOpen => state == GameRunState.running || (state == GameRunState.queued && ptHold.isEmpty);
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
    if (achTotal < 0) return '${tr('Offen')} (?)';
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
    this.playtestOf = 0,
    this.live = false,
    this.state = FreePkgState.waiting,
    this.detail = 'Bereit zum Hinzufügen',
  });

  final int appid;
  final int subid;
  final String name;
  int achievements;
  final bool isDemo;
  /// 'game' | 'demo' | 'dlc' | 'software' | 'soundtrack' | 'mod' | 'playtest' | 'unknown'
  final String itemType;
  final bool hasTradingCards;
  /// v3.9.4: the playtest of this base game (then [appid] and [subid] are 0).
  final int playtestOf;
  /// v4.2.7: found in Steam's list of changes (free_live.dart), not by the Store search.
  final bool live;
  FreePkgState state;
  String detail;

  bool get isPlaytest => playtestOf > 0;

  /// The app whose rating, tags, languages, wishlist … count (a playtest: its base game).
  int get filterAppid => appid > 0 ? appid : playtestOf;

  /// Key in claimed_free.json (same as the Python app).
  String get key => appid > 0 ? 'app:$appid' : (isPlaytest ? 'pt:$playtestOf' : 'sub:$subid');

  String get normalizedType {
    if (isPlaytest) return 'playtest';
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
      'https://cdn.cloudflare.steamstatic.com/steam/apps/$filterAppid/header.jpg';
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

