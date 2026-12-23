import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/settings_layout.dart';

void main() {
  test('column count follows the page width', () {
    expect(settingsColumnsFor(900), 1);
    expect(settingsColumnsFor(1149), 1);
    expect(settingsColumnsFor(1150), 2);
    expect(settingsColumnsFor(1899), 2);
    expect(settingsColumnsFor(1900), 3);
    expect(settingsColumnsFor(2380), 3); // 32" at 2560x1440 minus the sidebar
  });

  test('every card appears exactly once in every layout', () {
    for (final entry in kSettingsColumns.entries) {
      expect(entry.value.length, entry.key);
      final all = [for (final col in entry.value) ...col];
      expect(all.toSet().length, all.length, reason: 'duplicate card in ${entry.key} columns');
      expect(all.toSet(), {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25}, reason: '${entry.key} columns');
    }
  });
}
