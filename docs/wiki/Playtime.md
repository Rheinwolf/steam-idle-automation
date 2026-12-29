# Playtime ⏱

## Playtime is built from blocks, on its own page (3.1.7)

A plan is made of blocks that run one after the other. Every block says which games, how long and in which order.

- **Which games?** All games / Paid games / Free games
- **How long?** Fixed: until every game has … hours / Random: every game its own hours from … to … / Every game … hours, whatever it has / Until the price per hour is low enough / Price per hour, games without a price fixed / As long as it takes to finish the game / Only a few minutes, so none stays “never played” / Until I stop it
- **And then?** Next block only when all are finished / Next block uses free places at once

- **Blocks instead of a long list of settings:** what runs, for how long and in which order is now set on the Playtime page itself. A plan is made of blocks that run one after the other, for example: paid games up to 36 to 384 hours first, then every free game up to 10 hours. You can keep several plans and switch between them.
- **Random hours that look real:** every game gets its own target between two numbers you choose, from 1 minute to 1 million hours. A small neural network that learned from real playtimes rolls it: most games stay near the lower end, a few become favourites. It also knows the usual playtime of 4,623 games. Everything is inside the program, nothing is asked on the internet.
- **New order:** most progress first, counted in percent of the target.
- **Your settings move along by themselves:** the first start turns them into a plan that does the same as before. The old file stays beside it as `config.before-plans.json`. Each Steam account has its own dice.
- **Android and iPhone:** the same blocks open from the Playtime page of the app.

## Hide single games in every list (3.2.2)

- **Out of sight:** right-click a game and choose “Hide game”. It disappears from the lists, and for a few seconds one click brings it back. A line below the list says how many games are hidden and opens a page where you hide or show many at once.
- **It goes on running:** a hidden game still idles and still counts in the totals. That is the difference to the exclusion list, which stops a game but keeps showing it.
- **Your choice:** hide only in some places (playtime and achievements; statistics, reports and tools; saves, screenshots and Workshop; phone, voice and AI), show a hidden game while it runs, leave hidden games alone completely, or take them out of the totals. Each Steam account has its own hidden games.
- **Android and iPhone:** tap a game, then “Hide game”. The page *Lists* shows how many are hidden and brings back one or all of them.

## How it works

For every game the program starts a small invisible helper process. The helper tells Steam "I am game 12345" through Steam's own library – Steam shows the game as *running* and counts playtime. The real game is never started, nothing is downloaded, the game doesn't even have to be installed.

Like a coat on a chair in a café: the seat counts as taken, even though nobody is eating.

## Which games run?

The queue contains your whole library – bought games, free licenses, installed apps/tools and AppIDs you added by hand – **minus**:

- games that already reached the **target playtime**,
- games on the **exclusion list** (anti-cheat/multiplayer by default),
- games that may still be **refunded** (refund protection, see below),
- games you skipped by right-click.

- **Tabs above the playtime list:** *All*, *Open*, *Done* and *Skipped*, each with its number of games, just like Achievements and Free Packages.
- **Always live:** a game that reaches its target moves from *Open* to *Done* by itself. The chosen order stays, and Playtime and Achievements each remember their own tab.

## Target and limits

| Setting | Meaning |
|---|---|
| Target playtime (`skip_above_hours`) | each game runs until it has this many hours (plus ~6 minutes safety), then stops. `0` = no target |
| Hours per game (`hours_per_game`) | upper limit for one run, `0` = no limit |
| Games at once (`max_parallel`) | 1–32, default 30 |
| Order (`playtime_order`) | fewest hours left first (default), most left, name A–Z / Z–A, random |
| Target mode (`target_mode`) | `hours` = one fixed target, `price` = per game until its **price per hour** reaches a goal (since 0.8.3) |

**Price per hour (0.8.3):** a game that cost 0.49 € runs until 0.49 € ÷ hours rounds to 0.00 € → 98 h. An upper limit (`price_max_hours`) keeps expensive games from needing thousands of hours. Price sources: normal Steam price, current price, lowest price ever (IsThereAnyDeal, own free key) or your own prices (right-click › *Set my own price*, or CSV import).

**Combined (1.0.8):** `target_mode` = `combo` idles games with a price until the price per hour goal and everything without a price (free games, apps, tools) until the fixed target playtime. With target playtime 0 only games with a price run.

**Idle as long as people need to finish the game (1.6.4, `target_mode` = `beat`):** Each game runs until it has the time people need to finish it: story, story with extras or 100 %. A percentage, extra hours and a lower and upper limit adjust it. From IGDB, the game database of Twitch, with your own free key, or from you: right-click a game or import a CSV file. Your own times always win. HowLongToBeat does not let programs read its times, so the right-click menu only opens its search in the browser.

**Live change (1.0.8):** all four target kinds (fixed playtime, endless with both values 0, price per hour, combined) can be switched while Playtime runs; the program asks first and then restarts only the running games whose time left changes.

## Shared places (playtime + achievements) (1.6.6)

Playtime fills every place. When games with new achievements are waiting, as many playtime games as needed pause, the achievements are unlocked, and the place goes back. Both modes have to be running.

- **Off by default, everything adjustable:** the number of places, which game makes room (by default the one furthest from its target), from how many waiting games on, protection for almost finished games, how soon the place goes back and an extra limit for slow unlock runs. Several achievement games at once borrow that many places. Paused games continue first (`slot_share*` in `config.json`).
- If the waiting game is idling itself, it uses its own place.
- All 32 places are taken: a game you start yourself records no playtime. Lower the number or switch on the pause while you play.

### The right game makes room for Achievements (2.2.7)

- **A nearly finished game no longer waits:** while Playtime lends places to Achievements, the game furthest from its target is now always the one that pauses. After a restart, for example for an update, a game with a few minutes left could wait while one with many hours left kept running. Now the two swap places, and the paused game goes on first as soon as a place is free. Games you started by hand keep their place.
- **The default for everyone:** *Furthest from its target* is the default for the game that makes room, also for new installations. If you chose another game or another order in the settings, that stays as it is and nothing is swapped.

## Playlists and paid games only (2.0.8)

A playlist holds up to 32 favourites. One button starts them, and they run until you stop them. Steam counts no more than 32 games at once.

- **Playlists:** put up to 32 favourite games into a named list, press one button, and they run until you stop them. As many lists as you like; a right-click on a game adds it to one.
- **Paid games only:** Playtime then takes only games that have a price, on Steam or entered by you. Free games, titles without a price and games borrowed from the family stay out.
- **Your choice:** instead of running until you stop them, a list can also go up to a number of hours per game. Order, games at the same time and the exclude list can be set for each list. You can switch while games are running.
- **What runs:** *Whole library* / *Paid games only* / *Playlists* → *Edit playlists …* → *Start this now*
- **How long:**
  - until you stop it
  - until every game has X h
  - X h per game, then stop
  - target from the settings
- **Also run games from the exclusion list:** Careful: that list holds online games with cheat protection, such as Counter-Strike 2. They stay out unless you want it otherwise.

## Free and paid games idle one after the other, and you choose the first list (3.0.3)

- **Two tables, one above the other:** under “What runs” there is now “Free games first, then paid games” and “Paid games first, then free games”. Each kind has a table of its own, they are never mixed. The lower one starts only when the upper one is through. The order you chose, for example closest to the target first, counts inside each table.
- **Only one kind:** “Free games only” is new, next to “Paid games only”.
- **Play every game for a few minutes:** no game stays “never played”. Each one runs until it has 5 minutes, then the next one starts. You set the minutes yourself (1 to 600) under Settings → Playtime, and it works for free or paid games alone or one kind after the other.
- **The list you want right away:** Settings → General → “First list of a view” decides which tab is selected when you switch to Playtime, Achievements or Free Packages. It starts with “All”, pick “Open” and you never click over again. Each view can differ, and the phone app follows.
- **Your own rules:** choose where games without a price and games borrowed from the family belong, and whether the lower table may use places the upper one leaves empty. The line between the tables can be dragged.

## What do I play today? (2.8.0)

The die picks something from your own library, so that you can play for once instead of only idling. You decide what may come up.

- **The die decides:** the new button on the Playtime page draws one to six games by chance and shows picture, own hours, playthrough time and reviews. From there you play or install, open the store page, idle the game or put it on a playlist. “Never again” keeps a game out for good.
- **Only real playing counts:** the time this program idled is taken off. So a game with 100 idled hours that you never saw still counts as “never really played”.
- **You load the die:** new, started or forgotten games, alone or together, genre, playthrough time, reviews, installed or not. Under “Advanced” there is what comes up more often, how long a suggestion is not repeated, and own conditions like those of the collection rules.
- **Good to know:** playthrough times need your own free IGDB key. Games whose details are missing only take part on request. Only idle runs recorded by this program can be taken off, not those of other tools.

## Self-destruct mode (2.6.6)

- **The whole library at once, for real:** *Playtime → What runs → Self-destruct mode*, or the red button on the first page of the phone app. A fire-red warning shows how many games it is for you, and “Start” stays locked for at least 120 seconds, on the PC and on the phone. The PC measures the time itself.
- **A log that outlives the crash:** Every line goes straight to the disk: each game that starts, plus memory, processor and handles every second. After a crash the app shows how long your PC survived, how many games were running and which one was the last.
- **The safety net:** Before the start the app copies settings, lists and databases. “Stop everything” always works, also from the phone. The mode never starts or carries on by itself after a crash, a restart or an update, and it unlocks no achievements.
- This is not a simulation. Your playtime may be saved, but the PC can freeze or crash with a blue screen. Save everything and close all other programs BEFORE you start. Steam is known to count 32 games at once. Whether it counts more is unproven. Games you excluded, borrowed or could still refund stay out.

### Self-destruct mode: installed games for real, and no phone may start it (3.0.2)

- **Now also for real:** under “Kind of self-destruct” you choose what starts: “The whole library idles” (as before), “All installed games for real” or “Both: installed ones for real, the rest idles”. Real games open with windows, graphics and sound. Stopping closes them, by force if need be: progress that is not saved is gone.
- **No phone may start it, not even an admin phone:** that is how it comes. Instead of the red warning the phone shows a green page: “Phew, lucky you! You cannot start this mode from afar. Your PC lives on.” Only the PC can allow it, with “Phones may start this mode”. Stopping always works.
- **If you allow it, both warn:** the red warning on the phone stays as it was. The PC shows it too, with the name of the phone, the timer and a “Defuse” button.
- "For real" means: Steam starts the game as if you had clicked Play. Programs, tools and games that still need an update stay out, and so does everything the protections keep out. Games that run through another launcher you may have to close yourself.

## You start a 33rd game yourself (1.9.9)

- **You start a 33rd game yourself:** Steam counts at most 32 games at once. If idling uses all of them and you start one more, a Windows notification, the phone app and the log now tell you, because your own game may get no playtime.
- **Make room (optional):** if you like, the idle game furthest from its target steps aside. It keeps its hours and goes on as soon as you close your game. Which game goes, from how many games on, how soon and how often you are told: all adjustable.
- Steam counts at most 32 games at once, so your own game may get no playtime. Windows can hold messages back while a full-screen game runs; you then find them in the notification center.
- “Pause while I play a game myself” is on: all idle games pause then anyway.

### It stays at 32 games when you start one yourself (2.1.7)

- **Room by itself:** if you start a game while all 32 places are taken, the idle game furthest from its target now steps aside by itself, usually within a few seconds. Your game and the idle games together make 32 again, and the list shows it. When you close your game, the idle game carries on with its hours. If “Pause while I play a game myself” is on, all idle games pause as before.
- **Your settings move along:** until now the program only told you, unless you had changed that. On the first start every installation is switched to making room, once. If you prefer only the message, choose *Only tell me* in the settings; that choice then stays.
- **No 33 after an update:** after a restart for an update, Playtime gave the place of an achievement game that was still running to another game, so 33 ran for a while. Games that carry on through an update now keep their places.

## Games from the Steam family (1.6.9)

- **See whose game it is:** games your Steam family lends you now appear in the library with their owner. A table shows who owns, shares and borrows how much, and which of your games the family cannot play and why.
- **Idling borrowed games is off by default:** a running borrowed game occupies a copy in the family. Once switched on, the program leaves games alone that others played in the last 14 days, unless a copy is free. Days, copies, games at the same time and members to leave out are adjustable, and achievements have their own switch (`family_*` in `config.json`).
- **Changed behaviour:** borrowed games you had installed used to run along unnoticed. They now wait until you allow it. Starting a single game by hand always works.
- **Read only:** the program invites nobody, removes nobody and approves nothing. It needs the Steam login, and Steam does not say who is playing right now. So far tested with imitated answers only, not with a real family.
- Achievements and playtime count for your account, not for the owner. Leave multiplayer games with anti-cheat alone: a cheating ban also hits the owner.
- Copies count: if the family owns more copies than other people played lately, one is free and the game may run.

## While it runs

- The list shows every game with *hours now / target*, time left and status (running, waiting, done).
- **Auto refresh** (default every 3 minutes) reloads the library, so newly claimed games join automatically.
- **Standby:** when everything is done, the runner waits for new games instead of ending (`watch_for_new_games`).
- **Pause while you play** (0.7.2): if you start a real game yourself, idling pauses and continues afterwards.
- **Playing on another device** (1.5.2): Idling pauses when a game runs on your Steam Deck, laptop or second PC and continues two minutes after you close it. Games this program idles itself never count, although Steam shows them as “playing” too.
- **Right-click** a game: start only this one, skip, open the store page, copy the AppID, set an own price.

## Tripwire: watch the playtime (1.9.4)

- **Notices by itself:** every 10 minutes the app asks Steam for its own hours. It speaks up when nothing is added for two hours although games run, when single games are left out, or when the app and Steam are more than 3 hours apart. The message goes to the log, the PC and the phone, and an all-clear follows.
- **Hardly any false alarms:** Steam often reports late. So only real running time counts, an alarm needs several checks in a row, a pause, a sleeping PC or missing answers from Steam start the waiting again, and the app learns how late Steam usually is.
- **Your choice:** all limits are in the settings under “Tripwire”. The Steam Web API key is needed; borrowed family games cannot be checked.

### Tripwire: how much is missing, why, and how to fix it (2.8.6)

- **No more “something is wrong”:** the tripwire names every game that is affected, with the hours in the app, the hours at Steam, the offset between them and the time since when Steam no longer counts. Below it stands the probable cause, for example an internet outage with its times, on the PC and on the phone.
- **Repair with one tap:** “Restart the game” ends the game, starts it again and makes up the missing time. With “Repair by itself” the app does that alone, at most twice per game; then it says what else helps. Both can be switched off, and the page shows what was repaired and whether Steam counts again.
- **Earlier alarm:** an update of the app no longer starts the waiting all over again. For a game that has already ended, 30 missing minutes are enough for an alarm instead of three hours. Both limits are in the settings.

## Internet outage: keep running, compare afterwards (2.5.1)

- **Keeps calm:** When the internet drops, the app notices it instead of complaining. Games and achievements keep running, only Free Packages waits. Once a minute (adjustable, 1–60) it looks whether the internet is back.
- **Check list afterwards:** Once the PC is online again, the app compares with Steam whether playtime and achievements arrived, and catches up on what is missing. It measures instead of promising: Valve documents that achievements are sent later, but says nothing about playtime.
- **Info board on the phone:** The next time you open the phone app, a board lies over it once: how long the PC was away, what kept running and what arrived. A message tells you when the PC is back and how the comparison ended.
- **False alarm gone:** During an outage the app took its own test connection for a game you had started (“Spacewar”) and restarted another game every minute.

### Tick off internet outages, look them up later, and see all IP addresses (2.8.5)

- **Ticked off means gone:** the note about an outage has a button “Mark as read”. After that it disappears from the overview, on the PC and on every phone. Before, it stayed for a whole day.
- **History of the outages:** the PC writes down when the internet was gone, for how long, and whether everything arrived at Steam afterwards. PC and phone show it under “Internet and IP addresses”, with the number, the total time and the longest one. How long it is kept, whether short outages count and whether it is written at all is up to you (*Settings → Cache*).
- **Which device has which IP:** the same page lists the addresses of the PC and of your phones: home network, mobile network, VPN, and the address the internet sees with its country. A tap copies one. The address on the internet comes from Cloudflare; you can switch that off.

## Protection

- **Refund protection** (0.6.3): games bought less than 14 days ago **and** played less than 2 hours are left alone, so idling never costs you your refund right.
- **Exclusion list:** anti-cheat games are never started.
- Steam allows 32 games at once per account; the program never goes beyond that.

## PC sleep (2.7.9)

The PC does not fall asleep by itself while something runs. When everything is finished, it can go to sleep on request.

- **No more nodding off:** as long as playtime, achievements, free packages or trading cards are running, the PC does not fall asleep by itself. The screen may still turn off, and the moment the work ends the PC may sleep as usual. On battery this is off.
- **A sale counts, too (3.2.8):** while your inventory is being listed on the market, the PC does not fall asleep or switch itself off either.
- **And then lights out, on request:** when everything is finished, the PC can sleep, hibernate or shut down. Off by default (*Settings → PC sleep*), and after one time it switches itself off again unless you want it every time.
- **Nothing gets lost:** first nobody may touch mouse and keyboard for 10 minutes, then a window in front of everything counts down from 2 minutes: cancel, later or now. No program is ever forced to close; if something is unsaved, Windows asks and the PC stays on.
- **Considerate:** it waits while you play, while another program keeps the PC awake (film, download) and, if you like, for certain hours. Runs you stopped yourself do not count as finished. “Stop everything” on the phone cancels it as well.
- **Good to know:** closing the lid or choosing sleep yourself always works. On Linux, shutting down works on GNOME and KDE only, because other desktops do not ask open programs first; macOS has no hibernation.

## Invisible to friends (3.2.9)

- While games idle, Steam shows you as offline to your friends. Afterwards your old status comes back. It changes nothing about your profile: the hours and the recently played games stay visible there, as your privacy settings allow.
- **Hidden before the first game starts:** your status changes first, the games follow. After the last game your old status comes back, even if the program crashed or was closed in between.
- **Off until you switch it on:** *Settings → Invisible to friends*. You choose invisible or offline, the status afterwards, for which modes and between which hours. A status you change yourself stays.
- “As before” only works if Steam tells the program your status. If it does not, nothing is hidden and the log says so. A fixed status always works.
- **On Android and iPhone, too:** the pages for playtime and achievements show whether you are hidden, and “Show me now” or “Hide me again” changes it for this run. All settings are on the phone as well.
- Otherwise the first game waits 12 seconds at most and starts even if Steam does not play along. (*Start games only once I am hidden*)

## Paid prices (3.3.0)

- Reads your own purchase history from Steam, so the price per hour counts with what you really paid. It needs the web login (sessionid and steamLoginSecure). The program only reads: it never buys or returns anything, and the list stays on this PC.
- **The price per hour finally counts with your money:** pick “What I really paid (purchase history)” as the price source, and the target and the statistics use what you paid in the sale instead of the full price. If the program does not recognize a name, you tell it once which game it is.
- Steam only shows the total of a cart. The program shares it out and marks such prices as an estimate (≈).
- **Refunds in view:** Steam takes a game back within 14 days and with less than 2 hours of playtime. The list shows the last day, and the program tells you before it is over or when such a game has become much cheaper. You decide and click in Steam yourself.
- **On Android and iPhone, too:** the page “Paid prices” in the library shows sums, purchases and deadlines, with search and filters. Only admin phones see it unless you choose otherwise on the PC, and the phone keeps nothing.

## What idling costs in electricity (3.0.9)

- **A plain amount instead of a feeling:** the statistics page on the PC and the *Playtime* page on the phone show what idling costs today, in 7 days, this month, this year and in total. Hours that are already recorded count as well. Many games at once are still one PC, so its power is only counted once.
- **An estimate, and marked as one:** the program cannot measure the power draw. It starts with typical values (60 W, 0.373 € per kWh) and says so until you enter your own. If you change a value, the past is recalculated.
- **If the PC is on anyway:** then only the few extra watts of idling count, always or at the hours and days you choose. A second price for the night rate is possible, and 30 currencies.

## One button stops everything (1.9.7)

- **Stop everything:** ends all running work with one click: games, achievements, Free Packages, trading cards, searches and downloads. The program stays open, and automatic starts rest until you start something yourself.
- **Stop everything and quit:** ends everything cleanly, saves and then closes the program for good, with everything in the background. Unlike the X, it never just moves next to the clock.
- **Your choice:** what gets stopped, whether it asks first, how long automatic starts rest and how much time games get to close. Both buttons are also in the menu of the icon next to the clock.

## 🏆 Rank hunter (1.9.5)

- **Total playtime with a live countdown:** the statistics page adds up the hours of your whole library, offline, and counts down to the second until the next goal: 10,000, 20,000, 50,000 … or one every 2,000 hours, as you like. The countdown only moves while games are running.
- **Your real pace:** the program measures how many hours a day really come together instead of assuming 32 games around the clock. If your playtime target is reached before the next goal, it says so. A rank title comes with it, from “Newcomer” to “Lord of the clocks”.
- **Your place on Steam Ladder (2.1.2):** with your own Steam Ladder key you also see your rank in the world, the region and the country, and whom you overtake next and when. Without a key everything else works just the same. The key comes from your account on steamladder.com, is stored encrypted and goes nowhere else. By itself the program asks every 10 minutes (adjustable, 3.0.0), more often only with the button, and links to steamladder.com next to the numbers.
- **Rank hunter: every next place, also far below the top 100 (2.9.2):** Progress every day: the app remembers your place on Steam Ladder at every look. Next to country, region and world you see how many places you have gained since the day before (or a week, a month, the very first look). The next places: a table shows the places right above yours, how many hours they take and about when you get there. Steps, number of rows and comparison can be set, down to every single place. Numbers instead of names: Steam Ladder tells the app only the names of the best 100. The hours for the places below are estimated at first and follow your real climb after about a day. So that your place really moves, the app asks Steam Ladder to read your profile again before a look, at most every 4 hours; this can be switched off.
- **A small party when your total playtime reaches a goal, on the PC and on the phone (3.0.7):** 20,000 hours happen only once: when your total playtime reaches a goal, the PC and the phone app say so. Every goal is celebrated exactly once, also after a restart. If you passed it up to 7 days before this update, the party is made up for. It does not get in the way: a small note with the button “Show picture”, nothing more. It waits while you are playing yourself, and at night until the morning. A picture to share: your hours, the days without a break, the date and the number of games, wide, square or upright. On the PC you save or copy it, on the phone you share it. It stays on your device until you do. All reached goals are kept under Reached goals. Your goals: 20,000 hours is only the start. Under Settings → Rank hunter → Party at a goal you enter as many as you like, also with names, or celebrate the goals of the countdown. Confetti, quiet hours, colours and what is on the picture can be set, too.
- **Ask Steam Ladder again with one tap, on the phone and on the PC (3.0.0):** A button right at the numbers: “Ask Steam Ladder again” is on the phone under Total hours and in the PC window below your places. The phone hands it to the PC, the key stays there. Country, region and world at once: every 10 minutes the PC loads all three. You switch between them at the next places, without a new question. New hours at fixed times: at 0, 4, 8, 12, 16 and 20 o'clock the app asks Steam Ladder to read your profile again. If it refuses, the app tries again every minute. The first time waits for the next of these times. Both intervals can be set. The limit in view: at the bottom you see how many of the 1,000 requests an hour this app has used, and from when Steam Ladder can read new hours. The app counts its own requests, because Steam Ladder does not tell. After “too many requests” it pauses for an hour.
- **Catch-up calculator for the playtime ranking of a game (3.0.8):** When do you pass whom: type in the hours of other players, several at once if you like. The app shows how long it takes and on which day you are in front: if they stop, if they go on as before, and if they run it 24/7. Your own hours are already there. A link instead of typing: paste the link to a public Steam profile, then the PC gets the hours and the pace of the last two weeks from Steam itself. For typed hours the app works out the pace as soon as you type them in again a day later. It also says “never”: a game counts at most 24 hours a day, so nobody who runs it around the clock can be caught. The app also warns you when your target playtime would stop the game before that. Where to find it: right-click a game in the playtime list → “Catch up in the ranking …”, or the button “Catch-up calculator” on the statistics page. The phone shows the result on the page of the game. The app does not read the rankings of single games on steamladder.com; a link opens them.
- **Rank hunter: places and hours in one list, and the number cards on top (3.0.1):** One list instead of two: the next places and the goals in hours stand in one list, sorted by hours. Every row shows the place and the hours next to each other. For a goal like 20,000 h you also see which place it leads to (≈ = estimated). Easier to read across: every other row is shaded, and the row under the mouse stands out. Settings → Rank hunter → Shade the list of places and goals offers rows, columns, both or none. Overview first: the cards with titles, total playtime, account value and achievements now stand above the rank hunter. This can be switched off (Show the number cards above the rank hunter). Better estimate: a fast or slow climb no longer distorts the places close to the top 100, and every row uses the pace shown above the list.

### Compare paid games only, live hours on the iPhone (2.4.9)

- **Two totals below each other:** The rank hunter now shows a table with your whole library and with the paid games only: hours, games, what is running, pace and the next goal. Both count every second.
- **One switch for everything:** Headline, countdown and the table of goals switch between *Everything* and *Paid games only*. Whether games that are no longer sold count as paid is up to you.
- **(2.7.3) New view of the total: “Steam counts”.** It leaves out the games Steam is still learning about, on the PC and in the phone apps, with its own countdown and goals. Tap a line on the phone to switch.
- **(2.7.6) Total playtime with up to 20 decimals:** from the fourth on it is split into hours, minutes, seconds, milliseconds and so on down to attoseconds. It counts live, on the PC and in the phone apps.
- **Honest about the joke:** Steam only counts minutes, the program counts on from there. Its clock ends at nanoseconds. The three steps below that are pure show, and the setting says so.
- **(2.8.4) Countdown without tiles:** the time to the next goal is now written like the total playtime, as one plain line: 3 days · 21 h · 47 min · 49 s. The whole area is more compact.
- **(2.8.4) Two goals at once:** next to the next goal, a second countdown runs to a far one, 100,000 hours unless you change it (*Settings → Rank hunter → Second goal beside it, in hours*, 0 = off). In a narrow window the two stand below each other.
- **(2.8.4) The total in days:** below the total playtime you read “= 730.4 days in total”. It is the same time converted, nothing to add. If you like, it is split into days, hours, minutes and seconds, or turned off (*Convert the total playtime to days below it*).
- **iPhone app:** The total hours show two decimals and count live, with the same switch for paid games.

## Estimated time (ETA)

The program learns how fast it really works and when your PC is usually on. The finish time is a real date. Hover the ETA card to see how it was calculated.

**Total ETA (all modes)** (1.0.7): the strip at the top of the Overview combines Free Packages, Achievements and Playtime. They run side by side, so the total is the moment the slowest mode – the *bottleneck* – is done, not the sum. Claimed games are unlocked first and idled afterwards; Achievements and Playtime share Steam's 32 places. With nothing running it previews the Free Packages steps you ticked.
