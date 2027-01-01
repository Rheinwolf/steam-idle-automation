# Free Packages 🎁

Steam regularly gives away games, DLCs and tools for free ("free licenses"). The program finds them and adds them to your account – like a collector who walks through the shop and picks up every free sample.

## Login

Claiming needs a Steam store login (cookies `sessionid` + `steamLoginSecure`).

1. Tab 🎁 → **🌐 Steam Login**. A small browser window (Edge/Chrome/Brave) opens.
2. Log in as usual (Steam Guard included). The window closes by itself.
3. The cookies are stored in `config.json`, encrypted with AES-256-GCM on every system (since 1.3.6; before, Windows kept them in the Credential Manager), never in plain text. *Remember me* renews them every 24 hours in the background.
4. **Since 1.2.7** the login also survives updates and restarts: when the program starts without cookies, it reads them from the Mini-Browser in the background (it keeps its own Steam login). Closing the login window counts as *cancelled*.
5. **Renewed in time:** up to three hours before the Steam sign-in runs out, the program fetches a fresh one in the background, without interrupting Free Packages. For this, tick *Remember me* once when you sign in. The small browser window is now closed properly, so the sign-in is really kept. **Only Free Packages waits:** if you do have to sign in again, playtime and achievements keep running. After the sign-in Free Packages goes on with the same package. No message holds the whole program up any more. (2.0.0)

## Search and filters

- Types: games, demos (off by default), DLC, software, soundtracks, mods.
- Only with achievements (on), only with trading cards, search term.
- **Only giveaways** (`free_only_promos`): only limited-time -100 % offers, no free-to-play.
- **Only wishlist**, skip ignored apps, skip what you own.
- Paste a list of SubIDs from **SteamDB**.

### Fine filter for Free Packages (1.5.1)

- **Filter by rating, tags and language:** Free Packages can be narrowed down by minimum rating (share of positive reviews, minimum number of reviews), wanted and unwanted tags, and languages, if you like only with full audio. For DLC and demos without reviews of their own the base game's rating counts. Nothing is thrown away: relax the filter and the titles are back at once.
- **Playtests are a type of their own:** switched off by default. Open playtests are joined directly, closed ones are only requested if you allow it. They do not count towards Steam's activation limit.
- **Claiming pauses while you play:** when a game runs that the program did not start, claiming waits and goes on once you close it, if you like only after some extra minutes. On by default.
- **After updating:** the catalog asks Steam once for the languages of all titles (about 25 minutes in the background). All options are in `config.json` (`free_*`).

### New free packages live from Steam (1.8.4)

- **Minutes instead of the next search:** Steam keeps a public list of everything that changes in its store. The program now reads it every five minutes, and a new free package goes to the front of the queue in Free Packages, before the thousands that are already waiting. Until now it only turned up when the whole list was searched again.
- **No login:** the list is read anonymously, without your account, name or password. Only claiming needs your Steam login, as before.
- **Free, but not out yet:** such packages are remembered and added once they are released. What was missed while the program was closed is made up for at the next start.
- **The Steam catalog stays fresh too:** the same list names every game, DLC and demo that has just changed. With the Steam catalog switched on, the program looks them up in the Store and writes the answers straight into the cache: price, discount, release date, reviews, new titles. The regular catalog update stays on for what Steam's list no longer covers.
- **You decide:** nine options in the new box *Live from Steam* in Free Packages: how often, what goes to the front, what is reported, whether finds are claimed at once even while Free Packages is not running (off by default), and how long everything is remembered.

### Every game brings its free DLCs along (2.4.6)

- **Game first, DLCs right behind it:** Each time a game is added, the program asks Steam which of its DLCs are free and puts them next in line. So the base game is already there, and “needs the base game” no longer happens to them.
- **Games you already have:** They are gone through in the background, and again after 14 days. What is found stands in the list with its number of achievements. Anything that costs money is dropped.
- **Free, but only via Steam:** Some free DLCs have no package on the web, so only Steam itself can add them. The list keeps them under *Skipped*, a right-click opens them in Steam, and on request the program does that by itself.
- **Your choice:** Nine options in the new box *Free DLCs of your games*: which games, what goes to the front, what is added without *Start*, messages, and how often to look again.

### “19 not loaded yet”, although everything was there (2.4.7)

- **Counted correctly:** Packages from the live stream and free DLCs were in the list, but not in the *loaded* number. So the page asked for packages that no click could load. Now everything in the list counts, and something is only missing while the search is really unfinished.
- ***Load ALL* answers:** While packages were being added or the program waited for Steam, a click on it showed nothing at all. Now a short message tells the result.

### The window stood still although only the background was busy (2.5.3)

- **Free Packages:** The page read Steam's long list of packages again and again in the window itself. Now this happens in the background, and only when Steam has changed the list.
- **Inventory and statistics:** Prices after fees are calculated once per price instead of once per line. The statistics are counted beside the window.
- **No game lost during an update:** If Windows or a cleaning tool had emptied the temporary folder, single games could not be handed over to the new version. The folder is now simply created again.
- **The log names the culprit:** If the window does not answer for more than 1.5 seconds, the log also notes which other part of the program was busy.

## Checks before claiming (0.6.2)

The program asks Steam what you already own, what's on your wishlist and ignore list, and skips packages that Steam would refuse anyway (DLC without base game, no store page). Saves time and activations.

**DLC, soundtracks and mods (0.9.2):** the base game comes from Steam's store data or, for community mods, from the store page. Steam refuses such a package without its base game with an empty HTTP 500; the program then checks the store, skips the package for good (*needs the base game …*) and does not count it as a cooldown sign.

**From the catalog** (1.2.0): with *Cache the whole Steam catalog* on, the base game and the paid/free check come from the catalog first, and free apps from the catalog that you do not own yet (0 € with a package, free to play) are added to the list.

**Free Packages: free base games, paid games, retry button (0.9.3):**

- **Free base game first:** when a DLC needs a base game that is free itself (free to play or a -100 % giveaway), the program adds the base game first and then the DLC, instead of skipping the DLC for good. Some free-to-play games (e.g. *Simutrans*) can only be added in the Steam client – then the DLC says so, and right-click › *Add base game in Steam (client)* opens Steam's install window (just close it, the game stays in your library).
- **Skips come back by themselves:** DLCs waiting for a base game return to *Open* as soon as you own the base game.
- **Paid games are no longer tried:** Steam's "free" search also lists games in a free weekend or trial (e.g. *Battlefield 6* for 17,49 €). They are now skipped as *Costs money* before the program even looks for a licence.
- **Retry button fixed:** *Retry skipped ▾* opens a menu: all skipped packages (except already owned and manually skipped ones) or one kind of skip, each with its count. Before, it only took back "rejected" packages, so it seemed to do nothing. "Costs money" skips are checked again after a week.

**Retry protected achievements, a real Free Packages reload, row highlight (0.9.4):**

- **🔄 Reload really starts from zero:** a short dialog asks what to wipe: the search cache (list, total, achievement counts), the App-details cache (prices, base games), automatic skips (costs money, base game missing, no free package …) and, if you want, your own manual skips. The choice is remembered. Titles already added always stay. The counters start at 0 and grow again while the whole Store is searched. *⚡ Load ALL* in contrast keeps everything and only continues where the last search stopped.
- **Row highlight goes away:** clicking anywhere outside a list (above it, on a button, in another list) or on an empty part of the list now removes the highlighted row. Picking an entry from a right-click menu keeps it.

**Counters while searching, windows on the right monitor (0.9.7):**

- **Counters while the search runs:** *Loaded / Total* shows Steam's total with a *~* until every page is loaded (Steam only estimates it), and *open* counts only titles that are already loaded – the same number as the *Open* tab, e.g. *10,530 open · ~13,104 not loaded yet*. Before, titles not loaded yet counted as open (23,634 instead of 10,530). The progress line reads *Loaded: 11,600 / ~24,704*.
- **Windows open on the right monitor:** extra windows (Reload dialog, history, licence clean-up …) and message boxes open centred over the program window, on the same monitor. Before, Windows put them top left on the main monitor – with the program full screen on a second monitor that looked like a crash.

**A clear reason instead of "no free SubID" (0.9.8):**

- **Clear reasons instead of "no free SubID":** when a store page offers nothing to add, the list now says why: *costs money (17,49€, -75%)* for games that are only discounted or in a free weekend, *Early Access without a buy option – no longer sold to new players*, *removed from sale*, *not released yet (coming soon)*, *free to play only through the Steam client* or *no buy option on the store page – delisted or not sold in your region*. Paid titles land in the *costs money* group and are checked again after a week.
- Entries skipped before keep their old text until you use *Retry skipped*.

**Early Access, closed playtests, Steam decides about the limit (1.0.0):**

- **Early Access is recognised now:** 0.9.8 still wrote "no free SubID" for Idle Medieval Tavern. The reason: every Steam store page carries a style rule that mentions the buy box, even when the page has no buy box at all, and the check took it for one. Only a real buy box counts now, so the list says *Early Access without a buy option – no longer sold to new players*. When `/api/appdetails` knows nothing about an app (delisted games), the store page itself is read too instead of "no store page for your account".
- **Closed playtests:** Gridiron, NightSpawn and similar pages only offer *Request access* – the list now says *closed playtest – only via "Request access" on the store page*.
- **Steam decides about the limit, not our counter:** the own counter (about 30 per 90 minutes) only guesses Steam's limit; manual adds and the other app can make it run ahead (it showed 32/30 while adding by hand still worked). When it says "full", the next package is tried anyway: if Steam accepts it, Steam decides from then on until it reports the limit itself; only then the cooldown starts.

**Claim order = list order (1.0.3):**

- **The visible top is taken first:** with *Store scan: newest* and the list sorted by achievements, the claimer took the newest titles (often without a known achievement count, so far down the list) while the top of the list never moved. It now takes packages exactly in the order the list shows: the title at the top is checked, added and leaves the *Open* list, then the next one moves up.

**Login page while logged in = activation limit (1.0.5):**

- **No more false "session expired":** after about 30 claims in a few minutes Steam answered the next ones by sending them to its login page – while the login itself was fine (the check said *logged in* every time). The app took that for an expired session, renewed it again and again and finally asked for new cookies. Now it checks the login: logged in, yet sent to the login page = Steam's activation limit, so the normal cooldown starts and the session is left alone.

## Steam's limit

Steam allows about **30 activations per 90 minutes** (rolling window). The program counts them itself (`free_window_limit` / `free_window_minutes`, adjustable) and waits during the cooldown (default 91 minutes) instead of hammering Steam.

## Errors explained

Every Steam answer (all 84 purchase-result codes) is shown in plain words, grouped (limit, already owned, region lock, …). **HTTP 403 with a valid login** = this package is blocked, it is skipped. If a package is refused, random others decide (`free_random_checks`, 2 by default): if one goes through, the refused package is skipped, otherwise the program pauses. Right-click › *Skip* / *Retry* by hand.

**No internet (0.8.9):** if Steam cannot be reached at all, this is not counted as a refusal. The program shows *No internet*, waits until the connection is back and then retries the same package. Outages therefore never trigger a cooldown or an automatic skip.

## Claiming only (since 1.0.5)

*Start* only claims packages. With the endless loop (`pipeline_loop`) on, the next packages are fetched automatically after the cooldown. Achievements and Playtime are started separately on their own tabs; the former automatic chain (reload library → achievements → playtime) was removed in 1.0.5.

## Watcher (0.6.9)

Checks every N hours for new giveaways (`free_watch_hours`, 0 = off) and claims them (or only reports them).

## Clean up free licenses (0.7.0)

Lists free licenses on your account with type (game, demo, DLC, software) and achievements. Remove the ones you don't want (e.g. all demos). **Games with achievements are protected** by default.

**Why did Free Packages suddenly show ~29,000 entries instead of ~24,700?** Up to 1.4.4 the whole-Steam catalog added about 4,600 announced but unreleased (*Coming soon*) games that Steam calls free. No demos were added. Since 1.4.5 they stay in the cache and only show up once released.

## Free games at other stores (2.6.4)

Looks at what Epic, GOG and Prime Gaming are giving away and tells you. No sign-in at these stores is needed, and nothing is claimed for you: the button opens the store page, the rest is yours. Prime needs a paid Amazon Prime membership, and Amazon names no end date.

- **One list for three stores:** *Free Packages → Epic, GOG, Prime* shows what Epic, GOG and Prime Gaming are giving away right now, until when, and what has been announced. One click opens the store page.
- **Tells you in time:** New free games are reported on the PC, on the phone and, if you like, on Discord and the like. Under “Advanced” you can add a reminder before the end and announced games. What you tick off is never mentioned again.
- **No sign-in, no claiming:** The app only reads public pages of the stores. Fetching the game stays your job; think of it as the friend who shouts “free pizza” but does not carry it home for you.
- **Honest about Prime:** Amazon only names the day a game begins, never the end, so the list says “end not stated”. Prime games need a paid Amazon Prime membership.
