import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/card_farming.dart';
import 'package:steam_idle_preview/core/play_detect.dart';

const _vdf = '''"Registry"
{
	"HKCU"
	{
		"Software"
		{
			"Valve"
			{
				"Steam"
				{
					"apps"
					{
						"440"
						{
							"Running"		"1"
						}
						"570"
						{
							"Running"		"0"
						}
					}
				}
			}
		}
	}
}
''';

const _reg = '''
HKEY_CURRENT_USER\\Software\\Valve\\Steam\\Apps\\440
    Running    REG_DWORD    0x1

HKEY_CURRENT_USER\\Software\\Valve\\Steam\\Apps\\570
    Running    REG_DWORD    0x0

End of search: 2 match(es) found.
''';

void main() {
  test('reads Running flags from registry.vdf and reg query', () {
    expect(PlayDetect.parseRegistryVdf(_vdf), {440});
    expect(PlayDetect.parseRegQuery(_reg), {440});
    expect(PlayDetect.parseIgnoreList('12, x 440;12'), {12, 440});
  });

  test('detector pauses for a foreign game and resumes after quiet checks', () async {
    final running = <int>{431960};
    var now = DateTime(2026);
    final det = PlayDetector(reader: () async => {...running}, clock: () => now);
    expect((await det.check({10})).$1, PlayAction.none);
    running.add(10);
    expect((await det.check({10})).$1, PlayAction.none);
    running.add(500);
    final (a, games) = await det.check({10});
    expect(a, PlayAction.pause);
    expect(games, {500});
    running.remove(500);
    expect((await det.check(<int>{})).$1, PlayAction.none);
    expect((await det.check(<int>{})).$1, PlayAction.resume);
    // our own game stays "ours" for the grace time after it stopped
    now = now.add(const Duration(seconds: 30));
    expect((await det.check(<int>{})).$1, PlayAction.none);
    now = now.add(PlayDetect.ownGrace);
    expect((await det.check(<int>{})).$1, PlayAction.pause);
  });

  test('paused card farmer stops its games and waits', () async {
    final live = <int>{};
    var waits = 0;
    late CardFarmer farmer;
    farmer = CardFarmer(
      fetch: () async => [const CardGame(appid: 1, name: 'A', drops: 2)],
      startGame: (g) async => live.add(g.appid),
      stopGame: (id) async => live.remove(id),
      isRunning: live.contains,
      onEvent: (e, [d]) {},
      wait: (_) async {
        waits++;
        if (waits == 1) farmer.setPaused(true);
        if (waits == 4) farmer.stop();
      },
    );
    await farmer.run();
    expect(live, isEmpty);
    expect(waits, greaterThanOrEqualTo(4));
  });
}
