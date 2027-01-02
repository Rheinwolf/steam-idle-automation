# Getting started

## The first start in 4 steps

1. **Start Steam** and log in.
2. **Start Steam Idle Automation.** Your account is found automatically (`loginusers.vdf`) and your library loads from Steam's local cache – no API key needed.
3. **Test:** click **Test (2 min)**. In your Steam friends list you should now see "Playing Spacewar" (AppID 480, Valve's free test game). If yes, everything works.
4. **Start:** choose ⏱ **Playtime** or 🏆 **Achievements** and click **▶ Start**.

You can close the window at any time. Running games stop cleanly, and the next start continues where you left off.

## Setup assistant: step by step through the most important settings (2.9.1)

- **At the first start** it asks one question at a time, in nine short steps: language, Steam account, playtime, look, phone, AI, pictures and what closing the window does. Good suggestions are already chosen or marked “recommended”.
- **Nothing is a must:** “Skip” closes it at any time, and everything can be changed later in the settings. Those who already use the program are not bothered. You find it again at any time in the settings under “General”.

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

## Living knot on the overview (4.0.0)

- **One look tells what runs:** every running game is a point of light that travels along the steel wires, orange for hours and blue for achievements. A green point is on its way while free packages are being added. While anything runs, the knot itself sways in space; with nothing running it stands still as cold steel and uses no computing power.
- **News as light:** every new achievement sends a blue ring of light once through the whole knot, every new free package a green one.
- **Your choice:** in the settings under “Design” the knot can move, stand still or be switched off. In a small window it moves into the tile “Running now”, so the list loses no row.

## The new window runs smoothly (2.0.7)

- **Designs and pages:** a new design no longer freezes the window. What you see changes at once, the rest follows. Pages and menus open without a slow animation, and large groups of settings build up bit by bit.
- **Running light:** a slow comet now glides evenly instead of moving in jerks.
- **Lists:** all running games are green. A click on empty space clears the mark, and the mark stays on its game when the list gets shorter or longer. Enter opens the marked game, the game menu says when a licence is missing, and copying an AppID is confirmed.
