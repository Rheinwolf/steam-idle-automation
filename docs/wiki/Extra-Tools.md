# Extra tools

Besides idling, the program brings a small toolbox. Most of it is in **⚙ Settings** or on the **🎁 Free Packages** tab.

## 🃏 Trading cards (0.7.1)
Idles games that still have card drops and checks your badges page every 20 minutes (`cards_check_minutes`). 4 games at once by default (`cards_parallel`). Needs the Free Packages login.

1.6.1: **Farm cards in your order:** seven orders (fewest drops, least played, random …) and an optional warm-up that first runs many games side by side until their cards can drop.

### Every open trading card in one sweep, with a message when a card has arrived (3.0.4)

- **One after the other:** the “Trading cards” button beside the playtime list works through all games that still have cards. Games under 3 hours warm up together first, then each runs alone until its last card, is closed, and the next one starts. With several games at once Steam hardly gives any cards.
- **You see when a card is there:** every game shows how many cards are left and roughly when the next one comes. A list keeps what has arrived, with name and time, and your phone gets a message: for every card, for every finished game, only at the end, or never. The phone app has a page for it that also starts and stops the sweep.
- **Playtime and achievements wait meanwhile** and then go on by themselves, so they collect no hours in that time. If you do not want that, switch off “Pause Playtime and Achievements meanwhile”; the cards then come more slowly.
- **Your own numbers stay:** if you had changed the number of games or the warm-up before, “My own numbers” is selected. Everyone else gets “In one sweep (recommended)” instead of four games at once.

### Card watch (3.3.1)

- A new game often brings trading cards along, and nobody collects them until somebody presses start. The card watch reads your badges page every few hours and starts the collecting itself. It needs the web login (sessionid and steamLoginSecure). If you stop it by hand, those games stay alone until more cards come.
- **Off until you want it:** choose how often it looks, whether it collects or only tells you, whether all open cards count or only new ones, how many must be waiting and whether running playtime comes first.
- Cards need more than two hours of playtime, and that ends the right to a refund. With the refund protection on, the watch waits; starting by hand always takes every game.
- **On Android and iPhone, too:** the trading card page says when the PC last looked, when it looks again and why it is waiting. All settings are there as well.

## 🛒 Inventory & market (1.6.1)
- **Inventory & market** (next to the trading cards): all your Steam items with the cheapest offer, what you get after Steam's fees, their gem value and whether selling or gems bring more. Badges show which cards are missing and what they cost. Your own listings are compared with the cheapest offer.
- **Missing cards at the trade bot:** the badge list shows which missing cards the bot of SteamCardExchange has in stock. Open a set and every missing card shows its stock and price in credits. It is only shown and linked, the app never sends a trade offer. one request covers all games and is kept for 6 hours. It only runs when you ask for it, without login or account data. Filter, limits and automatic lookup are adjustable (`market_trade_*`). (1.9.1)
- **Selling only after your yes:** it is switched off until you allow it. Then you see the exact list with prices and confirm it, and Steam asks once more in its own phone app. One copy of every item and all foil cards stay, expensive items are only offered one at a time, there is a daily limit, and a sale whose answer got lost is never repeated.
- **Adjustable:** price rule, lowest price, pauses, limits and more (`market_*`, `cards_order`, `cards_warmup_*` in `config.json`). Tested with sample data, not yet with a real sale on Steam.

### More for cards and market (1.8.9)
- **Highest buy order:** the inventory shows what someone would pay for an item right now. *Sell to buy orders* sells at once at that price, but only from a share of the cheapest offer that you set (default 70 %).
- **New prices for your own listings:** the program works out new prices by your price rule and shows old and new side by side. Only what you confirm is changed. You set how far a price may fall, from which age and from which difference it is touched.
- **Booster packs:** a new tab shows for which games you can make packs, how many gems they cost and whether that pays off. Make and open packs right there, after a preview and your yes. Because neither can be undone, both are off until you allow them.
- **Tested with sample data only:** nothing of this has been tried on a real Steam account yet. Start with one cheap item.
- **“Not signed in” although you are:** Steam issues a login of its own for its community pages. The program now fetches it by itself through its login window; before, it sent the store's login, which Steam refuses there. Card farming and the count of free sale items in the event helper had the same cause. If the program has no saved login window yet, sign in once more.

### Inventory as a page of its own (1.9.3)
- **Everything in one list:** the new *Inventory* page in the main window shows all your Steam inventories together: cards, backgrounds, emoticons, booster packs and the items of your games. Each with its value after Steam's fees, as a list or summed up by game, with filters for game, kind, state and price.
- **Clear it all out:** *Sell everything shown* offers whatever your filter leaves. Before that you see every item, the number of pieces and what you get after the fees; without your yes nothing is sold. Depending on the account Steam then wants each listing confirmed in its phone app. The program tells you so, but cannot do it for you.
- **Favourites stay safe:** *Protect / unprotect* keeps an item from being sold, turned into gems or opened. *Never sell items of this game* leaves out a whole game. Items above a price you set (default 2) are only offered one at a time.
- **Rules of its own:** lowest price, copies that stay, kinds, daily limits, pauses, columns and double-click are set right on the page. The market window keeps its own, more careful rules. The list can be saved as a CSV file.
- **Tested with sample data only:** nothing of this has been tried on a real Steam account yet. Start with one cheap item.

### The price history of the whole market (2.4.4)
- **“Price history of the whole market” (off by default):** Loads what each of about 460,000 items has cost since it exists: your own items first, slowly and without your login. That takes roughly six to seven weeks of running time and about half a gigabyte; the program works both out before it starts. It goes on after every restart, can be paused, and waits while your inventory or the market list is loading. Scope, order, time span, pace and size are options.
- **“How often to update”:** Your own items (daily) and the whole market (every 7 days, was 30) now have an interval each, from daily to yearly or only by hand. Before the whole market is loaded every day, the program warns you with numbers: about 14 GB of download a month.
- **Loaded once, continued for free:** After that, every update of the market list adds the new price. The market view has a 30-day column, and a chart opens without asking Steam again.

### Swap spare trading cards with friends (2.6.5)
- **“Card swaps” in the inventory:** The app compares your spare cards with the public inventories of your friends and lists swaps one for one, always the same game and the same kind. You can add other people with their trade link.
- **It only looks:** The app never sends, accepts or confirms an offer. It shows the exact list and opens Steam's trade page in your browser; you put the offer together, send it and confirm it yourself. A message for the chat is ready to copy.
- **“Swap cards” in the settings:** What each of you may get, how many copies stay, foil cards, finished badges, price limit, skipped games and the pause between two inventories. In a narrow window the inventory now shows a list instead of cut-off tabs.

### A watch list with a price alarm for the Steam market (2.6.1)
- **“Watch list” in the inventory:** Put items on it with a right-click, from your inventory or the whole market, or by the link of a market page. For each one you choose a lowest and a highest wish price, a rise or fall in percent, the time span and its own interval.
- **It only tells you:** The alarm never buys or sells anything and asks Steam without your login. It rings once, is ready again when the price has gone back, and comes to the PC and the phone. In the quiet hours it waits until they are over.
- **“Price alarm” in the settings:** How often it checks, which price counts, how many checks in a row it takes, reminders, quiet hours and the pause between two questions. Under heavy load it slows down by itself.

### The inventory remembers everything (2.3.8)
- **Contents and prices stay:** The Inventory page opens at once with what it knew last, even offline or without a sign-in. Old prices turn grey instead of disappearing. Nothing is ever sold by an old price; Steam is asked again first.
- **“Price history”:** Right-click an item for its chart with pieces sold, a 30-day trend column, and export as CSV. “Worth over time” shows what your inventory was worth day by day.
- **“Whole market” (off by default):** Puts about 460,000 items with price and offers into the cache and makes them searchable. It asks slowly and without your login, remembers its place, and can be paused. All limits are options.

### A logbook for the inventory (2.4.0)
- **Every item has a history (off by default):** Once switched on, each reading of the inventory notes with date and time what is new, gone, more, fewer, dearer or cheaper. A game whose inventory Steam does not hand out does not count as gone. The time before it is switched on cannot be made up for.
- **“History”:** A new view lists all changes; “What was there on a day” shows what you owned on any day and what it was worth then. Right-click an item and choose “Number and price over time” for its chart, list and CSV export.
- **You choose how long:** 3, 7, 14 or 30 days, 3 or 6 months, 1 year, everything, or your own number of days; for all items or for a single one. A shorter time asks before older entries are deleted. The inventory can be read by itself every 24 hours, so no day is missed.
- **Charts** of prices and worth now also offer 3, 7 and 14 days and 6 months.

### Sell the whole inventory at your own speed (3.2.5)

- **You set the speed:** before a sale starts, the preview asks how often an item is listed: every 5, 10, 15, 30 or 60 seconds, or any number from 2 seconds to 1 hour (10 by default). It shows right away how long everything takes and when it is done.
- **So that Steam Guard keeps up:** if you like, take a longer break after a number of items, wait while too many listings are still unconfirmed, and choose the order (as in the list, dearest or cheapest first, game by game). Confirming stays with you, in the Steam app.
- **Pause at any time:** a bar shows what is listed, when the next item follows and how long it still takes. You can pause, continue, stop or change the speed in the middle. What is already listed stays listed.
- **Android and iPhone:** while the PC is selling, the home page shows the same with pause, stop and speed. The phone never starts a sale and never confirms one.

## 🧩 Buy missing cards (3.2.7)
Works out how many of each card you still need up to the badge level you chose, and opens Steam's page with the right numbers filled in. You press the button there yourself; the program never buys anything.

- **The right number of each card:** for a level 5 badge you need five of each. With 5 of 10 cards you get five of each missing one and four of each you already have. Extra copies and the levels your badge already has are taken off.
- **One set or many at once:** pick sets by hand or take the suggestion, for example only sets you have started, only games with a certain number of hours, only so many sets, or only up to a budget. Sets with one very expensive card can be left out.
- At Steam, check the prices and press the button there. Steam places buy orders and needs enough money in your Steam Wallet. Cards you buy cannot be sold or traded for a week. Buy orders that are still open are not counted here.
- **Where to find it:** the button “Buy missing cards” in the inventory, among the free tools and in the window *Inventory, badges and market*. “Into the basket at Steam” opens Steam's page with everything filled in; if it does not fit on one page, the pages follow one after another.
- **On Android and iPhone, too:** “Buy missing cards” in the statistics and on the page of the trading cards. The PC does the sums, the phone opens Steam's page in its browser, where you have to be signed in.
- **All of them, not just the first ten:** the PC now reads the prices of all matching sets bit by bit, whether or not the phone is open. It asks slowly enough for Steam, so a long list takes some hours, and after a restart it carries on where it stopped. (3.9.8)
- **An old price stays visible, with its date:** it used to vanish after six hours and came back as “price unknown”. The basket is still never filled by old prices; the PC asks Steam again first. (3.9.8)
- **You can see how far it is:** PC and phone show, for example, “120 of 507” and say why a price is still missing. (3.9.8)
- **Finish what you have started:** the list now shows only what the next badge of each set still lacks, so 22 cards per set become a handful. The count up to the chosen badge level is one tap away. (4.0.1)
- **Sort it your way:** fewest missing cards, cheapest, most played or by name, now on the phone as well. (4.0.1)
- **What it brings:** the page says how many badges, and about how much money, the next Steam level takes, and how many XP all open sets give together. Complete sets and cards that still drop for free are counted separately. (4.0.1)

## 🏅 Your Steam level and the cheapest way up (3.3.5)

- **Where you stand:** the window “Steam level” on the Free Packages tab shows your level, your XP and how many are missing. It also says where your XP come from and what a higher level gives you: more room on the friends list, a new showcase every ten levels and booster packs more often.
- **The cheapest way up:** choose the next level, the next full ten or a level of your own. The program picks the badges whose missing cards cost the least, puts those first that you can make for free with cards you already have, and adds up the price.
- **Your rules:** a price limit for one badge level and one for everything together, how high a badge may go, with or without foil cards. Games that still drop cards for you are left out unless you want them in.
- **Nothing is bought by itself:** Steam's own page opens with the missing cards, and you press the button there. Before the next purchase that set is read again, so nothing is bought twice.
- **On Android and iPhone, too:** the page “Steam level” in the library shows level, goal and list. Phones that may control the PC can have it ask Steam again and look for cheaper sets. On the PC you choose which phones see it.
- It needs your Steam Web API key and a public profile, and for the way with cards your sign-in at Steam's website. If you like, the program looks regularly and tells you about every new level; that is off until you turn it on.
- **No more empty list without a word (3.7.5):** if the way to the next level offers nothing, the desktop app and the phone app now say why and what helps, for example because your badges are finished or because games still drop free cards. If Steam rebuilds the page again, they say that too.

## 🩺 The Steam check notices when Steam changes something (3.3.7)

- **What it does:** Steam sometimes rebuilds its pages without saying a word, and then a list in this program stays empty. The window “Steam check” on the Free Packages tab asks Steam the 26 questions the program otherwise asks, too, and shows for each whether the answer is as expected and what needs it.
- **It tells you what is really wrong:** Has Steam changed something, has your sign-in run out, is your Web API key not accepted, is your profile private, or is Steam down for a moment? Every line has an explanation in plain words, and what you can do.
- **A report to copy:** one button copies the result as text, so a repair can start at the right place. It holds no key, no account name and nothing from your answers.
- **By itself, if you like:** the program looks regularly and tells you when Steam answers differently, and again when it works. It only speaks up when a second look finds the same, so a short hiccup stays quiet. This is off until you turn it on.
- **On Android and iPhone, too:** the page “Steam check” in the library shows every line, with what needs a look first. Phones that may control the PC can start a check. On the PC you choose which phones see it.
- It only reads: nothing is bought, sold or changed. Questions that need your key or your sign-in are left out when there is none, and you can deselect each one.

## 💖 Wishlist and deal alarm (0.7.5)
*Wishlist …* on the Free Packages tab: your wishlist with today's prices, discounts and when the sale ends. The **deal alarm** checks every N hours (`wishlist_check_hours`) and writes a log line when a game reaches your minimum discount (`wishlist_min_discount`, default 50 %) or price limit (`wishlist_max_price`). Each price is reported once.

### Wish prices for your wishlist (3.3.3)

- **Name your price:** every game on your wishlist can get a price of its own, a minimum discount or “only at its lowest price”. When that is met, you hear about it. All other games follow your general rules, and single games can be silenced.
- **Is it really cheap?** The list shows the lowest price next to today's price. With your own free IsThereAnyDeal key it is the lowest price Steam ever asked; without one the program uses the prices it has seen itself.
- **Told once, and in time:** a message on the PC, on the phone and, if you like, on Discord and the like, each offer once. If you want, you also get a reminder some hours before an offer ends. Until now there was only a line in the log. The program never buys anything.
- **On Android and iPhone, too:** the page “Wishlist and deal alarm” in the library shows prices, lowest prices and when an offer ends, with search and filters. Phones that may control the PC can set wish prices there. On the PC you choose which phones see the list, and the phone keeps nothing.

## 📅 Release calendar (2.8.1)
Shows when the games on your Steam wishlist come out and tells you before it happens. Steam names an exact day for some games and only a month, a quarter or a year for others; those stand below the month, because the calendar never invents a day. No sign-in is needed, but the wishlist must be public or a Web API key entered.

- **Your wishlist as a calendar:** *Free Packages → Release calendar* shows every game on the day it comes out, with its picture, month by month or as a list with a countdown. One click opens the store page.
- **Tells you in time:** you get a message the day before, when a game is out, when a date is announced and when it is moved. On the PC, on the phone and, if you like, on Discord and the like. Single games can be muted.
- **Never invents a day:** if Steam only names a month, a quarter or a year, the game stands below the month instead of on a made-up day.
- **Take it along:** all exact days can be saved as a calendar file for Google Calendar, Outlook or the phone. No sign-in is needed, but the wishlist must be public or a Web API key entered.

## 📰 News of your games (3.2.4)
Patch notes and news from the makers of your games, as Steam publishes them. No sign-in and no key are needed. Steam is asked game by game: often for what you play, rarely for the rest.

- **One list for all your games:** the button “News of your games” on the page *Statistics* shows patch notes and announcements of the games you own, newest first. Only patch notes, only unread, only games with a star, or a search. You read the text right in the app, in your language where the makers translated it. A right-click on a running game opens its own news.
- **Tells you when you want it:** give your favourite games a star and you get a message when something new appears, on the PC, on the phone and, if you like, on Discord and the like. Several posts are collected into one message.
- **Easy on Steam:** no sign-in and no key. The app asks game by game, at most 240 times an hour: often for what you play, rarely for the rest. With a large library it takes a day or two until every game was asked once. How often and for which games can be set.
- **Android and iPhone:** the same list opens from the page *Library* of the app, and every game page leads to its own news. What you read on one device is read on all of them.

## 🔑 Redeem keys (0.7.4)
Paste many Steam keys at once; the program redeems them one by one and respects Steam's limit. The result list (`keys_redeemed.json`) stores keys only **masked**.

## 💾 Savegames (0.7.8)
Lists every game with Steam Cloud saves on this PC. Back up selected or all games as ZIP, keep the newest N per game (`savegame_keep`), restore any backup. Before every restore the current files are backed up first. To move saves to another PC: copy the backup folder, choose it there, restore.

**Save places beyond Steam Cloud (1.3.9):** with the Ludusavi database (open manifest, downloaded on demand, cached, updated weekly by ETag) the window also finds saves in AppData, Documents, the game folder and the registry. Each place is stored portably (`<winAppData>/…`), so a restore works on another PC. Options: which games, save/config places, other systems, Proton, registry, safety brakes, more game folders – basic view plus "Advanced". Licence: Ludusavi Manifest MIT, data PCGamingWiki CC BY-NC-SA 3.0.

**Savegame editor (1.4.1):** *✏ Edit save…* opens the selected game's save files and changes single values: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs in the registry and gzip/zlib-packed saves in their own format, everything else as hex (search for numbers and text, patch bytes). Only changed values are written, the rest stays byte for byte. Before every save the file is copied to `savegames/editor/<AppID>/` (*Undo* brings it back); if the game changed the file meanwhile nothing is written. Close the game first. 22 options (`save_editor_*`).

**New main tab *💾 Savegames* (1.4.7):** every game of your library in one list, with the saves found on this PC next to it (Steam Cloud folders and the Ludusavi places): source, files, size, last change and the backups made so far. Search by name or AppID, show all games, only those with saves or only those without, and sort by name, last change, size or AppID – no matter what is idling. *✏ Edit save…*, *💾 Back up now*, *📂 Open folder* and *Show places* work on the selected game; *📄 Open any file…* opens a save the search did not find. Before, the savegame editor was four clicks deep under *Settings → Extras → Savegames*. *✏ Edit save…* opens the editor for that game right away, *🗂 Savegames …* opens the backup window with the game already selected. search automatically when the tab opens, also list saves of games that are not in the library, show backups, and what a double-click does (edit, show places, open folder, back up). Stored in `config.json` (`savetab_*`).

**Savegames in plain words, cheat menu and mods (1.5.7):**
- **Money instead of gibberish:** money, experience, cookies or orbs are shown as plain values with quick buttons (+1,000,000, ×10, Max) and ready-made cheats such as “repair everything” or “all skills”. First games: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheats & plain text:** this new button in the Savegames tab also lists the codes, console commands and launch options the games have themselves (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 games in all) and puts a finished save in place (Tomb Raider 2013, Just Cause 2).
- **Mods from their own GitHub repository:** installed, updated and removed with one click, first the Buckshot Mod Menu. A setup is only started when its checksum matches the one GitHub reports.
- **Offline only:** online games and games with anti-cheat stay locked. Every save is backed up before a change and read again afterwards. The truck values were checked with real saves, but not yet inside the running game. Options: `cheats_*` in `config.json`, own game descriptions included.

**Savegames of games that are not from Steam, safer registry saves (2.5.5):**
- **Games not from Steam:** The *Savegames* tab now also finds saves of games you added to Steam yourself and of games in folders you name. It looks them up in the Ludusavi database (about 2,700 games that are not on Steam, plus those that also exist elsewhere).
- **Own games:** For everything no list knows, enter a name and pick the folders or files. Backing up and restoring work as for every other game. Whole drives and folders such as Documents are refused.
- **Registry saves restored safely:** Before a restore, the present registry keys are now backed up too, and the question lists the keys. Only keys the database assigns to this game are written; everything else in a backup stays out. If one part of a backup is broken, nothing is changed at all.
- **No more half values:** Unity games store some numbers in an unusual form that backups used to cut in half. They are now kept byte for byte. New options: also keys for all users, keep newer values or restore exactly, size limit. Registry saves of games running through Proton on Linux are not covered yet.

### Savegames backed up by themselves (3.3.4)

- **Play, stop, saved:** when you stop playing a game, the program copies its savegames. It compares them with the last backup first, so nothing is copied twice when nothing has changed.
- **It tidies up after itself:** five automatic backups per game stay, or as many as you like. You can also set an age and a limit for the space they take. The newest one always stays, and backups you made by hand are never deleted by this.
- **Your rules:** all games, only some, or all but some. If you like, it also backs up when a game starts or every few minutes while you play. The button “Back up what has changed” does it at once for all games. You hear about it only when something goes wrong, after every backup, or never.
- **On Android and iPhone, too:** the page “Savegames” in the library shows which games have backups, from when and how large. Phones that may control the PC can start a backup there. No file ever goes to the phone, and backups are put back only on the PC.
- It works while the program is running, for games you start through Steam. On a Mac, Steam does not say which game is running, so there only the button works. It is off until you turn it on in the settings.

## 💽 Disk space & installs (0.7.6)
Every Steam library folder with free space, every installed game by size and last played date, *Open folder*, *Uninstall in Steam*. **Leftovers** (shader cache, workshop files, abandoned downloads of games that are gone) go to the **recycle bin** only – never deleted for good, never a game folder.

### Which games can go when a drive is full (3.4.0)

- **Idling is not playing:** Steam writes “last played: today” on every game that was idled. The program takes its own idling off first, so you see what you have really not touched for years.
- **Only as many as needed:** you say how many GB should be free. The program marks just enough games for that, large ones you have not played for a long time first, and counts what Steam forgot to delete before that.
- **Steam does the uninstalling:** you choose, Steam asks once more for each game. The list shows which games have a savegame backup, and one button makes the missing ones first. You can idle a game without installing it.
- **Your rules:** warn below a number of GB or a share of the drive; suggest the largest, the longest unplayed or the least played first; recently played, new and often played games stay; single games and drives can be left out for good.
- **On Android and iPhone, too:** the page “Make room” in the library shows every drive and the same list. Phones that may control the PC can protect a game. Nothing can be uninstalled from the phone.
- The list is in the window “Installation and disk space” on the tab “Make room”. The message about a nearly full drive is off until you turn it on, under “Make room on full drives” in the settings. Only idling this program has written down can be taken off.

## 🗂 Tidy collections (0.8.0, optional)
Builds extra Steam collections by rules you tick: genre, playtime groups, installed, free licenses, 100 % achievements. **Nothing happens by default.** Your own collections are never touched – the program only writes collections with its own name prefix (`SIA · `). Steam must be closed; a backup is made first, *Restore backup* undoes it.

### Collections that fill themselves by rules (1.5.3)
- **“All demos”, “all with 100 % achievements”, “everything rated 90 % or better”:** in *🏷 Tidy collections* each rule keeps one Steam collection filled – or one per genre, main tag, rating, type, release year or developer.
- **Templates and rule editor:** 16 ready-made rules under *From template*, or your own from 28 conditions (type, genre, tags, rating, achievements, playtime, price, Steam Deck, own collections …), combined with “all” or “at least one”. Smallest size, “only the best 20” and exceptions are under *Advanced*; the number of matching games is shown live.
- **Nothing without preview and backup:** the preview names every game that comes in (＋) or goes out (−), only changed collections are written, and the backup is compared with the original first. While store data is missing, writing is locked. Your own collections are never touched.
- **In the collection rules (1.9.0):** playthrough time, share of it you have played, days since you last played and ProtonDB are new conditions, so “Steam Deck verified and under 10 hours” is one rule. New templates include *Mastered* (100 % achievements and longer played than a playthrough takes) and *Abandoned* (started, not finished and untouched for months). ProtonDB is asked for one game at a time and only for games that pass every other condition. Answers are kept. While a rating is missing, writing collections stays locked, so no game drops out by mistake. Playthrough times come from IGDB with your own free key or from times you typed in.

## 🧹 Steam leftovers
Removes empty `shadercache` folders and orphaned registry keys of uninstalled games (on by default, `cleanup_steam_leftovers`). Buttons *Clean Steam leftovers now* and *Restart Steam*.

## 👥 Steam accounts (1.5.9)
- **One click instead of signing in:** *Settings → Steam accounts* lists the accounts Steam on this PC already remembers. The program stops what is running, closes Steam, sets the other account and starts Steam again. Passwords are never read, asked for or stored.
- **Every account keeps its own things:** finished games, Free Packages history, playtime and achievement settings, exclusions, Web API key and store login belong to one account and come back when you return. You choose what is kept apart. If one program switches, the other one follows.
- **Nothing gets lost:** the two Steam settings are backed up before every switch and put back if something fails, a switch interrupted by a crash is finished on the next start, and afterwards the program checks who really signed in.
- **After the switch** nothing starts by default; if you like, what was running before or what ran last on that account. Under *Advanced*: waiting times, number of backups, offline mode, start Steam minimized, show login names (`account_*` in `config.json`).
- Add an account: in Steam choose “Change account” (not “Sign out”), sign in once and tick “Remember me”.

## 🎪 Steam events (1.6.2)
- **What is on and what is still open:** *Settings → Steam events* shows the current Steam sale, how many of its free items you already have, what was done today and the dates of the coming sales, festivals and Next Fest.
- **A reminder first:** by default the program only tells you, on this PC and on the phone, and every message comes once. If you allow it, it goes through your discovery queue every day, but only while the sale gives something for it and with a pause after every game. It also takes the free sticker of the day if the sale has one.
- **Never money, points or votes:** nothing is bought, no points are spent, and the vote in the Steam Awards stays yours. Games from the queue count as viewed afterwards. If Steam changes something, the program says so and stops instead of guessing.
- **Many options** under *Advanced*: which queue, how many per day, pause, time of day, which messages, how many days before (`event_*` in `config.json`). Both programs share the progress, so nothing is done twice. Checked with a simulated Steam; the steps that need a login have not run on a real account yet.
- The phone needs app version 1.6.2 and shows the message in the language of the PC program. The helper runs in the windows of both programs, not in server mode.

## 📸 Screenshots and Workshop files in one window (1.6.3)
- **Every screenshot on this PC:** sorted by game, with preview, search, filters and size. The game names come from your PC, so this works offline too.
- **Deleting with a safety net:** Steam has to be closed, the program asks first, and every picture goes into a backup ZIP. One click brings it all back, including the entry in Steam's list.
- **Export and add:** save pictures as a ZIP or folder with readable names, or put your own PNG and JPG pictures into Steam's screenshot list. Nothing is uploaded or published by the program, you do that yourself in Steam.
- **Workshop:** every downloaded item with name, size and state: up to date, newer version waiting, missing, removed from the Workshop. Leftovers of games that are no longer installed go to the recycle bin after a question.
- **Options:** `shots_*` and `workshop_*` in `config.json`. So far tested with made-up Steam folders only, not with a real one.

### Screenshots copied into your own folder by themselves (3.3.8)

- **Press F12, play on, find it again:** Steam hides screenshots in folders with numbers for names. When you stop playing, the program puts a copy of every new one into your folder, with a readable name such as “Half-Life 2 2026-12-28 21-04-10.jpg” and one folder per game.
- **A backup in your cloud on the way:** choose a folder that Proton Drive, OneDrive or another service keeps in step, and the pictures end up there, too. The program itself uploads nothing.
- **Your originals stay as they are:** Steam's folder is only read, and in your folder nothing is ever deleted or replaced. A picture that is already there is not copied twice, and a copy you throw away does not come back.
- **Your rules:** all games, only some, or all but some; sorted by game, year or month; also the pictures you already have, or only new ones. The program leaves room on the drive, 1000 MB unless you choose otherwise, and speaks up only when something goes wrong.
- **On Android and iPhone, too:** the page “Screenshots” in the library shows how many pictures each game has and how many have a copy. Phones that may control the PC can have new ones copied. Small previews on the phone are off until you allow them on the PC, because screenshots can show chats or names.
- It works while the program is running and is off until you turn it on, under “Copy screenshots automatically” in the settings or in the window “Screenshots & Workshop”. Pictures of hidden games are left out unless you want them.

## 🖼️ Pictures of the whole Steam store in advance (1.7.4)
- **The whole store on your disk:** an option in Settings loads the pictures of all Steam store pages into one file. The Store search and Free Packages then show their pictures at once, even without internet. Off by default.
- **You know the size before you start:** the program loads a few real pictures and tells you how much room and time the rest needs. Measured in December 2026 for the whole store: about 12 GB in normal size, 3 GB small, 25 GB large, several hours in the background.
- **Your choice:** whole store, only your library or only your wishlist; games, DLCs, demos and more; picture size, folder, limit in GB, speed and time of day (`spic_*`). It pauses while you play yourself.
- **Stop and go on:** pause at any time, after a restart it continues where it stopped. Both programs share the file and never load the same picture twice. Deleting always asks first.
- **More memory for pictures:** 256 MB instead of 64, up to 8 GB (`qt_pic_memory_mb`).

## 🗃️ Year in review (1.9.8)
- **Your PC's personnel file:** the *Year in review* button on the statistics page opens a file with five pages: Time card, Shifts, Duties, Awards, Reference. Every page can be saved as a picture.
- **Only what is proven:** it counts recorded runs and the unlock times from Steam, estimates nothing and says from which day on there are data. On the first start it reads older runs from the program's own log. With several Steam accounts it leaves that out, because the log does not say whose run it was.
- **Both programs write it down:** which game ran when, and when a free package was claimed, is now kept for good in one small file per year in the data folder (`play_history_2026.json`). It stays on your computer.
- **Six options:** for example the number of games on the list, hiding game names, or plain sentences instead of the wink.

**Steam Replay (2.6.8)**

- **A sixth page, “Steam Replay”:** The year in review now also shows what Steam itself counted: hours, games, achievements, days in a row, hours per month and the most played games, next to what the app recorded.
- **Nothing estimated:** Steam counts from 1 January to 14 December on all your devices, the app only what it started on this PC. The page says so. If Steam gives no numbers, it tells you why, and a button opens the Replay on Steam's own page.
- **Honest note:** Reading was tested with real public Replays. A private Replay needs your Steam sign-in or your Web API key; that has only been tested with a simulated Steam so far.

## 🏆 A trophy cabinet with your rarest achievements (3.4.3)

- **The rarest first:** Steam only shows how rare an achievement is game by game. “Trophy cabinet” puts the unlocked achievements of your whole library into one list, with the share of players who have each of them.
- **Points:** the rarer, the more: 1 point for what everybody has, 100 points at 1 %, 1000 points at 0.1 % and below. You also see how many you have up to 1 %, 5 %, 10 %, 25 % and 100 %.
- **Three lists:** the achievements, the games with their points and their rarest one, and what was added lately. You can search them and save them as a CSV table.
- **Without this program's help, if you like:** the switch “Only games without this program's help” leaves out every game in which the achievements mode ran. What remains you really earned.
- **A message for a rare one, if you like:** you choose from how many percent on, and whether for all games or only those without help. It is off until you turn it on.
- **On Android and iPhone, too:** the page “Trophy cabinet” in the library shows the same lists and the switch. The phone saves none of it.
- You open it with the button “Trophy cabinet” on the page “Statistics”. It needs your Web API key, and “Game details” must be public on Steam. A big library is asked about bit by bit with pauses; later only games with new achievements are. Single games and those with thousands of achievements can be left out.

## 📚 Work off your pile of shame (3.4.4)

- **What is still waiting:** “Pile of shame” sorts your whole library into these groups: Never touched, Playing, Left lying, Finished, Mastered, Given up, Never ends.
- **Only what you really played counts:** idling is taken off, and achievements unlocked by this program do not count. A game with 100 % that nobody ever played stays on the pile.
- **What to finish next:** the games in the order you choose, each with the time left. You also see how many hours the whole pile takes and when it is gone at your own pace.
- **Your word counts:** you can set the state and the playthrough time of a game by hand, leave out single games and save the lists as a CSV table.
- **Messages only if you like:** when you have finished a game, and once a week or month how the pile is doing. Both are off until you turn them on.
- **On Android and iPhone, too:** the page “Pile of shame” in the library shows the same lists. A phone that may control can also set the state of a game. The phone saves none of it.
- You open it with the button “Pile of shame” on the page “Statistics”. Nothing is asked at Steam for it. The playthrough times come from IGDB with your own free key, or from you; without them it still shows what you never touched.

## 📥 Steam's downloads at a glance (3.4.6)

- **What is loading, what is waiting and why:** “Steam downloads” shows every game that is not up to date with how far it is, the speed and the time left, and keeps a list of what was finished.
- **Idling no longer blocks your updates:** unless you allow it in Steam, it does not load while a game runs, and to Steam an idled game is a running one. With “Idling makes way for downloads”, playtime, achievements and trading cards pause until everything is loaded and then go on by themselves. It is off until you turn it on; the button “Make way now” does it once.
- **The PC stays awake for it:** it does not go to sleep before Steam is finished. What happens afterwards is up to you under “PC sleep”; if you like, downloads alone can switch it off, too.
- **Messages only if you like:** for every finished game or once when everything is there, and when Steam holds a download back.
- **On Android and iPhone, too:** the page “Steam downloads” in the library shows the same. A phone that may control can let idling make way or go on. The phone saves none of it.
- You open it with the button “Steam downloads” on the page “Statistics”. Steam's files are only read, its settings are never changed, and nothing is asked at Steam online for it. How closely it follows depends on how often Steam writes those files.

## 🪦 See which of your games can no longer be bought (3.4.7)

- **What has vanished from the shop:** “No longer for sale” lists the games in your library that Steam no longer sells, in three groups: No longer sold, Store page gone, Not in your country. You keep them and can go on playing.
- **Since when:** Steam does not say when a game vanished. So the program looks by itself once a day and notes the day. For everything that was gone before the first look, the list says “before” that day.
- **No false alarm:** a game only counts when it is still missing at a second look 12 hours later. If the shop claims that most of your games are gone at once, nothing is noted.
- **Messages only if you like:** when a game vanishes, or also when one comes back. Your wishlist can be watched, too, because what vanishes there can no longer be bought from Steam. Both are off until you turn them on.
- **On Android and iPhone, too:** the page “No longer for sale” in the library shows the same list. The phone saves none of it.
- You open it with the button “No longer for sale” on the page “Statistics”. It takes one question to Steam for every 200 games, without a key or a login. Demos, test versions and tools are left out unless you want to see them. The list can be saved as a CSV table.

## 🧩 See which DLCs your games are missing and what they cost (3.4.9)

- **What is missing:** “DLCs of your games” lists the DLCs of your games that are not on your account, with today's price, the discount and the day the sale ends. You can switch between: All missing, On sale, Free, New, Games.
- **How complete each game is:** the games show how many of their DLCs you have, and what the missing ones cost together, today and without the discounts.
- **It does not guess:** what you own is in Steam's list of licences on this PC. If that is missing, the page says so instead of calling everything missing.
- **Messages only if you like:** when a new DLC comes out for one of your games, or when one is on sale, from a discount and up to a price you choose. Every offer is told once. Off until you turn it on.
- **On Android and iPhone, too:** the page “DLCs of your games” in the library shows the same lists. The phone saves none of it.
- You open it with the button “DLCs of your games” on the page “Statistics”. It takes one question to Steam for every 200 games and every 200 DLCs, without a key or a login. The program never buys anything: a double click only opens the store page. The lists can be saved as a CSV table.

## 🚀 See, change and get back the launch options of all your games (3.5.0)

- **All in one list:** Steam hides launch options such as `-novid` in the properties of every single game. “Launch options” shows them for your whole library, with a search and as a CSV table.
- **Changed only while Steam is closed:** Steam writes its file itself when it quits and would undo every change. So a change waits and is written as soon as Steam is closed. The program never closes Steam for it, and it makes a copy of the file first.
- **Nothing gets lost any more:** launch options are not in the Steam Cloud. If they vanish on this PC, for example after a new installation of Steam, “Bring back what was lost” puts them back. The program notes every change with its day.
- **Many games at once:** pick several games to add something, take something out or use a template of your own. What looks like a slip is marked: an open quotation mark, a word twice, a missing `%command%`.
- **On Android and iPhone, only to read:** a launch option can start any program, so no phone can change one. Passwords and keys in them are blacked out before the PC sends them.
- You open it with the button “Launch options” on the page “Statistics”. Steam is asked nothing, everything happens in one file on this PC.

## 👥 How many people are playing your games right now (3.5.2)

- **A look into every lobby:** “Player numbers” shows for your whole library how many people have each game running at this moment, with a search, a filter and as a CSV table.
- **From crowded to deserted:** every game says how alive it is. Games without a single soul are marked, and so are those in which your idling PC is the whole community. If Steam does not count a game, it says so instead of showing a zero.
- **What is usual:** Steam only ever tells the current number. The program therefore notes the best number of each day and, after three days, shows whether more or fewer people are playing than usual, and the highest number it has seen.
- **When a game wakes up or falls asleep:** if you like, you get a message, on the PC, the phone or Discord. It counts only when a second look some hours later says the same, because at four in the morning every game is quiet. Off unless you switch it on.
- **On Android and iPhone:** the same list with search and filter, also in the demo. Hidden games stay out.
- You open it with the button “Player numbers” on the page “Statistics”. Neither a key nor a login is needed. Steam answers for one game per question, so a big library is asked in small portions spread over the day; how often and how fast is up to you.

## ☁️ See the savegames in your Steam Cloud and copy them to your PC (3.5.3)

- **A look into the cloud:** “Savegames in the Steam Cloud” shows for which games Steam keeps files of yours, how many and how large, also for games that are not installed. With search, filter and as a CSV table, and for each game the list of its files.
- **Copies at home:** one button puts copies into a folder on your PC, each game in its own. After that only new and changed files are fetched. If you like, the program does it by itself; that is off unless you switch it on.
- **Older versions stay:** when a savegame changes, your previous copies are kept, three of each file by default. What disappears from the cloud stays on your PC.
- **It only reads:** nothing in the cloud is changed, deleted or uploaded. If the drive gets too full, the copying stops in time and tells you.
- **On Android and iPhone:** the same list with search and filter, also in the demo, and a button that makes the PC copy one game or all of them. The copies always land on the PC, and the phone sees no file names.
- You open it with the button “Savegames in the Steam Cloud” on the page “Statistics”. It uses the web login you already set up for the free packages. Looking costs one question to Steam; copying costs one more for each game with something new.

## 📌 Your own notes, ratings and states for every game (3.5.5)

- **Where was I again?** “Game notes” keeps a note for each game: where you stopped, what comes next, which door you should never open again. With a search through names and texts, filters, pinned games at the top and as a CSV table.
- **Your rating, your verdict:** five stars with halves, 1 to 10 or 1 to 100; you can change the scale at any time and nothing is lost. In the same place you say whether a game is finished, on hold or dropped, and “Pile of shame” knows it at once. A list shows what you finished but never rated.
- **A reminder at the right moment:** if you like, the note appears when you start a game, and at the end you are asked where you stopped. Idled games do not count. Off unless you switch it on.
- **Private:** the notes stay in the folder of the program. Steam never sees them, they are not written to the log, and messages to the phone only say that there is a note, not what is in it.
- **On Android and iPhone:** read, write, rate and pin on the couch, also in the demo. If the note was changed on the PC in the meantime, nothing is overwritten; you are told instead. The phone keeps no copy, and you decide which phones may see the notes.
- You open it with the button “Game notes” on the page “Statistics”, or with “Note and rating” in the menu of a game. Reminders need to know which game is running; where Steam does not tell, the notes work all the same.

## 🛍️ Your games from other stores, compared with Steam (3.5.6)

- **Where do I own what?** “Games from other stores” lists what you own at Epic, GOG and Amazon, read from the Epic Games Launcher, GOG Galaxy, Heroic and Amazon Games. If you have linked Xbox, Ubisoft or other accounts in GOG Galaxy, their games are in it too. With search, filters, your hours and as a CSV table.
- **Do not buy it twice:** the list marks what you also have on Steam and what is on your Steam wishlist although you already own it elsewhere.
- **Honest about names:** the comparison goes by names. If only the edition differs, such as “Ultimate Edition”, it says “probably”, and remasters stay games of their own. If two games only share a name, a right click ends the comparison.
- **A message if you like:** when you own a game twice, or when you already own a wish elsewhere. Off unless you switch it on.
- **On Android and iPhone:** the same list with search and filters, also in the demo. Folders are never sent, hidden games stay out, and you decide which phones may see it.
- You open it with the button “Games from other stores” on the page “Statistics”. Only files that the launchers keep on this PC are read: no login, no internet, and nothing is changed there. A launcher that is not installed is simply skipped.

## 🤝 Programs that start and end with your games (3.5.8)

- **Your helpers come along:** OBS, Discord, a mod manager or your own script start by themselves when you begin to play, and close again when you are done. After the game there is a short wait, so a crash does not take everything down.
- **For every program its own plan:** for all games, all but some, or only certain ones; together with the game or after it (good for a backup); with a delay, start options, its own folder and minimized (Windows).
- **It closes politely:** leave open, ask to close, or close by force if need be. A program that was already running before is never closed.
- **Only real play counts:** games that are merely idled start nothing.
- **On Android and iPhone:** you see which programs are open and what happened last, also in the demo, and can switch each one on or off. A phone can neither add nor start a program, and it never sees a file or folder.
- You open it with the button “Programs for your games” on the page “Statistics”; “Start with this game” in the menu of a game assigns one quickly. A program that asks for administrator rights is not started; the history says so.

## 🧩 Watch and save your Workshop mods (3.5.9)

- **See what your mods are up to:** “Workshop mods” lists every mod from the Steam Workshop on this PC: which one has an update, which one was changed since you last played, and which one has vanished from the Workshop. With search, filters, size and as a CSV table.
- **Keep what would be lost:** when an author deletes a mod, Steam sooner or later removes it from your PC as well. On wish the program copies your mods into a folder of your choice first: all of them, only those of certain games, or only those that have just vanished.
- **The way back after a bad update:** keep up to 20 older versions of every mod, for the day an update breaks your savegame.
- **No false alarm:** a vanished mod is only reported after a second look, and if Steam claims that several mods, and with them all you have, vanished at once, the program does not believe it. Messages about vanished mods or updates are off unless you switch them on.
- **On Android and iPhone:** the same list with search and filters, also in the demo. You can start a new look or a copy from there; the files always stay on the PC, and folders are never sent.
- You open it with the button “Workshop mods” on the page “Statistics”. No key and no login are needed. The program only copies what Steam has already downloaded, and changes nothing in Steam's folders.

## 📔 A diary of what you really played (3.4.1)

- **Without the idling:** Steam adds up playing and idling, so its hours say little here. The diary notes every game that runs without this program having started it, with its beginning and its end.
- **Your real hours, from the first day:** the list “Real hours of the library” takes the idling this program knows of off Steam's hours, for every game and for your whole library.
- **Four lists and a chart:** games, days, sessions and real hours, for today, 7 days, 30 days, a year or everything, next to the same time before. You can search them and save them as a CSV table.
- **Your rules:** sessions that are too short, or so long that you forgot to close the game, do not count; short breaks belong to the session; a night of playing can belong to the evening before; single games stay out. You can delete sessions, or have old ones forgotten.
- **Messages, if you like:** a reminder of a break, a word when your limit for the day is reached, and a summary every week or month. They are off until you turn them on.
- **On Android and iPhone, too:** the page “Play diary” in the library shows the same lists. The phone keeps nothing of it and cannot delete anything.
- You open it with the button “Play diary” on the page “Statistics”; the options are under “Play diary” in the settings. Sessions are noted on Windows and Linux while the program runs. On a Mac Steam does not say which game is running, so only the real hours work there. Idling from before the program kept notes is not known and counts as played.

## 👥 Compare with friends (3.1.2)
Your playtime next to that of your Steam friends: all hours, the last two weeks and every game you have in common. The app only sees what Steam shows to everybody; closed profiles are listed as private. What it reads stays on this PC.

- **Three views:** “Friends” lists everybody by hours, with your place and who is right ahead of and behind you. “One friend” puts you next to one person, game by game. “Game by game” shows your place among all friends who own the same game.
- **The same rule for everybody:** your own hours are asked the same way as those of your friends, so nobody gets a head start. While games run, your hours keep growing in the list.
- **Where to find it:** the button “Compare with friends” on the page *Statistics*. The app asks for one friend after the other, once a day at most unless you want it sooner. Single people can be left out, single games as well.

## 🏅 Compare achievements (3.2.6)
Your achievements next to those of your Steam friends: all together, friend by friend and game by game, down to the single achievement. The app only sees what Steam shows to everybody. What it reads stays on this PC; besides that, only your paired phones can show it.

- **Three views:** “Friends” ranks everybody by unlocked achievements, games at 100 % or average completion. “One friend” puts you next to one person, game by game, and can show only the games where one of you has more. “Game by game” shows your place in each game and who has the most.
- **Down to the single achievement:** double-click a game to see every achievement, what to do for it, how rare it is worldwide and since when each of you has it. What only your friend has comes first. Texts of hidden achievements stay hidden unless you want to see them.
- **Easy on Steam:** one question covers up to 100 games, and later only games with new playtime are asked again, every three days at most unless you want it sooner. Pause, number of friends and age can be set.
- **Where to find it:** the button “Compare achievements” on the page *Statistics*. Friends and games you left out of the hours comparison are left out here as well.
- **On Android and iPhone too:** “Compare achievements” on the statistics page of the app and on the page of each game: the ranking, one friend and every achievement of a game with the date. You decide on the PC which phones may see it (`remote_friend_achievements`): as for the hours, all, those with “Control”, only admin phones or none. It is encrypted on the way, and the phone stores none of it.

## 🎲 A game night with your Steam friends (3.6.7)

- **What can all of us play tonight?** Tick who is in, and “Game night” shows the multiplayer games of the whole group: who has them, how many hours you have together, the reviews and the price. Save the group, and next time one click is enough.
- **Not only what everybody has:** games with Remote Play Together need a single copy for all of you. Free games and games that only one of you lacks are listed too, with who lacks them and what they cost. The program never buys anything.
- **Cut to your evening:** online, co-op, against each other, on one sofa or in the local network; new for everyone or known to all; by hours, reviews, name or price. If you still cannot agree, the draw decides, and the list goes into your chat as text.
- **Nobody is guessed:** whoever hides their games on Steam is named but not counted. The store is asked about games, never about people. Steam does not say how many people fit into a game, so look at the store page before all of you install it.
- **On Android and iPhone:** the same groups, filters and draw, also in the demo. You decide on the PC which phones may see it (`remote_night`): as for the hours, all, those with “Control”, only admin phones or none. The names travel encrypted, and the phone stores none of it.
- You open it with the button “Game night” on the page “Statistics”. It uses your free Steam Web API key. People and games you left out of the comparison with friends stay out here as well.

## 🔎 Store search (1.4.9)
Own main tab after **📊 Statistics**: searches the whole cached Steam catalog (~200,000 apps) offline. Filter by type, price, discount, achievements, review score, release date, platforms, Steam Deck, tags, categories, developer and publisher – or type a search line like `trophies>=5000 price<=2`. **Hide owned games** is on by default. Presets: *5000+ achievements*, *cheapest games for the game count* (real paid games, no free-to-play, sorted by price), *well rated and cheap* and more; save your own. Columns, sorting and the result limit are in *Display options*; export as CSV. The first time the catalog fetches the extra fields once (about 25 minutes in the background).

**In the store search (1.9.0):** two new columns, *Playthrough time* and *ProtonDB* (how well a game runs on Linux and the Steam Deck). Both can be sorted, filtered in the form and typed into the search line, for example `deck:verified beat<=10` or `proton:gold`. The button *Load playthrough times and ProtonDB* asks for the games of the current search.

- **Packs next to Games in the store search:** every bundle and package on Steam (about 49,500) with its number of games, how many of them are new for you, and the price per new game. Ready-made searches such as *Cheapest per game* or *Everything up to 1 €*, filters and sorting included. The first load takes about ten minutes, after that the list is there at once. (2.1.1)
- **Mark and collect:** tick games and packs in both lists, for example all the 49-cent ones, and *Put into the cart* puts them into your Steam cart together. Before that you see the list with today's prices. What you own, what is already in the cart or in a marked pack is left out.
- **The program never pays:** it only fills the cart. You complete the purchase yourself on Steam's page.
- **Honest note:** loading packs and prices was tested with the real Steam. Filling the cart of a signed-in account has so far only been tested with a simulated Steam.

- **Package catalog:** the cache options have a new block below the Steam catalog. *Cache the whole package catalog* asks Steam about every package number there is and keeps the answers in `steam_cache.db`: name, price, contents and discount of everything in the store, plus what Steam reveals about packages outside the store. About many of those Steam only says that they exist. (2.1.9)
- **At your pace:** you start, pause and refresh it separately from everything else. The first pass takes about five to six hours; after a pause or a restart it goes on at the same place. It is off until you switch it on, and you choose how much is loaded.
- **Stays fresh by itself:** packages that Steam's list of changes names are asked for again within minutes. On top of that there are short passes by the rule in the cache table and a complete one every 30 days. Refreshing never deletes anything.
- **Pack search included:** while the catalog is on, the pack search uses its list and no longer loads its own.

## 🔎 Search in every column (0.5.9)
Every table has a search box per column: text, `!word` (without), `>20`, `<5`, `5..10`, `a | b` (or).

## News to Discord, Telegram and more (2.6.0)

Everything is off until you switch it on, and you use accounts of your own; there is no shared service in between. Discord and Telegram can read what is sent there. Addresses and tokens are stored encrypted and never appear in the log.

- **Four more places for the news:** Discord, Telegram, Home Assistant and any webhook of your own (n8n, Node-RED, Slack …). Finished games, stops, free packages, Steam events, internet outages and the morning report go there, also without a phone.
- **Everybody uses their own access:** there is no shared service in between, and everything is off until you switch it on. Addresses and tokens are stored encrypted and blackened in the log.
- **Every place has its own rules:** which messages, with or without names of games, silent or not. Quiet hours, collecting and a daily limit apply to all. Home Assistant and your own address can also get a regular sign of life.
- **Test before you trust:** each place has a test button and says in plain words what is wrong. The Telegram chat is found at the press of a button. If one service hangs, the others and the games carry on.

### Discord

1. In Discord: right-click your channel → Edit Channel → Integrations → Webhooks → New Webhook.
2. Copy the webhook URL and paste it above.
3. Send a test, then switch it on.

### Telegram

1. In Telegram, write /newbot to @BotFather, pick a name and paste the token above.
2. Open your new bot, tap Start and write it anything.
3. Press “Find my chat”, send a test, then switch it on.

### Home Assistant

1. In Home Assistant, open your profile → Security → create a long-lived access token and paste it above. The way “webhook” needs no token, only the ID of the webhook trigger.
2. Send a test, then switch it on.
As an event (steam_idle_message) or webhook, your automations can react to kind, title and text.

### Your own address (webhook)

For everything else that takes a webhook, such as n8n, Node-RED, Slack, Mattermost or a script of your own. Outside your home network the address has to start with https.

## 🌐 A browser extension that shows on Steam's pages how far a game is here (2.7.8)

- **A box on the game's page:** in the store, in the community and with the trading cards you see hours, target, achievements and whether the game is running. One click starts or stops it. If it is on your free list, the box says so.
- **Small signs on pictures:** in the search, in lists and on the start page every game of your library carries its hours. ▶ = running, ✓ = target reached.
- **Price and lowest price (3.2.3):** on the store page of a game you do not own yet, the box shows today's price, the lowest price ever with its day, and how far apart they are. At the lowest price it turns green. This needs your own free IsThereAnyDeal key in the program's price settings.
- **Without a key:** the box shows the lowest price the program has seen itself, and since when it has been watching. It does not claim that this was the lowest ever.
- **Adjustable:** switch it off in the program or in the extension, show it for games you own as well, and choose how close to the lowest price the box turns green.
- **What things are worth (3.6.4):** in the market search and in your inventory, a small sign on each item shows what you would get for it after fees, and how many you have. The values come from what the program already knows, so a full page costs Steam no question. "≈" marks a rough value from the list of the whole market.
- **The item whose page is open:** price, what you get after fees, how many you own, the change over 30 days and a year, the range of the last year and the sales of the last 24 hours.
- **Your inventory:** the inventory page shows how many items you have and what they bring after fees.
- **Badges:** on the page of a badge, a click fetches what the missing cards for the next level and for the highest level cost. The next button opens Steam's own purchase page with those cards.
- **Only looking:** the extension never buys, sells or confirms anything, you do that on Steam. Every part can be switched off, and you choose which amount the signs show and from which amount on they appear.
- **The icon in the browser:** it shows how many games are running. Click it to see them, to stop single ones, and to start or stop playtime.
- **How to get it:** Settings → Browser extension → “Set up the extension” shows the three steps. It works in Chrome, Edge, Brave, Opera, Vivaldi and Firefox. The extension is not in the browsers’ stores yet, so you load it from a folder; after an update of the program it renews itself. Firefox forgets it when it closes.
- **Private:** it talks only to the program on the same PC, with its own key. It sees neither passwords nor your Steam sign-in and cannot unlock achievements. If you like, it may only look.

## 🔤 Choose your font: 60 included, over 1,800 more on demand (3.6.1)

- **Every part its own font:** under “Look” → “Fonts” you choose what text, headings, lists and code are written in. The window changes at once, and one click brings back the usual font.
- **A list that copes with thousands:** each name is written in its own font, even before you load it. Search and filter by type, origin and script, and try your own sentence in any size.
- **Load only what you like:** 60 families come with the program. Over 1,800 free ones from Google Fonts can be loaded one at a time with “Load”, always checked and with their licence.
- **Your own collection:** with “Own folders” you show the program your font folders. They are only read, nothing in them is changed or copied.
- **No empty boxes:** what a font cannot write, such as Arabic, Hindi or Japanese, is written by a suitable other one. For 19 scripts, small Noto fonts come along in case your system has none.

## 🎲 The font dice: another font every few minutes, hours, days, weeks or months (3.6.6)

- **A surprise on schedule:** with “Change the font at random” under “Fonts”, the window draws a new font every 20 minutes, every 3 days or once a month, as you like. It is off until you switch it on.
- **Your rules:** choose which fonts take part (included, favourites, those on this PC or all), which kinds, and whether everything changes, only the headings, or each part on its own. No font comes twice before all have had a turn.
- **Always a way back:** “Bring back my font” in the note, in the tray menu or Ctrl+Shift+F brings your own font back at once. Those buttons are always written in the usual font, even if the dice picked hieroglyphics.
- **It does not get in the way:** only fonts that can write your language take part, nothing is loaded from the internet, and a change waits while you type, scroll or answer a question. Idling does not notice any of it.
- **Try fonts with your own text:** under “Fonts” your test text can be shown in every row of the list (“In the list too”), with ready-made samples for letters and lookalikes such as 0 and O. Mark the best ones with a star.
- **Pages of their own:** the settings now end with “Fonts” and, below it, “Languages”. Languages are fetched and removed right there, without another window, and dialects will get a list of their own.
