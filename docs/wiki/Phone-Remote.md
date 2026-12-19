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

## On the road

Install [Tailscale](https://tailscale.com/) on PC and phone and use the address marked *Tailscale* (100.x.x.x). Don't open a port in your router.

Developers: the API is described in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
