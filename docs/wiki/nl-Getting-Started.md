# Aan de slag

## De eerste start in 4 stappen

1. **Start Steam** en log in.
2. **Start Steam Idle Automation.** Je account wordt automatisch gevonden (`loginusers.vdf`) en je bibliotheek laadt uit Steams lokale cache – geen API-key nodig.
3. **Testen:** klik op **Test (2 min)**. In je Steam-vriendenlijst zou nu „Speelt Spacewar” moeten staan (AppID 480, Valves gratis testgame). Zo ja, dan werkt alles.
4. **Starten:** kies ⏱ **Speeltijd** of 🏆 **Prestaties** en klik op **▶ Start**.

Je kunt het venster altijd sluiten. Lopende games stoppen netjes en de volgende start gaat verder waar je gebleven was.

> 👋 Bij de eerste start opent een welkomstscherm in 3D. De assistent vraagt naar account, telefoon, AI, bewaarde afbeeldingen en automatisch starten, legt voor- en nadelen uit en stelt alles in. Je kunt hem overslaan en later openen onder *Instellingen → Welkomstscherm*.

## De tabbladen

| Tabblad | Wat er staat |
|---|---|
| 📊 Overzicht | lijsten voor Speeltijd en Prestaties, voortgang, resterende tijd, start/stop |
| 🎁 Free Packages | gratis pakketten zoeken en claimen, verlanglijst, keys |
| ⚙ Instellingen | alles wat instelbaar is, plus hulpmiddelen (savegames, schijfruimte, collecties …) |
| 📜 Logboek | wat het programma nu doet, logbestand, loglimieten |

## Met of zonder API-key?

| | zonder key (lokaal) | met key *(aanbevolen)* |
|---|---|---|
| Instellen | niets | gratis key, 1 minuut |
| Privéprofiel | werkt | *Gamedetails* moeten openbaar zijn |
| Speeltijden | die op deze pc zijn gesynchroniseerd | exacte cloud-speeltijden van alle pc's |
| Aantal prestaties | alleen games in Steams cache | elke game, direct |
| Idlen / ontgrendelen | identiek | identiek |

**Een key halen:** open <https://steamcommunity.com/dev/apikey>, log in, vul `localhost` in als domein, vink het vakje aan, klik op **Registreren**. Kopieer de key van 32 tekens naar *Instellingen → API-key*, klik op **Opslaan**. Je 17-cijferige SteamID64 wordt vanzelf ingevuld.

> 🔐 Behandel de key als een wachtwoord: nooit in een chat of screenshot.

## Goede eerste instellingen

- **Doel-speeltijd:** hoeveel uur elke game moet halen (bijv. 26). Games die al hoger zitten, worden overgeslagen.
- **Tegelijk:** tot 30 (Steam staat 32 per account toe; het programma laat er 2 vrij voor jou).
- **Uitsluitingslijst:** laat de anti-cheat-games erin staan.

Details van elk veld: [Instellingen-overzicht](nl-Settings-Reference).

## Het nieuwe venster loopt soepel (4.5.0)

- **Thema’s en pagina’s:** een nieuw thema bevriest het venster niet meer. Wat je ziet verandert meteen, de rest volgt. Pagina’s en menu’s openen zonder trage animatie, en grote groepen instellingen worden stukje bij beetje opgebouwd.
- **Looplicht:** een langzame komeet glijdt nu gelijkmatig in plaats van schokkerig.
- **Lijsten:** alle actieve games zijn groen. Een klik op een lege plek heft de selectie op, en die blijft bij haar game als de lijst korter of langer wordt. Enter opent de geselecteerde game, het gamemenu meldt een ontbrekende licentie en het kopiëren van een AppID wordt bevestigd.
