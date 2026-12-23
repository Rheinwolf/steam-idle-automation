/// v1.0.5: how the Settings page spreads its cards over 1, 2 or 3 columns.
///
/// Card numbers follow the one-column order of the page:
/// 0 phone remote, 1 themes, 2 caches, 3 Steam account, 4 library,
/// 5 playtime/achievements, 6 Free Packages, 7 debug log, 8 stats & achievement editor (v1.3.7),
/// 9 idle schedules (v1.3.8), 10 playing on another device (v1.5.2),
/// 11 unlock pace (v1.5.4), 12 AI assistants (v1.5.6), 13 Steam accounts (v1.5.9),
/// 14 Steam events (v1.6.2), 15 quickest 100 % and chart (v1.6.5), 16 shared places (v1.6.6),
/// 17 Steam family (v1.6.9), 18 folders (v1.8.3),
/// 19 push messages to the phone (v1.8.8), 20 tripwire (v1.9.4),
/// 21 rank hunter (v1.9.5), 22 good-morning report (v1.9.6), 23 stop everything (v1.9.7),
/// 24 Steam sign-in with the phone (v2.0.3), 25 phone remote on the road (v2.1.6).
library;

/// Columns for a Settings page that is [width] logical pixels wide.
int settingsColumnsFor(double width) {
  if (width >= 1900) return 3;
  if (width >= 1150) return 2;
  return 1;
}

/// Which cards go into which column. Fixed on purpose, so a card never jumps
/// to another column when something inside it opens or closes.
const Map<int, List<List<int>>> kSettingsColumns = {
  1: [
    [0, 25, 19, 24, 1, 18, 2, 3, 13, 4, 17, 5, 16, 11, 15, 21, 10, 9, 14, 20, 22, 23, 6, 7, 8, 12],
  ],
  2: [
    [3, 13, 4, 5, 16, 11, 10, 9, 14, 20, 22, 7, 23],
    [0, 25, 19, 24, 12, 6, 17, 8, 15, 21, 1, 18, 2],
  ],
  3: [
    [3, 13, 4, 17, 18, 2, 7],
    [5, 16, 11, 10, 9, 14, 20, 22, 8, 12],
    [0, 25, 19, 24, 6, 15, 21, 1, 23],
  ],
};
