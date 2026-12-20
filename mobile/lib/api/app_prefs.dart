/// Settings of the phone app itself (v3.6.5), kept next to the PCs in the phone's safe.
///
/// [start]: which screen the app opens with –
/// `auto` (default: the PC directly when only one PC is shown, else the overview),
/// `overview` (always the list of PCs), `last` (the PC used last) or the id of one PC.
/// [hidden]: PCs left out of the overview (still paired, still notifying).
class AppPrefs {
  const AppPrefs({this.start = 'auto', this.hidden = const {}, this.lastOpen = ''});

  final String start;
  final Set<String> hidden;
  final String lastOpen;

  AppPrefs copyWith({String? start, Set<String>? hidden, String? lastOpen}) =>
      AppPrefs(start: start ?? this.start, hidden: hidden ?? this.hidden, lastOpen: lastOpen ?? this.lastOpen);

  Map<String, dynamic> toJson() => {'start': start, 'hidden': (hidden.toList()..sort()), 'lastOpen': lastOpen};

  factory AppPrefs.fromJson(Map<String, dynamic> j) => AppPrefs(
        start: j['start'] is String && (j['start'] as String).isNotEmpty ? j['start'] as String : 'auto',
        hidden: j['hidden'] is List ? (j['hidden'] as List).map((e) => '$e').toSet() : const {},
        lastOpen: j['lastOpen'] is String ? j['lastOpen'] as String : '',
      );

  /// The PC to open when the app starts, `null` = the overview.
  /// [ids] are all paired PCs in their order.
  String? startPc(List<String> ids) {
    final shown = ids.where((id) => !hidden.contains(id)).toList();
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
