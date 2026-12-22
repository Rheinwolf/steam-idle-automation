# Getting started

## The first start in 4 steps

1. **Start Steam** and log in.
2. **Start Steam Idle Automation.** Your account is found automatically (`loginusers.vdf`) and your library loads from Steam's local cache – no API key needed.
3. **Test:** click **Test (2 min)**. In your Steam friends list you should now see "Playing Spacewar" (AppID 480, Valve's free test game). If yes, everything works.
4. **Start:** choose ⏱ **Playtime** or 🏆 **Achievements** and click **▶ Start**.

You can close the window at any time. Running games stop cleanly, and the next start continues where you left off.

> 👋 At the first start a welcome screen opens: choose language, window, design and account there, look at the short introduction or skip it. You find it again under *Settings → Welcome screen*.

## The tabs

| Tab | What's there |
|---|---|
| 📊 Overview | the lists for Playtime and Achievements, progress, time left, start/stop |
| 🎁 Free Packages | search and claim free packages, wishlist, keys |
| ⚙ Settings | everything adjustable, plus tools (savegames, disk space, collections …) |
| 📜 Log | what the program is doing right now, log file, log limits |

## With or without API key?

| | without key (local) | with key *(recommended)* |
|---|---|---|
| Setup | none | free key, 1 minute |
| Private profile | works | *Game details* must be public |
| Playtimes | those synced on this PC | exact cloud playtimes from all PCs |
| Achievement counts | only games Steam has cached | every game, at once |
| Idling / unlocking | identical | identical |

**Getting a key:** open <https://steamcommunity.com/dev/apikey>, log in, type `localhost` as domain, tick the box, click **Register**. Copy the 32-character key into *Settings → API key*, click **Save**. Your 17-digit SteamID64 is filled in by itself.

> 🔐 Treat the key like a password: never post it in a chat or screenshot.

## Good first settings

- **Target playtime:** how many hours each game should reach (e.g. 26). Games already above it are skipped.
- **Games at once:** up to 30 (Steam allows 32 per account; the program keeps 2 free for you).
- **Exclusion list:** leave the anti-cheat games in it.

Details for every field: [Settings reference](Settings-Reference).
