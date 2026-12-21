import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/free_packages.dart';

void main() {
  test('v3.7.7: every kind is scanned, the shown ones first, one kind per scan', () {
    const opts = FreeScanOptions(includeGames: true, includeDlc: true, includeDemos: false,
        includeSoftware: false, includeSoundtracks: false, includeMods: false, onlyAchievements: false);
    final order = opts.kindScanOrder();
    expect(order.take(2), ['games', 'dlc']);
    expect(order.toSet(), FreeScanOptions.kinds.toSet());
    final demos = opts.onlyKind('demos');
    expect(demos.selectedCategory1(), [10]);
    expect(demos.inferredScanItemType('Some Game'), 'demo');
    expect(opts.onlyKind('dlc').toStoreQueryParams()['category1'], '21');
    expect(opts.onlyKind('dlc').onlyAchievements, isFalse);
  });
}
