/// Settings of the phone app itself (v3.6.5), kept next to the PCs in the phone's safe.
///
/// [start]: which screen the app opens with –
/// `auto` (default: the PC directly when only one PC is shown, else the overview),
/// `overview` (always the list of PCs), `last` (the PC used last) or the id of one PC.
/// [overview] (v4.6.7): off = no list of PCs and no arrow to it, the app always shows a PC ([start], else the last one).
/// [road] (v4.5.9): how the PCs are reached – `auto`, `home` (only directly) or `only` (only through the mailbox).
/// [hidden]: PCs left out of the overview (still paired, still notifying).
class AppPrefs {
  const AppPrefs({this.start = 'auto', this.hidden = const {}, this.lastOpen = '', this.road = 'auto', this.overview = true});

  final String start;
  final Set<String> hidden;
  final String lastOpen;
  final String road;
  final bool overview;

  AppPrefs copyWith({String? start, Set<String>? hidden, String? lastOpen, String? road, bool? overview}) => AppPrefs(
      start: start ?? this.start, hidden: hidden ?? this.hidden, lastOpen: lastOpen ?? this.lastOpen,
      road: road ?? this.road, overview: overview ?? this.overview);

  Map<String, dynamic> toJson() => {'start': start, 'overview': overview, 'hidden': (hidden.toList()..sort()), 'lastOpen': lastOpen, 'road': road};

  factory AppPrefs.fromJson(Map<String, dynamic> j) => AppPrefs(
        start: j['start'] is String && (j['start'] as String).isNotEmpty ? j['start'] as String : 'auto',
        hidden: j['hidden'] is List ? (j['hidden'] as List).map((e) => '$e').toSet() : const {},
        lastOpen: j['lastOpen'] is String ? j['lastOpen'] as String : '',
        road: const {'home', 'only'}.contains(j['road']) ? j['road'] as String : 'auto',
        overview: j['overview'] != false,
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
