# Phone remote 📱

Control the PC program from your phone – no cloud, no account. The phone talks directly to your PC.

## Two ways

| | Browser page | Phone app |
|---|---|---|
| Install | nothing – open the page, *Add to Home Screen* | Android `.apk` / iPhone `.ipa` from the release |
| Several PCs | no | yes |
| Notifications in background | limited | yes |

## Turn it on (PC)

*Settings → Phone remote → Turn on.* A **QR code**, an **8-character pairing code** and the PC's addresses appear. First time on Windows: allow the firewall question.

## Pair (phone)

- **Browser:** scan the QR code with the camera (same Wi-Fi).
- **App:** *Add PC → Scan QR code*.

## Install the app

- **Android:** download `SteamIdleAutomation-vX.Y.Z-Android.apk`, open it, allow *Install unknown apps* once. Updates install over the old version.
- **iPhone:** download `…-iOS-unsigned.ipa`, install with [Sideloadly](https://sideloadly.io/) and your free Apple ID. Apple lets such apps run 7 days; Sideloadly renews them while it runs on the PC.

## What you can do

Overview with progress and time left; start/stop Playtime, Achievements and Free Packages; lists with search; start single games; change games at once; read the log; get notifications (target reached, packages added, run finished). Achievements only start after a confirmation on the phone.

**Offline alarm:** if a PC cannot be reached for 30 minutes (15–240, set per PC), the phone notifies you once, and again when it is back.

## Security

- **Off by default.**
- Every request needs the pairing code; 10 wrong codes lock that address for a minute. *New code* disconnects every phone.
- **Encrypted (3.2.1):** HTTPS with a certificate the PC makes itself. The QR code carries its fingerprint, so the app accepts only *your* PC (pinning) – nobody on the same Wi-Fi can listen in. Since 3.2.6 the certificate is made with the proven `cryptography`/OpenSSL library.
- **New certificate:** never / at every start (default) / every X days or weeks. Paired phones take it over by themselves.
- A browser warns once per certificate (self-made) – that is expected.

## Stays paired (3.6.5)

- Pairing code, pairing password, Steam API key, IsThereAnyDeal key and AI key are stored **encrypted** in `config.json` (Windows DPAPI – only your Windows account on this PC can open them). Plain values of older versions are encrypted at the first start. After a restart of the app or the PC the phone simply connects again.
- The phone app keeps its pairings in the phone's secure storage (Keystore / Keychain).
- **New IP address?** The app asks the home network for its PC (by an ID made from the pairing password) and takes the new address by itself. iPhone: sideloaded apps may not send this search – type the new address once.

## One-time codes (3.6.5)

- The app no longer sends the fixed code but an **8-digit one-time code** (TOTP, RFC 6238, HMAC-SHA256) that changes every 30 seconds and is made from the pairing password. A code someone catches is worthless half a minute later.
- A new pairing gets a random **128-character password**. *🔑 Password for one-time codes …* makes a new one or takes your own (16–128 visible characters). Changing it disconnects every phone – scan the QR code again.
- Phone and PC clocks may differ a little; the app corrects that by itself. The browser page keeps using the pairing code.

## App settings (3.6.5)

Gear icon in the app: **Start screen** – automatic (straight to the PC when only one is shown), always the overview, the PC opened last, or one fixed PC. **Shown PCs** – hide PCs you don't use; they stay paired.

## iPhone app with Liquid Glass (3.8.5)

- Since 3.8.5 the iPhone app is native (SwiftUI). On **iOS 26** it is drawn in Apple's *Liquid Glass*; on iOS 17–18 in frosted glass. Install `…-iOS-unsigned.ipa` with Sideloadly as before – your paired PCs stay.
- **Settings → Design** chooses the look (automatic, Liquid Glass, frosted glass, solid cards), clear or regular glass, accent colour, background (aurora, gradient, game cover, plain), dark/light and vibration. **Advanced** folds out corner radius, spacing, morphing, tab bar and status bar (iOS 26), covers, ring or bar, refresh interval, log size, *ask before stopping*. Recommended values are marked.
- The app icon follows the Home Screen: light, dark, tinted, and on iOS 26 clear or tinted glass. iPhones older than iOS 17 can use the classic Flutter build (`…-iOS-Flutter-classic.ipa` in the All-Files ZIP).

## Push to the phone (4.3.1)

Reaches the phone even when the phone app is closed or you are away from home. The free app ntfy shows the messages. They pass through its server, which can read them and sees this PC's internet address.

1. Install the free app ntfy on the phone (App Store or Google Play).
2. Tap + there and enter the channel name below.
3. Send a test.

- **How it works:** Apple allows no push for apps installed with Sideloadly, so the free app *ntfy* (iPhone and Android) receives the messages. Switch it on, enter the private channel in ntfy once, send a test.
- **Alarm when the PC falls silent:** if the PC freezes or loses power or internet, the phone rings after 30 minutes (adjustable). The alarm lies ready on the server, and the PC keeps pushing it back for as long as it lives.
- **From the phone too:** the phone apps have a new section that switches push on, shows and copies the channel and sends a test.
- **You decide:** off by default, because the messages pass through the ntfy server. What is reported, quiet hours, collecting, importance, a daily limit, an own server and more can be set, in the server mode without a window too.
- ntfy.sh allows a limited number of messages per internet address and day. Behind a VPN you share them with strangers. With a free ntfy account and its token you have your own allowance.

## Good-morning report (4.3.9)

A short message every morning: how many hours came in since the last report, new free games, achievements and errors. What goes to your phone through a foreign push server contains only numbers, unless you allow game names there.

- **Every morning on your phone:** how many hours came in since the last report and for which games, new free games, achievements, errors and what is running right now. The report arrives in the phone app, and also through ntfy if push messages are switched on.
- **Nothing is counted twice:** the program remembers a picture of your library and compares it the next morning. Stops, pauses and updates in between change nothing.
- **Little leaves your home:** what passes through the ntfy server contains only numbers. Names of games go there only if you switch that on yourself.
- **You decide:** time and days, what is in it, how many names, how late it may still come when the PC was off, no message when nothing has happened. A button shows the report at any time.

## On the road

Install [Tailscale](https://tailscale.com/) on PC and phone and use the address marked *Tailscale* (100.x.x.x). Don't open a port in your router.

**Proton VPN & co. don't help here:** they lead your phone to the internet, not to your own devices, and Android runs only one VPN at a time. Tailscale (free for private use) connects your own devices directly and encrypted.

Developers: the API is described in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
