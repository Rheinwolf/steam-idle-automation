/// v4.6.4: how many achievements are possible: library, plus every free package, on all of Steam. The twin of
/// `src/steam_idle/ach_reach.py`; both are checked with `tests/fixtures/shared/ach_reach.json`.
///
/// Three rows, each one contains the row above it, and next to each number what the Steam profile counts of it.
library;

import 'ach_reach_texts.dart';
import 'catalog.dart';
import 'l10n.dart';
import 'profile_features.dart';

const Map<String, Object> kReachDefaults = {
  'ach_table_on': true,
  'ach_table_games': true,
  'ach_table_have': true,
  'ach_table_gone': false,
  'ach_table_only_games': false,
};

Map<String, Object> normalizeReach(Map<String, dynamic> raw) =>
    {for (final e in kReachDefaults.entries) e.key: raw[e.key] is bool ? raw[e.key] as bool : e.value};

String reachT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kReachDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

class ReachSum {
  ReachSum([this.games = 0, this.total = 0, this.counted = 0, this.open = 0, this.unlocked = 0, this.unlockedCounted = 0]);
  int games; // with achievements
  int total; // their achievements
  int counted; // … of these on the Steam profile, as far as known
  int open; // games whose answer is missing: "counted" is then a lower limit
  int unlocked;
  int unlockedCounted;

  ReachSum operator +(ReachSum o) => ReachSum(games + o.games, total + o.total, counted + o.counted, open + o.open,
      unlocked + o.unlocked, unlockedCounted + o.unlockedCounted);
}

/// What is not in the library.
class Beyond {
  final free = ReachSum();
  final steam = ReachSum(); // without the free ones
  int goneGames = 0; // no longer in the store and not in the library
  int goneTotal = 0;
  bool partial = false; // the catalog is still being filled
}

/// [rows]: (appid, unlocked, total) of the account, nothing borrowed.
ReachSum reachOwn(Iterable<(int, int, int)> rows, Map<int, String> statuses) {
  final out = ReachSum();
  for (final (appid, unlocked, total) in rows) {
    if (total <= 0) continue;
    final got = unlocked.clamp(0, total);
    out
      ..games += 1
      ..total += total
      ..unlocked += got;
    final status = statuses[appid];
    if (status == null) {
      out.open++;
    } else if (status != kPfLimited) {
      out
        ..counted += total
        ..unlockedCounted += got;
    }
  }
  return out;
}

/// [free]: (appid, achievements), below 0 = not known. Every app counts once.
Beyond reachBeyond(Set<int> owned, Iterable<(int, int)> free, Map<int, CatalogApp> apps, Map<int, String> statuses,
    {bool gone = false, bool onlyGames = false, bool complete = true}) {
  final out = Beyond();
  void add(ReachSum to, int appid, int count) {
    to
      ..games += 1
      ..total += count;
    final status = statuses[appid];
    if (status == kPfFull) {
      to.counted += count;
    } else if (status != kPfLimited) {
      to.open++;
    }
  }

  final seen = <int, int>{};
  for (final (appid, count) in free) {
    if (appid > 0 && !owned.contains(appid) && count > (seen[appid] ?? 0)) seen[appid] = count;
  }
  seen.forEach((appid, count) => add(out.free, appid, count));
  var missing = 0;
  apps.forEach((appid, e) {
    if (owned.contains(appid)) return;
    final kind = e.kind, count = e.achievements;
    if (kind == null || (count == null && e.storeAch != false)) {
      missing++;
      return;
    }
    if (count == null || count <= 0 || seen.containsKey(appid) || e.comingSoon == true || (onlyGames && kind != 0)) return;
    if (e.freeNow || (kind >= 0 && e.price >= 0)) return add(out.steam, appid, count);
    out
      ..goneGames += 1
      ..goneTotal += count;
    if (gone) add(out.steam, appid, count);
  });
  out.partial = !complete || missing * 200 > apps.length; // a handful of new apps is missing every day
  return out;
}

class ReachTable {
  const ReachTable(this.head, this.rows, this.notes);
  final List<String> head;
  final List<List<String>> rows;
  final List<String> notes;
}

/// [catalog]: 'off', 'wait' or 'ready'.
ReachTable reachTable(Map<String, Object> options, ReachSum mine, Beyond rest, String catalog, String Function(int) num,
    {bool steam = true, bool wholeSteamChecked = true}) {
  final games = options['ach_table_games'] == true, have = options['ach_table_have'] == true;
  final ready = catalog == 'ready';
  String share(int got, int of, bool least) => of == 0 || least // a share of a lower limit would be too high
      ? num(got)
      : '${num(got)} (${(got * 100 / of).toStringAsFixed(1).replaceAll('.', L10n.decimalSeparator)} %)';

  final head = [
    '',
    if (games) reachT('ar_col_games'),
    reachT('ar_col_all'),
    if (have) reachT('ar_col_have'),
    if (steam) reachT('ar_col_counts'),
    if (steam && have) reachT('ar_col_have'),
  ];
  final whole = mine + rest.free + rest.steam;
  final rows = <List<String>>[];
  for (final (name, s) in [('library', mine), ('free', mine + rest.free), ('steam', whole)]) {
    if (name == 'steam' && !ready) {
      rows.add([reachT('ar_row_steam'), reachT('ar_$catalog'), ...List.filled(head.length - 2, '')]);
      continue;
    }
    final unfinished = name == 'steam' && rest.partial, least = unfinished || s.open > 0;
    rows.add([
      reachT('ar_row_$name'),
      if (games) num(s.games),
      '${unfinished ? '≥ ' : ''}${num(s.total)}',
      if (have) share(s.unlocked, s.total, unfinished),
      if (steam) '${least ? '≥ ' : ''}${num(s.counted)}',
      if (steam && have) share(s.unlockedCounted, s.counted, least),
    ]);
  }
  return ReachTable(head, rows, [
    if (ready && steam && whole.open > 0) ...[
      reachT('ar_note_open', {'open': num(whole.open), 'percent': (100 - whole.open * 100 / whole.games).toInt()}),
      if (!wholeSteamChecked) reachT('profile_catalog_off_scope'),
    ],
    if (ready && rest.partial) reachT('ar_note_missing'),
    if (ready && rest.goneGames > 0)
      reachT(options['ach_table_gone'] == true ? 'ar_note_gone_in' : 'ar_note_gone',
          {'ach': num(rest.goneTotal), 'games': num(rest.goneGames)}),
  ]);
}
