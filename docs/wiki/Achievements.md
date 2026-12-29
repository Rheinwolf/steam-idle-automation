# Achievements 🏆

> Achievements are **off by default**. Unlocking them is your decision – many players consider it cheating in their own profile, and some games react to it.

## Modes

- **Achievements only:** the program goes through games with achievements and unlocks them, without idling playtime (5-second session per game).
- **Achievement view per game** (0.6.7): right-click a game › *Achievements …* shows every achievement with its unlock rate. Unlock or **lock again** single achievements.
- **Natural unlocking** (0.6.8): the most common achievements first (by worldwide unlock rate) with a random pause between them – looks like real play instead of 50 trophies in one second.

## Settings

| Setting | Meaning |
|---|---|
| Games at once (`achievements_max_parallel`) | separate from playtime, default 1 |
| Maximum per game (`achievements_max`) | `0` = all |
| Pause between (`achievements_delay_seconds`) | seconds between two achievements |
| Random up to (`achievements_delay_max_seconds`) | with natural unlocking: random pause between the two values |
| Natural order (`achievements_natural`) | common ones first |
| Order (`achievements_order`) | progress, most/fewest achievements, most open, name, random |

## Unlock pace like a playthrough (1.5.4)

For the Achievements mode: order and pauses follow a real playthrough instead of a fixed number of seconds. Each game stays open for its whole time and keeps its slot. Meant for single-player achievements on your own account; the exclusion list (multiplayer and anti-cheat games) still applies.

- **Order and pauses from the worldwide unlock rates:** common achievements first, and the rarer the next one is, the longer the pause. You set the hours per game or the average minutes per achievement.
- **Or like a friend's public profile:** the same order and pauses as in the friend's unlock times, faster if you like. Achievements the friend does not have and games the profile does not show follow the worldwide rates or stay locked – your choice.
- **Off by default, every value adjustable:** new settings group *Unlock pace (like a playthrough)* with random variation, shortest and longest pause and a live preview (`ach_pace_*` in `config.json`). The exclusion list still applies, a stopped run continues later, and Steam shows the real unlock date as always.

## Unlock pace after real profiles (2.5.4)

- **Several profiles:** Up to five public profiles can serve as template. The app takes the first one that fits or the one with the most achievements. It passes over profiles that are private, have too few unlock times or got most achievements in the same moment.
- **Fits your time:** Take order and pauses or only the order, and stretch or shrink the whole template to the hours you want. Achievements the profile lacks can go in between, where their worldwide rate fits. On request nothing is unlocked at night.
- **Preview per game:** “Pace template” in the achievements of a game shows order, pause and expected time before anything happens. Every game can have its own profile.
- **Little is kept:** Only the achievement names and the seconds between them, no name, no SteamID, no date. A paused game goes on with the same template, even offline (30 days, adjustable, deletable on the cache page).

## Lost 100 %: finished games that got new achievements (3.2.0)

A developer adds achievements to a game you finished long ago, and the game quietly drops below 100 %. The program remembers your perfect games, compares them with Steam and tells you when that happens. With a Web API key Steam itself is asked; without one only the files of the Steam client on this PC are read, so some changes show up late.

- **The program watches your perfect games:** when a developer adds achievements to a game you finished long ago, or resets some, the game quietly drops below 100 %. Now you get a message, and a list shows which game it was, when it happened and how many achievements are missing.
- **Back to 100 %:** you choose whether the Achievements mode takes such games at once, waits some days or leaves them to you. A button in the list hands over one game or all of them, after a question.
- **Fixed:** a game that was finished once was never looked at again by the Achievements mode, so later achievements stayed locked forever.
- **Everything adjustable:** how often it looks, what is reported and from how many new achievements on, Steam family games, messages on the PC and the phone.
- **Android and iPhone:** the same list with the same buttons, on the Achievements page and on the first page as soon as a game is open.

## Quickest 100 %, guide search and achievements over time (1.6.5)

- **Which game is nearly done?** *Quickest 100 % …* in the overview and in the statistics ranks your unfinished games by how much is still in the way, from the worldwide unlock rates of the achievements you still need. Effort is a number of points for comparing games, not a number of hours.
- **A guide for every achievement:** *Search a guide* opens a search for exactly this achievement, on Steam, Google, DuckDuckGo, Bing, YouTube or an address of your own.
- **Achievements over time:** a bar chart in the statistics shows your unlocks per day, week, month or year, with best day and days in a row. With an API key the times come from Steam, without one from the files of the Steam client on this PC. Every option is in the settings (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Lists

Tabs **All / Open / Finished / Checked / Skipped**. *Checked* are games where nothing could be unlocked (e.g. server-protected achievements).

- **Retry protected:** the Achievements tabs have a new button *🔁 Retry protected (n)*, like *Retry skipped* in Free Packages. It sends every title from *Checked* back to *Open*, and the next Achievements run checks it again against Steam's current list. Achievements that Steam marks as protected (server-only) still cannot be unlocked by any tool – a retry helps when a game was updated or something failed before. (0.9.4) Since 0.9.6 the button *🔁 Retry ▾* only appears on the *Checked* tab, set apart and without a number; its menu offers all protected titles, and a single title is retried with a right-click.
- **No licence:** After a free weekend, a refund or a loan the game stays in the list, but Steam no longer starts it. Such games count as checked instead of failing in every run, and come back by themselves once you own them. (1.7.5)
- **The run moves on:** Steam does not unlock achievements of a DLC that is not on your account, and the program knocked at each of them anyway. Now it asks Steam first, leaves them out, checks the game off once everything else is done and gives its place to the next one. Achievements the developer has archived are left out as well. (2.4.5)
- **“Missing DLCs”:** A button above the achievements list shows every such DLC with its game, the number of achievements and the price. A free one opens in Steam with one click; the program never buys or adds anything by itself. (2.4.5)
- **Comes back by itself:** Once the DLC is on the account, 10 minutes after you opened it in Steam, or after 7 days, the game is open again. All of this can be adjusted or switched off. (2.4.5)
- **No pause after a refusal:** If Steam turns down an achievement, the program no longer waits before the next one. (2.4.5)
- **Row numbers:** the number on the far left shows the place in the list as it is shown right now. It is only a guide while scrolling and sorts nothing; the order comes from the menu. Can be switched off in the settings. (1.7.6)

## Protected achievements

Some games keep achievements on their servers. The program reads Steam's schema (`appcache/stats/UserGameStatsSchema_<id>.bin`) and skips them instead of trying again and again. Games that Steam refuses (e.g. an init error) are skipped for the current run.

## Counts in advance

With an API key you see *unlocked / total* for every game at once, and games at 100 % are skipped automatically. Without a key only games Steam has already cached show counts.

**Two achievement counts** (1.0.9): *Whole library* counts every achievement of every game you own. *Like the Steam profile* leaves out games marked "Steam is learning about this game" on the store – Steam does not count those in the profile's Achievement Showcase and completed games. Switch each on or off in the Settings next to *Natural unlocking*. The first check reads one store page every 2 seconds and is then remembered (`profile_features_cache.json`). Games without a store page any more cannot be checked and are counted. Since 1.1.3 the settings show how far this check is (*x of y games checked*), and *Start check over …* deletes the cache completely and checks every game again. Since 1.1.3 every game's store page is read; "more than 100 achievements" or trading cards do not prove that a game counts.

**Whole Steam catalog** (1.1.9): with *Cache the whole Steam catalog* on, the app checks not only your library but every app on Steam – your own games first, then the rest. New games are then already known when they arrive. *Update catalog* asks only for new and changed apps (also once a day by itself), *Rebuild catalog …* deletes `steam_catalog.json` and `profile_features_cache.json` and starts from zero. The first full run takes about two days in the background. Needs your Web API key and SteamID64.

**Everything in the catalog** (1.2.0): the catalog also keeps the store details of every app – kind (game, demo, DLC, mod, software, soundtrack …), price, discount and whether it has achievements or trading cards. Achievement counts and the Steam-profile check are only asked for apps with achievements. *Catalog statistics …* shows the totals.

**Steam-profile check covers the whole catalog again (counts first, 429 slows down)** (1.2.8): games the store marks with *Steam Achievements* are checked even while their exact count is still unknown, and the check takes the whole catalog in as soon as the counts are in instead of waiting for the store details.

**Achievement potential** (1.2.0): the Achievements tab now also shows how many achievements you could have with every free package redeemed and every achievement in it unlocked (*Potential …*: your achievements, the free packages you do not own yet, their achievements, the total, what is still open and the free packages with the most achievements). Apps you already own are counted once.

**Table: what is possible on all of Steam** (2.2.1): **Everything at a glance:** a small table in the Achievements tab has three rows: *Library*, *With every free package* and *Every game on Steam*. Each shows the games, their achievements, what you already have, and under *Steam counts* the part that shows up on your profile. Each row contains the one above it. **No invented numbers:** the last row needs the cached Steam catalog; until then it says so instead of showing a zero. As long as games are unchecked, *≥* means "at least". Games that are no longer sold are left out, and a note says how many achievements that is. **Adjustable:** the button *Table* folds it away, and columns, games no longer sold and demos can be switched in the settings. In a low window the list comes first, a click on the button shows the table anyway.

## Stats & achievement editor (1.3.7)

Right-click a game → *Edit stats (change values) …* opens every stat of the game: name, current value, default and the limits the game sets. Tap a row, type a new value (`1 000`, `1,5` and `1.5` all work) and press *Save*. Before anything goes to Steam the program checks the game's rules: below the minimum, above the maximum or lower than before for a stat that may only increase is blocked; a bigger jump than the game allows per save or a very large change shows a warning. 🔒 marks protected stats (only the game's server may change them), ⌀ average rates (read-only).

Before every save the old values go into `stats_backups/<AppID>/` in the data folder; *Backup …* puts them back. *Reset everything …* (switch it on in the settings first) resets every stat, optionally every achievement too – Steam cannot undo that. Every option is in *Settings → Stats & achievement editor*; see the [settings reference](Settings-Reference).

## Achievement sets with goals (2.5.9)

- **Tab “Sets”:** Right-click a game → achievements → “Sets”. Every update, DLC or class that Steam lists as a set gets its own row with a bar, what is still to go and what is out of reach.
- **A goal per set:** 50%, a plain number or 0 to leave a set alone. “Unlock up to the goal” unlocks exactly that much, by default the most common ones first.
- **The run keeps to it:** Once every set is at its goal, the game is checked off and its place goes to the next one. A new goal opens it again.
- **By hand too:** Achievements of a missing DLC and archived ones are marked 🧩 and left out when you unlock them yourself, as the run already did.
- **An honest result:** The program looks again after saving and says how many Steam left out, refused or took back.
