import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/ach_potential.dart';

void main() {
  test('v3.6.3: library plus every free package, nothing counted twice', () {
    final pot = achievementPotential(
      {10: (5, 20), 11: (0, -1), 12: (30, 30)},
      [
        (11, 'Owned already', 40),
        (20, 'Free A', 12),
        (20, 'Free A', 12),
        (21, '', -1),
        (21, 'Free B', 8),
        (22, 'No ach', 0),
        (0, 'sub only', 5),
        (23, 'Unknown', -1),
      ],
    );
    expect((pot.ownedGames, pot.ownedUnlocked, pot.ownedTotal), (2, 35, 50));
    expect((pot.freeApps, pot.freeWithAch, pot.freeAchievements, pot.freeUnknown), (4, 2, 20, 1));
    expect(pot.total, 70);
    expect(pot.open, 35);
    expect(pot.fraction, closeTo(0.5, 1e-9));
    expect(pot.top, [(12, 20, 'Free A'), (8, 21, 'Free B')]);
    final empty = achievementPotential({}, []);
    expect((empty.total, empty.open, empty.fraction), (0, 0, 0.0));
  });
}
