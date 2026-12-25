/// Settings of the phone app itself (v3.6.5), kept next to the PCs in the phone's safe.
///
/// [start]: which screen the app opens with –
/// `auto` (default: the PC directly when only one PC is shown, else the overview),
/// `overview` (always the list of PCs), `last` (the PC used last) or the id of one PC.
/// [overview] (v4.6.7): off = no list of PCs and no arrow to it, the app always shows a PC ([start], else the last one).
/// [road] (v4.5.9): how the PCs are reached – `auto`, `home` (only directly) or `only` (only through the mailbox).
/// [pingCount], [pingJokes], [logOthers], [logTests] (v4.6.8): measurements per press (1, 3, 5 or 10), funny remarks,
/// and whether the change log also shows the PC programs and the lines about tests.
/// [live] … [notifyStarted] (v4.7.5): notifications of this app. [live]: Android keeps a line open and hears news at
/// once, [liveRoad]: through the mailbox too, [roadMinutes]: how often to look there while no line is possible,
/// [liveAwake]: hold the processor awake. The rest: which news are worth a notification (same as on the iPhone).
/// [pingBoth], [pingDir], [pingPeriod] (v4.7.2): also let the PC measure, and what the history shows (`both`, `up`, `down`;
/// `day`, `week`, `all`). [pingId] is a random name of this phone in the PC's history, '' until the first ping.
/// [logLines], [logFontSize], [termReplay] … [termWrap] (v4.8.6): the log as a terminal. It runs through `once` per visit
/// to the PC or `always` when it opens, [termSpeed] lines per second (60, 150, 400, 0 = at once), in `green`, `amber`,
/// `white` or `app`; [termWrap] breaks long lines.
/// [hidden]: PCs left out of the overview (still paired, still notifying).
class AppPrefs {
  const AppPrefs({this.start = 'auto', this.hidden = const {}, this.lastOpen = '', this.road = 'auto', this.overview = true,
      this.pingCount = 1, this.pingJokes = true, this.logOthers = false, this.logTests = false,
      this.live = true, this.liveRoad = true, this.roadMinutes = 15, this.liveAwake = false,
      this.notifyGameFinished = true, this.notifyModuleFinished = true, this.notifyStopped = true,
      this.notifyStandby = true, this.notifyFreeClaimed = true, this.notifyStarted = false,
      this.pingBoth = true, this.pingDir = 'both', this.pingPeriod = 'week', this.pingId = '',
      this.logLines = 200, this.logFontSize = 11.5, this.termReplay = 'once', this.termSpeed = 150, this.termColor = 'green',
      this.termWrap = true});

  final String start;
  final Set<String> hidden;
  final String lastOpen;
  final String road;
  final bool overview;
  final int pingCount;
  final bool pingJokes, logOthers, logTests, pingBoth;
  final String pingDir, pingPeriod, pingId;
  final bool live, liveRoad, liveAwake;
  final int roadMinutes;
  final bool notifyGameFinished, notifyModuleFinished, notifyStopped, notifyStandby, notifyFreeClaimed, notifyStarted;
  final int logLines, termSpeed;
  final double logFontSize;
  final String termReplay, termColor;
  final bool termWrap;
  static const roadChoices = [5, 15, 30, 60];

  AppPrefs copyWith({String? start, Set<String>? hidden, String? lastOpen, String? road, bool? overview,
          int? pingCount, bool? pingJokes, bool? logOthers, bool? logTests,
          bool? pingBoth, String? pingDir, String? pingPeriod, String? pingId,
          int? roadMinutes, bool? live, bool? liveRoad, bool? liveAwake, bool? notifyGameFinished, bool? notifyModuleFinished,
          bool? notifyStopped, bool? notifyStandby, bool? notifyFreeClaimed, bool? notifyStarted,
          int? logLines, double? logFontSize, String? termReplay, int? termSpeed, String? termColor, bool? termWrap}) => AppPrefs(
      start: start ?? this.start, hidden: hidden ?? this.hidden, lastOpen: lastOpen ?? this.lastOpen,
      road: road ?? this.road, overview: overview ?? this.overview,
      pingCount: pingCount ?? this.pingCount, pingJokes: pingJokes ?? this.pingJokes,
      logOthers: logOthers ?? this.logOthers, logTests: logTests ?? this.logTests,
      roadMinutes: roadMinutes ?? this.roadMinutes,
      live: live ?? this.live,
      liveRoad: liveRoad ?? this.liveRoad,
      liveAwake: liveAwake ?? this.liveAwake,
      notifyGameFinished: notifyGameFinished ?? this.notifyGameFinished,
      notifyModuleFinished: notifyModuleFinished ?? this.notifyModuleFinished,
      notifyStopped: notifyStopped ?? this.notifyStopped,
      notifyStandby: notifyStandby ?? this.notifyStandby,
      notifyFreeClaimed: notifyFreeClaimed ?? this.notifyFreeClaimed,
      notifyStarted: notifyStarted ?? this.notifyStarted,
      pingBoth: pingBoth ?? this.pingBoth, pingDir: pingDir ?? this.pingDir, pingPeriod: pingPeriod ?? this.pingPeriod, pingId: pingId ?? this.pingId,
      logLines: logLines ?? this.logLines, logFontSize: logFontSize ?? this.logFontSize, termReplay: termReplay ?? this.termReplay,
      termSpeed: termSpeed ?? this.termSpeed, termColor: termColor ?? this.termColor, termWrap: termWrap ?? this.termWrap);

  Map<String, dynamic> toJson() => {'start': start, 'overview': overview, 'hidden': (hidden.toList()..sort()), 'lastOpen': lastOpen, 'road': road,
        'pingCount': pingCount, 'pingJokes': pingJokes, 'logOthers': logOthers, 'logTests': logTests,
        'pingBoth': pingBoth, 'pingDir': pingDir, 'pingPeriod': pingPeriod, 'pingId': pingId,
        'logLines': logLines, 'logFontSize': logFontSize, 'termReplay': termReplay, 'termSpeed': termSpeed, 'termColor': termColor, 'termWrap': termWrap,
        'roadMinutes': roadMinutes, 'live': live, 'liveRoad': liveRoad, 'liveAwake': liveAwake, 'notifyGameFinished': notifyGameFinished, 'notifyModuleFinished': notifyModuleFinished, 'notifyStopped': notifyStopped, 'notifyStandby': notifyStandby, 'notifyFreeClaimed': notifyFreeClaimed, 'notifyStarted': notifyStarted};

  factory AppPrefs.fromJson(Map<String, dynamic> j) => AppPrefs(
        start: j['start'] is String && (j['start'] as String).isNotEmpty ? j['start'] as String : 'auto',
        hidden: j['hidden'] is List ? (j['hidden'] as List).map((e) => '$e').toSet() : const {},
        lastOpen: j['lastOpen'] is String ? j['lastOpen'] as String : '',
        road: const {'home', 'only'}.contains(j['road']) ? j['road'] as String : 'auto',
        overview: j['overview'] != false,
        pingCount: const {3, 5, 10}.contains(j['pingCount']) ? j['pingCount'] as int : 1,
        pingJokes: j['pingJokes'] != false,
        logOthers: j['logOthers'] == true,
        logTests: j['logTests'] == true,
        roadMinutes: roadChoices.contains(j['roadMinutes']) ? j['roadMinutes'] as int : 15,
        live: j['live'] != false,
        liveRoad: j['liveRoad'] != false,
        liveAwake: j['liveAwake'] == true,
        notifyGameFinished: j['notifyGameFinished'] != false,
        notifyModuleFinished: j['notifyModuleFinished'] != false,
        notifyStopped: j['notifyStopped'] != false,
        notifyStandby: j['notifyStandby'] != false,
        notifyFreeClaimed: j['notifyFreeClaimed'] != false,
        notifyStarted: j['notifyStarted'] == true,
        pingBoth: j['pingBoth'] != false,
        pingDir: const {'up', 'down'}.contains(j['pingDir']) ? j['pingDir'] as String : 'both',
        pingPeriod: const {'day', 'all'}.contains(j['pingPeriod']) ? j['pingPeriod'] as String : 'week',
        pingId: j['pingId'] is String && RegExp(r'^[a-z0-9]{4,16}$').hasMatch(j['pingId'] as String) ? j['pingId'] as String : '',
        logLines: j['logLines'] is num ? (j['logLines'] as num).toInt().clamp(20, 1000) : 200,
        logFontSize: j['logFontSize'] is num ? (j['logFontSize'] as num).toDouble().clamp(8, 18) : 11.5,
        termReplay: j['termReplay'] == 'always' ? 'always' : 'once',
        termSpeed: const {0, 60, 400}.contains(j['termSpeed']) ? j['termSpeed'] as int : 150,
        termColor: const {'amber', 'white', 'app'}.contains(j['termColor']) ? j['termColor'] as String : 'green',
        termWrap: j['termWrap'] != false,
      );

  /// Switches the overview. Without it there has to be a main PC: the one chosen before, else the [open] one.
  AppPrefs withOverview(bool on, List<String> ids, {String? open}) {
    final p = copyWith(overview: on);
    return on || start == 'last' || ids.contains(start) ? p : p.copyWith(start: open ?? p.startPc(ids) ?? 'last');
  }

  /// The PC to open when the app starts, `null` = the overview.
  /// [ids] are all paired PCs in their order.
  String? startPc(List<String> ids) {
    final shown = ids.where((id) => !hidden.contains(id)).toList();
    if (!overview) return ids.contains(start) ? start : (ids.contains(lastOpen) ? lastOpen : shown.firstOrNull ?? ids.firstOrNull);
    switch (start) {
      case 'overview':
        return null;
      case 'last':
        return ids.contains(lastOpen) ? lastOpen : (shown.length == 1 ? shown.first : null);
      case 'auto':
        return shown.length == 1 ? shown.first : (ids.length == 1 ? ids.first : null);
      default:
        return ids.contains(start) ? start : (shown.length == 1 ? shown.first : null);
    }
  }
}
