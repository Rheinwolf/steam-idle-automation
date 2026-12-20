import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/live_target.dart';

void main() {
  test('a save changes the target only when a target setting differs', () {
    const cfg = AppConfig(skipAboveHours: 2, hoursPerGame: 0);
    final before = LiveTarget.ofConfig(cfg);
    expect(LiveTarget.same(before, LiveTarget.ofPatch({'api_key': 'x', 'skip_above_hours': 2.0}, cfg)), isTrue);
    expect(LiveTarget.same(before, LiveTarget.ofPatch({'target_mode': 'combo'}, cfg)), isFalse);
    expect(LiveTarget.same(before, LiveTarget.ofPatch({'skip_above_hours': 0}, cfg)), isFalse);
  });

  test('restart only when the run time really changes', () {
    expect(LiveTarget.needsRestart(oldSeconds: 3600, newSeconds: 3630, noTarget: false), isFalse);
    expect(LiveTarget.needsRestart(oldSeconds: 3600, newSeconds: 7200, noTarget: false), isTrue);
    expect(LiveTarget.needsRestart(oldSeconds: 3600, newSeconds: 0, noTarget: false), isTrue); // -> endless
    expect(LiveTarget.needsRestart(oldSeconds: 3600, newSeconds: 3600, noTarget: true), isTrue);
  });

  test('summaries name every mode', () {
    const hours = AppConfig(skipAboveHours: 2, hoursPerGame: 0);
    final endless = LiveTarget.ofConfig(const AppConfig(skipAboveHours: 0, hoursPerGame: 0));
    expect(LiveTarget.summary(endless), contains('endlos'));
    expect(LiveTarget.summary(LiveTarget.ofConfig(hours)), contains('2 h'));
    expect(LiveTarget.summary(LiveTarget.ofPatch({'target_mode': 'combo', 'price_goal': 0.0}, hours)),
        contains('0.00'));
  });
}
