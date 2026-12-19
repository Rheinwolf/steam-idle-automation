# Telefoonbediening 📱

Bedien het pc-programma vanaf je telefoon – geen cloud, geen account. De telefoon praat rechtstreeks met je pc.

## Twee manieren

| | Browserpagina | Telefoon-app |
|---|---|---|
| Installatie | niets – pagina openen, *Zet op beginscherm* | Android-`.apk` / iPhone-`.ipa` uit de release |
| Meerdere pc's | nee | ja |
| Meldingen op de achtergrond | beperkt | ja |

## Aanzetten (pc)

*Instellingen → Telefoonbediening → Aanzetten.* Er verschijnen een **QR-code**, een **koppelcode van 8 tekens** en de adressen van de pc. De eerste keer op Windows: sta de firewallvraag toe.

## Koppelen (telefoon)

- **Browser:** scan de QR-code met de camera (zelfde wifi).
- **App:** *Pc toevoegen → QR-code scannen*.

## De app installeren

- **Android:** download `SteamIdleAutomation-vX.Y.Z-Android.apk`, open het, sta één keer *Onbekende apps installeren* toe. Updates installeren over de oude versie heen.
- **iPhone:** download `…-iOS-unsigned.ipa` en installeer het met [Sideloadly](https://sideloadly.io/) en je gratis Apple ID. Apple laat zulke apps 7 dagen draaien; Sideloadly vernieuwt ze zolang het op de pc draait.

## Wat je kunt doen

Overzicht met voortgang en resterende tijd; Speeltijd, Prestaties en Free Packages starten/stoppen; lijsten met zoeken; losse games starten; aantal tegelijk wijzigen; het logboek lezen; meldingen (doel bereikt, pakketten toegevoegd, run klaar). Prestaties starten pas na bevestiging op de telefoon.

**Offline-alarm:** is een pc 30 minuten onbereikbaar (15–240, per pc instelbaar), dan meldt de telefoon dat één keer, en nog eens als hij terug is.

## Beveiliging

- **Standaard uit.**
- Elk verzoek heeft de koppelcode nodig; 10 foute codes blokkeren dat adres een minuut. *Nieuwe code* koppelt alle telefoons los.
- **Versleuteld (3.2.1):** HTTPS met een certificaat dat de pc zelf maakt. De QR-code bevat de vingerafdruk, dus de app accepteert alleen *jouw* pc (pinning) – niemand op dezelfde wifi kan meeluisteren. Sinds 3.2.6 wordt het certificaat gemaakt met de beproefde bibliotheek `cryptography`/OpenSSL.
- **Nieuw certificaat:** nooit / bij elke start (standaard) / elke X dagen of weken. Gekoppelde telefoons nemen het vanzelf over.
- Een browser waarschuwt één keer per certificaat (zelfgemaakt) – dat is normaal.

## Onderweg

Installeer [Tailscale](https://tailscale.com/) op pc en telefoon en gebruik het adres met *Tailscale* (100.x.x.x). Open geen poort in je router.

Ontwikkelaars: de API staat beschreven in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
