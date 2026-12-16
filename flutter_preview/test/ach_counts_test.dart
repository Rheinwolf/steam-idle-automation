import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/steam_library.dart';

void main() {
  test('parseTopAchievements reads unlocked/total like the Python app', () {
    final m = SteamLibraryService.parseTopAchievements({
      'response': {
        'games': [
          {'appid': 10, 'total_achievements': 5, 'achievements': [{}, {}]},
          {'appid': 20, 'total_achievements': 0},
          {'appid': 'x'},
        ]
      }
    });
    expect(m, {10: (2, 5), 20: (0, 0)});
  });

  test('batches of 100, keeps a failed batch unknown, fills absent games with 0', () async {
    final cfg = const AppConfig(apiKey: '0123456789ABCDEF0123456789ABCDEF', steamId: '76561198000000000');
    final ids = List.generate(250, (i) => i + 1);
    final calls = <int>[];
    var failOnce = true;
    final got = <int, (int, int)>{};
    await SteamLibraryService.fetchAchievementProgress(
      cfg: cfg,
      appIds: ids,
      retryBase: Duration.zero,
      fetch: (uri) async {
        final batch = uri.queryParameters.entries
            .where((e) => e.key.startsWith('appids'))
            .map((e) => int.parse(e.value))
            .toList();
        calls.add(batch.length);
        if (batch.contains(101) && failOnce) {
          failOnce = false;
          return null; // the whole batch failed (e.g. after all retries)
        }
        return '{"response":{"games":[{"appid":${batch.first},"total_achievements":3,"achievements":[{}]}]}}';
      },
      onBatch: got.addAll,
    );
    expect(calls, containsAll([100, 50]));
    expect(got[1], (1, 3));
    expect(got[2], (0, 0));
    expect(got.containsKey(150), isFalse); // failed batch stays unknown
    expect(got[201], (1, 3));
  });
}
