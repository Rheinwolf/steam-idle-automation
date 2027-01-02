# Changelog – Steam Idle Automation (Desktop app)

> 🌍 **Translations:** [Deutsch](i18n/de/CHANGELOG-Python.md) · [Français](i18n/fr/CHANGELOG-Python.md) · [Español](i18n/es/CHANGELOG-Python.md) · [Italiano](i18n/it/CHANGELOG-Python.md) · [Português (BR)](i18n/pt-BR/CHANGELOG-Python.md) · [Nederlands](i18n/nl/CHANGELOG-Python.md) · [Polski](i18n/pl/CHANGELOG-Python.md) · [Русский](i18n/ru/CHANGELOG-Python.md) · [Українська](i18n/uk/CHANGELOG-Python.md) · [Türkçe](i18n/tr/CHANGELOG-Python.md) · [日本語](i18n/ja/CHANGELOG-Python.md) · [简体中文](i18n/zh-CN/CHANGELOG-Python.md) · [繁體中文](i18n/zh-TW/CHANGELOG-Python.md) · [한국어](i18n/ko/CHANGELOG-Python.md) · [العربية](i18n/ar/CHANGELOG-Python.md) · [हिन्दी](i18n/hi/CHANGELOG-Python.md) · [Bahasa Indonesia](i18n/id/CHANGELOG-Python.md) · [Tiếng Việt](i18n/vi/CHANGELOG-Python.md) · [ไทย](i18n/th/CHANGELOG-Python.md) · [বাংলা](i18n/bn/CHANGELOG-Python.md) · [اردو](i18n/ur/CHANGELOG-Python.md) · [Español (Latinoamérica)](i18n/es-419/CHANGELOG-Python.md) · [Português (Portugal)](i18n/pt-PT/CHANGELOG-Python.md) · [Bahasa Melayu](i18n/ms/CHANGELOG-Python.md) · [Čeština](i18n/cs/CHANGELOG-Python.md) · [Magyar](i18n/hu/CHANGELOG-Python.md) · [Română](i18n/ro/CHANGELOG-Python.md) · [Svenska](i18n/sv/CHANGELOG-Python.md) · [Ελληνικά](i18n/el/CHANGELOG-Python.md) · [Български](i18n/bg/CHANGELOG-Python.md) · [Dansk](i18n/da/CHANGELOG-Python.md) · [Suomi](i18n/fi/CHANGELOG-Python.md) · [Norsk bokmål](i18n/nb/CHANGELOG-Python.md) · [Hrvatski](i18n/hr/CHANGELOG-Python.md) · [Slovenčina](i18n/sk/CHANGELOG-Python.md) · [Lietuvių](i18n/lt/CHANGELOG-Python.md) · [Slovenščina](i18n/sl/CHANGELOG-Python.md) · [Latviešu](i18n/lv/CHANGELOG-Python.md) · [Eesti](i18n/et/CHANGELOG-Python.md) · [Gaeilge](i18n/ga/CHANGELOG-Python.md)

A version that is missing here contains no changes to this program.

## [4.1.4] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.1.3] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.1.2] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.1.1] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.1.0] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.9] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.8] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.7] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Added – Demos stay out, and have a box of their own
- **Apps, tools and demos separately:** each has its own box now, wherever they used to be chosen together. Demos are off by default, and a small note appears when something switches them on.
- **A real check:** Steam's own data says what is a demo, not the name. While demos are off, none gets playtime, however it would be started. Titles Steam does not identify wait as well, and you see how many there are.
- **Free packages:** every package is checked for demos before it is added.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Fixed – The program no longer freezes
- **No more standstill:** since v4.0.0 the living knot and the loading of game pictures could wait for each other for ever. The window froze, the processor ran close to 100 %, and the phone app called the PC offline. Now neither waits for the other.
- **Knot switched off because of this?** You can switch it on again.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [4.0.3] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Added – Buy missing cards: finish the sets you have started, and see what it does for your Steam level
- **Finish what you have started:** the list now shows only what the next badge of each set still lacks, so 22 cards per set become a handful. The count up to the chosen badge level is one tap away.
- **Sort it your way:** fewest missing cards, cheapest, most played or by name, now on the phone as well.
- **What it brings:** the page says how many badges, and about how much money, the next Steam level takes, and how many XP all open sets give together. Complete sets and cards that still drop for free are counted separately.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Added – Living knot on the overview
- **One look tells what runs:** every running game is a point of light that travels along the steel wires, orange for hours and blue for achievements. A green point is on its way while free packages are being added. While anything runs, the knot itself sways in space; with nothing running it stands still as cold steel and uses no computing power.
- **News as light:** every new achievement sends a blue ring of light once through the whole knot, every new free package a green one.
- **Your choice:** in the settings under “Design” the knot can move, stand still or be switched off. In a small window it moves into the tile “Running now”, so the list loses no row.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Fixed – Buy missing cards: the PC reads the prices of every set
- **All of them, not just the first ten:** the PC now reads the prices of all matching sets bit by bit, whether or not the phone is open. It asks slowly enough for Steam, so a long list takes some hours, and after a restart it carries on where it stopped.
- **An old price stays visible, with its date:** it used to vanish after six hours and came back as “price unknown”. The basket is still never filled by old prices; the PC asks Steam again first.
- **You can see how far it is:** PC and phone show, for example, “120 of 507” and say why a price is still missing.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.6] – 2027-01-02

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.5] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Fixed – The window stays within reach when monitors are switched off and on
- **Back in its place:** when monitors are switched off or on, Windows throws the window around. About three seconds after things calm down, the program puts it back where it was, on the same monitor.
- **The title bar stays on the screen:** some pages made the window taller than the monitor, and it grew upwards, until nobody could reach the title bar any more. No page can do that now.
- **F11 held down counts once:** it used to switch up to 31 times a second between full screen and window, and the taskbar flickered along.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.2] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.1] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.9.0] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.9] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.8] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.7] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.6] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Added – Twelve small things from the old window are back
- **It asks before it hurts:** “Clear login profile” now asks first. And if you delete the Steam catalog, the question says beforehand that loading it again takes about half an hour.
- **It speaks up:** if the settings cannot be saved, a message stays until it works, and the program tries again every minute. The log now says when a run goes into standby, and why a start is still waiting for prices or playthrough times.
- **Free Packages:** turn off “Use Steam Store search” under “Types”, and only your pasted SteamDB list is worked through. Below the list you see which rows are on the screen.
- **Explanations and a key:** hints are back on the start buttons, for backups, in the Store search and above the tray icon. The Delete key takes a game out of a playlist, and the log notes more changes again.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Added – You set how many random packages are checked after a refusal
- **Random packages to check after a refusal:** after a refusal 1, 2, 3, 5 or 10 random packages decide, or as many as it takes until one works. It starts at 2. You find it under Settings › Free Packages.
- **One switch instead of three:** “Until one works” also goes on trying during the pause, with longer and longer gaps from 1 to 10 minutes and always another package. It replaces the old test during the cooldown, its interval and the auto-skip after failures.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Fixed – One refused package no longer holds up all the other free packages
- **The queue moves again:** if Steam refused a package, the program asked a second time for the reason, landed on a login page and took that for Steam’s activation limit. Now Steam’s first answer counts. After a refusal two random packages decide: if one goes through, only the refused package is dropped; if not, the program pauses. Every check draws different ones.
- **Steam’s own words are back:** the package shows what Steam really said. If the base product is missing, the package moves to “Skipped” right away, without a pause.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.1] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.8.0] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.7.9] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.7.8] – 2027-01-01

No individual changes – see the [shared change log](../CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Fixed – Full screen has a visible way out, and a second start opens no second program
- **A door with a handle:** after F11 the maximize button only switched between full screen and maximized. Now the title bar shows “Leave full screen”. Esc, a double click, the maximize button and pulling the title bar lead out as well, back to the size from before.
- **One is enough:** if the program is already running, another start brings its window to the front instead of opening a second program that starts the same games once more. If it is just closing, the new one waits. The log now says who started it and how the window changes.
- **No more shrinking:** a window that was closed while maximized lost about 16 pixels with every start. It now keeps its size.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Changed – Every list fills the window, whatever its size
- **No more dead space:** every large list now goes down to the bottom edge, in Playtime, Achievements, Free Packages and on all other pages, in every window size. Until now the fullest page set the height for the others, and below them lay fallow land.
- **The zoom stays inside:** larger or smaller only changes rows, text and pictures. The frame of the list does not move. Rows are still never cut in half.
- **Three options less:** same height, which lists share it and a fixed number of rows are gone. Old values in your settings no longer do anything.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Fixed – Silent updates keep the desktop shortcut, a failed Setup says so
- **Your desktop stays as it is:** when the Windows Setup runs without a window, for example from a script or a package manager, an update no longer deletes the desktop shortcut. One you have deleted yourself does not come back either. Updates from within the program never had this fault.
- **A failure is called a failure:** if the installation does not work, the Windows Setup without a window now ends with an error code instead of reporting success. The Setup window on Linux does the same.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Added – The font dice: another font every few minutes, hours, days, weeks or months
- **A surprise on schedule:** with “Change the font at random” under “Fonts”, the window draws a new font every 20 minutes, every 3 days or once a month, as you like. It is off until you switch it on.
- **Your rules:** choose which fonts take part (included, favourites, those on this PC or all), which kinds, and whether everything changes, only the headings, or each part on its own. No font comes twice before all have had a turn.
- **Always a way back:** “Bring back my font” in the note, in the tray menu or Ctrl+Shift+F brings your own font back at once. Those buttons are always written in the usual font, even if the dice picked hieroglyphics.
- **It does not get in the way:** only fonts that can write your language take part, nothing is loaded from the internet, and a change waits while you type, scroll or answer a question. Idling does not notice any of it.
- **Try fonts with your own text:** under “Fonts” your test text can be shown in every row of the list (“In the list too”), with ready-made samples for letters and lookalikes such as 0 and O. Mark the best ones with a star.
- **Pages of their own:** the settings now end with “Fonts” and, below it, “Languages”. Languages are fetched and removed right there, without another window, and dialects will get a list of their own.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Added – Languages and fonts live only in their folders
- **Drop it in and it is there:** put a language file into `languages` or a font into `fonts`, and you can choose it after the next start. Delete it and it is gone. Nothing else has to be changed.
- **Missing is no drama:** what is broken or not there is skipped without a word, only the log makes a note. If the chosen language is missing, the program speaks English, else any language it finds; if the font is missing, it takes the standard one. It even starts when both folders are empty.
- **Every file speaks for itself:** a language file says its own name, its writing direction and its number format. The central list is gone, so one file cannot trip up the others.
- **Your own files stay:** Setup, updates and fetching leave them alone. If you changed a language file of the program, your version is kept in the data folder before an update replaces it.
- **Straight to the folder:** “Manage languages” has the new button “Open folder”. The languages are now in alphabetical order, with English first.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Added – Browser extension: market values on Steam's pages
- **What things are worth:** in the market search and in your inventory, a small sign on each item shows what you would get for it after fees, and how many you have. The values come from what the program already knows, so a full page costs Steam no question. "≈" marks a rough value from the list of the whole market.
- **The item whose page is open:** price, what you get after fees, how many you own, the change over 30 days and a year, the range of the last year and the sales of the last 24 hours.
- **Your inventory:** the inventory page shows how many items you have and what they bring after fees.
- **Badges:** on the page of a badge, a click fetches what the missing cards for the next level and for the highest level cost. The next button opens Steam's own purchase page with those cards.
- **Only looking:** the extension never buys, sells or confirms anything, you do that on Steam. Every part can be switched off, and you choose which amount the signs show and from which amount on they appear.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Fixed – Languages stay, unplugged mods are not lost, programs start reliably
- **A broken language file steps aside:** the program then takes the next good one instead of showing gaps. One download that fails no longer holds up the others, an error is reported once and not again and again, and removing the language that is on screen no longer crashes the window.
- **“Programs for your games” does not get stuck:** one program that will not start no longer stops the others, and one that is just closing starts again for the next game. A cleared history stays cleared. On Linux, shortcuts and simple scripts start as well.
- **An unplugged drive is not a disappearance:** “Workshop mods” no longer reports your mods as gone just because a drive is missing. One mod that does not fit or cannot be read no longer ends the copying of the rest.
- **“Fonts” forgets nothing:** fonts with an apostrophe in their name work, a font on an unplugged drive stays selected, and a full disk no longer costs you the list of loaded fonts.
- **A file in use is only in use:** if “Pile of shame”, “Play diary”, “Steam downloads” or the play history cannot read their file for a moment, they no longer put an older backup in its place. On Windows, the window waits less often while something is being saved.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Added – Choose your font: 60 included, over 1,800 more on demand
- **Every part its own font:** under “Look” → “Fonts” you choose what text, headings, lists and code are written in. The window changes at once, and one click brings back the usual font.
- **A list that copes with thousands:** each name is written in its own font, even before you load it. Search and filter by type, origin and script, and try your own sentence in any size.
- **Load only what you like:** 60 families come with the program. Over 1,800 free ones from Google Fonts can be loaded one at a time with “Load”, always checked and with their licence.
- **Your own collection:** with “Own folders” you show the program your font folders. They are only read, nothing in them is changed or copied.
- **No empty boxes:** what a font cannot write, such as Arabic, Hindi or Japanese, is written by a suitable other one. For 19 scripts, small Noto fonts come along in case your system has none.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Fixed – Notes are never overwritten, and no launcher loses its games
- **Nobody overwrites your note:** before “Game notes” saves, it looks at what is in the file by now. If another PC or your phone has changed the note in the meantime, the program says so and your text stays in the window.
- **Closed means saved:** the window of a note only closes once the note is really stored. A file that is in use for a moment or another Steam account no longer costs you the text, and it never ends up with the wrong account.
- **Reminders count properly:** sleep mode and a changed clock no longer spoil the play time, and a note you have rewritten is shown again.
- **One broken file stops nobody:** if a launcher has a file that cannot be read, “Games from other stores” still shows everything from its other files and keeps the rest from last time. Until now, all games of that launcher could be missing.
- **Only news is news:** a launcher that is read for the first time, another way to compare or a second PC with the same folder no longer brings messages about games you have had for years.
- **Hidden stays hidden:** a hidden game no longer turns up in “Games from other stores” when it only comes from the family library or your library is still loading. Hours are shown with a decimal place, so half an hour is no longer “0 h”.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Fixed – The Steam Cloud is really copied, and player numbers know what is usual
- **Copies really come by themselves:** whoever opened “Savegames in the Steam Cloud” every few days kept putting off the automatic copying. And after an error, a stop or the end of the program it now goes on after a few hours or at the next start, not only days later.
- **One broken page stops nobody:** if Steam cannot show the files of one game, all the others are copied all the same. And if Steam rebuilds its page, the program no longer claims to have a complete copy.
- **Two accounts, two folders:** if two accounts on one PC own the same game, each gets a folder of its own. Until now one could push the savegames of the other out of the older versions.
- **Odd names, deep folders:** files with umlauts or blanks in their address arrive, and so do very long paths on Windows.
- **No endless waiting:** a network drive that never answers no longer keeps the PC on. And a game you open while Steam is still being asked now shows its files instead of an empty list.
- **“Player numbers” learns even when it rarely looks:** with a look every five days or less often, the usual number was never known. Games without an answer no longer hold up all the others, and a game that wakes up from zero stands at the top.
- **Off means off:** if you switch off “Player numbers” during a look, it ends at once. Large libraries no longer stop the window while saving, and nothing is lost when you quit.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Fixed – Launch options stay whole, passwords stay hidden, and no DLC is left out
- **Passwords stay on the PC:** “Launch options” now also hides them for the phone when they stand in single quotes, after a semicolon or inside a web address.
- **Adding adds only what is missing:** a template with `-novid -nojoy` no longer puts `-novid` there twice. Variables such as `PROTON_LOG=1` stay at the very front, otherwise the game would not have started.
- **Nothing is deleted by mistake:** if you edit several games with different launch options and press OK on the empty line, they all stay as they are. Taking something out no longer touches games that never had it.
- **Ready at once:** the launch options also open before your library is loaded. What you change in Steam itself is noticed even while another change is still waiting.
- **“DLCs of your games” on a server:** without a window the page always said there was no connection to Steam. Now it shows your DLCs there, too.
- **Every DLC counts:** games with more than 500 DLCs were cut off, Train Simulator has almost 900. And with thousands of sales the window no longer stands still for seconds.
- **No false alarm:** if you change the store country, not every DLC is reported as a new sale any more. An option you change during a look is no longer forgotten.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Fixed – Idling always comes back after a download, and “Stop everything” reaches every question to Steam
- **Making way always ends:** if a Steam folder stopped answering, such as a network drive that was switched off, idling could stay paused for good. Now the longest time you set always counts.
- **“Steam downloads” misses less:** a small update that began and ended between two looks now appears in the list. Games you ignore still count when the program checks whether Steam is busy, and a clock that is put back no longer confuses the speed.
- **Options work at once:** switching the watching off also ends making way and no longer keeps the PC awake. How long the list is kept applies right away, and “Look now” shows its result even while the watching is off.
- **“Stop everything” reaches everything:** it now also stops the questions for “No longer for sale”. Changing another option no longer starts the ones for your Steam level again. While you switch accounts or are offline, the shop is left alone.
- **“No longer for sale” asks less:** if the shop leaves a game out of its answer, it is asked again after an hour at the earliest instead of every 30 seconds. A shop that knows only a few of your games is no longer taken for a changed one.
- **Notes stay:** if a game is missing from your library for a short time, the day it vanished from the shop is kept for 90 days.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Fixed – “Trophy cabinet” fills without the achievements mode, and “Pile of shame” knows your real pace
- **“Trophy cabinet” no longer stays empty:** it only knew games whose achievements the achievements mode had counted before. Now it asks about every game, and games you played lately are asked about again at every look.
- **The first one counts, too:** the first achievement of a game, and everything in a game you have just begun, now appears under the latest ones and in the messages. Before, only games that already had one did.
- **Fewer false alarms:** a single game Steam says nothing about no longer makes your profile look private. An empty library no longer clears the cabinet, and a game with fifty achievements at 0.0 % no longer hides its other ones.
- **“Stop everything” stays:** changing an option no longer starts the questions to Steam again. What was read before the stop is still reported.
- **“Pile of shame” keeps accounts apart:** if you change the SteamID while the list is being read, the hours of one account no longer end up in the notes of the other.
- **A truer pace:** what you played on a Steam Deck or another PC now counts for “Pile of shame”. Newly included games get their playthrough time at once, and a time you type in while the list is being read is no longer lost.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Fixed – “Make room” and “Play diary” say the same, and nothing goes without a question
- **The same real hours everywhere:** “Make room”, “Play diary” and “What do I play today?” now take the idling off in the same way. A game that was idled since the library was loaded had too few real hours before, or looked as if it had just been played.
- **Played first, idled later:** Steam only keeps the last date. “Make room” now asks the diary when you really played, so such a game is no longer suggested as untouched.
- **Always a question first:** both lists of installed games now ask before they send anything to Steam, even if there is a backup. An incomplete savegame backup no longer counts as one. Steam still asks itself afterwards.
- **“Stop everything” stays:** an open page on the phone no longer starts the reading again right away. A list older than ten minutes is read again when you look at it, and a library that Steam knows by two names counts once.
- **The diary** finds your account even if it only becomes known later, drops sessions that are too old at once, and fills itself as soon as the library is loaded.
- **Phones:** a phone that may not see a page can no longer press its buttons either. That goes for “Make room”, “Play diary”, savegames, screenshots, Steam level, Steam check, prices and wishlist.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Fixed – Safer screenshot copies and a gentler Steam check
- **Nothing is ever replaced:** a copy is written next to its place, compared with the original and only then gets its name. If another program puts a file with that name there at the same moment, both stay.
- **One bad picture stops nothing:** a screenshot that cannot be read, or a game whose folder refuses files, no longer holds up the pictures of the other games. A full drive is now named as the reason.
- **The folder:** “Copy missing ones again” first makes sure that the folder can be reached before it forgets anything. A folder inside Steam's own is also recognized when it goes by another name, for example through a link.
- **The Steam check asks gently:** there is a pause between any two requests. If Steam says that it is too much, that address is left alone for 15 minutes, even if you start a check by hand.
- **The second look** only asks what was in doubt, not everything again. A question that was stopped halfway no longer counts as “Steam has changed something”.
- **“Stop everything”** keeps the Steam check stopped even if you change one of its options right afterwards.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Fixed – Savegames that stay safe
- **Checked before it counts:** every finished backup is read again before it is kept. An empty or damaged one no longer passes for a backup, and files that could not be read are named.
- **Restoring is all or nothing:** the backup is checked first, and your savegames are only replaced once every file is ready. A full disk no longer leaves you with half a savegame.
- **Tidying up:** the backup just made always stays, incomplete backups no longer push out complete ones, and two Steam accounts on one PC no longer push out each other's.
- **Switching off and moving:** the PC only sleeps or shuts down once the game you just played is backed up, and while the backup folder is on its way to another place, new backups wait.
- **“Stop everything”** now also ends a backup you started by hand, after the game it is at. A stopped look at your Steam level no longer starts again half a minute later.
- **Wish prices:** games that are given away are reported, a wish set before the first price keeps its value, and after a change of country you hear about offers again. Long wishlists get the lowest price for every game.
- **Steam level:** if another account is signed in at Steam's website, its cards are no longer mixed with your level.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Fixed – Stopped stays stopped
- **Card watch:** games you stopped by hand or with “Stop everything” now really rest until more cards come. Before, the watch could start them again right away.
- **“Stop everything” and quitting** now also end the check for lost 100 % and the reading of paid prices. A look that was cut off is made up for later instead of counting as done, and the message about a refund deadline is no longer lost.
- **Changing the Steam account:** paid prices and open cards of one account no longer show up in the other, and your status with friends is put back before Steam closes.
- **Refund protection:** if the card watch goes on after an account change, it still leaves games alone that you can give back.
- **An honest message:** if the card watch left games out, it no longer says that all cards are collected.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Fixed – A sale is no longer cut off
- **Selling the inventory:** while your things are being listed, the PC stays on, updates wait and quitting asks first. Before you change the Steam account, the sale is ended properly.
- **Time left of a sale:** it stands still while you pause the sale or have to confirm listings first. Before, it kept running down.
- **Hidden games stay out of messages:** news and lost 100 % no longer name them, and the numbers on the buttons match the lists.
- **Achievements of friends:** friends who hide their hours are read again in full, so new achievements show up. An empty answer from Steam no longer counts as “no achievements”.
- **News:** an old post can be set back to unread, also with thousands of posts.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Fixed – The change log shows the right texts again
- **After switching from an old 5.x:** the change log window showed the texts of older versions that once had the same number. The program now notices such leftovers by itself and loads the right texts. Automatic updates no longer stay switched off because of a leftover note either.
- **The hint “shown in English”** now appears only for versions where something really is in English.
- **New button “Delete and rebuild”** below the list of versions: it deletes only the saved texts of the change log and loads them again. Settings and playtimes are not touched, and without internet the old texts stay.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Added – Browser extension: price and lowest price on store pages
- **Price and lowest price:** on the store page of a game you do not own yet, the box shows today's price, the lowest price ever with its day, and how far apart they are. At the lowest price it turns green. This needs your own free IsThereAnyDeal key in the program's price settings.
- **Without a key:** the box shows the lowest price the program has seen itself, and since when it has been watching. It does not claim that this was the lowest ever.
- **Adjustable:** switch it off in the program or in the extension, show it for games you own as well, and choose how close to the lowest price the box turns green.
- **Currencies:** prices in zloty, francs, Canadian dollars and many more are now recognised as such instead of being taken for euros or US dollars.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Fixed – Playtime plans no longer get stuck
- **Blocks with “As the playlist says”:** if the playlist aimed for a price per hour or for finishing a game, the block waited forever and nothing started. Now it runs, and the settings show the matching options.
- **A new target counts for every game:** after raising the hours, switching the plan or rolling the dice again, games that were already through stayed “done”. Now they go on up to the new target.
- **Older phone apps and the command line:** changing the hours only changes the hours. Before, it could turn a block into a different kind.
- **Without a window (server):** a plan from the phone with a price as the target now loads its prices right away.
- **Catch-up calculator:** Steam links with a “=” in them are accepted.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Security – Security findings checked and gaps closed
- **Folders (Linux):** a relative path in `XDG_CONFIG_HOME` or `XDG_DATA_HOME` is now ignored, as the standard says. Before, settings and the key could end up in whatever folder the program was started from.
- **Paths from outside:** folders from system variables, the Steam folder and the Steam library now pass one shared check that only accepts full paths. Your data stays where it is.
- **Sign-in browser (Linux, macOS):** before signing in, only a left-over sign-in browser of this program is closed. Before, another program with a similar path in its command could be hit too.
- **AppImage:** the command line starts itself again only from a real `.AppImage` file.
- **Steam Deck plugin:** two reported gaps in a build tool are closed. The plugin itself is unchanged.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Added – Lists of the same size in every mode, and only whole rows
- **One size:** the lists of Playtime, Achievements and Free Packages now have exactly the same height, so nothing jumps when you switch. If you like, this counts for all pages with a large list.
- **Zoom that snaps:** every step shows exactly one row more or one row fewer, and the rows fill the list. No row is cut in half at the bottom any more, whatever the size of the window.
- **Row by row:** scrolling always stops on a whole row, now also after dragging the scroll bar. The end of a list is a whole row too.
- **Set in one place:** *Settings → Look → Size of the lists and whole rows*. There you also choose a fixed number of rows for all modes, the rows per zoom step and the rows per wheel notch.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Changed – Rank hunter: places and hours in one list, and the number cards on top
- **One list instead of two:** the next places and the goals in hours stand in one list, sorted by hours. Every row shows the place and the hours next to each other. For a goal like 20,000 h you also see which place it leads to (≈ = estimated).
- **Easier to read across:** every other row is shaded, and the row under the mouse stands out. *Settings → Rank hunter → Shade the list of places and goals* offers rows, columns, both or none.
- **Overview first:** the cards with titles, total playtime, account value and achievements now stand above the rank hunter. This can be switched off (*Show the number cards above the rank hunter*).
- **Better estimate:** a fast or slow climb no longer distorts the places close to the top 100, and every row uses the pace shown above the list.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Added – Setup assistant: step by step through the most important settings
- **At the first start** it asks one question at a time, in nine short steps: language, Steam account, playtime, look, phone, AI, pictures and what closing the window does. Good suggestions are already chosen or marked “recommended”.
- **Nothing is a must:** “Skip” closes it at any time, and everything can be changed later in the settings. Those who already use the program are not bothered. You find it again at any time in the settings under “General”.
- **Arabic:** the circles of choices now stand on the right, and their text is no longer cut off.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Changed – Phone remote: everything on one clear page, with one QR code
- **Three steps from top to bottom:** switch on, choose where you want to use the phone, pair it. Your paired phones stand right below. Everything rare is sorted under “Advanced”.
- **“Only at home” or “At home and on the road”:** Cloudflare is no longer a second world next to your Wi-Fi, it comes on top of it. At home everything keeps running over the Wi-Fi.
- **One QR code instead of two:** the page always shows the one that fits your choice. With “At home and on the road” you scan it once, then the phone switches between Wi-Fi and mailbox by itself.

## [2.8.8] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Changed – Rank hunter: plain countdowns, a second goal and the total in days
- **Countdown without tiles:** the time to the next goal is now written like the total playtime, as one plain line: 3 days · 21 h · 47 min · 49 s. The whole area is more compact.
- **Two goals at once:** next to the next goal, a second countdown runs to a far one, 100,000 hours unless you change it (*Settings → Rank hunter → Second goal beside it, in hours*, 0 = off). In a narrow window the two stand below each other.
- **The total in days:** below the total playtime you read “= 730.4 days in total”. It is the same time converted, nothing to add. If you like, it is split into days, hours, minutes and seconds, or turned off (*Convert the total playtime to days below it*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Added – A browser extension that shows on Steam's pages how far a game is here
- **A box on the game's page:** in the store, in the community and with the trading cards you see hours, target, achievements and whether the game is running. One click starts or stops it. If it is on your free list, the box says so.
- **Small signs on pictures:** in the search, in lists and on the start page every game of your library carries its hours. ▶ = running, ✓ = target reached.
- **The icon in the browser:** it shows how many games are running. Click it to see them, to stop single ones, and to start or stop playtime.
- **How to get it:** Settings → Browser extension → “Set up the extension” shows the three steps. It works in Chrome, Edge, Brave, Opera, Vivaldi and Firefox. The extension is not in the browsers’ stores yet, so you load it from a folder; after an update of the program it renews itself. Firefox forgets it when it closes.
- **Private:** it talks only to the program on the same PC, with its own key. It sees neither passwords nor your Steam sign-in and cannot unlock achievements. If you like, it may only look.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Fixed – The Setup no longer gives up because of a program that has already ended
- **Leftovers do not stop the Setup:** sometimes Windows keeps an ended program in its list until the next restart. The Setup tried to close it, could not, and stopped without changing anything. Now it notices that the program has ended and goes on.
- **A failure looks like one:** the last page now shows a cross, says “Failed” instead of “Done”, gives the reason and what to do.
- **Shorter file names:** the downloads no longer have “Python-Tkinter” in their names. Only the two update files keep it, because older versions look for it. The release page shows them without it.
- **New installations** go into the folder “Steam Idle Automation”. Existing ones stay where they are.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Fixed – One entry in the taskbar and Start menu of Windows
- **No more leftovers in the taskbar settings:** entries like “SteamIdleAutomation.exe.sia-old7” are removed. They came from updates of the old window. Entries of other programs are not touched.
- **The icon stays switched on:** if you switched it on in the taskbar settings and Windows forgets it, the program switches it on again. If you switch it off, it stays off. New setting: “Keep the icon switched on in the taskbar settings”.
- **One shortcut, called “Steam Idle Automation”:** no more “Python/Tkinter” in the Start menu, on the desktop and under “Installed apps”. Installed copies rename themselves. You uninstall through “Installed apps”.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Fixed – Self-destruct mode on a Mac
- **The Mac's memory is back:** the red warning and the log now show free and total memory and the processor load on a Mac too. Before, there was only a dash, and the limit “Emergency brake” never took effect.
- **After a crash:** the app now also notices on a Mac whether the whole computer was restarted or only the app had crashed.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Added – Steam Replay in the year in review
- **A sixth page, “Steam Replay”:** The year in review now also shows what Steam itself counted: hours, games, achievements, days in a row, hours per month and the most played games, next to what the app recorded.
- **Nothing estimated:** Steam counts from 1 January to 14 December on all your devices, the app only what it started on this PC. The page says so. If Steam gives no numbers, it tells you why, and a button opens the Replay on Steam's own page.
- **Honest note:** Reading was tested with real public Replays. A private Replay needs your Steam sign-in or your Web API key; that has only been tested with a simulated Steam so far.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Fixed – Wrong headings in the settings
- **The right names are back:** “Paired phones” was called “Price history”, and “Steam sign-in with the phone” was called “Playlists”, each with the wrong explanation. Two parts of the app had used the same internal name for different texts.
- **Cannot happen again:** a new test finds internal names that are used twice.
- **Self-destruct mode:** when you close the red warning, its start key is thrown away at once. Until now it lasted until the window had faded away.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Added – Swap spare trading cards with friends
- **“Card swaps” in the inventory:** The app compares your spare cards with the public inventories of your friends and lists swaps one for one, always the same game and the same kind. You can add other people with their trade link.
- **It only looks:** The app never sends, accepts or confirms an offer. It shows the exact list and opens Steam's trade page in your browser; you put the offer together, send it and confirm it yourself. A message for the chat is ready to copy.
- **“Swap cards” in the settings:** What each of you may get, how many copies stay, foil cards, finished badges, price limit, skipped games and the pause between two inventories. In a narrow window the inventory now shows a list instead of cut-off tabs.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Fixed – Rare crash while the window opens or closes
- **Memory is tidied up in the right place, always:** Since 2.2.8 only the thread that draws the window tidies up memory while the window is open. During the start and the closing, another thread could still do it and take a window apart that is not its own. Now the rule holds from the first window to the very end.
- **Why it matters for updates:** While the old version closes, it hands over to the new one. A crash at that moment could have stopped the handover.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Added – A watch list with a price alarm for the Steam market
- **“Watch list” in the inventory:** Put items on it with a right-click, from your inventory or the whole market, or by the link of a market page. For each one you choose a lowest and a highest wish price, a rise or fall in percent, the time span and its own interval.
- **It only tells you:** The alarm never buys or sells anything and asks Steam without your login. It rings once, is ready again when the price has gone back, and comes to the PC and the phone. In the quiet hours it waits until they are over.
- **“Price alarm” in the settings:** How often it checks, which price counts, how many checks in a row it takes, reminders, quiet hours and the pause between two questions. Under heavy load it slows down by itself.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Achievement sets with goals
- **Tab “Sets”:** Right-click a game → achievements → “Sets”. Every update, DLC or class that Steam lists as a set gets its own row with a bar, what is still to go and what is out of reach.
- **A goal per set:** 50%, a plain number or 0 to leave a set alone. “Unlock up to the goal” unlocks exactly that much, by default the most common ones first.
- **The run keeps to it:** Once every set is at its goal, the game is checked off and its place goes to the next one. A new goal opens it again.
- **By hand too:** Achievements of a missing DLC and archived ones are marked 🧩 and left out when you unlock them yourself, as the run already did.
- **An honest result:** The program looks again after saving and says how many Steam left out, refused or took back.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Added – Savegames of games that are not from Steam, safer registry saves
- **Games not from Steam:** The *Savegames* tab now also finds saves of games you added to Steam yourself and of games in folders you name. It looks them up in the Ludusavi database (about 2,700 games that are not on Steam, plus those that also exist elsewhere).
- **Own games:** For everything no list knows, enter a name and pick the folders or files. Backing up and restoring work as for every other game. Whole drives and folders such as Documents are refused.
- **Registry saves restored safely:** Before a restore, the present registry keys are now backed up too, and the question lists the keys. Only keys the database assigns to this game are written; everything else in a backup stays out. If one part of a backup is broken, nothing is changed at all.
- **No more half values:** Unity games store some numbers in an unusual form that backups used to cut in half. They are now kept byte for byte. New options: also keys for all users, keep newer values or restore exactly, size limit. Registry saves of games running through Proton on Linux are not covered yet.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Fixed – The window stood still although only the background was busy
- **Free Packages:** The page read Steam's long list of packages again and again in the window itself. Now this happens in the background, and only when Steam has changed the list.
- **Inventory and statistics:** Prices after fees are calculated once per price instead of once per line. The statistics are counted beside the window.
- **No game lost during an update:** If Windows or a cleaning tool had emptied the temporary folder, single games could not be handed over to the new version. The folder is now simply created again.
- **The log names the culprit:** If the window does not answer for more than 1.5 seconds, the log also notes which other part of the program was busy.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Fixed – “19 not loaded yet”, although everything was there
- **Counted correctly:** Packages from the live stream and free DLCs were in the list, but not in the *loaded* number. So the page asked for packages that no click could load. Now everything in the list counts, and something is only missing while the search is really unfinished.
- ***Load ALL* answers:** While packages were being added or the program waited for Steam, a click on it showed nothing at all. Now a short message tells the result.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### New – Every game brings its free DLCs along
- **Game first, DLCs right behind it:** Each time a game is added, the program asks Steam which of its DLCs are free and puts them next in line. So the base game is already there, and “needs the base game” no longer happens to them.
- **Games you already have:** They are gone through in the background, and again after 14 days. What is found stands in the list with its number of achievements. Anything that costs money is dropped.
- **Free, but only via Steam:** Some free DLCs have no package on the web, so only Steam itself can add them. The list keeps them under *Skipped*, a right-click opens them in Steam, and on request the program does that by itself.
- **Your choice:** Nine options in the new box *Free DLCs of your games*: which games, what goes to the front, what is added without *Start*, messages, and how often to look again.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Fixed – Stuck at 244 of 1001: the rest belongs to a DLC
- **The run moves on:** Steam does not unlock achievements of a DLC that is not on your account, and the program knocked at each of them anyway. Now it asks Steam first, leaves them out, checks the game off once everything else is done and gives its place to the next one. Achievements the developer has archived are left out as well.
- **“Missing DLCs”:** A button above the achievements list shows every such DLC with its game, the number of achievements and the price. A free one opens in Steam with one click; the program never buys or adds anything by itself.
- **Comes back by itself:** Once the DLC is on the account, 10 minutes after you opened it in Steam, or after 7 days, the game is open again. All of this can be adjusted or switched off.
- **No pause after a refusal:** If Steam turns down an achievement, the program no longer waits before the next one.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Added – The price history of the whole market
- **“Price history of the whole market” (off by default):** Loads what each of about 460,000 items has cost since it exists: your own items first, slowly and without your login. That takes roughly six to seven weeks of running time and about half a gigabyte; the program works both out before it starts. It goes on after every restart, can be paused, and waits while your inventory or the market list is loading. Scope, order, time span, pace and size are options.
- **“How often to update”:** Your own items (daily) and the whole market (every 7 days, was 30) now have an interval each, from daily to yearly or only by hand. Before the whole market is loaded every day, the program warns you with numbers: about 14 GB of download a month.
- **Loaded once, continued for free:** After that, every update of the market list adds the new price. The market view has a 30-day column, and a chart opens without asking Steam again.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Changed – All cache settings in one place
- **Everything under Settings → “Cache & Steam catalog”:** The options for inventory, history, market prices, game bundles, ProtonDB, time to beat, achievement rates, family, leaderboards, pings and pictures were spread over other pages and windows. They have moved here, sorted by topic; all your values stay as they were.
- **Quick to find:** Buttons at the top jump to each topic. “Search a setting” finds the history of your items as well, and a result leads straight to its place.
- **The history is easier to load:** Beside its options there are buttons to open it, to read the inventory now and to load price histories. The old places keep a button that leads to the cache settings.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Fixed – Freezes while the inventory loads
- **No more standing still:** With a big inventory the window could stop for seconds, again and again, while prices or price histories were loading. Filling the list is now about 14 times faster in our measurement with 1,137 lines, and nothing is calculated while another page is open.
- **The Steam market says why it waits:** It pauses while your inventory is asking Steam, but only showed “Asking Steam which games have a market”. Now it says that it is waiting and that nothing is lost.
- **Straight on after a restart:** It continues at the saved place at once, without asking for the list of games again.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Clearer settings:** “Load everything again by itself” is now called “Update automatically”, for the Steam market and for the bundles. Updating deletes nothing there. “Items of 1 games” is history as well. The market card also says which game it is reading: it starts with Steam itself.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Added – A logbook for the inventory
- **Every item has a history (off by default):** Once switched on, each reading of the inventory notes with date and time what is new, gone, more, fewer, dearer or cheaper. A game whose inventory Steam does not hand out does not count as gone. The time before it is switched on cannot be made up for.
- **“History”:** A new view lists all changes; “What was there on a day” shows what you owned on any day and what it was worth then. Right-click an item and choose “Number and price over time” for its chart, list and CSV export.
- **You choose how long:** 3, 7, 14 or 30 days, 3 or 6 months, 1 year, everything, or your own number of days; for all items or for a single one. A shorter time asks before older entries are deleted. The inventory can be read by itself every 24 hours, so no day is missed.
- **Charts** of prices and worth now also offer 3, 7 and 14 days and 6 months.

### Fixed – A rare crash
- **Looking for a hang could cause a crash:** Since v2.3.9 the log notes where the window got stuck. Looking there could keep a half-drawn part of the window alive for too long, and the program could crash. Now it only reads along.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Fixed – The window waited for the cache
- **Change log without a pause:** It was in the cache all along, but opening it had to wait until another part of the program had finished saving a big list, which could take seconds shortly after a start. It is now read beside the window.
- **Reading no longer queues behind saving:** This holds for every list in the cache, such as prices, packages and the library.
- **The log says where it got stuck:** If the window does not answer for more than 1.5 seconds, the log notes what it was doing.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Added – The inventory remembers everything
- **Contents and prices stay:** The Inventory page opens at once with what it knew last, even offline or without a sign-in. Old prices turn grey instead of disappearing. Nothing is ever sold by an old price; Steam is asked again first.
- **“Price history”:** Right-click an item for its chart with pieces sold, a 30-day trend column, and export as CSV. “Worth over time” shows what your inventory was worth day by day.
- **“Whole market” (off by default):** Puts about 460,000 items with price and offers into the cache and makes them searchable. It asks slowly and without your login, remembers its place, and can be paused. All limits are options.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Fixed – Found in the log of everyday use
- **A file in use no longer counts as damaged:** When a virus scanner or a sync program held a settings file for a moment, the program fell back to the older backup copy. Now it waits briefly and reads the file again.
- **Games Steam refuses:** Without a licence on your account they failed as an error in every run. If Steam refuses one twice although it is online, it is now left out for a while and asked again later.
- **Inventory and market:** If the Steam Community does not know your sign-in, the inventory page now shows the button that takes you to it. The program also no longer waits up to 20 seconds again and again.
- **Event helper:** After the last game of the queue it gives Steam a moment to add the sale item before it stops for the day.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Changed – One window only
- **The classic window is gone:** It was drawn with Tkinter, which stuttered. Whoever used it gets the new window (Qt) after the update without doing anything; settings and running games stay. You can go back with the older versions in the update window, or with the goodbye release.
- **Now in the new window too:** A button for the free IsThereAnyDeal key, “32/32 full” at the top, a hint when an API key has the wrong length, a message when saving fails, and more lines in the log.
- **Rare crash right after the start:** Memory is now tidied up only in the thread that draws the window, never in the middle of drawing. That was the most likely cause.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Fixed – Pack search
- **Old packs go away:** When the package catalog was complete for the first time, the pack search could go on showing outdated packs. They now disappear right away.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.2.2] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

## [2.2.1] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Fixed
- **Settings in the new window:** options below a folded *Advanced* block disappeared with it, for example the cache table. They are visible again.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Added – Filter the playtime list
- **Tabs above the playtime list:** *All*, *Open*, *Done* and *Skipped*, each with its number of games, just like Achievements and Free Packages. In the classic and the new window.
- **Always live:** a game that reaches its target moves from *Open* to *Done* by itself. The chosen order stays, and Playtime and Achievements each remember their own tab.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Added – PC lighting in the colours of the window
- **Keyboard, mouse, fans and memory join in:** they show the same moving colours as the running light of the window, in step with it. A slow comet glides from lamp to lamp instead of jumping.
- **Two ways, nothing to install:** through OpenRGB if you already use it (switch on “SDK Server” there), otherwise through Windows Dynamic Lighting, which only works while the window is in front.
- **The old lighting comes back:** when you switch it off, when the program closes and, after a crash, at the next start. The colours are never written into the memory of the devices.
- **Off by default, with many options:** effect, colours, direction, speed, brightness, one light through all devices or a full lap on each, only while games are running, and a tick for every device. In both windows.
- Experimental: not tested with real RGB devices yet. Whether it works for you or not, please tell us in a GitHub issue.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Improved – The new window runs smoothly
- **Designs and pages:** a new design no longer freezes the window. What you see changes at once, the rest follows. Pages and menus open without a slow animation, and large groups of settings build up bit by bit.
- **Running light:** a slow comet now glides evenly instead of moving in jerks.
- **Lists:** all running games are green. A click on empty space clears the mark, and the mark stays on its game when the list gets shorter or longer. Enter opens the marked game, the game menu says when a licence is missing, and copying an AppID is confirmed.
- **Tests:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Improved – Window first, everything else after
- **The window no longer hangs after the start:** the hidden settings page used to be laid out at every start and blocked the window as long as the library was being read. That now happens when you open the page. In a test with an 8-second library the longest hang fell from 8 seconds to half a second (Linux).
- **One after the other:** running games and the overview come first. The Steam sign-in, the Steam catalog and the profile check follow one by one. The library also no longer waits up to 20 seconds for the invisible browser that renews the sign-in. You can choose *Everything at once* and set the pauses under “General” (new window) or “Extras” (classic window).
- **Fixed – a start just before an update got lost:** if you pressed Start and the program restarted for an update while the library was still being read, the new version did not know about it. Now it starts the run. After an update the library is read once instead of twice.
- **Fixed – the closed window now really ends:** on one PC the classic window's program stayed behind invisibly after closing and kept 2 GB reserved for hours. It now ends right after saving, like the new window.
- **Tests:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Improved – A quarter of the memory
- **Much less RAM:** with the whole Steam catalog (317,000 apps) the window needed 1,393 MB, now 331 MB (measured on Linux).
- **You choose:** under “Cache & Steam catalog” there are *Automatic*, *Everything in RAM* and *Only the active part* (210 MB in the same test). *Automatic* keeps everything from 24 GB of built-in RAM on; the limit and the number of apps that stay can be set. With *Only the active part* a store search with filters takes a few seconds.
- **Lighter game processes:** the small process of each game no longer loads the settings. With 32 games at once that adds up.
- **Tests:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Fixed
- **New window and server mode:** answering “Yes” to end a running server mode did nothing but claim it had ended. Now it really ends.

## [2.0.1] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Fixed – Qt
- **The new window (Qt) hangs far less often:** background work now steps aside while the window draws.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Added – Year in review
- **Your PC's personnel file:** the *Year in review* button on the statistics page opens a file with five pages: Time card, Shifts, Duties, Awards, Reference. Every page can be saved as a picture.
- **Only what is proven:** it counts recorded runs and the unlock times from Steam, estimates nothing and says from which day on there are data. On the first start it reads older runs from the program's own log. With several Steam accounts it leaves that out, because the log does not say whose run it was.
- **Six options:** for example the number of games on the list, hiding game names, or plain sentences instead of the wink.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Fixed – Cache list
- A click on *Tag names* or *Workshop names and versions* in the cache list shows what the cache is for again, instead of nothing.
- **Tests:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Fixed – The window stays on its monitor
- **After an update while minimized:** a small window could open on the main monitor afterwards. It is now put in its place before it is minimized.
- **Moved or hidden:** a maximized window that was moved to another monitor with Win + Shift + arrow key opens there next time, and a window hidden next to the clock keeps its latest place.
- **Tests:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Fixed – Playtime is counted once
- **After a stop or a pause:** a run is no longer added to hours that Steam has already updated. Before, such games were taken for finished and left out at the next start, until the program was restarted.
- **Tests:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Changed – A tidy new window with zoom
- **Every job has its own menu entry:** *Playtime*, *Achievements* and *Free Packages* now stand side by side, sorted under *Idling*, *Games* and *Results*. The menu shows its names and how many games run.
- **A switch is a switch:** a click on *Achievements* no longer leaves the old playtime list standing while the program is busy. The search boxes stand above their columns again.
- **Zoom:** make the lists larger or smaller with the buttons next to the search, Ctrl + mouse wheel or Ctrl + and Ctrl − (70–250 %). The whole window can be enlarged as well (80–200 %, after a restart).
- **Settings like in Windows:** compact, in the middle and sorted into five areas instead of stretched across the whole screen. Updates have their own page.
- **Tests:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### New – Row numbers in every game list
- **Numbers on the far left:** the *Playtime* and *Achievements* lists now count their rows, as Free Packages already did: plain numbers that show which place of the list you are looking at while scrolling. They start at 1 again after every new order, tab or search.
- **Only a guide:** the numbers sort nothing; the order still comes from the menu. A click on “#” changes nothing, and the search box above it in Free Packages, which was of no use, is gone.
- **Can be switched off:** new option in the settings of both windows, saved as `row_numbers` in `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).

- **Tests:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Fixed – The new window is smooth and shows its lists
- **Filters show their games again:** *Open*, *Done* and the other filters in Achievements stayed empty when clicked. *Free Packages*, the storage manager and the market had the same fault. A change now takes a few hundredths of a second.
- **Scrolling rebuilt:** one glide that follows the wheel at once and never takes longer when the program is busy. Touchpads and free-spinning wheels glide too. Rows are drawn once and then only moved.
- **Pictures are there before you are:** saved pictures of the whole library are read into memory after the start. Missing ones are fetched quietly from Steam.
- **Playtime and Achievements switch at once,** and a slow answer from Steam after a failed game no longer holds up the window.
- **Adjustable:** feel of the glide, drawn rows, reading ahead, fetching ahead and memory for pictures (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` in `config.json`).
- **Tests:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Fixed – Small windows
- **New window:** in a narrow window the rows of buttons continue on a second line, the filter panel folds away, and game names stay readable instead of shrinking to three letters.
- **Classic window:** the status line at the bottom and the buttons of the SteamDB import were pushed out of the picture and are visible again. Rows of buttons continue on a second line, and the filters of *Free Packages* fold to one line in a low window (a click on the title opens them).
- **Command line and server:** changed family and target settings are also noticed while the library is loading.
- **Tests:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Changed – New window (Qt)
- **Smooth and modern:** the program opens with a new window. Lists scroll smoothly and stop on whole rows, and it looks the same on Windows, macOS and Linux. Every page and every option has moved over.
- **Designs and running light:** ready-made designs or your own colours, and a coloured light that runs around the window, the cards or the table. All of it is adjustable and can be switched off.
- **No graphics overlay:** the window draws without Direct3D and OpenGL, so MSI Afterburner and RivaTuner stay out of it.
- **The classic window stays for now:** *Classic window* at the bottom left restarts the program with it, *New window (Qt)* in its settings leads back. Running games keep running.
- **Good to know:** the download is larger because Qt comes with it. Where the new window cannot open (for example on macOS before 14), the classic one opens by itself.
- **Fixed – after a pause:** when the program had paused because you were playing, another device was in use or a schedule said so, the paused games ended again right after the restart and dropped out of the run. Now they carry on.
- **Tests:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Fixed – Restart after an update
- **The window can be used at once:** the store catalog and the price list are read in the background. Before, the program could show “not responding” for about ten seconds after the start.
- **Running games are no longer shown as stopped:** until the new version has taken them over, it says “being taken over”. *Start* stays locked that long, so no game runs twice.
- **Right monitor:** a maximized window opens on the monitor it was on, not on the main one.
- **Tests:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Added – Command line & server mode
- **Type instead of click:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` and more control the running program, with `--json` and exit codes for scripts.
- **Server mode:** `steam-idle serve` runs without any window, with the same settings, schedules, pauses, phone remote and AI access. It waits for Steam, pauses when Steam is gone and stops cleanly.
- **Docker image:** `ghcr.io/rheinwolf/steam-idle-automation:server` with Steam and a browser window for signing in. You sign in yourself. Signing in and idling in the container are not tested with a real account yet.
- **Adjustable:** new settings group *Command line & server mode* (`cli_*`, `server_*` in `config.json`). Achievements need `--yes` every time.
- **Tests:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Fixed – Mouse wheel scrolled two windows at once
- **Only the window under the mouse scrolls:** with the *Settings* tab open, turning the mouse wheel in a second window (savegames, achievements, lists, any dialog) also scrolled the settings page behind it. The settings page listened to every wheel event of the whole program. Now it only scrolls when the mouse is over the page itself; a text box or list inside the page that can still scroll keeps the wheel, and a drop-down list or number box no longer moves the page while its value changes.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Fixed – Window froze on "Check for updates"
- **No more freeze:** when Windows does not let the program write into its own folder (typically an installation for all users in Program Files), *Check for updates* – and the automatic check every 6 hours – froze the whole window as soon as a new version was found. The idling games went on in the background until the program was closed. The cause was the write test of the built-in updater: Windows answers "access denied", and Python's temporary-file function reads that as "this name is taken" and tries the next name – up to about two billion times. The test now writes one plain probe file and answers at once.
- **Important for 1.3.8–1.4.3:** install 1.4.4 once with the `…-Windows-Setup.exe` from the release page; the update window of the old version would freeze again.
- **Tests:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).

## [1.4.1] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Added – The program speaks 17 languages
- **15 new languages:** French, Spanish, Italian, Portuguese (Brazil), Dutch, Polish, Russian, Ukrainian, Turkish, Japanese, Chinese (Simplified), Chinese (Traditional), Korean, Arabic and Hindi join English and German – all of the program's roughly 1,530 texts, with the same placeholders (a test checks every one).
- **Follows the system language:** *Settings → Language* starts on *Auto / System* (recommended). The program then uses the Windows display language (on macOS/Linux the system locale) and falls back to English if that language is not one of the 17. Any language can also be picked by hand; `config.json` keeps it as `language` (empty = automatic). A change applies after a restart, and the program says so.
- **Numbers and Steam texts match:** languages that write 1,5 get a decimal comma, and Steam pages and achievement names are requested in the chosen language (Hindi uses English, because Steam has no Hindi).
- Arabic is shown left to right, because Tkinter has no right-to-left layout. The Flutter program still speaks English and German.
- **Tests:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).

## [1.3.1] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

No individual changes – see the [shared change log](../CHANGELOG.md).
- **Tests:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Added – Cache the whole Steam catalog, caches in a folder of their own
- **Whole Steam catalog (optional, off by default):** *Settings → Cache the whole Steam catalog* loads the app list and the achievement counts of **every app on Steam** (Web API key + SteamID64) and runs the Steam-profile check ("Steam is learning about this game") for every game with achievements – your own games first. A new game is then already known when it arrives. Saved, sorted 0 to ∞, in `steam_catalog.json`.
- **Update or rebuild:** *Update catalog* only asks for new and changed apps (also automatically once a day); *Rebuild catalog …* deletes `steam_catalog.json` and `profile_features_cache.json` after a question and starts from zero. The first full profile check takes about two days in the background (one store page every 2.5 seconds), after that only new games are added.
- **Free Packages** reuses the catalog's achievement counts and no longer asks Steam for them.
- **Cache folder:** every cache now lives in a folder of its own, apart from settings and progress – default `<data folder>\cache`, any other folder can be chosen in the settings. Existing caches move there once, nothing is overwritten or loaded again; app updates never touch them. Both programs use the same folder (`config.json` key `cache_dir`).
- **Tests:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Added – Native Windows ARM64 downloads
- **Windows ARM64:** new downloads for ARM laptops (e.g. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. The window runs as native ARM64 code instead of in Windows' x64 emulation.
- **Steam part stays x64:** Valve ships the Steam library (`steam_api64.dll`) for x64 only, and an ARM64 program cannot load it. So the small per-game worker stays x64 and runs in Windows' emulation, just like Steam itself on ARM laptops. It ships inside the ARM64 download as `steam_worker_x64.exe`.
- **Updates stay ARM64:** the ARM64 version only updates to ARM64 files, the x64 version never picks them.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Changed – Every JSON file is readable and sorted
- **Sorted A to Z, 0 to infinity:** every data file the program writes (settings, finished-games lists, Steam-profile check, store caches, prices …) now lists its entries in reading order: names alphabetically, AppIDs by value (9 before 10 before 100). A newly checked game is filed in its place instead of being appended at the end.
- **Readable everywhere:** all JSON files now use the readable layout with one entry per line, none is one endless line any more. The log file stays as it is.
- **Order that means something stays:** lists whose order matters (collection rules, search order, timelines) keep it. AppID lists (exclusion list, extra AppIDs, pause exceptions) are saved sorted.
- **Same in both apps:** Python and Flutter write the very same file. Existing files are sorted the next time they are saved.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Added – Every release has a package
- **Packages for every release:** the *Record a deployment* workflow now also checks that the version has its package on ghcr.io. If it is missing, it builds it once from that version's tag and publishes it. Only 0.0.3 was missing; every other release already had one.
- **Deployments for every release:** all 111 releases, from 0.0.3 to 1.1.4, are now recorded as GitHub deployments that link to their release page.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Changed – Windows .exe files no longer look like malware to Microsoft Defender
- **Own bootloader:** Microsoft Defender's machine learning called the v1.1.4 Portable a "Trojan" – a false alarm. The cause is the ready-made PyInstaller bootloader (the small unpacker at the start of the .exe), which thousands of malware samples share byte for byte. Every release now compiles its own bootloader from source, and a check stops the release if the stock one slips back in.
- **File details:** every Windows .exe now names its publisher (Rheinwolf), product, version and copyright (right-click → *Properties* → *Details*).
- **FAQ:** what to do when Defender or another virus scanner reports the program.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Added – Complete roadmap, every release becomes a deployment
- **Roadmap complete again:** the roadmap in the README (English and all 16 translations) lists every released version again, from 0.0.2 to 1.1.4. A new test makes sure no version can be released without its roadmap row.
- **Deployments:** every finished release is now recorded as a GitHub deployment (environment *release*) that links to its release page – only once all files are uploaded. Older versions can be recorded with the new *Record a deployment* workflow.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Added – Steam-profile check: explained in the settings + start over
- **The settings show the check:** under *Like the Steam profile* a live line says how far it is (e.g. *1,514 of 2,600 games checked – running, at most about 45 min left*; when done: how many count, how many Steam leaves out, how many have no store page), plus a plain explanation why the number starts as an estimate and gets exact game by game.
- **Start check over …** (asks first) deletes `profile_features_cache.json` completely, including its backup, and checks every game again – for when the number looks wrong or the check stopped with errors. A check that is still running stops and cannot write the old file back.
- **Fixed – Steam-profile number too high:** the shortcuts "more than 100 achievements" and "Steam Trading Cards" counted as "counts on the profile" – wrong for older games ("18+": 5,000 achievements, "Deuterium Wars": cards, both left out by Steam). Every game's store page is now read; old caches forget their "counts" answers once and check them again.
- **Tests:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Added – Keep running next to the clock + window memory
- **What the X does:** *Settings → Extras → Window X button*: ask every time, keep running next to the clock, or quit. The question has *Remember my choice*.
- **Icon next to the clock (notification area):** left click = small overview in the app's colours (Playtime, Achievements, Free Packages with status, progress bar, numbers and time left), double click = open window, right click = menu with the status, *Open window*, start/stop Playtime and Achievements and *Quit*. The tooltip shows a one-line summary. Optional: the minimize button hides there too. Talks to Windows directly, no extra packages.
- **Window memory:** monitor, position, size and maximized/fullscreen (**F11**) come back at the next start. If that monitor is gone, the window opens on the main monitor instead of off-screen.
- **Autostart *minimized*** goes next to the clock when the icon is in use.
- **Tests:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Fixed – *Connect Claude Desktop* with newer Claude Desktop versions
- **Right file again:** newer Claude Desktop versions moved their data to `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. The button still wrote into the old folder, where only a "moved" note is left, so Claude never saw the program. It now finds the new folder (directly or through the note) and writes there; once Claude has moved, the old folders are left alone.
- **"Connected" tells the truth:** an old entry in a folder Claude no longer reads no longer counts as connected.
- 🔒 Still only files named `claude_desktop_config.json`, in a `Claude` folder or in a `claude_<id>` folder directly inside `Claude-Data`. From the note only the folder name is taken, never a path.
- **Tests:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Added – AI assistants (MCP)
- **AI assistants (MCP):** The program speaks **MCP** (Model Context Protocol), the open standard that Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio and many more understand. One interface for every AI – none of them needs its own.
- *Settings → AI assistants (MCP) → Allow AI assistants.* Click **Connect Claude Desktop** – or **Other AI apps…**, pick your app and copy the text it shows.
- **Always (read-only):** status of all three modes with time left · search the big lists (thousands of games) by name, state, progress, hours or open achievements · statistics of a list · find one game everywhere · the log (secrets filtered) · events (run finished, target reached, packages added) · this manual in 17 languages.
- **Only with *Allow control*:** start/stop Playtime, Achievements and Free Packages · reload the library · games at once · start/stop one game. Achievements additionally need a *yes* from you in the chat: the AI must ask first.
- 🔒 Listens on **127.0.0.1 only** – nothing on your network or the internet can reach it. Needs its **own key** (not the phone code). 10 wrong keys lock it for a minute. Never hands out the Steam Web API key, login cookies, the phone code or its secret. Log lines are filtered.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Added – Achievement count like the Steam profile
- **Two counts, each can be switched on or off:** *Whole library* adds up every achievement of every game you own (as before). *Like the Steam profile* leaves out the games whose store page says "Steam is learning about this game" – Steam does not count them in the profile's achievement and completed-games numbers, which is why the profile showed fewer. Both switches sit in the Settings next to *Natural unlocking*; *Why two numbers?* explains it in detail.
- **How the app finds out:** more than 100 achievements or Steam Trading Cards always count; otherwise the store page is read once (one page every 2 seconds, so Steam never blocks) and remembered in `profile_features_cache.json` (shared by both programs).
- **Tests:** 9 new tests (`test_profile_features.py`), 579 in total.

## [1.0.8] – 2026-12-20

### Added – Combined target: paid games by price, everything else by playtime
- **New target mode *Combined*:** games with a price idle until their price per hour goal (for example 0.00 €/h), while free games, free licenses, apps, tools and games without a price idle until the fixed target playtime – both in one run.
- **Safe start:** while the prices are still loading nothing starts; with a target playtime of 0 only games with a price are idled.
- **Change the target during a run:** switching between fixed playtime, endless, price per hour and combined (or changing hours or the €/h goal) while Playtime runs now asks first. After a yes the queue is rebuilt and running games whose time left changes restart at once with the new time left – the time they already ran counts.
- **Tests:** 6 new tests (`test_price_target.py`, `test_live_retarget.py`), 570 in total.

## [1.0.7] – 2026-12-20

### Added – Total ETA for all three modes
- **One finish time for everything:** A new *Total ETA (all modes)* strip at the top of the Overview tells you how long it takes until Free Packages has claimed everything, every achievement is unlocked and every game has reached its target hours. The modes run side by side, so it is not the sum of the three ETAs but the moment the slowest mode is done – the *bottleneck*, named right next to the date.
- **Parallel on purpose:** claimed games arrive at the measured Free Packages speed, a game with achievements is unlocked first and idled afterwards, Achievements and Playtime keep their own limits and share Steam's 32 places. Your daily rhythm turns the running time into a real date. With nothing running it previews the Free Packages steps you ticked. Hover it for the step-by-step calculation.
- **Tests:** 13 new tests (`test_total_eta.py`, cases shared with the Flutter program), 564 in total.

## [1.0.6] – 2026-12-20

### Changed – the Settings page uses the width of big screens
- **Up to three columns:** in a wide window (from about 2100 px, e.g. a 32" screen in full screen) the Settings tab shows its groups in three columns, from about 1300 px in two, below that in one as before. Which group sits in which column is fixed, so nothing jumps around.
- **Rows wrap instead of being cut off:** rows of buttons and fields that no longer fit into a narrower column continue on the next line, and long hint texts wrap to the column width.
- **Tests:** 3 new tests (`test_settings_layout.py`), 551 in total.

## [1.0.5] – 2026-12-19

### Fixed – "session expired" although you were logged in
- **No more false "session expired":** after about 30 claims in a few minutes Steam answered the next ones by sending them to its login page – while the login itself was fine (the check said *logged in* every time). The app took that for an expired session, renewed it again and again and finally asked for new cookies. Now it checks the login: logged in, yet sent to the login page = Steam's activation limit, so the normal cooldown starts and the session is left alone.

### Changed – Free Packages only claims packages
- **No more automatic pipeline:** *Start* in Free Packages now only claims packages – with cooldown and, if switched on, the endless loop that fetches the next packages after the cooldown. The switches *Reload library*, *Unlock achievements* and *Idle playtime* are gone: Achievements and Playtime are started on their own tabs, and Free Packages no longer takes them over. Old settings are switched off automatically.
- **Tests:** 7 new tests (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 in total.

## [1.0.4] – 2026-12-19

### Fixed – Each release contains exactly its own version
- **Release builds the right commit:** every build job of a release now checks out exactly the commit that started it. Before, a job took whatever `main` pointed to when it started, so a pull request merged during a build could end up under the previous version number, or a version was skipped (v1.0.0 got no downloads this way).
- **Tests:** 3 new tests (`test_release_workflow.py`), 541 in total.

## [1.0.3] – 2026-12-19

### Fixed – packages are added in the order the list shows
- **The visible top is taken first:** with *Store scan: newest* and the list sorted by achievements, the claimer took the newest titles (often without a known achievement count, so far down the list) while the top of the list never moved. It now takes packages exactly in the order the list shows: the title at the top is checked, added and leaves the *Open* list, then the next one moves up.
- **Tests:** 3 new tests (`test_claim_follows_view.py`), 538 in total.

## [1.0.2] – 2026-12-19

### Fixed – Crash-safe saving, both programs at once
- **No more lost or half-written files:** every data file (settings, finished games, free-package history, caches, phone remote certificate …) is written to a temporary file with a unique name, checked and only then swapped in. A crash, power cut or full disk keeps the previous version.
- **Automatic repair:** the last good version stays as `<file>.bak`. A damaged file is restored from it on start, the damaged one is kept as `<file>.corrupt`, and the program tells you.
- **Python and Flutter at the same time:** saving writes only the settings you changed and keeps what the other program changed meanwhile (same setting: the later save wins); finished-games lists are merged.
- **Failed saves are shown:** a full disk or missing write access now gives a clear message instead of failing silently.
- **More secrets hidden in the log:** the phone remote token and pairing code and the IsThereAnyDeal key are masked too.
- **Release only with green tests:** a release is built only after all Python and Flutter tests have passed.
- **Docs:** README intro, banner and headings corrected in all 17 languages; wiki *Data and privacy* explains safe saving.
- **Tests:** 35 new tests (safe saving, settings compatibility with the Flutter program using shared test data, interface texts, Setup AppIds), 535 in total.

## [1.0.1] – 2026-12-19

### Changed – Design Alpha: list of copied files instead of the spinner
- **Design Alpha Setup – live file list:** on the Installing page the Design Alpha Setup now shows every file it has just copied, in a list that scrolls along, with a counter (*123 files copied*). The circling comet is gone. The normal Setup is unchanged.
- **Tests:** Setup tests updated, 500 in total.

## [1.0.0] – 2026-12-19

### Fixed – Early Access was not recognised, a wrong cooldown
- **Early Access is recognised now:** 0.9.8 still wrote "no free SubID" for Idle Medieval Tavern. The reason: every Steam store page carries a style rule that mentions the buy box, even when the page has no buy box at all, and the check took it for one. Only a real buy box counts now, so the list says *Early Access without a buy option – no longer sold to new players*. When `/api/appdetails` knows nothing about an app (delisted games), the store page itself is read too instead of "no store page for your account".
- **Closed playtests:** Gridiron, NightSpawn and similar pages only offer *Request access* – the list now says *closed playtest – only via "Request access" on the store page*.
- **Steam decides about the limit, not our counter:** the own counter (about 30 per 90 minutes) only guesses Steam's limit; manual adds and the other app can make it run ahead (it showed 32/30 while adding by hand still worked). When it says "full", the next package is tried anyway: if Steam accepts it, Steam decides from then on until it reports the limit itself; only then the cooldown starts.
- **Tests:** 8 new tests (`test_store_page_reason_real.py`), 500 in total.

## [0.9.9] – 2026-12-19

### Changed – Smarter Setup, optional new look
- **Running program is closed first:** before installing, the Windows Setup checks whether the program is running from its installation folder and asks whether to close it. It closes it gently first (like clicking the X, so idling stops cleanly), and firmly if it is still running after 6 seconds. Portable copies elsewhere keep running.
- **Desktop shortcut on update:** an update now shows the checkbox *Keep the desktop shortcut*, ticked when the shortcut is on your desktop. Untick it and the shortcut is removed. The combo Setup does the same for both programs.
- **Design Alpha:** an extra Setup `…-Setup-Design-Alpha.exe` in a new dark look (background picture, Welcome page, fade-in, animation while installing). It installs exactly the same program.
- **Tests:** 5 new Setup tests (`test_combo_installer.py`), 492 in total; the Windows dry run now also checks closing and the shortcut.

## [0.9.8] – 2026-12-19

### Changed – A clear reason for every title without a free licence
- **Clear reasons instead of "no free SubID":** when a store page offers nothing to add, the list now says why: *costs money (17,49€, -75%)* for games that are only discounted or in a free weekend, *Early Access without a buy option – no longer sold to new players*, *removed from sale*, *not released yet (coming soon)*, *free to play only through the Steam client* or *no buy option on the store page – delisted or not sold in your region*. Paid titles land in the *costs money* group and are checked again after a week. Entries skipped before keep their old text until you use *Retry skipped*.
- **Tests:** 10 new tests (`test_no_free_sub_reason.py`), 487 in total.

## [0.9.7] – 2026-12-19

### Fixed – Counters while searching, windows on the right monitor
- **Counters while the search runs:** *Loaded / Total* shows Steam's total with a *~* until every page is loaded (Steam only estimates it), and *open* counts only titles that are already loaded – the same number as the *Open* tab, e.g. *10,530 open · ~13,104 not loaded yet*. Before, titles not loaded yet counted as open (23,634 instead of 10,530). The progress line reads *Loaded: 11,600 / ~24,704*.
- **Windows open on the right monitor:** extra windows (Reload dialog, history, licence clean-up …) and message boxes open centred over the program window, on the same monitor. Before, Windows put them top left on the main monitor – with the program full screen on a second monitor that looked like a crash.
- **Tests:** 8 new tests (`test_dialog_place_and_counts.py`), 477 in total.

## [0.9.6] – 2026-12-19

### Changed – Retry protected achievements
- **Retry button moved:** *Retry protected* no longer sits between the Achievements tabs like an extra tab. It only appears on the *Checked – protected* tab, set apart and without a number: *🔁 Retry ▾* opens a menu with *All protected titles (n)*. A single title goes back to *Open* with a right-click › *🔁 Retry this protected title*.
- **Tests:** 4 new tests (`test_retry_protected_menu.py`), 469 in total.

## [0.9.5] – 2026-12-19

### Changed – Free Packages cache is readable
- **Readable cache files:** `free_cache.json` (Free Packages search) and `appdetails_cache.json` (prices, base games) are now saved as a tidy list: indented, one entry per line, instead of one endless line. You can open them in any text editor and scroll down. Existing files turn readable the next time they are saved (any search or *🔄 Reload*). The program reads both layouts.
- **Tests:** 3 new tests (`test_readable_json.py`), 465 in total.

## [0.9.4] – 2026-12-19

### Added – Retry protected achievements, a real Free Packages reload, row highlight
- **Retry protected:** the Achievements tabs have a new button *🔁 Retry protected (n)*, like *Retry skipped* in Free Packages. It sends every title from *Checked – protected* back to *Open*, and the next Achievements run checks it again against Steam's current list. Achievements that Steam marks as protected (server-only) still cannot be unlocked by any tool – a retry helps when a game was updated or something failed before.
- **🔄 Reload really starts from zero:** a short dialog asks what to wipe: the search cache (list, total, achievement counts), the App-details cache (prices, base games), automatic skips (costs money, base game missing, no free package …) and, if you want, your own manual skips. The choice is remembered. Titles already added always stay. The counters start at 0 and grow again while the whole Store is searched. *⚡ Load ALL* in contrast keeps everything and only continues where the last search stopped.
- **Row highlight goes away:** clicking anywhere outside a list (above it, on a button, in another list) or on an empty part of the list now removes the highlighted row. Picking an entry from a right-click menu keeps it.
- **Update errors shown again:** if downloading an update failed, the window now shows Steam Idle Automation's error message instead of crashing silently.
- **Tests:** 12 new tests (`test_retry_protected_reload.py`), 462 in total.

## [0.9.3] – 2026-12-19

### Fixed – Free Packages: free base games, paid games, retry button
- **Free base game first:** when a DLC needs a base game that is free itself (free to play or a -100 % giveaway), the program adds the base game first and then the DLC, instead of skipping the DLC for good. Some free-to-play games (e.g. *Simutrans*) can only be added in the Steam client – then the DLC says so, and right-click › *Add base game in Steam (client)* opens Steam's install window (just close it, the game stays in your library).
- **Skips come back by themselves:** DLCs waiting for a base game return to *Open* as soon as you own the base game.
- **Paid games are no longer tried:** Steam's "free" search also lists games in a free weekend or trial (e.g. *Battlefield 6* for 17,49 €). They are now skipped as *Costs money* before the program even looks for a licence.
- **Retry button fixed:** *Retry skipped ▾* opens a menu: all skipped packages (except already owned and manually skipped ones) or one kind of skip, each with its count. Before, it only took back "rejected" packages, so it seemed to do nothing. "Costs money" skips are checked again after a week.
- **Tests:** 13 new tests (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Fixed – DLC and mods without their base game
- **Base game detected properly:** community mods (e.g. *Turok 2: Rok Match*) are now checked too – Steam's store data names no base game for them, so the program reads it from the store page. When Steam's app-details service is busy (about 200 requests per 5 minutes), the store page is asked instead, so a DLC no longer slips through.
- **A bare HTTP 500 is no longer a "possible cooldown":** Steam refuses a DLC without its base game with an empty HTTP 500. The program now checks the store right away; if the base game is missing, the package is skipped for good (*needs the base game … – Steam refused the claim*) and does not count towards the cooldown guess. If Steam sends its own sentence, it is shown word for word.
- **Skipped stays skipped:** packages saved as skipped no longer show up at the top of the *Open* tab with an old *Error* label after *Retry all rejected*. Claiming a single package by hand uses the same checks.
- **Tests:** 13 new tests (`test_dlc_base_game.py`), 437 in total.

## [0.9.1] – 2026-12-19

### Added – Start with the PC and carry on after a restart
- **Autostart:** *Settings › Start with the PC* adds a sign-in entry for this edition (Windows registry *Run*, Linux autostart folder, macOS LaunchAgent; no administrator rights). Options: *then carry on idling* (on) waits until Steam runs plus a grace time (60 s, adjustable) and restarts Playtime and/or Achievements if they were running before the restart; *minimized* (on). The Stop button clears the note (`resume.json`, shared by both editions); closing the window does not, so a power cut or a Windows update restart no longer ends a long idle run.
- **Tests:** 13 new tests (`test_autostart.py`), 424 in total.

## [0.9.0] – 2026-12-19

### Docs – Complete wiki
- **12 wiki pages in 17 languages:** installation, getting started, playtime, achievements, Free Packages, extra tools, phone remote, settings reference (every setting with its default), data and privacy, FAQ and troubleshooting, developer guide.
- **Always current:** every change to a feature or setting updates the wiki in the same pull request; a new test (`tests/test_wiki.py`) checks that every page exists in all languages and that wiki links work.
- **Nothing changes in the program itself.**

## [0.8.9] – 2026-12-19

### Fixed – Free Packages keep going after an internet outage
- **No more false errors:** when the internet drops, packages are no longer marked as failed ("store page network error"). The program notices that Steam cannot be reached at all, shows "📡 No internet 0:12:34" and waits.
- **Resumes by itself:** it checks every 10–60 seconds and continues with the same package as soon as the connection is back; the log says when it went and when it came back. An outage no longer counts as a Steam rejection, so it can neither fake a cooldown nor auto-skip good packages.
- **Store scan:** an outage no longer uses up the scan's retry budget – the scan pauses and resumes where it stopped.
- **Tests:** 10 new tests (`test_offline_resume.py`), 406 in total.

## [0.8.8] – 2026-12-19

### Docs – Wiki taken back for now
- **Came too early:** the wiki from v0.8.7 is out again for the moment, so that v0.8.9 can come first. It returns complete in v0.9.0.
- **Nothing changes in the program itself.**

## [0.8.7] – 2026-12-19

### Docs – Complete wiki
- **12 wiki pages in 17 languages:** installation, getting started, playtime, achievements, Free Packages, extra tools, phone remote, settings reference (every setting with its default), data and privacy, FAQ and troubleshooting, developer guide.
- **Always current:** every change to a feature or setting updates the wiki in the same pull request; a new test (`tests/test_wiki.py`) checks that every page exists in all languages and that wiki links work.
- **Nothing changes in the program itself.**

## [0.8.6] – 2026-12-19

### Docs – Community standards and wiki
- **Community files:** new Code of Conduct, contributing guide, security policy (how to report a vulnerability privately), accessibility statement and support page – all in 17 languages.
- **GitHub templates:** forms for bug reports and feature requests, a link for private security reports and a pull request checklist.
- **Wiki:** home page, installation and FAQ in 17 languages; the pages live in `docs/wiki/` and are copied into the GitHub wiki automatically on every push.
- **Nothing changes in the program itself.**

## [0.8.5] – 2026-12-19

### Added – Statistics dashboard
- **New Statistics page:** titles, played vs. never started, total playtime, average and median per played game, a playtime distribution chart and your most played games. Achievements: unlocked of total, perfect games, started games and average completion.
- **Account value like SteamDB:** the value of your library at regular price, current price and lowest price ever (IsThereAnyDeal key), the value of games you never played, your overall price per hour, how many games already round to 0.00 €/h and two lists: most expensive hours and games almost at 0.00 €/h. *Load prices* fetches store prices without an API key; own prices always win.
- **Tests:** 6 new tests (`test_stats_dashboard.py`), 396 in total.

## [0.8.4] – 2026-12-19

### Security – Safer updates and phone remote
- **Verified updates:** the built-in updater only downloads from GitHub over HTTPS, checks the SHA-256 checksum GitHub publishes for every release file and refuses a file that does not match – before the Setup starts with admin rights. Downloads now go into a fresh private temp folder, and a file name can no longer point outside it.
- **Phone remote:** error answers no longer contain internal error text (it could reveal folder names on the PC), and the list of wrong-code attempts is capped so many guessing addresses cannot fill the memory.
- **Code scan checked:** all 118 findings of GitHub's code scanning (CodeQL) were reviewed. They are false alarms: the "uncontrolled" paths come from your own settings, environment variables, tests and build scripts, and programs are always started without a shell. The one worth hardening was fixed: the Linux AppImage location is only trusted if it really points to an `.AppImage` file.
- **Tests:** 6 new tests for the update download (wrong checksum, foreign hosts, redirects, unsafe file names).

## [0.8.3] – 2026-12-19

### Added – Idle target "price per hour"
- **New target per game:** instead of one fixed target playtime, each game can run until its price per hour reaches a goal (Settings › Target). Default goal 0.00 €: the game runs until price ÷ hours rounds to 0.00 € (below 0.005 €), e.g. 0.49 € → 98 h, 1.79 € → 358 h. An optional upper limit stops expensive games from needing thousands of hours. Free games and games without a price are left out.
- **Four price sources:** normal Steam price (default), current price with sale, lowest Steam price ever (IsThereAnyDeal, needs your own free key; without one the normal price is used) or only your own prices. Store prices come without an API key and are cached for a day in `prices_cache.json`.
- **Own prices:** right click a game › *Set my own price* or import a CSV (`AppID;price` or `name;price`). An own price always wins and is saved in `own_prices.json`, shared by both apps. The overview shows each game's own target (e.g. 12.3 / 98).
- **Tests:** 8 new tests (`test_price_target.py`), 384 in total.

## [0.8.2] – 2026-12-19

### Security – Certificates from proven libraries
- **No cryptography of our own any more:** the phone remote's key and certificate are now made by the `cryptography` package (OpenSSL) instead of our own curve maths.
- **Nothing changes for you:** same files, paired phones keep working, the fingerprint only changes when a new certificate is due anyway.
- **Running from source:** `start.bat` / `start.sh` install `cryptography` by themselves if it is missing; without it the remote runs unencrypted and says so in the log.
- **Tests:** certificate tests rewritten (checked with OpenSSL), 376 in total.

## [0.8.1] – 2026-12-19

### Changed – Smarter time estimates (ETA)
- **Free Packages in stages:** the estimate now splits the open list into expected claims and quick skips (learned from your runs) and starts from Steam's real limit of about 30 licenses per 90 minutes (≈ 20 per hour) instead of the app's own counter setting. Then it switches to your measured speed; recent days count more than old ones.
- **Daily rhythm:** the program learns in which hours it actually runs. The finish time is now a real calendar date instead of "if the PC never sleeps".
- **Explained on hover:** point at an ETA card to see every stage: open packages, expected claims and skips, measured speed, pure running time, your rhythm and a realistic range (from – to).
- **Playtime & Achievements:** while Free Packages is running, the card also shows how long it takes including the games still coming in. Achievements learn the start-up time and the seconds per achievement from finished games (a tiny linear model – one artificial neuron).
- **Shared learning file:** both programs now read and write the same `eta_stats.json` (version 2) and keep each other's data.
- **Tests:** 5 new tests, 376 in total.

## [0.8.0] – 2026-12-19

### Added – Optional library tidy-up, smarter free-license clean-up
- **Tidy collections (optional):** a new button in Settings builds extra Steam collections from rules you tick: main store genre, playtime (never / under 1 h / 1–10 h / over 10 h), installed on this PC, free licenses / apps, and 100 % achievements. Nothing happens by default. Your own collections and sorting are never touched: the app only writes and removes collections it created itself (marked by a name prefix). Steam has to be closed, every write makes a backup first, and *Restore backup* puts it back.
- **Free-license clean-up knows what a package is:** new *Type* column (game, demo, DLC, software, other) and *Achievements* column, read from the Steam store and cached for 30 days, plus a type filter, e.g. *Demo* only.
- **Games with achievements are protected:** *Protect games with achievements* is on by default. Such licenses are greyed out, cannot be selected and are left out of a removal, so free games with achievements stay while demos can go.
- **Tests:** 12 new tests (`test_collections_tidy.py, test_license_cleanup.py`), 371 in total.

## [0.7.9] – 2026-12-19

### Fixed – Hours of running games shown too high
- **Hours of running games:** while a game was idling, the overview added the whole run time on top of Steam's number. But the library is refreshed every few minutes, and Steam's number already contains part of the run – so the run was counted twice. A game showed e.g. 30.8 / 26 h while it really had 25.9 h, and it looked as if the target stop did not work. The stop itself was always right (each game runs only until target + 6 min). Now the list shows *hours at start + time run* (Steam's number wins only when it is higher).
- **Tests:** 3 new tests (`test_live_hours.py`), 348 in total.

## [0.7.8] – 2026-12-19

### Added – Savegame manager
- **Savegames:** a new button in Settings lists every game with Steam Cloud saves on this PC (files, size, last change). Back up selected games or all of them as ZIP files into a backup folder of your choice, keep the newest N per game, and restore any backup. To move saves to another PC, copy the backup folder, choose it there and restore. Both apps use the same ZIP format.
- **Safe restore:** before every restore the current files are backed up first (these safety copies are never pruned), files not in the backup are left alone, unsafe paths in a ZIP are refused, and the app warns when Steam is still running.
- **Fixed:** the *Open* button next to the data folder showed the disk-space button's text since v0.7.6.
- **Tests:** 12 new tests (`test_savegames.py`), 345 in total.

## [0.7.7] – 2026-12-19

### Security – Encrypted phone remote
- **HTTPS with the PC's own certificate:** the phone remote now runs encrypted (TLS). The program makes its own certificate on first start; both programs share it (`remote_tls_cert.pem` next to `config.json`).
- **Pinning:** the QR code carries the certificate's fingerprint. The phone app accepts only that certificate, so nobody on the same Wi-Fi can listen in or pretend to be your PC. *Settings → Phone remote* shows the fingerprint.
- **New certificate – you choose:** *never*, *at every program start* (default) or *every X days/weeks*. Paired phones take the new one over by themselves, secured by a secret from the QR code – no new scan needed.
- **Browser:** the web remote shows a one-time warning per certificate (self-made, not from an authority); that is expected. Encryption can be switched off.
- **Tests:** 11 new tests, 344 in total.

## [0.7.6] – 2026-12-19

### Added – Disk space and installs
- **Disk space & installs:** a new button in Settings opens a window with every Steam library folder (free space and a fill bar), every installed game by size with last played date, an *Open folder* and an *Uninstall in Steam* button (Steam does the uninstalling).
- **Leftovers:** shader cache and workshop files of games that are no longer installed, plus abandoned downloads and temp folders, with their sizes. Selected leftovers go to the recycle bin only (Windows Recycle Bin, macOS Trash, Linux trash) – never deleted for good, and never a game folder.
- **Tests:** 7 new tests (`test_storage.py`), 333 in total.

## [0.7.5] – 2026-12-19

### Added – Wishlist and deal alarm
- **Wishlist:** a new *Wishlist …* button on the Free Packages tab shows your Steam wishlist with today's prices, discounts and when each sale ends – biggest discount first. Double-click opens the store page.
- **Deal alarm:** set a minimum discount (default 50 %) and/or a price limit and how often to check (hours, 0 = off). New deals are written to the log once per price; when a sale ends the game is forgotten, so the next sale is reported again (`wishlist_alerts.json`). Works without the Free Packages login – the wishlist must be public, or a Web API key entered.
- **Tests:** 8 new tests (`test_wishlist.py`), 326 in total.

## [0.7.4] – 2026-12-19

### Added – Redeem many Steam keys at once
- **Redeem keys:** a new *Redeem keys …* button on the Free Packages tab opens a window. Paste any text (a mail, a bundle page, a list) – the app finds every Steam key in it and redeems them on your account one after another, a few seconds apart, using the Free Packages login.
- Each key shows its result (redeemed, already owned, invalid, already used, base game missing, region locked …). When Steam's hourly limit is reached the app stops and the rest stay *waiting*. The history file `keys_redeemed.json` keeps keys only shortened (`ABCDE-*****-*****`).
- **Tests:** 8 new tests (`test_key_redeem.py`), 318 in total.

## [0.7.3] – 2026-12-19

### Added – Steam's own steamclient64.dll
- **Steam's own library:** besides a game's `steam_api64.dll`, the app can now talk to Steam through the Steam client's own `steamclient64.dll` (like Steam Achievement Manager does). It always matches your Steam version and needs no installed game at all.
- *Automatic* (default) keeps using a game's `steam_api64.dll` and only switches to Steam's own library when none is found. *Always Steam's own* (Settings) uses it every time.
- **Tests:** 8 new tests (`test_steamclient.py`), 310 in total.

## [0.7.2] – 2026-12-19

### Added – Pause while you play yourself
- **Pause while you play yourself:** every 10 seconds the app looks at which Steam apps are running (Windows registry, Linux registry.vdf). When a game runs that this app did not start, Playtime, Achievements and card farming pause – their games stop and the ones cut short go back to the front of the queue with the time they already ran.
- Once your game has been closed for about 20 seconds, everything goes on by itself. Tools that always run (Wallpaper Engine, SteamVR, redistributables, Linux runtimes) do not count; add more AppIDs under *Not counted as playing*. On by default, can be switched off in Settings.
- **Tests:** 8 new tests (`test_play_detect.py`), 302 in total.

## [0.7.1] – 2026-12-19

### Added – Farm trading cards
- **Farm trading cards:** a new button *Trading cards* in the Playtime view reads your badges page on steamcommunity.com (with the login from the Free Packages tab) and lists every game that still has card drops left, fewest drops first.
- *Start farming* idles up to N of these games at once (default 4), looks at the badges page again every few minutes (default 20), stops games whose drops are used up and starts the next ones until no drops are left. Excluded games are left out; farming shares Steam's 32-game limit with the other modes.
- **Tests:** 10 new tests (`test_card_farming.py`), 294 in total.

## [0.7.0] – 2026-12-19

### Added – Clean up free licenses
- **Clean up free licenses:** a new button *Clean up free licenses …* in the Free Packages tab lists the free licenses on your Steam account that Steam lets you remove – the same list as Steam › Account › Licenses – with search and a filter *only those this app claimed*.
- Select rows, confirm, and they are removed one by one with a short pause. Nothing is removed on its own. Removed packages are not claimed again by the Free Packages run or the watcher; getting one back only works while it is still free.
- **Tests:** 6 new tests (`test_license_cleanup.py`), 289 in total.

## [0.6.9] – 2026-12-19

### Added – Watcher for limited-time giveaways
- **Watcher:** a new row in the Free Packages tab asks the Steam Store every few hours (you pick how many, 0 = off) which paid games are 100 % off right now – free to keep – and claims the new ones by itself, while the app is open. Free-to-play titles are left out.
- It respects your activation limit, skips what you own, already claimed or skipped, and only reports the finds when automatic claiming is off or you are not logged in. *Check now* runs it at once; the row shows the next and the last check. Off by default; both apps share the file free_watch.json.
- **Tests:** 7 new tests (`test_free_watch.py`), 283 in total.

## [0.6.8] – 2026-12-19

### Added – Natural achievement unlocking
- **Unlock naturally:** a new switch in the settings unlocks the most common achievements first – sorted by how many players worldwide have them – so your profile fills up the way it would for a real player instead of in the game's internal order.
- **Random pauses:** next to *Delay* there is now a *to* field. When it is larger than the delay, every pause between two achievements is a random length in between (e.g. 5–30 minutes). The preview and the confirmation say so. Both are off by default; the old behaviour stays the same.
- **Tests:** 4 new tests (`test_natural_unlock.py`), 276 in total.

## [0.6.7] – 2026-12-19

### Added – Achievement view for each game (unlock or lock single achievements)
- **Right-click a game → Show achievements:** a window lists every achievement of that game with its state, description, the date you unlocked it and how many players worldwide have it. Search and *All / Unlocked / Locked* filter included. The texts come in the language of your Steam client.
- **Unlock or lock again exactly what you select** – with a confirmation, saved on Steam right away. Locking again (like Steam Achievement Manager) also removes the unlock date. Protected 🔒 achievements (only the game's server may change them) are left out. The automatic runs still never touch achievements on their own.
- **How it works:** the worker has two new modes, `--list-achievements` and `--unlock` / `--lock` with achievement names; Steam shows the game as running for a few seconds while it reads or saves.
- **Tests:** 8 new tests (`test_achievement_view.py`), 272 in total.

## [0.6.6] – 2026-12-19

### Added – Free Packages: only giveaways, demos really off
- **Only giveaways (−100 %):** a new filter leaves out games that are always free (free to play) and keeps only limited-time giveaways – the ones you keep forever once claimed. The app asks the Steam Store right before claiming (answers cached for a week in `appdetails_cache.json`).
- **Demos really off:** with *Demos* switched off, demos that slip through Steam's search are now recognised by their store details and left out too. Both filters only hide packages and are never saved as skips, so switching them off brings everything back.
- **Tests:** 5 new tests (`test_cost_filter.py`), 264 in total.

## [0.6.4] – 2026-12-19

### Security – Steam login cookies in the Windows Credential Manager
- **No more cookies in plain text:** on Windows the two Steam cookies for Free Packages (`sessionid`, `steamLoginSecure`) now live in the Windows Credential Manager (*Control Panel › Credential Manager › Windows Credentials*, entry `SteamIdleAutomation/FreePackagesCookies`), encrypted with your Windows login. `config.json` only keeps empty fields, so a copied or synced data folder no longer carries your Steam login.
- **Moved automatically:** cookies an older version left in `config.json` are moved there at the next start and removed from the file. Both programs share the entry, so logging in once is enough. Switching *Save cookies* off deletes it. macOS and Linux keep the old behaviour for now.
- **Tests:** 7 new tests (`test_credstore.py`), 259 in total.

## [0.6.3] – 2026-12-19

### Added – Protected achievements and refund protection
- **Protected achievements are skipped:** some achievements can only be granted by the game's own server (Steam Achievement Manager calls them *protected*). The app reads them from Steam's local cache (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), no longer tries to unlock them and counts a game as finished when only protected ones are left. The list shows them as `🔒 n`.
- **Refund protection:** Steam refunds a game within 14 days of purchase with less than 2 hours played. Games the app sees for the first time are now left alone until 14 days have passed or 2 hours are reached, so idling never eats your refund window. The app remembers when it first saw each game (`first_seen.json`, shared by both programs); on the very first start every game counts as old, so nothing is held back. Free licenses don't count, and starting a game by hand still works. Setting: *Refund protection* (on), days and hours adjustable.
- **Tests:** 8 new tests (`test_refund_protected.py`), 252 in total.

## [0.6.2] – 2026-12-19

### Added – Free Packages: checks before claiming
- **Owned games straight from your Steam account:** one request to Steam (`/dynamicstore/userdata`) lists every app and package you own, plus your wishlist and ignore list. Packages you already have are no longer even tried. Setting: *Owned from Steam account* (on).
- **Pre-check:** before a claim the app asks the Steam Store whether the package is a DLC or soundtrack whose base game you don't own, or has no store page for your account (region lock, removed). Those are skipped right away and saved with the reason, so they cost none of the ~30 activations per 90 minutes. Answers are cached for a week (`appdetails_cache.json`). Setting: *Pre-check* (on).
- **New filters:** *Leave out ignored games* (on) and *Only wishlist* (off). They only hide packages and are not saved as skips, so switching them off brings everything back.
- **Tests:** 9 new tests (`test_store_userdata.py`), 244 in total.

## [0.6.1] – 2026-12-19

### Added – Portable versions for Linux and macOS
- **Linux AppImage:** every release now has `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` and `…-linux-arm64-Portable.AppImage` – one file, `chmod +x`, double-click. Nothing is installed; the `.tar.gz` and `.deb` stay as before.
- **macOS Portable ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` holds the same signed-ad-hoc `SteamIdleAutomation.app` as the `.dmg` plus a short *First Launch* note. Unzip, keep it anywhere, start it (first time: right-click → *Open*).
- **Data folder next to the AppImage:** an AppImage runs from a temporary folder that changes on every start. The program now uses the folder that holds the `.AppImage` file as its own folder, so *Data folder → Next to program* and a `libsteam_api.so` placed next to it work.
- **Checked in every pull request:** a new check builds and smoke-tests the AppImage (x86_64 + ARM64) and the macOS ZIP. 4 new tests (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Fixed – Free Packages: Steam's real limit and clear error messages
- **No more re-login loop:** HTTP 403 from Steam now means *this package is blocked for your account* (region lock or retired), not *logged out*. Before, a single such package (e.g. SubID 105502) made the app renew the login thousands of times. An emergency brake also stops the pipeline after 3 session renewals within 10 minutes.
- **Steam's real limit:** about 30 free licenses per 90 minutes, not 50 per hour. The app counts its own activations (shared by both programs) and pauses by itself before Steam refuses. Settings: *Steam limit: max. activations* and *per (min)*, 0 = off, freely adjustable. New installations start with 30 / 90; existing installations keep 50 / 60 until you change it.
- **All 84 Steam result codes:** every answer is sorted by its number first (owned, limit, base game missing, not available, temporary, account), and the note column shows Steam's message in the app language – word for word when Steam sends an error page. Packages that need a base game or are region-locked are skipped at once instead of being retried.
- **Smaller log:** past 10 MB the log file is renamed to `.1` (at most 3 old files are kept).
- **Log limits of your own choice (Log tab):** split the log at any size or never, keep any number of old parts (0 = all, the oldest goes first). A hint explains that without splitting nothing is deleted automatically and only "Clear file" frees space. "Clear file" now also removes the old parts; the log level moved from Settings to the Log tab.
- **Tests:** 21 new tests (`test_claim_limits.py`), 231 in total.

## [0.5.9] – 2026-12-18

### Added – a search box in every column
- **Search per column:** every table now has a row of search boxes right at the column headings – type in *Name*, *AppID*, *Playtime*, *Status* … and only matching rows stay. Several boxes work together.
- **Small search language:** plain text (case and word order don't matter), `!demo` hides matches, `>20`, `<5`, `>=`, `<=`, `=` and `5..10` compare the first number in the cell (hours, %, achievements), `a | b` finds either. *Esc* empties a box; active boxes are highlighted.
- **Where:** the library table (⏱ Playtime / 🏆 Achievements) and the 🎁 Free Packages table. Running games keep updating while a filter is set; the *#* column keeps the full-list position.
- **Tests:** 10 new tests (`test_column_filter.py`), 209 in total.

## [0.5.8] – 2026-12-18

### Added – Combo Setup for Windows
- **One Setup for both programs:** the new `SteamIdleAutomation-v…-Combo-Setup.exe` installs Python/Tkinter and Flutter/Dart in one go. Each program still gets its own name, folder, Start menu entry, uninstaller and update check – the combo Setup only runs the two normal Setups one after the other, silently.
- **Also the updater:** started again, it updates the programs that are already installed, in their existing folder and for the same user(s). The *Ready* page shows what happens, e.g. *update 0.5.7 → 0.5.8* or *new installation*.
- **Choose:** both are ticked; untick the one you don't want. Desktop icons and *Start after installing* are optional.
- **Every Setup is also the updater:** the Python/Tkinter and the Flutter/Dart Setup now notice an existing installation and only ask what's needed – no license, folder, Start menu or task pages again. They keep the folder, shortcuts and install mode, close the running program and show *Update 0.5.7 → 0.5.8* before updating in place. Settings and progress stay.
- **Checked in every pull request:** a Windows test builds the combo Setup with stand-in Setups, runs it twice (install, update) and checks for two separate programs in two folders.

## [0.5.7] – 2026-12-18

### Added – Phone remote
- **Control from the phone:** *Settings → Phone remote*. Turn it on, scan the QR code and the phone's browser shows the overview: progress, time left, running games and start/stop for ⏱ Playtime, 🏆 Achievements and 🎁 Free Packages.
- **Like an app on the home screen:** iPhone *Share → Add to Home Screen*, Android *Install app*. Dark Steam look, English and German.
- **Lists and single games:** Playtime, Achievements and Free Packages with search and filters; start or stop one game with a tap; change the number of parallel games; read the log.
- **Notifications:** run started, finished or stopped, game reached its target, packages added.
- **Safe:** off by default. Every request needs the 8-character pairing code; 10 wrong codes lock that address for a minute; *New code* disconnects every phone. Achievements only start after a confirmation on the phone. On the road: Tailscale.
- **One remote for both programs:** Python/Tkinter and Flutter/Dart serve the same page and the same API.
- **Ready for a native app:** a documented, versioned API (`docs/REMOTE_API.md`) with a capabilities list, an event feed for push notifications and a QR format an app can read.
- **Tests:** 13 new tests (`test_remote_server.py`), 191 in total.

## [0.5.6] – 2026-12-18

### Fixed – One list in start order, and status tabs for Achievements
- **No hidden games at the start:** with a target playtime only Steam's real hours decide what is finished. Games listed in `done.json` from an earlier run showed as open but were skipped silently at the start (for example 30 games at 25.x of 26 h).
- **One list, worked top to bottom:** in ⏱ Playtime, running, waiting and open games share one list in the chosen order. A running game no longer jumps into a block on top; it sits where its hours put it and climbs live.
- **Achievements tabs:** *All / Open / Done / Checked – protected / Skipped* above the table, like the Free Packages tabs. They replace the separate *Show list* window.
- **Free Packages:** the *Skipped* link opens the *Skipped* tab instead of a separate window; *Retry rejected* sits next to the tabs.
- **Tests:** 178 in total.

## [0.5.5] – 2026-12-18

### Added & fixed – Playtime order and a reliable stop at the target
- **Order for ⏱ Playtime:** a new *Order* box above the table: *least time left first* (default – the games closest to the target start first), *most time left first*, *name A → Z / Z → A* and *random* (with *Reshuffle*). It sorts the table and the start queue the same way and is saved as `playtime_order`.
- **Waiting games show in real start order:** the table listed them by name, so the next games looked random. The next game to start is now always on top.
- **New games keep the order:** games found by the automatic refresh slot into the chosen order instead of being added at the end.
- **Never past the target:** waiting games get their fresh playtime on every refresh, so a game that got playtime elsewhere is not started again with its old, too long time left. Games that already reached the target are dropped and never started.
- **Tests:** 12 new tests (`test_playtime_order.py`), 175 in total.

## [0.5.4] – 2026-12-18

### Fixed – the whole library is found again (1,500+ titles instead of ~600)
- **New Steam cache format:** recent Steam clients no longer keep the local app list in one file (`appcache/appinfo.vdf`) but in 256 small files (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). The app did not know this format, found no local titles and only showed what the Steam Web API returns (about 600 owned and played games). Free licenses, unplayed free-to-play games, tools and software from the local Steam client are back.
- Older Steam clients with the single file keep working.
- **Tests:** 2 new tests, 163 in total.

## [0.5.3] – 2026-12-18

### Added – own program with its own name, change log and update check
- **Clear name everywhere:** window title, Windows *Apps & Features*, Start menu and desktop shortcut now read *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Old shortcuts named *(Python)* are replaced on update.
- **Own change log:** this file. The Flutter/Dart program has its own (`CHANGELOG-Flutter.md`).
- **Update check:** on start the app looks for a newer release and shows only the changes of this program. *Update now* downloads and starts its own Setup; portable copies open the download page. Settings: *Check for a newer version on start* and *Check for updates now*.
- **New file names:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tests:** 7 new tests (`test_updater.py`), 161 in total.

## [0.5.2] – 2026-12-16

### Fixed – clean Windows packages, real achievement counts and the right version number
- **Python and Flutter no longer overwrite each other:** both Windows installers used the same AppId, folder and shortcut name, so installing one replaced the other and the shortcut could start the wrong app. The Python edition now has its own AppId, folder and shortcut *Steam Idle Automation (Python)*; the Flutter edition installs as *Steam Idle Automation (Flutter)* and removes old Python leftovers from its folder.
- **Clear file names:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` and `…-Python-Portable.exe`.
- **Achievement counts load for the whole library:** the Flutter app asked Steam once per game (about 1,800 requests at once); Steam throttled most of them, and those games stayed *open (?)*. It now asks for 100 games per request like the Python app, retries throttled requests with back-off, and games without achievements (dedicated servers, tools) are recognised as such.
- **Correct version everywhere:** window title and sidebar showed a fixed *v2.2* / *v2.3*; the version now comes from one constant.
- **Tests:** 2 new Flutter tests (`ach_counts_test.dart`), 43 in total.

## [0.5.0] – 2026-12-15

### Added – Python app: list order, status tabs and clickable tiles for Free Packages
- **List order** with the same 8 choices as the Flutter app: achievements (most/fewest first), name A–Z / Z–A, AppID (newest/oldest first), status and random. It only re-sorts what is already loaded – no new Store scan.
- **Status tabs** above the Free Packages table: *All*, *Open*, *Added* and *Skipped*, each with its count.
- **Clickable tiles:** *Matches* shows all, *Added* jumps to the added ones, *Time left* to the open ones.
- **Separate Store scan order** (relevance, newest, best reviews) saved as `free_store_sort_by`. Old settings move over automatically, so both apps now read `free_sort_by` the same way (list order).
- **Saving keeps settings of the other app:** the Python app no longer drops keys that only the Flutter app knows when it saves `config.json`.
- **Tests:** 8 new tests (`test_free_view.py`), 154 Python tests in total.

## [0.4.1] – 2026-12-14

### Fixed
- **Maximized Close Button Click-Through on Windows 10/11 HiDPI & Multi-Monitor Setups (`src/steam_idle/app.py`):**
  - Enabled native Windows **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` with fallback) before `tk.Tk()` creation and scaled window geometry & table row heights cleanly via `get_ui_scale()`. This eliminates the Windows 10/11 mixed-DPI non-client hit-test mismatch where clicking the top-right **X** button of a maximized window could click through and close a maximized window behind it (e.g. a browser), while also making the UI crisp on 4K/HiDPI displays.
  - Added a re-entry guard (`_closing`) and a 50 ms deferred `root.destroy()` in `on_close()` so Windows always finishes the `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` event cycle on our window before unmapping it.

## [0.4.0] – 2026-12-14

### Added & Improved
- **Real-Time Free Packages → Playtime & Achievements Live Push (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Every package successfully claimed by the **🎁 Free Packages** thread — whether from the continuous batch pipeline, an early cooldown-unlock probe, or a right-click single-package claim — is now pushed **immediately in real time (0 ms)** directly into `self.games` and both the **⏱ Playtime** and **🏆 Achievements** overview tables, KPI counters, and ETAs (even when Playtime/Achievements are idle, without waiting for a manual reload or Steam's Web API cache).
  - Running **⏱ Playtime** and **🏆 Achievements** schedulers receive the newly claimed game directly into their live queues (honoring the active Achievements sort order); idle **⏸ Standby** schedulers wake automatically after a short 2.5 s license-settle delay so the local Steam client has registered the new license before `SteamAPI_Init`.
  - `_merge_live_library()` preserves freshly pushed real-time games across lagging Steam Web API responses so a newly claimed game never flickers out, and SubID-only imports automatically schedule a background library reconciliation.

## [0.3.9] – 2026-12-14

### Added & Improved
- **Dark Windows 10/11 Titlebar That Stays Dark When Unfocused (`src/steam_idle/app.py`):**
  - Applied native Windows DWM attributes (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) to the main window and every dialog (`tk.Toplevel`), eliminating the bright white top bar when the window loses focus.
- **Clean Dropdown / Combobox Selection Without Sticky Blue Highlight (`src/steam_idle/app.py`):**
  - Styled `TCombobox` `selectbackground` / `selectforeground` to match the dark field theme and automatically clear text selection after `<<ComboboxSelected>>` across every dropdown (Achievements order, Free Packages sort, Settings, Debug level, etc.).
- **Right-Click Single-Item Start & Claim Across All 3 Modes (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Playtime:** Right-click any game → **▶ Idle this game now** (starts a focused single-game run, or promotes it to the very front of an active playtime queue via `enqueue_games(..., front=True)`).
  - **🏆 Achievements:** Right-click any game → **🏆 Unlock achievements for this game now** (starts immediately or promotes to the front of an active achievements queue).
  - **🎁 Free Packages:** Right-click any package → **➕ Claim this package now** (resolves SubID if needed, claims directly in the background, updates the live table & `claimed_free.json`, and wakes running Playtime/Achievements).

## [0.3.8] – 2026-12-14

### Added – First Stable Cross-Platform Release (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Full macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64) Support:**
  - **Cross-Platform Steamworks Discovery (`src/steam_idle/steamworks.py`):** Automatically locates and validates native Steamworks libraries matching host OS & CPU architecture — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (descending cleanly into `.app` & Unity `.bundle` trees), and **Linux** ELF64 (`x86_64` & `aarch64`) `libsteam_api.so`.
  - **Cross-Platform Steam Folders, Config & Cleanup (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Auto-detects Steam on **macOS** (`~/Library/Application Support/Steam`) and **Linux** (native `~/.steam/steam`, `~/.local/share/Steam`, plus **Flatpak** and **Snap** installations).
    - Native OS config paths (`~/Library/Application Support/Steam Idle Automation` on macOS, `$XDG_CONFIG_HOME/steam-idle-automation` on Linux, macOS `.app` bundle-aware `app_dir()`).
    - Cross-platform Steam client detection (`pgrep`) and graceful **Restart Steam** on macOS (`Steam.app`) and Linux (native & Flatpak).
    - Extended macOS & Linux Chromium/Chrome/Edge/Brave/Vivaldi Mini-Browser discovery and safe POSIX stale-profile cleanup.
  - **macOS & Linux Tkinter UI Polish (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Native macOS right-click (`<Button-2>` and `Ctrl+Click`), smooth macOS trackpad scrolling & Linux X11 `<Button-4>`/`<Button-5>` mouse-wheel scrolling everywhere, OS-appropriate fonts, PNG window icons (`root.iconphoto`), platform-neutral `dll_missing` messages, and an executable `start.sh` source launcher.
- **Automated Multi-Platform Packaging & 4-OS CI (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Pure-stdlib icon generator producing `assets/icon.ico`, `assets/icon.png` (256×256), and Apple `assets/icon.icns` (16–512 px).
  - Every release now builds, smoke-tests, and publishes **8 assets** across 4 native GitHub Actions runners (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` & `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad-hoc signed `.app` bundle + `Applications` symlink + first-launch note)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **Source ZIP & GHCR Package:** `steam-idle-automation-0.3.8.zip` & `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Fixed
- **Achievements Table & Start Queue Now Match 1:1 (No Jumping When Clicking Start) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Previously, games already stored in `achievements_done.json` that still had remaining server-protected / DLC achievements (e.g. `244 / 1001`) were still displayed as **`○ open`** at the top of the **🏆 Achievements** table before clicking Start — then skipped when clicking Start, making the entire list jump to a completely different set of games and jump back again on Stop.
  - Those already-processed titles now get their own clear **`✔ checked (protected)`** (`ROW_CHECKED`) state directly below genuine open titles, so the open rows shown before Start match `select_achievement_games()` 1:1 (in the exact selected order) and never jump when starting or stopping, and the **Done** KPI card matches the exact remaining count.
- **Right-Click Context Menu in Overview Table (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Right-clicking any **`✔ checked (protected)`** / **`✔ done`** game in **🏆 Achievements** offers **↻ Re-check for achievements** (removes it from `achievements_done.json` and live-enqueues it if the Achievements runner is active), alongside **🌐 Open Steam Store page** and **📋 Copy AppID**.

## [0.3.6] – 2026-12-14

### Added
- **Configurable Achievements Unlock & Overview Order (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - New **Order** dropdown right above the **🏆 Achievements** table (and synchronized in **Settings → Extras**), persisted as `achievements_order` in `config.json`, supporting **7 sorting modes**:
    - **📈 Progress (closest to 100 %)** *(default)*
    - **🏆 Most achievements first (high → low)** — highest total trophies per game down to fewest
    - **🏆 Fewest achievements first (low → high)**
    - **🎯 Most open achievements first**
    - **🔤 Name (A → Z)** and **🔤 Name (Z → A)**
    - **🎲 Random** — stable across refreshes with a dedicated **🔀 Reshuffle** button that generates a fresh random order on click
  - **Live queue reordering & exact table sync:** Changing the order (or clicking **🔀 Reshuffle**) immediately updates the overview table, queue preview dialog, and any **currently running** Achievements queue (`Scheduler.reorder_pending`) without interrupting active games; newly claimed/discovered games auto-slot into the chosen order, and waiting rows display in exact execution order.

## [0.3.5] – 2026-12-14

### Fixed
- **Failed Random Sanity & Cooldown Probes Immediately Return to Original Rank (No Stuck Green Rows) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Previously, random sanity probes in `run_deep_sanity_probe()` emitted `CLAIM_CLAIMING` (pinning the package at the top of the **🎁 Free Packages** list in green) and never reset it when the probe failed, causing rejected random probes to pile up permanently at the top of the list across cooldown cycles.
  - Failed random sanity probes (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) and failed background cooldown probes from deep in the catalog now immediately emit `"waiting"`, snapping each rejected probe right back to its exact original sorted rank (`○ Waiting`) without pinning it at the top.
  - Eliminated a worker-vs-UI race condition in `_upsert_free_row(..., update_state=False)` so a queued `CLAIM_CLAIMING` paint can never overwrite a state that the worker already reset to `"waiting"`, and cleared any lingering `CLAIM_CHECKING` / `CLAIM_CLAIMING` states when restarting after cooldown or stopping the pipeline.
- **Clearer Status Colors in Free Packages Table (`src/steam_idle/app.py`):**
  - **Warm Amber (`#f0b429`)** is now used for in-flight requests (`⏳ Checking…` / `▶ Adding…`), while **Green (`#a4d007`)** is reserved strictly for packages that were **actually added** (`✔ Added`) — preventing in-flight probes from looking like added packages.

## [0.3.4] – 2026-12-14

### Improved
- **Random Full-Catalog Sanity Probe Against Clusters of 3+ Blocked Free Packages (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Before entering a 50/h cooldown after 3 consecutive Steam rejections (`HTTP 500`), the claimer now tests up to **2 fresh random packages** drawn from across the **entire** remaining catalog (picking a brand-new random package on every attempt, never repeating previously tried items).
  - If a random package succeeds (`CLAIM_OK`), Steam is 100 % proven **not** in cooldown: all 3 consecutive failures immediately increment toward their 3× auto-skip limit and claiming continues without a false cooldown — even when 3, 10, or more region-locked / age-gated packages sit back-to-back at the very top of the catalog (and even if random probe #1 unluckily hits another blocked item!).
  - Cooldown auto-probes also sample randomly across the full pending catalog so no cluster at the front can ever stall early cooldown detection.
- **Cleaner `debug_log.py` Settings Summary:** Refined the `sessionid=` / `steamLoginSecure=` redaction regex so sanitized placeholders like `free_sessionid=<set len=24>` aren't double-rewritten while still redacting every real credential value.

## [0.3.3] – 2026-12-14

### Added
- **Right-Click Manual Skip Context Menu for Free Packages (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Right-clicking any row in **🎁 Free Packages** immediately selects it and opens a dark Steam-themed context menu with **⏭ Skip package** (or **↻ Undo skip** if already skipped), **🌐 Open Steam Store page**, and **📋 Copy AppID / SubID**.
  - **Works live even during an active Cooldown:** A thread-safe live overlay syncs manual skips directly into any running Free Packages pipeline / cooldown probe loop so a stuck package is skipped on the very next probe without stopping or restarting.
  - **Dedicated „👤 Manually skipped“ category (`SKIP_CAT_MANUAL`):** Persisted in `claimed_free.json`, shown accurately as *Skipped – Manually skipped* in the main table (even after restart), and listed under its own color-coded category & filter inside the clickable **`X skipped ↗`** details dialog (with one-click **↻ Retry selected**).

## [0.3.2] – 2026-12-14

### Improved
- **Always-visible, larger, high-contrast scrollbars for giant catalogs (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Minimum 10 % thumb size (`MIN_THUMB_FRACTION = 0.10`):** Even with 25,000–100,000+ rows in **🎁 Free Packages**, the draggable scrollbar handle stays generously sized (~35–45 px tall) instead of shrinking to a microscopic 1–2 px sliver, while mapping the full list linearly from row #1 to the very last row.
  - **Permanent, wider (~19 px), high-contrast styling:** Steel-blue handle (`#5a84ab` with 3 grip lines, brightening to `#7cc7f4` / `#66c0f4` on hover/drag) on a dark `#12161d` track — never blends into the panel or auto-hides.
  - **Clip-proof layout everywhere:** Packed vertical scrollbars first (`side="right"`) in `VirtualTable`, Settings, Skipped dialog, queue dialogs, and replaced the Log tab's native auto-hiding `ScrolledText` scrollbar with the same permanent `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Added
- **Auto-Skip Unclaimable / Region-Locked Free Packages After 3 Confirmed Rejections (`src/steam_idle/freepackages.py`):**
  - If a single free package fails individually with a Steam error (e.g. `HTTP 500` due to a regional restriction, age gate, or broken license) **3 times** (configurable via `Auto-skip after failures`, `0 = off` in **Settings → Free Packages**), it is automatically skipped and saved to `claimed_free.json` so it no longer blocks the front of the queue.
  - **100 % cooldown-safe:** Rejection counts are **only** incremented when a subsequent claim in the same run succeeds (`CLAIM_OK`), proving Steam is not in a 50/h cooldown — valid packages rejected together during a real cooldown are never falsely skipped. Single-fail retries are interleaved safely with working packages, and cooldown probes rotate past previously failed items so no broken package can stall early cooldown detection.
- **Clickable „Skipped ↗“ Detail Dialog under „Added“ (`src/steam_idle/app.py`):**
  - Clicking **`X skipped ↗`** directly below the **Added** card in **🎁 Free Packages** opens a searchable, category-filterable overview listing **every** skipped package along with its AppID/SubID, category (**✖ Rejected (3×)**, **🔒 Base game req.**, **– No free SubID**, **● Already owned**), exact reason, and timestamp.
  - Includes **double-click / `Enter`** to open the package's Steam Store page plus one-click **↻ Retry selected** and **↻ Retry all rejected** buttons.

## [0.3.0] – 2026-12-14

### Added
- **Configurable Continuous Debug Logging (`src/steam_idle/debug_log.py`):**
  - **Three log levels** selectable in **Settings → Extras** and directly in the **📜 Log** tab toolbar (takes effect immediately and persists in `config.json`):
    - **Off (`off`):** Writes nothing to disk at all (zero log file created).
    - **Important only (`important`, default):** Records session start/end, settings/storage changes, library loads, starts/stops/standby/summaries, warnings, errors, and uncaught exceptions.
    - **Everything (`all`):** Full diagnostic trace across every subsystem (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` Store HTTP/retries/429/SubID/claim/cooldown probes, `cleanup`, `crash`/`tk` exception hooks).
  - **Single continuous file with blank-line session breaks:** All logs append continuously to `steam_idle.log` (never overwritten on restart); every new launch inserts **3 blank lines** and a clear session banner (version, PID, OS, Python, level, data folder).
  - **Automatic secret redaction:** Steam Web API keys, `sessionid`, `steamLoginSecure`, and raw Steam tokens are always scrubbed (`<REDACTED>`) before writing to disk or displaying in the UI.
  - **Upgraded 📜 Log tab toolbar:** Live level switcher, optional **Show debug details here** checkbox (for watching `[DEBUG/...]` traces in-window), live file path & size display, plus one-click **📄 Open log file**, **📂 Open folder**, **🧹 Clear window**, and **🗑 Clear file** buttons.

## [0.2.9] – 2026-12-14

### Fixed
- **Mini-Browser Login cookie capture on Windows 11 Microsoft Edge (`src/steam_idle/steam_login.py`):**
  - On Windows 11, Edge's compat-layer relauncher spawned a child process (`--edge-skip-compat-layer-relaunch`) and exited the initial launcher PID after ~0.3 s, causing `capture_steam_login()` to report "cancelled" while the login window remained open and never capture the cookies after sign-in.
  - Now passes `--edge-skip-compat-layer-relaunch`, `--disable-background-mode`, and `--no-service-autorun`, tracks Mini-Browser liveness via CDP (`/json/list` & WebSocket) instead of trusting the launcher PID, closes the isolated instance gracefully via CDP `Browser.close` (leaving zero orphan processes and flushing cookies cleanly), clears any stale `steam_login_profile` lock before launch, and opens the regular Steam Store landing page instead of `/account/licenses/` before auto-closing.

## [0.2.8] – 2026-12-14

### Added
- **Built-in Steam Mini-Browser Login & Automatic 24h Session Renewal (`src/steam_idle/steam_login.py`):**
  - **One-click `🌐 Steam Login` button** directly in **🎁 Free Packages** and under **Settings → Free Packages** – no more manually digging for `sessionid` and `steamLoginSecure` in browser DevTools (F12)!
  - Opens a clean chromeless Mini-Browser popup (using Windows' pre-installed Microsoft Edge, or Chrome/Brave) directly on Valve's official `store.steampowered.com/login/` page with an isolated profile (`Documents\Steam Idle Automation\steam_login_profile`). Works with password, Steam Guard, and Steam Mobile QR code; captures & verifies both cookies automatically via localhost-only CDP and closes the Mini-Browser on its own.
  - **Automatic overnight 24-hour cookie renewal:** When you tick Steam's *"Remember me"* box once in the Mini-Browser, the Free Packages pipeline automatically renews expired 24-hour `steamLoginSecure` tokens silently in the background (`--headless=new`) and keeps running 24/7 without interruption. Includes a **✖ Clear login profile** button in Settings to sign out cleanly anytime.

## [0.2.7] – 2026-12-14

### Added
- **Full-row selection highlight & double-click Steam Store link across all overview tables (`VirtualTable`):**
  - Clicking any row in **🎁 Free Packages**, **⏱ Playtime**, or **🏆 Achievements** highlights the entire row from left to right (`#2e5c8a`) and keeps the selection glued to that exact game even while scrolling or live re-sorting.
  - Double-clicking a row (or pressing `Enter`) opens the game's or package's Steam Store page directly in your browser (`store.steampowered.com/app/<appid>/` or `/sub/<subid>/`).

### Fixed
- **Worker `UnicodeEncodeError: 'charmap'` crash in packaged `.exe` (`entry.py` & `worker.py`):** Forced UTF-8 with `errors="replace"` on `stdout`/`stderr`, added a UTF-8 buffer fallback in `say()`, and guarded `--worker` startup so non-Latin / emoji achievement names never trigger a PyInstaller exception popup again.
- **Complete 100 % Free Packages catalog coverage (`29,082 / 29,082` instead of `20,704 / 29,082`):** Switched full-catalog pagination for Relevance / Most-Achievements scans to Valve's deterministic `Released_DESC` ordering (eliminating the ~15–35 % cross-page duplicates from Steam's shifting Relevance index) and automatically upgrades incomplete legacy cache entries while keeping all cached achievement counts.
- **Non-blocking overnight Steam session expiry & auto `sessionid` refresh:** Before stopping on `CLAIM_AUTH_ERROR`, `claim_free_license` now re-checks `verify_session()` once to refresh rotated `sessionid` cookies or rule out transient glitches; if cookies genuinely expire overnight (~24 h Steam limit), Free Packages displays an inline status/badge warning instead of freezing the UI with a modal popup while Playtime & Achievements keep running.

## [0.2.6] – 2026-12-14

### Fixed
- **Free Packages scanner no longer stops after a few thousand items (`src/steam_idle/freepackages.py`):**
  - **Patient `HTTP 429` auto-resume with live countdown:** Valve's Store search rate-limits rapid requests after ~20–30 pages for 1–3 minutes (which previously exceeded the 30 s backoff cap and aborted the scan). The scanner now saves the cache immediately, slows page pacing adaptively (`0.4 s` base, gently backing off after 429s), waits out Valve's rate limit automatically (`15 s → 30 s → 60 s …`) with a live status countdown, and resumes seamlessly until 100 % complete (or manual Pause).
  - **Transient network, `IncompleteRead` & mid-catalog empty-page recovery:** Now catches `http.client.HTTPException` (e.g. `IncompleteRead`), retries `5xx` / timeout / truncated-JSON responses automatically, retries empty pages received mid-catalog instead of falsely marking the scan complete early, and catches any unexpected scan exception in the UI worker so scans never terminate silently.

## [0.2.5] – 2026-12-14

### Added
- **Auto-Refresh on Start & While Running + Standby / Watch Mode for New Games:**
  - **Fresh library on Start:** Clicking **▶ Start** in **⏱ Playtime** or **🏆 Achievements** now always fetches your latest Steam library first (including up-to-date achievement progress for Achievements) so newly added games are picked up right away.
  - **Live periodic Auto-Refresh (`auto_refresh_minutes`, default `3 min`, `0 = off`):** While Playtime or Achievements is active or in Standby, the library refreshes automatically in the background (with safe delta merging so progress never double-counts or flickers backwards) and immediately queues newly discovered games into running schedulers.
  - **Instant Free Packages wakeup:** When **🎁 Free Packages** claims new games, a debounced background refresh automatically wakes **🏆 Achievements** and **⏱ Playtime** so new games are unlocked and idled seamlessly.
  - **Standby / Pause Mode (`watch_for_new_games`, on by default):** When Playtime or Achievements finishes all open games (or starts with 0 open games), it stays armed in **⏸ Standby** (amber header pill + live next-check countdown) waiting for new games until you manually click **■ Stop**. **Reload** now also works live during runs and Standby.

## [0.2.4] – 2026-12-14

### Added
- **Virtualized full-catalog tables (`src/steam_idle/virtual_table.py`) – ALL packages scrollable at 60 FPS:**
  - **🎁 Free Packages:** Completely removed the old 450-row display cap (`active`/`pending`/`done` limits). Every single loaded and imported package (10,000–66,000+ entries) is now in the scrollable list – ordered Active → all Open/Waiting → all Added/Skipped → all Already Owned – with a new **`#`** rank column and a live viewport range indicator (`Rows 1–18 of 66,122`).
  - **⏱ Playtime & 🏆 Achievements:** Backed the library overview table with `VirtualTable` as well, keeping libraries with 10,000+ titles smooth without lag.
  - **Fast cached ownership lookup:** Cached local Steam `packageinfo.vdf` ownership lookups (30 s TTL, invalidated on library reload) so real-time streaming of 66,000+ packages never stalls the UI thread.

## [0.2.3] – 2026-12-14

### Added
- **Adaptive ETA across all 3 modes (`src/steam_idle/eta.py` + persistent `eta_stats.json`):**
  - **⏱ Playtime:** Shows remaining duration and expected completion date/time (`Today HH:MM`, `Tomorrow HH:MM`, weekday or date) both upfront and live while running, taking the shared 32-slot pool and calibrated worker overhead into account (or `∞` in endless mode).
  - **🏆 Achievements:** Uses known open achievement counts per game + configured delay + learned per-game Steam client overhead, showing estimated duration, finish timestamp, games/hour rate, and accuracy tier (`rough` → `learning` → `precise`).
  - **🎁 Free Packages:** Dedicated **ETA (all open)** KPI card with an immediate rough ballpark estimate at start, burst protection during the first 90-second 50/h window, and Empirical-Bayes rhythm convergence across hours & multi-day runs persisted in `Documents\Steam Idle Automation\eta_stats.json` (so after 2+ days of running, the ETA reflects your exact long-term rhythm across restarts), plus a live **Scan ETA** during `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Added
- **Shared 32-slot Steam pool (`SteamSlotPool`) & fully independent Start / Stop:**
  - **⏱ Playtime**, **🏆 Achievements**, and **🎁 Free Packages** can now be started and stopped completely independently – stopping one no longer stops the others, and Playtime + Achievements can run concurrently while sharing Valve's hard 32-process limit without AppID collisions.
  - Live **32-slot warning** in both Settings and the top header pill whenever the combined allocation reaches `32 / 32` (e.g. `31 Playtime + 1 Achievements`) warning that any additional real game launched on Steam will not track playtime.
- **Unlimited per-pass hours (`hours_per_game = 0`) & Endless mode:**
  - Setting **Max. hours per pass** to `0` disables the per-pass cap so only **Target playtime** applies (each game runs straight to target + 6 min).
  - Setting both **Max. hours per pass** and **Target playtime** to `0` enables endless idling (`∞`) until Stop, accompanied by a clear warning in Settings that games will not rotate automatically.
- **Load ALL Free Packages in real time + persistent disk cache (`Documents\Steam Idle Automation\free_cache.json`):**
  - Streams **all** matching free packages (no 250-item cap!) in 100-item pages with live achievement fetching, live descending re-sorting right in the table as higher-achievement titles arrive, instant cache hydration on restart/filter switch, and pause/resume support (`⚡ Load ALL` / `🔄 Rescan`).
  - Claiming now runs continuously (`free_batch_size = 0` default) straight from the live-sorted catalog while new pages stream in, replacing `Batch x/50` with an overall progress bar across all matching packages.

### Changed
- **Removed legacy "Unlock achievements" checkbox from Settings → Extras:** Playtime idling and Achievements unlocking are now 100 % cleanly separated via their dedicated Overview sub-views.

## [0.2.1] – 2026-12-13

### Added
- **Automatic Cooldown Probe (`free_cooldown_probe_enabled`, every 60 s by default):**
  - Configurable under **Settings → 🎁 Free Packages – Auto-Pipeline & Cooldown**: tests the first rejected package every N seconds (default 60 s) during Valve's rolling 50/hour cooldown. If slots free up early (e.g., after adding packages earlier in a browser or SteamDB), claiming resumes immediately instead of waiting a full 61 minutes.
- **Lossless restart from the front after cooldown (`probe_cooldown_ready` & `rejected_items`):**
  - Every package rejected during or right before cooldown (whether explicit rate-limit or consecutive HTTP 500 rejections) is preserved and retried from index 0 in descending achievement order once cooldown ends – no game is ever left behind.

### Changed
- **🎁 Free Packages moved into Overview as a 3rd sub-view (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Cleaner top-level navigation (`Overview`, `Settings`, `Log`) and a sleek, compact Free Packages overview + search/filter section leaving maximum room for the live 6-column table.
- **Web session & Auto-Pipeline settings moved into Settings:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, cookie storage, batch/cooldown/delay limits, auto-probe interval, and pipeline stages now live cleanly under **Settings**, reachable in one click via **⚙ Session & Pipeline**.

## [0.2.0] – 2026-12-13

### Added
- **Detailed Live Overview on the 🎁 Free Packages tab:**
  - Full 6-column color-coded overview table (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`) updating live in-place (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`) with a batch progress bar and prominent Cooldown countdown banner.
- **🏆 Most Achievements first sorting (`achievements_desc`, default for achievement presets):**
  - Fetches exact total achievement counts for unowned free packages in ~2 s (`IPlayerService/GetTopAchievementsForGames/v1` in batches of 100 with API key, or parallel public `GetGlobalAchievementPercentagesForApp/v2` without key) and ranks candidates strictly descending so games with the most achievements are claimed first.
- **✔ Test session button & automatic startup verification (`verify_session`):** Confirms your `sessionid` + `steamLoginSecure` cookies against `store.steampowered.com/account/licenses/`, shows your signed-in account name, and refreshes `g_sessionID` automatically.

### Fixed
- **CookieJar session handling (fixes 302 redirect loop that caused all Store pages to be skipped):** `SteamWebSession` now uses a real `http.cookiejar.CookieJar` so Steam's `Set-Cookie` redirects succeed cleanly and every logged-in Free-to-Play store page resolves its exact `AddFreeLicense(subid)`.
- **Accurate Steam 50/hour Cooldown detection:** Recognizes HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, English & German rate-limit messages, and 3 consecutive rejections (e.g. HTTP 500) as Cooldown – and never permanently buries rate-limited or errored items in `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Added
- **🎁 Free Packages & Auto-Pipeline tab (runs continuously in background – never pauses like a browser tab):**
  - **Detailed Steam Store free-package search & filters:**
    - 1-click presets: **📦 ALL packages** (~66k+), **🎮 All without Demos** (~29k+), **🏆 No Demos + Achievements** (~10k+), and **🎯 Games + Achievements** (~7.6k+).
    - Granular type checkboxes (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), feature filters (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), optional keyword search, sorting (`Relevance`, `Newest first`, `Best rated`), and live preview table.
  - **SteamDB / SubID import:** Paste SubIDs or the script from `https://steamdb.info/freepackages/` – extracts SubIDs cleanly and skips already-owned packages directly via `appcache/packageinfo.vdf` (<10 ms).
  - **Rate-limit-aware `AddFreeLicense` claimer:** Respects Valve's 50 free packages/hour limit with configurable batch size (default 45), cooldown (default 61 min), request delay, HTTP 429 handling, and `claimed_free.json` persistence.
  - **End-to-end Auto-Pipeline:** Seamlessly chains **1. Add Free Packages → 2. Reload library → 3. Unlock Achievements → 4. Idle Playtime** with an optional **Continuous loop** that waits out the hourly cooldown in the background and automatically grabs the next batch.
  - **Privacy-first Steam web session handling:** `sessionid` and `steamLoginSecure` stay in RAM only by default (never logged, never written to `config.json` unless the user explicitly enables *Save cookies*).

## [0.1.8] – 2026-12-13

### Added
- **Automatic Steam leftover cleanup (`cleanup_steam_leftovers`, on by default):**
  - After a worker finishes an **uninstalled** game (no `appmanifest_<appid>.acf` in any Steam library), the app automatically cleans up the empty `steamapps/shadercache/<appid>` skeleton folder (0 files) and the orphaned `HKCU\Software\Valve\Steam\Apps\<appid>` registry key created by Steam – genuinely installed games and non-empty caches are never touched.
- **One-click Steam maintenance buttons under Settings:**
  - **🧹 Clean Steam leftovers now** cleans up any previously accumulated empty shader cache folders and orphaned registry keys across all Steam libraries.
  - **🔄 Restart Steam** gracefully restarts the Steam client (`steam.exe -shutdown` → relaunch without signing out) to immediately clear Steam's in-memory "installed" display quirk.
- Clear UI tip (on the Dashboard, in Settings, and in the log after a run) explaining that uninstalled games temporarily appearing as "installed" in Steam use 0 bytes on disk and reset immediately upon restarting Steam.

### Changed
- Workers no longer set `SteamOverlayGameId` so Steam's game overlay renderer does not needlessly hook the headless background worker.

## [0.1.7] – 2026-12-13

### Added
- **Optional API key & SteamID64 (works out of the box without setup):**
  - When no Steam Web API key is entered, the app automatically detects the active Steam account from `config/loginusers.vdf` (with `userdata/` fallback), loads the entire library directly from the local Steam client cache, and reads locally cached achievement counts from `appcache/stats/*.bin` using a fast skip-parser (<1 s for hundreds of games).
  - When an API key is configured, it stays active in **Hybrid mode** (Steam Web API + local cache) for full cloud playtimes across all devices and 100 % complete upfront achievement counts.
- Live **Active mode** indicator and **ℹ️ Pros & Cons** comparison dialog under **Settings → Steam account (optional)**, plus a detailed comparison table in `README.md`.

### Changed
- First launch no longer forces the Settings tab when no API key is configured – the library loads immediately from the local Steam client.

## [0.1.6] – 2026-12-13

### Added
- Separate **Games at once (1–32)** setting for Achievements mode (`achievements_max_parallel`, default: **1**), completely independent from playtime idling's parallel game limit.
- The live pacing preview, confirmation dialog, and **Running now** card (`0 / 1` in Achievements view vs. `0 / 30` in Playtime view) now reflect the dedicated Achievements concurrency limit.

## [0.1.5] – 2026-12-13

### Fixed
- Clicking **Start** while on the **🏆 Achievements** overview now starts the Achievements mode directly (instead of switching back to Playtime), and the button label adapts automatically (**▶ Start (Playtime)** / **▶ Start (Achievements)**).
- Added a live plain-text preview under **Settings → Achievement pacing** so `Max. per game (0 = all)` vs. `Delay (sec.)` is immediately clear at a glance.
- Playtime idling with achievements enabled now skips querying stats on games without open achievements, and server-protected achievements no longer keep games uncompleted forever.

## [0.1.4] – 2026-12-13

### Added
- Complete **Achievements overview** alongside the playtime overview, toggled directly on the Overview tab (**⏱ Playtime** | **🏆 Achievements**):
  - Shows every title in your library – running games first, then games with open achievements (closest to 100 % first), finished games (100 %), games without achievements, excluded, and filtered titles – with `unlocked / total`, per-game progress bar and status.
  - Overall achievement progress bar across all counted games with achievements, showing both finished games and total `unlocked / total` achievements.
  - Automatic background loading of achievement counts across your entire library via Steam's batch API (`IPlayerService/GetTopAchievementsForGames/v1/`), plus live table and progress updates as each achievement unlocks.
- **Show list** now adapts to the active overview mode (showing either the playtime queue or games with open achievements and remaining counts).

### Changed
- **🏆 Achievements only** automatically skips games that are already at 100 % achievements (and games with 0 achievements) without launching unnecessary workers, prioritizes games closest to 100 %, and switches the overview to **🏆 Achievements**.

## [0.1.3] – 2026-12-13

### Added
- Achievement pacing settings (for both **Achievements only** and playtime idling):
  - **Max. per game** (`--achievements-max`, `0 = all`): cap how many achievements are unlocked per game in one run. Games with remaining locked achievements are not marked done in `achievements_done.json`, so the next run continues cleanly.
  - **Delay (sec.)** (`--achievements-delay`, `0 = instant`): wait a configurable number of seconds between each unlocked achievement, calling `StoreStats()` after every individual unlock so Steam records distinct timestamps while Stop still reacts immediately.
- Selectable shared **Data folder** in Settings (default: `Documents\Steam Idle Automation` – shared across Installer, Portable `.exe` and source runs), switchable between **Documents (shared)**, **Next to program (portable)**, **AppData**, and **Custom folder…** with **Browse…** and **Open** buttons. Existing `config.json` / `done.json` / `achievements_done.json` files are imported automatically on first start without deleting originals.

### Changed
- The Settings tab is now scrollable so Save and Reset remain reachable on smaller screens or high Windows DPI scaling.

## [0.1.2] – 2026-12-13

### Fixed
- Achievements now work with SDK 1.35–1.49 `steam_api64.dll` copies that do not export `SteamAPI_SteamUserStats_v011` or `SteamUserStats()`: the wrapper now acquires `ISteamUserStats` via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` using the exact ABI version detected from the DLL's exports (preventing vtable mismatches).
- `load_stats()` now waits until the user's achievement state is actually received from Steam (not just the schema count), retries `StoreStats()` once after pumping callbacks if needed, and skips ancient pre-1.24 DLLs without flat achievement exports during automatic DLL discovery.

## [0.1.1] – 2026-12-13

### Fixed
- Windows release workflow now runs the executable smoke tests via `python packaging/build.py --smoke-test` (`subprocess.run`) instead of PowerShell, ensuring Portable `.exe` and Setup `.exe` are uploaded reliably to GitHub Releases.

## [0.1.0] – 2026-12-13

### Added
- Local Steam client library reader (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` and `userdata/<id>/config/localconfig.vdf`): finds free licenses, low-playtime or unplayed games, and owned apps/tools that Steam's Web API omits, together with their real local playtime and achievement flags.
- Ready-to-use Windows executables – no Python installation needed:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): single standalone `.exe` that stores settings, progress and logs right next to itself.
  - **Installer** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup installer with Start Menu entry, optional Desktop shortcut, uninstaller, and clean user data storage in `%APPDATA%\Steam Idle Automation`.
- Automatic `steam_api64.dll` discovery from your installed Steam games (preferring a modern 64-bit DLL with achievement support; a manually placed DLL next to the program still takes priority).
- App icon (`assets/icon.ico`), local build script (`packaging/build.py`) and automatic Windows release builds in GitHub Actions.

### Changed
- Packaged executables run background workers via `--worker` instead of `python -m steam_idle.worker`.
- Library summary in the log now counts all locally discovered apps and tools, not only installed ones.

## [0.0.9] – 2026-12-13

### Added
- More sources: free licenses (`include_free_sub`), titles Valve has not reviewed yet, every app/tool/software installed in any Steam library folder, and your own AppIDs.
- Filters on the overview: Games, Free, Apps & tools, Own AppIDs, plus a name search. Only titles that pass the filters are idled.
- 🔄 Reload button; the library loads automatically when the window opens.

### Changed
- The overview always shows the whole library: type, hours (played / target), progress in percent and status (running, waiting, open, done, excluded, filtered out) for every title. Running titles are listed first.
- The overall progress bar now covers the whole library (excluded and filtered titles do not count).

### Fixed
- An error message when loading the library could crash the window instead of being shown.

## [0.0.8] – 2026-12-13

### Added
- “🏆 Achievements only” button: unlocks all achievements of every game that has any, without idling playtime. Each game is open for only a few seconds, up to the set number at the same time. The exclusion list still applies; games without achievements are skipped.
- Separate progress file `achievements_done.json`; the finished list shows the unlocked achievements per game, and the log shows the total for the run.
- Worker option `--achievements-only`.

## [0.0.7] – 2026-12-13

### Changed
- “Skip games above” is now the **target playtime**: each game runs only until it is just past the target (+6 minutes buffer), e.g. 12.5 h played and target 13 h → runs 0.6 h. “Hours per game” is now the upper limit for one run.
- The queue starts with the games closest to the target. The list view shows how long each game will run, and the time-left estimate uses each game's own run time.
- A game cut short by the upper limit is not marked as done, so the next run continues it.

## [0.0.6] – 2026-12-13

### Added
- Live overview: table of running games with status, time run, time left and a progress bar; cards for running, waiting, done and total time left; overall progress bar; lists “Up next” and “Finished in this run”.
- Modern dark design with tabs (Overview, Settings, Log).

### Changed
- Settings are grouped and explained; the test AppID field is clearly marked as only for the Test button, and the overview says that Start loads the whole library automatically.

## [0.0.5] – 2026-12-13

### Added
- Graphical interface (`start.bat`): fields for API key (hidden), SteamID64, hours per game, games at the same time, playtime limit, exclusion list, achievements and language; buttons Test, Show list, Start, Stop and Reset done list; live log and status line.
- Library loading via `IPlayerService/GetOwnedGames` including played free-to-play games, with clear messages for a wrong key or a private profile.
- Queue with up to 32 parallel games, skipping done, excluded and long-played games; progress saved in `done.json`, settings in `config.json`.
- Estimated total duration in the list view.
- Clean shutdown of all games on Stop and when the window is closed.
- Log files `steam_idle.log` (interface) and `test_worker.log` (test script).

## [0.0.4] – 2026-12-13

### Added
- Background worker `steam_idle.worker`: registers with Steam under a game's AppID via `steam_api64.dll` (ctypes), runs for a set time and shuts down cleanly.
- Support for different SDK versions (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 and the legacy accessor; optional `RequestCurrentStats`).
- Optional unlocking of all achievements (`--achievements`, off by default).
- Stop via stop file, parent process watchdog or Ctrl+C.
- `test_worker.bat`: double-click test with AppID 480 (Spacewar) for 2 minutes.
- Automated tests with fake Steam libraries and a test workflow.

## [0.0.3] – 2026-12-13

### Fixed
- Release workflow now checks out the code with plain git, because `actions/checkout` does not support SHA-256 repositories.

## [0.0.2] – 2026-12-13

### Added
- Project skeleton: README, MIT license, `.gitignore`, changelog.
- Automatic release and package workflow (GitHub Actions).
- Installation guide and roadmap.
- Translations of README and changelog into 16 languages (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Added
- Initial commit: the repository with its README.
