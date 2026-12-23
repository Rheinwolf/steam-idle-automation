/// v3.4.8: how the Settings page spreads its cards over 1, 2 or 3 columns.
///
/// Card numbers follow the one-column order of the page:
/// 0 phone remote, 1 themes, 2 caches, 3 Steam account, 4 library,
/// 5 playtime/achievements, 6 Free Packages, 7 debug log, 8 stats & achievement editor (v3.8.0),
/// 9 idle schedules (v3.8.1), 10 playing on another device (v3.9.5),
/// 11 unlock pace (v3.9.7), 12 AI assistants (v3.9.9), 13 Steam accounts (v4.0.2),
/// 14 Steam events (v4.0.5), 15 quickest 100 % and chart (v4.0.8), 16 shared places (v4.0.9),
/// 17 Steam family (v4.1.2), 18 folders (v4.2.6),
/// 19 push messages to the phone (v4.3.1), 20 tripwire (v4.3.7),
/// 21 rank hunter (v4.3.8), 22 good-morning report (v4.3.9), 23 stop everything (v4.4.0),
/// 24 Steam sign-in with the phone (v4.4.6), 25 phone remote on the road (v4.5.9).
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
