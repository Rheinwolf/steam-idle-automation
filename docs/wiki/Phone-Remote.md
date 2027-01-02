# Phone remote 📱

Control the PC program from your phone – no cloud, no account. The phone talks directly to your PC.

## Two ways

| | Browser page | Phone app |
|---|---|---|
| Install | nothing – open the page, *Add to Home Screen* | Android `.apk` / iPhone `.ipa` from the release |
| Several PCs | no | yes |
| Notifications in background | limited | yes |

## Turn it on (PC)

*Settings → Phone remote* (2.8.9)

**1. Switch on**

See and control this program from your phone. Three steps, then you are done.

**2. Where do you want to use your phone?**

- **Only at home:** Phone and PC are in the same Wi-Fi. There is nothing else to set up.
- **At home and on the road:** At home everything keeps running over your Wi-Fi. On the road, your own free Cloudflare mailbox comes on top. You pair the phone only once, and it switches between the two by itself.

## Pair (phone)

### Only at home

1. The phone must be in the same Wi-Fi as this PC.  
2. Open the phone app, tap “Add PC” and scan this QR code. Without the app: scan it with the camera and open the link in the browser.  
3. If Windows asks about the firewall, click “Allow access”.  
You only do this once per phone.  

### At home and on the road

1. Open the phone app. It does not matter where you are, mobile data and a VPN are fine.  
2. Tap “Add PC” and scan this QR code.  
Once per phone is enough. After that it switches by itself: your Wi-Fi at home, your mailbox on the road.  
Show the code to nobody else, because it lets a phone in.  

## Install the app

- **Android:** download `SteamIdleAutomation-vX.Y.Z-Android.apk`, open it, allow *Install unknown apps* once. Updates install over the old version.
- **iPhone:** download `…-iOS-unsigned.ipa`, install with [Sideloadly](https://sideloadly.io/) and your free Apple ID. Apple lets such apps run 7 days; Sideloadly renews them while it runs on the PC.

## What you can do

Overview with progress and time left; start/stop Playtime, Achievements and Free Packages; lists with search; start single games; change games at once; read the log; get notifications (target reached, packages added, run finished). Achievements only start after a confirmation on the phone.

**Offline alarm:** if a PC cannot be reached for 30 minutes (15–240, set per PC), the phone notifies you once, and again when it is back.

## Security

- **Off by default.**
- Every request needs the pairing code; 10 wrong codes lock that address for a minute. *New code* disconnects every phone.
- **Encrypted (0.7.7):** HTTPS with a certificate the PC makes itself. The QR code carries its fingerprint, so the app accepts only *your* PC (pinning) – nobody on the same Wi-Fi can listen in. Since 0.8.2 the certificate is made with the proven `cryptography`/OpenSSL library.
- **New certificate:** never / at every start (default) / every X days or weeks. Paired phones take it over by themselves.
- A browser warns once per certificate (self-made) – that is expected.

## Stays paired (1.2.2)

- Pairing code, pairing password, Steam API key, IsThereAnyDeal key and AI key are stored **encrypted** in `config.json` (Windows DPAPI – only your Windows account on this PC can open them). Plain values of older versions are encrypted at the first start. After a restart of the app or the PC the phone simply connects again.
- The phone app keeps its pairings in the phone's secure storage (Keystore / Keychain).
- **New IP address?** The app asks the home network for its PC (by an ID made from the pairing password) and takes the new address by itself. iPhone: sideloaded apps may not send this search – type the new address once.

## One-time codes (1.2.2)

- The app no longer sends the fixed code but an **8-digit one-time code** (TOTP, RFC 6238, HMAC-SHA256) that changes every 30 seconds and is made from the pairing password. A code someone catches is worthless half a minute later.
- A new pairing gets a random **128-character password**. *🔑 Password for one-time codes …* makes a new one or takes your own (16–128 visible characters). Changing it disconnects every phone – scan the QR code again.
- Phone and PC clocks may differ a little; the app corrects that by itself. The browser page keeps using the pairing code.

## App settings (1.2.2)

Gear icon in the app: **Start screen** – automatic (straight to the PC when only one is shown), always the overview, the PC opened last, or one fixed PC. **Shown PCs** – hide PCs you don't use; they stay paired.

## Phone app: straight to the main PC (2.2.4)

- **The overview can be switched off:** Switched off, the app always opens with your main PC and the arrow at the top left is gone. Your other PCs and “Add PC” are then in the Settings tab. You find it at the top of the app settings, under *Start screen*, and the main PC is chosen there too.
- **The way is shown:** Under the name of the PC you now see how the phone is connected: home network, Tailscale or Cloudflare.

## Phone app: ping and change log (2.2.6)

- **Ping button:** On the overview, below the cards. Press it, wait, and the milliseconds for the whole trip from the phone to the PC and back appear, together with the way it took. A tap on the card shows the last measurements, what is measured and the options.
- **Change log in the app:** Tap the app version in the settings: every version, newest first, in your language, with search and marks for the version on the phone and on the PC. A copy stays on the phone, so it can also be read without internet.

## Phone app: ping history (2.3.3)

- **Every ping is kept:** The PC writes each measurement into its cache database, and the phone loads the history from there, for a day, a week or everything. A new phone or a reinstalled app shows the old measurements at once. On the PC you can switch it off or set how long pings are kept.
- **Two directions:** Phone to PC is timed by the phone, PC to phone by the PC. Both are round trips, because a one-way time would need two clocks that agree to the millisecond.

## Phone app: the log as a mini terminal (2.4.8)

- **Loading like in a hacker film:** Open *Log* and the real log of the PC rushes through line by line. Every status line is measured: the way to the PC, the encryption, how fast the PC answered, and how many of the lines are there, as a number and in percent.
- **Stays live:** New lines appear at the bottom by themselves. Scroll up to read in peace, and one tap brings you back to the newest line. The whole log can be copied. After a restart of the program the PC also shows the last lines from before.
- **No more “empty” by mistake:** The page said “The log is empty” even while it was still loading or the PC did not answer. Now it says what is going on and why. On the iPhone the background also fills the whole width again.
- **Everything adjustable:** Speed (or no show at all), once per visit or every time, green, amber, white or the colour of the app, number of lines, font size and line wrapping.

### The log on the phone is live and as long as you like (2.7.4)

- **In real time:** a new line stands on the phone in the moment the PC writes it, also on the road through your Cloudflare mailbox. Until now whole packs of lines arrived every few seconds.
- **As many lines as you like:** choose 100, 200, 500, 1000, 2000, 5000 or everything in the log file, right at the top of the log page. Everything rushes through, and even a huge file is on the screen quickly.
- **The whole log file:** the phone now shows what the PC writes into its log file, not only the lines in the program window. You can switch back, and you can choose live, every 3, 5 or 15 seconds, or only by hand.
- **What it needs:** PC and phone app from this version on. With an older PC the page looks for new lines every 3 seconds.

### The log no longer breaks off while loading (2.8.3)

- **Everything really arrives:** with “All” the log could stop after a few thousand lines, because one single lost answer ended the whole load. On mobile data, through a VPN or your Cloudflare mailbox that happens easily. Now the app asks again by itself and goes on at exactly the same line, with nothing missing and nothing twice.
- **It adapts to the line:** the pieces grow on a quick connection and shrink on a bad one. If the connection stays away for longer, everything loaded so far stays, and the log goes on by itself as soon as it is back, or with “Go on loading”. Only the phone app has to be new for this.

## Tell your PC what to do: voice commands in the phone app (3.1.1)

- **Say it or type it:** a microphone button on the overview opens the page. “Start Portal 2”, “Stop everything” and “12 games at once” work, and the PC finds the game even if the name was only half understood.
- **First shown, then run:** you see what was heard and what the PC would do, and only your tap runs it. If you like, it runs after 3 seconds or only asks when unsure. Unlocking achievements always needs its own tap.
- **No new service, no costs:** the speech recognition of the phone listens, your PC understands the sentence, in 38 languages. The Android app gets no access to the microphone; the iPhone asks once.
- **iPhone: also with Siri and Shortcuts:** “Command for GAMING-PC” asks for the sentence, repeats what it understood and then does it.

## Android app: rebuilt from the ground up in the Pixel look (2.5.0)

- **Google's own building blocks:** The Android app now uses Google's newest design, Material 3 Expressive: the colours of your wallpaper, large numbers, moving progress waves and real game covers. It looks and moves like the apps of a Pixel phone.
- **Everything is there again:** Every page, message and setting came along, plus the total hours live with two decimals and a tile for the quick settings. The download shrinks from 58 MB to under 4 MB.
- **Pair once more:** Install it over the old app and scan the QR code of your PC again. The app reminds you. Nothing changes on the PC. Android 17 also asks whether the app may talk to devices in your home network.
- **Two real apps:** Both phone apps are now written in the language of their phone, the shared Flutter code is gone. The extra iPhone file for iOS older than 17 therefore ends with v2.4.9.

## The year in review is now on the phone too (2.7.7)

- **Your PC's personnel file, to swipe through:** cover, time card, shifts, duties, awards and letter of reference, with the same numbers as in the desktop app. The stamp comes down here as well, and you can feel it.
- **With Steam Replay:** Steam's own numbers stand next to those of your PC. The PC asks Steam, so your sign-in stays on the PC.
- **Where to find it:** on the page “Library” all year round, and around New Year right on the first page of the phone app. You can look back at earlier years too.
- **Your choices on the PC count here:** hidden names, the sober letter and the page with Steam Replay are taken over. PC and phone app need this version or a newer one.

## Info board after an internet outage (2.5.1)

- **Info board on the phone:** The next time you open the phone app, a board lies over it once: how long the PC was away, what kept running and what arrived. A message tells you when the PC is back and how the comparison ended.

### Tick off internet outages, look them up later, and see all IP addresses (2.8.5)

- **Ticked off means gone:** the note about an outage has a button “Mark as read”. After that it disappears from the overview, on the PC and on every phone. Before, it stayed for a whole day.
- **History of the outages:** the PC writes down when the internet was gone, for how long, and whether everything arrived at Steam afterwards. PC and phone show it under “Internet and IP addresses”, with the number, the total time and the longest one. How long it is kept, whether short outages count and whether it is written at all is up to you (*Settings → Cache*).
- **Which device has which IP:** the same page lists the addresses of the PC and of your phones: home network, mobile network, VPN, and the address the internet sees with its country. A tap copies one. The address on the internet comes from Cloudflare; you can switch that off.
- **Cloudflare stays Cloudflare:** the phone app sometimes said “home network” although it was connected through Cloudflare. It took “not known yet” for “at home”. Now it shows the way the last answer really took, and nothing as long as there was none.

### Tripwire: how much is missing, why, and how to fix it (2.8.6)

- **No more “something is wrong”:** the tripwire names every game that is affected, with the hours in the app, the hours at Steam, the offset between them and the time since when Steam no longer counts. Below it stands the probable cause, for example an internet outage with its times, on the PC and on the phone.
- **Repair with one tap:** “Restart the game” ends the game, starts it again and makes up the missing time. With “Repair by itself” the app does that alone, at most twice per game; then it says what else helps. Both can be switched off, and the page shows what was repaired and whether Steam counts again.
- **Earlier alarm:** an update of the app no longer starts the waiting all over again. For a game that has already ended, 30 missing minutes are enough for an alarm instead of three hours. Both limits are in the settings.

## The Android app updates itself (2.5.2)

- **Updates by itself (Android):** The app looks for a new version on GitHub, downloads it and installs it. Allow it once to install apps; from Android 12 on it then no longer asks. Older phones show Android's question each time. The button for doing it at once is on top of “What's new”.
- **As you like it:** Install by itself, download and ask, only tell or off. Under “Advanced”: how often it looks, only on Wi-Fi, when it may install, only while charging.
- **Checked before it installs:** The app compares the file's checksum with GitHub's and its signature with its own. A file that does not match is deleted.
- **iPhone:** Apple does not let an app installed from a computer replace itself. The app says when there is a new version and leads to the file.

## Android app: back to an older version, and a new name (2.7.5)

- **Back to an older version:** open an older version in the change log of the Android app and tap “Downgrade to …”. A warning says what can go wrong and what you lose. “Continue” stays locked for 10 seconds. The app checks the file from GitHub before it uses it.
- **From v2.7.5 on, everything stays:** these versions replace each other in both directions, with your paired PCs, settings and messages. The app writes your settings down first and fills in what the old version dropped when you return.
- **Older than v2.7.5:** Android only allows this after uninstalling, and that deletes the paired PCs, settings and messages on the phone. The app puts the checked file into “Downloads” and shows the three remaining steps. Nothing changes on the PC.
- **Automatic updates afterwards:** by default the app only tells you about new versions, so it does not climb up again by itself. You choose this under *App settings → App updates → Advanced*.
- **New name:** the phone app is now called *SIA: Remote Control* on Android and iPhone, short *SIA Remote* under the icon. SIA stands for Steam Idle Automation. Your paired PCs stay. The way back does not exist on the iPhone, because Apple does not allow it.

## Android: a widget for the home screen (3.1.0)

- **Your PC on the home screen:** the widget shows progress, remaining time and the running games with their covers, which fill with colour as they get closer to the goal. It adapts to its size, from a narrow strip to a whole list. A tap opens the matching page or the game, one button asks again, another starts or stops. The widget can only stop achievements, because the app asks before it unlocks any.
- **Every widget with settings of its own:** which PC, playtime, achievements, Free Packages or everything at a glance, light or dark, transparency, text size, number and order of the games and much more. Add it in the app settings or by holding a free spot on the home screen; from Android 12 on, hold the widget to change it.
- **Easy on the battery, also away from home:** it asks every 30 minutes (adjustable, or only when tapped), pauses on a low battery and also works through your Cloudflare mailbox. While the app or “Report at once” is on, it simply listens in. If the PC cannot be reached, the last numbers stay with their time. In the demo it shows only the invented PC.
- **Android: “Show game covers” can be switched off:** then neither the app nor the widget loads pictures from Steam. The privacy policy already promised this switch, but until now only the iPhone app had it.

## iPhone: the widget catches up with Android (3.1.3)

- **Large version, remaining time and buttons:** the widget now also comes in large, and extra large on the iPad, with a list of the running games whose covers fill with colour. It shows the remaining time. One button asks again, another starts or stops, both without opening the app. Achievements can only be stopped there, because the app asks before it unlocks any.
- **Every widget with settings of its own:** hold it and choose “Edit Widget”. Which PC, which area or everything at a glance, light or dark, colour, text size, number and order of the games, how often it asks and much more.
- **It asks the PC by itself:** every 30 minutes unless you choose otherwise, also through your Cloudflare mailbox. In Low Power Mode it pauses. If the PC cannot be reached, the last numbers stay with their time.
- **An empty widget says why:** a tap leads to a new page in the app with the reason, instructions and a preview. The iPhone file now names the drawer that app and widgets share, so that AltStore and SideStore can set it up. With Sideloadly and a free Apple ID the widget will probably still stay empty.

## Phone settings in a new order, the same everywhere from the start (3.1.5)

- **All PC settings in one place:** at the very bottom of the PC's page in the phone app is now an entry “All PC settings”. It also holds the design page of the PC, and many buttons work from there too, for example a new check or a test message. What only works on the PC, such as entering keys, signing in and deleting, is listed there by name instead of simply missing.
- **The same settings everywhere, on from the start:** right above it you choose whether and what is shared. Your PC and its phones now agree by themselves. The phone says so once, and one tap undoes it and brings its own settings back. Whoever said no before is left alone.
- **New switch on the PC:** “Include phones in the sync” in the settings of the phone remote, on from the start. Phones that may not change settings are left out.
- **Still never shared:** design, colours and everything secret. What a phone could lock itself out with is still changed on the PC only.

## Android and iPhone apps on the same footing (3.1.4)

- **Android, without opening the app:** the live progress can be limited to playtime, achievements or free packages, stops everything with one button and shows a countdown to the next game that finishes. Holding the app icon offers status, playtime, free packages and stop.
- **Android, in the app:** start and stop a game right from the list, share its store page, filter its achievements and see when you unlocked them. New settings: how often the numbers refresh, a question before stopping, vibration, and a hidden preview in the app switcher (Android 13 and later).
- **iPhone:** lists load on by themselves when you reach the end. If iOS blocks the camera or the notifications, the app now says so and leads to the right setting instead of showing a black picture or nothing.
- **In step:** these settings now travel between Android and iPhone, including which hours the ranking counts. Colours and design stay separate on every device. What only one system allows stays there, for example updating itself on Android.

## A Save button instead of changing everything at once (3.1.6)

- **Save button:** settings that build the running list anew (minutes per game, target, order, exclusions and more) now wait until you press “Save”. Saving stops all running games and starts again with the new settings. The time they ran counts.
- **Android and iPhone:** the same settings have the same button there. Several changes go to the PC together.

## Compare achievements (3.2.6)

- **On Android and iPhone too:** “Compare achievements” on the statistics page of the app and on the page of each game: the ranking, one friend and every achievement of a game with the date. You decide on the PC which phones may see it (`remote_friend_achievements`): as for the hours, all, those with “Control”, only admin phones or none. It is encrypted on the way, and the phone stores none of it.

## The whole phone app in real time (3.7.1)

- **What happens on the PC is on the phone right away:** every page that shows something from your PC follows along by itself, up to once a second. That goes for the overview, the lists, the statistics, the downloads and all the others. Until now each page asked again every few seconds.
- **Only what changed travels:** the PC waits until something is different and then sends just that part. While nothing happens, almost nothing is sent.
- **Free on the road, too:** through your Cloudflare mailbox the app now keeps one line open while you look at it. Cloudflare counts twenty messages on it as one request. The PC counts along as well: after many hours in one day it sends less often, every 5 and later every 30 seconds, so that the free limit lasts.
- **Set up your mailbox once more:** the open line needs its new version. The PC tells you, it takes a few clicks, and no phone has to be paired again. Until then the app asks every few seconds on the road, as before.
- **Android and iPhone:** both apps can do it. In the app's settings, “Real-time updates” offers “Always”, “Only on the direct way” and “Off”. It has not been tried on a real iPhone yet.

## A game night with your Steam friends (3.6.7)

- **On Android and iPhone:** the same groups, filters and draw, also in the demo. You decide on the PC which phones may see it (`remote_night`): as for the hours, all, those with “Control”, only admin phones or none. The names travel encrypted, and the phone stores none of it.
- The names of your friends and which games they have then go from this PC to the phone, always over the encrypted line. Steam shows both to everybody anyway, and the phone stores none of it.

## Compare your playtime with friends on the phone too (3.2.1)

- **Android and iPhone:** the comparison with your Steam friends now opens from the statistics page of the app: your place, who is just above and below you, everybody in order, and every game beside the friend who played it most. All hours or the last two weeks, with a search.
- **One friend:** tap a name to see every game you both own side by side, all of them or only those where one of you is ahead. “Read again” asks Steam anew, through the PC.
- **Names stay in your hands:** they go only to paired phones and only over the encrypted line, and the phone stores none of it. Which phones may see them is set on the PC: all, those with “Control”, only admin phones or none (`remote_friends`).

## Both times on the phone: for the games you have now, and with all free packages (3.7.2)

- **Halftime, told honestly:** while Free Packages is running, the Playtime page on the phone shows two times, each with its percentage, for Android and iPhone alike: until the games you have now are done, and until everything is done that Free Packages still brings. Below it says how many packages are still to come and when it should all be finished. The browser page shows it too.
- **One estimate for all:** the desktop app, the phones and the browser page now calculate with the same numbers. Until now the phones did not know that Free Packages keeps adding games, or that achievements take slots away from playtime.

## Steam sign-in with the phone works again, with a warning before it ends (3.7.3)

- **Steam wants to see it with its own eyes:** the Steam app no longer accepts a sign-in link that another app opens, it insists on scanning. So the PC now shows the QR code large in front of everything, and the phone app leads to Steam's scanner, on Android and iPhone alike. If the Steam app is on a second device, the phone can show the code itself.
- **Warned before the lights go out:** if the sign-in can no longer renew itself, for example after a new Windows, the PC and the phone say so while it still works, with the hours that are left. Until now it simply stopped a day later. Both can be switched off.

## Playtime is built from blocks, on its own page (3.1.7)

- **Blocks instead of a long list of settings:** what runs, for how long and in which order is now set on the Playtime page itself. A plan is made of blocks that run one after the other, for example: paid games up to 36 to 384 hours first, then every free game up to 10 hours. You can keep several plans and switch between them.
- **Android and iPhone:** the same blocks open from the Playtime page of the app.

## Card watch (3.3.1)

- **On Android and iPhone, too:** the trading card page says when the PC last looked, when it looks again and why it is waiting. All settings are there as well.

## Watch and save your Workshop mods (3.5.9)

- **On Android and iPhone:** the same list with search and filters, also in the demo. You can start a new look or a copy from there; the files always stay on the PC, and folders are never sent.
- Phones see the mods with their state and size, never a folder of this PC. Copies always end up on the PC. Hidden games stay hidden.

## Programs that start and end with your games (3.5.8)

- **On Android and iPhone:** you see which programs are open and what happened last, also in the demo, and can switch each one on or off. A phone can neither add nor start a program, and it never sees a file or folder.
- The phone sees the names of the programs, whether they are open and what happened last, never a file or folder. Phones that may control can switch a program on or off. They can neither add nor start one.

## Your games from other stores, compared with Steam (3.5.6)

- **On Android and iPhone:** the same list with search and filters, also in the demo. Folders are never sent, hidden games stay out, and you decide which phones may see it.
- The phone gets the names, the stores, whether a game is installed, your hours and the match with Steam. It never gets a folder. Hidden games stay out.

## Your own notes, ratings and states for every game (3.5.5)

- **On Android and iPhone:** read, write, rate and pin on the couch, also in the demo. If the note was changed on the PC in the meantime, nothing is overwritten; you are told instead. The phone keeps no copy, and you decide which phones may see the notes.
- The phone gets everything you wrote, your ratings, the states and your hours, always encrypted. It keeps none of it. Phones that may control can also write. Hidden games stay out.

## See the savegames in your Steam Cloud and copy them to your PC (3.5.3)

- **On Android and iPhone:** the same list with search and filter, also in the demo, and a button that makes the PC copy one game or all of them. The copies always land on the PC, and the phone sees no file names.
- Phones see the games with the number and size of their files, never file names or contents. The copies always go to the PC. Hidden games stay out.

## How many people are playing your games right now (3.5.2)

- **On Android and iPhone:** the same list with search and filter, also in the demo. Hidden games stay out.
- The phone gets the names of your games, how many people are playing them and your own hours. Hidden games stay out.

## See, change and get back the launch options of all your games (3.5.0)

- **On Android and iPhone, only to read:** a launch option can start any program, so no phone can change one. Passwords and keys in them are blacked out before the PC sends them.
- Only to read: launch options can start any program, so they are changed on the PC alone. Passwords and keys in them are blacked out, hidden games stay out.

## See which DLCs your games are missing and what they cost (3.4.9)

- **On Android and iPhone, too:** the page “DLCs of your games” in the library shows the same lists. The phone saves none of it.
- The phone gets the names and prices of the missing DLCs, and how many DLCs you have of each game. Hidden games stay out.

## See which of your games can no longer be bought (3.4.7)

- **On Android and iPhone, too:** the page “No longer for sale” in the library shows the same list. The phone saves none of it.
- The phone gets the names of these games, since when they are gone and your hours in them, on request also those of your wishlist. Hidden games stay out.

## Steam's downloads at a glance (3.4.6)

- **On Android and iPhone, too:** the page “Steam downloads” in the library shows the same. A phone that may control can let idling make way or go on. The phone saves none of it.
- The phone gets the names and sizes of what Steam loads and has loaded, the speed, and whether idling makes way. No folders. A phone that may control can let idling make way or go on.

## Work off your pile of shame (3.4.4)

- **On Android and iPhone, too:** the page “Pile of shame” in the library shows the same lists. A phone that may control can also set the state of a game. The phone saves none of it.
- The phone gets the names of your games with their state, your own hours, the playthrough time and when you last really played. It can also set the state of a game.

## A trophy cabinet with your rarest achievements (3.4.3)

- **On Android and iPhone, too:** the page “Trophy cabinet” in the library shows the same lists and the switch. The phone saves none of it.
- The phone gets the names of your rarest achievements with their games, the points and the sums. Hidden games stay out.

## A diary of what you really played (3.4.1)

- **On Android and iPhone, too:** the page “Play diary” in the library shows the same lists. The phone keeps nothing of it and cannot delete anything.
- The phone gets when you played which game and for how long, and the real hours of your library. Nothing can be changed or deleted from the phone.

## Which games can go when a drive is full (3.4.0)

- **On Android and iPhone, too:** the page “Make room” in the library shows every drive and the same list. Phones that may control the PC can protect a game. Nothing can be uninstalled from the phone.
- The phone gets the short name of each drive, its free space, and the name, size, own hours, last play and age of the savegame backup of each game. No folders. Nothing can be uninstalled from the phone.

## Screenshots copied into your own folder by themselves (3.3.8)

- **On Android and iPhone, too:** the page “Screenshots” in the library shows how many pictures each game has and how many have a copy. Phones that may control the PC can have new ones copied. Small previews on the phone are off until you allow them on the PC, because screenshots can show chats or names.
- Only the names of the games, numbers, dates and sizes go to those phones. A phone that may control can also have new pictures copied.
- Off until you turn it on, because screenshots can show chats or names. Only Steam's small preview is sent, about 200 pixels wide, over the encrypted line, and only when you open a game in the app. The phone does not store it.

## The Steam check notices when Steam changes something (3.3.7)

- **On Android and iPhone, too:** the page “Steam check” in the library shows every line, with what needs a look first. Phones that may control the PC can start a check. On the PC you choose which phones see it.
- The page only shows which answers are as expected, never what stands in them.

## Your Steam level and the cheapest way up (3.3.5)

- **On Android and iPhone, too:** the page “Steam level” in the library shows level, goal and list. Phones that may control the PC can have it ask Steam again and look for cheaper sets. On the PC you choose which phones see it.
- Your level, your XP and the badges of the cheapest way go to those phones. A phone that may control can also have the PC ask Steam again.

## Savegames backed up by themselves (3.3.4)

- **On Android and iPhone, too:** the page “Savegames” in the library shows which games have backups, from when and how large. Phones that may control the PC can start a backup there. No file ever goes to the phone, and backups are put back only on the PC.
- Only the names of the games and the date and size of the backups go to those phones, never a file. A phone that may control can also start a backup.

## Wish prices for your wishlist (3.3.3)

- **On Android and iPhone, too:** the page “Wishlist and deal alarm” in the library shows prices, lowest prices and when an offer ends, with search and filters. Phones that may control the PC can set wish prices there. On the PC you choose which phones see the list, and the phone keeps nothing.
- The list, its prices and your wishes then go from this PC to those phones, only over the encrypted line. Changing a wish needs a phone that may control.

## Buy missing cards (3.2.7)

- **On Android and iPhone, too:** “Buy missing cards” in the statistics and on the page of the trading cards. The PC does the sums, the phone opens Steam's page in its browser, where you have to be signed in.
- At Steam, check the prices and press the button there. Steam places buy orders and needs enough money in your Steam Wallet. Cards you buy cannot be sold or traded for a week. Buy orders that are still open are not counted here.
- **All of them, not just the first ten:** the PC now reads the prices of all matching sets bit by bit, whether or not the phone is open. It asks slowly enough for Steam, so a long list takes some hours, and after a restart it carries on where it stopped. (3.9.8)
- **An old price stays visible, with its date:** it used to vanish after six hours and came back as “price unknown”. The basket is still never filled by old prices; the PC asks Steam again first. (3.9.8)
- **You can see how far it is:** PC and phone show, for example, “120 of 507” and say why a price is still missing. (3.9.8)
- **Finish what you have started:** the list now shows only what the next badge of each set still lacks, so 22 cards per set become a handful. The count up to the chosen badge level is one tap away. (4.0.1)
- **Sort it your way:** fewest missing cards, cheapest, most played or by name, now on the phone as well. (4.0.1)
- **What it brings:** the page says how many badges, and about how much money, the next Steam level takes, and how many XP all open sets give together. Complete sets and cards that still drop for free are counted separately. (4.0.1)

## Invisible to friends (3.2.9)

- **On Android and iPhone, too:** the pages for playtime and achievements show whether you are hidden, and “Show me now” or “Hide me again” changes it for this run. All settings are on the phone as well.
- While games idle, Steam shows you as offline to your friends. Afterwards your old status comes back. It changes nothing about your profile: the hours and the recently played games stay visible there, as your privacy settings allow.

## Paid prices (3.3.0)

- **On Android and iPhone, too:** the page “Paid prices” in the library shows sums, purchases and deadlines, with search and filters. Only admin phones see it unless you choose otherwise on the PC, and the phone keeps nothing.
- What you bought and what it cost then goes from this PC to those phones, only over the encrypted line. No payment data is read or sent.

## Sell the whole inventory at your own speed (3.2.5)

- **Android and iPhone:** while the PC is selling, the home page shows the same with pause, stop and speed. The phone never starts a sale and never confirms one.
- **So that Steam Guard keeps up:** if you like, take a longer break after a number of items, wait while too many listings are still unconfirmed, and choose the order (as in the list, dearest or cheapest first, game by game). Confirming stays with you, in the Steam app.

## Hide single games in every list (3.2.2)

- **Android and iPhone:** tap a game, then “Hide game”. The page *Lists* shows how many are hidden and brings back one or all of them.
- **It goes on running:** a hidden game still idles and still counts in the totals. That is the difference to the exclusion list, which stops a game but keeps showing it.

## Android app: try it without a PC (2.9.0)

- **Demo:** *Try the demo* on the empty start page (or at the bottom of the app settings) opens an invented PC with invented games. Every page can be opened and used, nothing is sent. The iPhone app has had this for a while.
- **What the app does, in one place:** At the bottom of the app settings you now find what the app is for, what Steam's rules say about it, the privacy policy and the source code.
- **Ready for Google Play:** Every release now also contains the file for the store (`Google-Play.aab`). The app inside has no updater of its own, because Google Play does that there. The app from GitHub keeps updating itself as before.
- **In the demo you see only the demo:** while it is open, the notifications, the permanent message, the tile and the widgets are about the invented PC only. Your real PC keeps idling, but the phone does not report on it. When you leave the demo it is back by itself, and the time in the demo does not count as an outage. If you leave the demo open and put the phone away, your PC reports again after about an hour. (2.9.9)
- **Android: “Live progress” goes off at once:** the progress in the status bar used to stay for up to four minutes after you switched it off, because the phone was still waiting for an answer of the PC. Now it disappears right away and stays away, also after switching the notifications off and on. The small silent message belongs to “Report at once”; Android requires it while the line is open. (2.9.9)

## Manage phones: every phone with a key and rights of its own (2.5.7)

- **Every phone by itself:** *Settings → Phone remote* lists all paired phones with name, device, when they were last seen and over which way. Each one can be renamed and signed off alone, the others stay paired.
- **Rights:** Look only, Control or Admin for each phone. Only an admin phone may manage the others. The PC checks the rights at every single request; the app merely hides what is not allowed.
- **Signed off means out, on the road too:** Every phone now has a key of its own to the PC and to the Cloudflare mailbox. Until now a new code did not close the mailbox to old phones. The PC asks you to set up an older mailbox once more; the phones notice nothing of it.
- **No pairing again:** Phones that are already paired go on as before and fetch their key by themselves with the new app. A phone that was signed off says so kindly and offers to pair again.
- **Without the window too:** `steam-idle phones` does the same on the command line, and an admin phone does it in the phone app.

## The settings of the program on the phone (2.9.8)

- **Almost every switch, number and choice of the PC program is now on the phone:** under *Settings → Program settings*, with the same pages as in the window. What you change applies on the PC at once, at home and on the road.
- **Find instead of scroll:** one search goes through all pages. Every setting shows what it does and what is recommended, and one tap brings the recommendation back.
- **You decide who may:** phones with “Read only” just look. *Phones with “Control” may change the program's settings* can be switched off. Pages about access, sign-ins and other services always need an admin phone.
- **Still only on the PC:** tables, sign-ins, buttons, the design and a few things that could lock you out. Passwords and keys never travel, the phone only sees whether one is stored. More will follow step by step.

## Name of this device (2.7.3)

- **No more nameless “iPhone”:** the PC now shows the exact model by itself, for example “iPhone 17 Pro”. Phones that are already paired report it the next time they reach the PC, nobody has to pair again.
- **The name from the iPhone settings:** Apple hides it from apps. The Shortcuts app may read it and hand it over: *Settings → Name of this device* in the phone app shows the four steps. With an automation it stays up to date by itself.
- **Or a name of your own:** in the same place you can type one, or always show the model. A name given on the PC comes first.

### Android phones show their model (2.8.7)

- **“Galaxy S24 Ultra” instead of “SM-S928B”:** in the list of phones, an Android phone now appears by itself under the model name it is sold as. The app brings more than 12,000 phones and tablets from Google's public device list along, nothing is looked up online.
- **You decide:** *App settings → Name of this device* offers the model (recommended), the name from the Android settings or one of your own. A name given on the PC comes first.
- **Maker in front, if you like:** a new switch turns “Pixel 8” into “Google Pixel 8” and “iPhone 17 Pro” into “Apple iPhone 17 Pro”. It is there on Android and on the iPhone, and off at first.
- **No pairing again:** phones that are already paired report it the next time they reach the PC. From now on they also report a new name or a new Android version.
- **iPhone: maker switch in plain sight:** “Show the maker before the model” is now right in *App settings*, not only behind “Name of this device”. When your phone goes by its own name, the switch says that it changes nothing at the moment. Android says so too. (2.9.3)

## Messenger between PC and phones, end-to-end encrypted (2.5.8)

- **Write to each other:** The new page *Messenger* sends messages from the PC to a phone and back. With several phones there are single chats and groups, from phone to phone too. At home over Wi-Fi, on the road over your own Cloudflare mailbox.
- **End-to-end encrypted:** The sending device seals every message, and only the receiving ones can open it. Neither Cloudflare nor, between two phones, the PC in the middle can read it. Old keys are thrown away regularly, and a phone that was signed off gets no new messages.
- **Top secret:** Cover messages until somebody taps them, let them destroy themselves after reading, compare a 60-digit safety number, or destroy everything with one button.
- **You decide:** What a notification gives away, whether others see that you have read something, how long messages stay and how often the keys change. In the app “What is protected” says what is safe and what is not.

**What is protected**

- Every message is sealed on the sending device and only opens on the receiving ones (HPKE with X25519 and AES-256, signed with Ed25519). Neither Cloudflare can read it nor, between two phones, the PC in the middle.
- The PC sees who writes to whom and when, and about how much. Cloudflare only sees that something passes by.
- Letter keys are replaced regularly and thrown away. What somebody records today can no longer be opened a few weeks later, not even with a stolen device.
- Not protected: an unlocked or infected device, screenshots, somebody looking over your shoulder. Until you compare the safety number, the first key is taken on trust. Future quantum computers could open recorded letters.
- With the same settings on all devices, those that take part tell each other their settings, sealed like every message. Nobody takes part without a yes on the device itself. Whoever takes part can also change settings for the others, for example when old messages are deleted.
- No outside expert has checked this messenger. For real launch codes please keep using the red telephone.

**Messenger: the same settings on all devices (2.9.5)**

- **One switch, and all devices agree:** switch on “Same settings on all devices” in the messenger settings. Change something on one device, for example how long messages stay, and it changes on the PC and on every phone that takes part, one-to-one chats and groups alike.
- **Asked once, then never again:** every other device shows the question once, and nothing changes there before you say yes. After that it runs by itself, also on the road. A device that was off catches up the next time it is online.
- **Groups too:** you can rename a group and change who is in it from every device that takes part, not only from the one that made it.
- **You decide what is shared:** under “What this device shares with the others” every device can keep single settings to itself, or leave again at any time. The settings travel sealed like every message. All devices need this version.

**The same settings on all devices, not only in the messenger (2.9.7)**

- **One change, and it applies everywhere:** “Same settings on all devices” now has its own page in the settings of the PC and the phones. Besides the messenger it covers what you are notified about, the log, the ping, the change log, updates, the way to the PC and more. The PC joins in with the settings that it has in common with the phones.
- **What stays with each device:** design, colours, text sizes, sign-ins, keys and folders are never shared. Under “Shared from the other settings” every device can also leave out whole topics.
- **Already switched on?** Then every device asks once more whether the other settings may join in. Until you say yes, only the messenger is shared. All devices need this version.

## iPhone app with Liquid Glass (1.4.2)

- Since 1.4.2 the iPhone app is native (SwiftUI). On **iOS 26** it is drawn in Apple's *Liquid Glass*; on iOS 17–18 in frosted glass. Install `…-iOS-unsigned.ipa` with Sideloadly as before – your paired PCs stay.
- **Settings → Design** chooses the look (automatic, Liquid Glass, frosted glass, solid cards), clear or regular glass, accent colour, background (aurora, gradient, game cover, plain), dark/light and vibration. **Advanced** folds out corner radius, spacing, morphing, tab bar and status bar (iOS 26), covers, ring or bar, refresh interval, log size, *ask before stopping*. Recommended values are marked.
- The app icon follows the Home Screen: light, dark, tinted, and on iOS 26 clear or tinted glass. iPhones older than iOS 17 can use the classic Flutter build (`…-iOS-Flutter-classic.ipa` in the All-Files ZIP of v2.4.9, the last one).

## iPhone app with every detail and a new design (2.0.5)

- **Every card opens:** playtime, achievements, Free Packages, library, total hours, tripwire and Steam events each have a page of their own now. So does every game, with price, playthrough time, ProtonDB and its achievements. Secret ones stay covered until you tap them. The Android app has the same pages.
- **New look for iOS 27:** covers fill with colour from the bottom until the goal is reached, big figures say at a glance what is going on, and cards and buttons are Liquid Glass. Older iPhones from iOS 17 get frosted glass.
- **Outside the app too:** Live Activity on the Lock Screen and in the Dynamic Island, widgets, switches in Control Center, Siri and Shortcuts, and vibration. Everything can be switched off or adjusted in the settings.
- **Honest note:** installed with Sideloadly, the widgets will probably show only a hint instead of numbers, because the unsigned file lacks Apple's permission for a shared folder. So far the extras have only run in Apple's simulator, not on a real iPhone.

## iPhone app: name, demo and AltStore (2.0.6)

- **New name on the iPhone:** the app is now called *Idle Remote*. It is not an official product of Valve. PC program and Android app keep their names, and your paired PCs stay.
- **Try it without a PC:** *Try the demo* on the start screen or under *About* opens every page with an invented PC and invented games. A banner says so, nothing goes to Steam, and one second counts as one minute.
- **TestFlight and AltStore PAL are prepared, but not open yet.** They need a paid Apple account and Apple's check of each version. Until then install with Sideloadly as before. AltStore PAL is available in the EU, Japan and Brazil only.

## Notifications – straight from the phone app (2.3.7)

- **Android: at once, without a second app:** The phone app keeps its own line to the PC, at home directly and on the road through your own mailbox. Android shows a small silent message for it, which you can hide. You choose what is reported.
- **iPhone: prepared, not finished:** Real push needs a paid Apple developer account and a key in your own Cloudflare mailbox. Until then iOS decides when the app may look, so a message can be late.
- **Test button:** On the PC and in the phone app. The app ntfy stays as another way, but is no longer needed.
- **If you use the mailbox:** Set it up once more on the PC, then messages arrive at once on the road too. The phones stay paired.

**The phone app tells you about new versions (4.0.2)**

- **Your phone speaks up when a new version is out:** the message names the version and says in one line what is new, in the language of the app. A tap opens the change log.
- **No new flood:** the first version is reported at once, everything that follows within six hours comes together in one message. Once a day or each one on its own is possible too, or not at all.
- **Android and iPhone:** both apps can do it. Without Apple's push, iOS decides when an iPhone may look, so the message can arrive hours late there. The app says so next to the switch.
- **Your PC finds the version:** the desktop app passes it on once the files are ready, even if it has just updated itself. Its own search for updates has to be on for that.

**Notifications: one message instead of 29, and tidier settings (2.9.6)**

- **One message instead of 29:** new free packages and finished games are collected and arrive together, such as “29 new free packages are here 💸”, with the first names below. Packages that the program adds by itself as soon as they appear are now counted too.
- **First what, then when:** the notification page of the phone app now asks in this order what you want to hear about and when: as soon as things are quiet, at a fixed interval, once a day or at once. The “when” counts for all phones of this PC and can be changed on the phone and on the PC.
- **For friends of spam:** every package as a message of its own is still there, as “At once, every single one (many messages)”. It is just no longer the default.
- **ntfy moved to the back:** the extra app is folded away and explained better. On Android nobody needs it, the phone app reports by itself. It only helps on the iPhone if messages have to arrive at once.

## Push to the phone (1.8.8)

Reaches the phone even when the phone app is closed or you are away from home. The free app ntfy shows the messages. They pass through its server, which can read them and sees this PC's internet address.

1. Install the free app ntfy on the phone (App Store or Google Play).
2. Tap + there and enter the channel name below.
3. Send a test.

- **How it works:** Apple allows no push for apps installed with Sideloadly, so the free app *ntfy* (iPhone and Android) receives the messages. Switch it on, enter the private channel in ntfy once, send a test.
- **Alarm when the PC falls silent:** if the PC freezes or loses power or internet, the phone rings after 30 minutes (adjustable). The alarm lies ready on the server, and the PC keeps pushing it back for as long as it lives.
- **From the phone too:** the phone apps have a new section that switches push on, shows and copies the channel and sends a test.
- **You decide:** off by default, because the messages pass through the ntfy server. What is reported, quiet hours, collecting, importance, a daily limit, an own server and more can be set, in the server mode without a window too.
- ntfy.sh allows a limited number of messages per internet address and day. Behind a VPN you share them with strangers. With a free ntfy account and its token you have your own allowance.

## Good-morning report (1.9.6)

A short message every morning: how many hours came in since the last report, new free games, achievements and errors. What goes to your phone through a foreign push server contains only numbers, unless you allow game names there.

- **Every morning on your phone:** how many hours came in since the last report and for which games, new free games, achievements, errors and what is running right now. The report arrives in the phone app, and also through ntfy if push messages are switched on.
- **Nothing is counted twice:** the program remembers a picture of your library and compares it the next morning. Stops, pauses and updates in between change nothing.
- **Little leaves your home:** what passes through the ntfy server contains only numbers. Names of games go there only if you switch that on yourself.
- **You decide:** time and days, what is in it, how many names, how late it may still come when the PC was off, no message when nothing has happened. A button shows the report at any time.

## Steam sign-in with the phone (2.0.3)

When Free Packages needs a new sign-in, one tap in the phone app starts it. The PC shows a QR code, you scan it with the official Steam app and approve there. No password passes through this program. Needs the encrypted phone remote.

- **Start on the phone, scan at the PC:** when Steam's sign-in has run out, the phone app shows which PC is asking. One tap and that PC shows a QR code, you scan and approve it in the official Steam app, and Free Packages goes on where it stopped.
- **Your password stays with Steam:** it never passes through this program. The link travels only over the encrypted connection to your phone, never through ntfy and never into the log. Only approve when you have just tapped yourself.
- **Renews itself:** the PC keeps the approved sign-in encrypted with AES-256 and renews it without a browser. You can switch that off, and also set the message to the phone, the waiting time and the name Steam shows.
- **Honest note:** asking Steam for the link was tested for real. Everything after the approval has so far only been tested with a simulated Steam.

## Steam Deck (1.9.2)

A plugin for [Decky Loader](https://decky.xyz/) shows the idle status in Game Mode. The Deck only looks and gives commands; the idling itself still happens on the PC.

1. **Get Decky:** install Decky Loader in Desktop Mode, if you do not have it yet.
2. **Load the plugin:** still in Desktop Mode, download `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` from the release. Do not unzip it.
3. **Install:** back in Game Mode press the **…** button → Decky (plug icon) → gear. Turn on *Developer mode* under *General*, then choose *Developer → Install Plugin from ZIP File → Browse*.
4. **Pair:** turn on the phone remote on the PC. In the plugin choose *Search the home network* or type the address, compare the fingerprint with the one on the PC and type the 8-character code.

- **Shows:** playtime, achievements and Free Packages with progress and time left, the games running now, and why something is paused. A dot on the icon shows it at a glance: green = running, yellow = waiting, grey = off, red = PC not reachable.
- **Messages:** target reached, everything finished, packages added, stopped; more under *Settings*, further options under *Advanced*.
- **Security:** same encryption, certificate check and one-time codes as the phone app. The pairing is stored on the Deck in a file that only the Deck's user can read; the file itself is not encrypted. *New code* or a new password on the PC locks a lost Deck out.
- **Updates:** Decky does not update plugins from a ZIP file by itself. Install the new ZIP the same way; your pairing stays.
- **Honest note:** so far tested without a real Steam Deck. Controller focus, the on-screen keyboard and standby are the likeliest places for surprises.

## On the road

### Phone remote on the road (without a VPN) (2.1.6)

Reach this PC from anywhere. Phone and PC meet at a mailbox in your own free Cloudflare account. Cloudflare only carries sealed letters: they are encrypted, and only this PC and your paired phones have the key.

1. Create a free account at Cloudflare (or use the one you have).
2. Open the token page. Everything is already filled in: "Continue to summary", then "Create Token", and copy it.
3. Paste it here and set up. The program uses the token once and does not keep it.
4. Then pair your phone with the QR code. Once is enough, for at home and on the road.

- **Reach your PC from anywhere:** phone and PC meet at a small mailbox in your own free Cloudflare account. Set it up once with a few clicks in Settings, group Phone remote. The phone apps learn the way by themselves the next time you open them at home, without a new QR code. At home they keep talking to the PC directly.
- **Nobody reads along:** every message is sealed with AES-256 before it leaves the PC or the phone. Cloudflare only carries closed envelopes. No port is opened in your router, and you decide whether the phone may control, sign in to Steam and see the log on the road, or only look.
- **Tested on a real iPhone:** the way through Cloudflare works on mobile data, even with PC and phone each in their own VPN (Proton VPN). A VPN may stay on, on both devices.
- **One card instead of two:** Wi-Fi at home and Cloudflare on the road now stand together, with simpler explanations. Once the mailbox is set up, its setup steps disappear.
- **The address stays:** the address in the QR code is remembered. Another one is only used after you confirm it. Phones that are already paired are not affected.
- **Which way is it using?** The card shows whether your phone is connected over Wi-Fi, Tailscale or Cloudflare right now, or when it was last there. In all three PC windows.
- You normally leave this as it is. Another address is only needed for Tailscale or a second network, and the program asks before it changes. Cloudflare is not in this list because the phone finds that way by itself. (2.2.3)

### Pair a phone from anywhere (2.7.2)

- **No home network needed:** *Settings → Phone remote → At home and on the road* shows a QR code. Scan it with the phone app, over mobile data, in another Wi-Fi or with a VPN on. Until now a phone had to be in the same Wi-Fi once.
- **An invitation, not a master key:** the QR code lets in one phone, for 10 minutes, and can do nothing else. Both numbers can be set. The shared pairing code is not in it. The phone gets a key of its own at once, so you can give it rights and sign it off like any other.
- **The VPN is called by its name:** when the PC does not answer and a VPN is on, the phone app now says so and tells you what helps, instead of only “not reachable”.
- **What it needs:** the mailbox in your own Cloudflare account. The PC tells you if yours is too old and has to be set up once more.

### A phone can bring in another phone (2.8.8)

- **Nobody has to be at the PC:** a phone that is an admin shows a QR code under *Manage phones → Pair another phone*. The other phone scans it, or you send it as a link. It works from anywhere, through your own Cloudflare mailbox.
- **You decide what the new one may do:** look only or control, how long the QR code is valid and how many phones it lets in. It never makes an admin; you do that afterwards in the list. If the inviting phone loses its admin rights, its QR code is void at once.
- **What it needs:** this version on the PC and on the admin phone, and the mailbox. The new phone needs version 2.7.2 or later.

### Phone list: how old is Android's security update? (2.9.4)

- **The real age of an Android phone:** Pixels only ever say “Android 17”, even after big updates. The list of paired phones on the PC now also shows the date of the security update. The phone app sends it to your PC only, and again after every update.
- **Late phones stand out:** if the update is more than 90 days old, a ⚠ appears next to it. You can set the number of days (“Mark security updates older than this many days”) or switch the date off (“Show the date of the security update for Android phones”), both under *Phone remote → Advanced*. The app on the phone needs this version too.

### The other way: Tailscale (VPN)

Install [Tailscale](https://tailscale.com/) on PC and phone and use the address marked *Tailscale* (100.x.x.x). Don't open a port in your router.

**Proton VPN & co. don't help here:** they lead your phone to the internet, not to your own devices, and Android runs only one VPN at a time. Tailscale (free for private use) connects your own devices directly and encrypted.

Developers: the API is described in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## A small party when your total playtime reaches a goal, on the PC and on the phone (3.0.7)

- **20,000 hours happen only once:** when your total playtime reaches a goal, the PC and the phone app say so. Every goal is celebrated exactly once, also after a restart. If you passed it up to 7 days before this update, the party is made up for.
- **It does not get in the way:** a small note with the button “Show picture”, nothing more. It waits while you are playing yourself, and at night until the morning.
- **A picture to share:** your hours, the days without a break, the date and the number of games, wide, square or upright. On the PC you save or copy it, on the phone you share it. It stays on your device until you do. All reached goals are kept under *Reached goals*.
