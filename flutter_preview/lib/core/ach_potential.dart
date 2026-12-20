/// v3.6.3: achievement potential – what the library would hold with every free package
/// redeemed and every achievement in it unlocked (port of `freepackages.achievement_potential`).
library;

class AchievementPotential {
  int ownedGames = 0; // library games with achievements
  int ownedUnlocked = 0;
  int ownedTotal = 0;
  int freeApps = 0; // free packages not in the library yet (one per app)
  int freeWithAch = 0;
  int freeAchievements = 0;
  int freeUnknown = 0; // … whose count is not known yet
  final List<(int, int, String)> top = []; // (achievements, appid, name), most first

  int get total => ownedTotal + freeAchievements;
  int get open => total - ownedUnlocked < 0 ? 0 : total - ownedUnlocked;
  double get fraction => total == 0 ? 0.0 : ownedUnlocked / total;
}

/// [owned]: `{appid: (unlocked, total)}` of the library (total < 0 = not known).
/// [free]: `(appid, name, achievements)` from Free Packages and the catalog (achievements < 0 =
/// not known). Apps already in the library and repeats are left out.
AchievementPotential achievementPotential(
  Map<int, (int, int)> owned,
  Iterable<(int, String, int)> free, {
  int topN = 25,
}) {
  final pot = AchievementPotential();
  for (final (unlocked, total) in owned.values) {
    if (total > 0) {
      pot.ownedGames++;
      pot.ownedTotal += total;
      pot.ownedUnlocked += unlocked.clamp(0, total);
    }
  }
  final seen = <int, (String, int)>{};
  for (final (appid, name, ach) in free) {
    if (appid <= 0 || owned.containsKey(appid)) continue;
    final prev = seen[appid];
    if (prev != null && (prev.$2 >= 0 || ach < 0)) continue;
    seen[appid] = (name.isNotEmpty ? name : (prev?.$1 ?? ''), ach);
  }
  for (final e in seen.entries) {
    final (name, ach) = e.value;
    pot.freeApps++;
    if (ach < 0) {
      pot.freeUnknown++;
    } else if (ach > 0) {
      pot.freeWithAch++;
      pot.freeAchievements += ach;
      pot.top.add((ach, e.key, name.isNotEmpty ? name : 'App ${e.key}'));
    }
  }
  pot.top.sort((a, b) => a.$1 != b.$1 ? b.$1.compareTo(a.$1) : a.$2.compareTo(b.$2));
  if (pot.top.length > topN) pot.top.removeRange(topN, pot.top.length);
  return pot;
}
