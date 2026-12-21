// Savegame tab (v3.9.0), mirror of src/steam_idle/save_browser.py.
//
// Every game of the library next to the saves found on this PC (Steam Cloud
// folders + Ludusavi places) and the backups in the backup folder, joined by
// AppID, filtered by a search text and "show", sorted by "sort".

import 'savegames.dart';

const List<String> kSaveTabShows = ['all', 'with', 'without'];
const List<String> kSaveTabSorts = ['name', 'modified', 'size', 'appid'];
const List<String> kSaveTabDoubles = ['edit', 'places', 'folder', 'backup'];

const Map<String, dynamic> kSaveTabDefaults = {
  'savetab_show': 'all',
  'savetab_autoscan': true,
  'savetab_extra': true,
  'savetab_backups': true,
  'savetab_sort': 'name',
  'savetab_double': 'edit',
};

class SaveTabRow {
  SaveTabRow(this.appid, this.name, this.save, {this.inLibrary = true, this.backups = 0, this.lastBackup = 0});
  final int appid;
  final String name;
  final SaveSet? save;
  final bool inLibrary;
  final int backups;
  final double lastBackup;

  bool get hasSave => save != null;
  int get files => save?.files ?? 0;
  int get size => save?.size ?? 0;
  double get modified => save?.modified ?? 0;
  String get source => save?.source ?? '';
}

class SaveTabOptions {
  SaveTabOptions({
    this.show = 'all',
    this.autoscan = true,
    this.extra = true,
    this.backups = true,
    this.sort = 'name',
    this.doubleClick = 'edit',
  });

  String show;
  bool autoscan;
  bool extra;
  bool backups;
  String sort;
  String doubleClick;

  static String _pick(Object? v, List<String> allowed, String def) => allowed.contains('$v') ? '$v' : def;

  factory SaveTabOptions.fromConfig(Map<String, dynamic> m) => SaveTabOptions(
        show: _pick(m['savetab_show'], kSaveTabShows, 'all'),
        autoscan: m['savetab_autoscan'] != false,
        extra: m['savetab_extra'] != false,
        backups: m['savetab_backups'] != false,
        sort: _pick(m['savetab_sort'], kSaveTabSorts, 'name'),
        doubleClick: _pick(m['savetab_double'], kSaveTabDoubles, 'edit'),
      );

  Map<String, dynamic> toConfig() => {
        'savetab_show': show,
        'savetab_autoscan': autoscan,
        'savetab_extra': extra,
        'savetab_backups': backups,
        'savetab_sort': sort,
        'savetab_double': doubleClick,
      };
}

class SaveBrowser {
  /// Search: every word must appear in the name or the AppID (case ignored).
  static bool matches(SaveTabRow r, String query) {
    final words = query.trim().toLowerCase().split(RegExp(r'\s+')).where((w) => w.isNotEmpty);
    final hay = '${r.name.toLowerCase()} ${r.appid}';
    return words.every(hay.contains);
  }

  /// [games]: (appid, name) of the library; [names] resolves names of games not in it.
  static List<SaveTabRow> buildRows(
    Iterable<(int, String)> games,
    Iterable<SaveSet> saves, {
    Iterable<SaveBackup> backups = const [],
    String query = '',
    String show = 'all',
    bool extra = true,
    String sort = 'name',
    String Function(int appid)? names,
  }) {
    final best = <int, SaveSet>{};
    for (final s in saves) {
      if (s.appid <= 0) continue;
      final cur = best[s.appid];
      if (cur == null || s.files > cur.files) best[s.appid] = s;
    }
    final counts = <int, int>{};
    final last = <int, double>{};
    for (final b in backups) {
      counts[b.appid] = (counts[b.appid] ?? 0) + 1;
      if (b.created > (last[b.appid] ?? 0)) last[b.appid] = b.created;
    }
    final rows = <SaveTabRow>[];
    final seen = <int>{};
    for (final (appid, name) in games) {
      if (appid <= 0 || !seen.add(appid)) continue;
      rows.add(SaveTabRow(appid, name.isEmpty ? 'App $appid' : name, best[appid],
          backups: counts[appid] ?? 0, lastBackup: last[appid] ?? 0));
    }
    if (extra) {
      for (final MapEntry(key: appid, value: s) in best.entries) {
        if (!seen.add(appid)) continue;
        final name = s.name.isNotEmpty ? s.name : (names?.call(appid) ?? 'App $appid');
        rows.add(SaveTabRow(appid, name, s, inLibrary: false, backups: counts[appid] ?? 0, lastBackup: last[appid] ?? 0));
      }
    }
    var out = switch (show) {
      'with' => rows.where((r) => r.hasSave),
      'without' => rows.where((r) => !r.hasSave),
      _ => rows,
    }
        .where((r) => matches(r, query))
        .toList();
    int byName(SaveTabRow a, SaveTabRow b) {
      final c = a.name.toLowerCase().compareTo(b.name.toLowerCase());
      return c != 0 ? c : a.appid.compareTo(b.appid);
    }

    switch (sort) {
      case 'modified':
        out.sort((a, b) => b.modified != a.modified ? b.modified.compareTo(a.modified) : byName(a, b));
      case 'size':
        out.sort((a, b) => b.size != a.size ? b.size.compareTo(a.size) : byName(a, b));
      case 'appid':
        out.sort((a, b) => a.appid.compareTo(b.appid));
      default:
        out.sort(byName);
    }
    return out;
  }

  /// (games shown, games with saves, total save size in bytes)
  static (int, int, int) summary(List<SaveTabRow> rows) {
    final withSave = rows.where((r) => r.hasSave).toList();
    return (rows.length, withSave.length, withSave.fold(0, (a, r) => a + r.size));
  }
}
