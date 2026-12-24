# FAQ en probleemoplossing

## Vragen

**Kan ik verbannen worden?**
Voor Steam is idlen hetzelfde als een game die op de achtergrond draait. Valves VAC is gericht op valsspelen in multiplayer – daarom zijn anti-cheat-games standaard uitgesloten. Prestaties ontgrendelen kan tegen de regels van sommige games ingaan. Alleen met je eigen account, op eigen risico.

**Moet de game geïnstalleerd zijn?**
Nee. Alleen *één* geïnstalleerde game is nuttig, omdat zijn `steam_api64.dll` wordt geleend – en zelfs dat is sinds 3.1.7 niet meer nodig (Steams eigen `steamclient64.dll`).

**Kan ik ondertussen gewoon spelen?**
Ja. Sinds 3.1.6 pauzeert het idlen terwijl je zelf speelt. Vrienden zien de geïdlede game mogelijk als „speelt nu”. Sinds 3.9.5 ook als je op een ander apparaat speelt, bijv. een Steam Deck.

**Kan ik meerdere Steam-accounts gebruiken?**
Ja, sinds 4.0.2: *Instellingen → Steam-accounts* wisselt zonder wachtwoord tussen accounts die Steam al onthoudt. Er is altijd maar één account ingelogd, dus er idlet ook maar één tegelijk.

**Waarom 30 games en niet meer?**
Steam staat 32 tegelijk per account toe. 30 laat ruimte voor jou.

**Moet de pc aan blijven?**
Ja, speeltijd telt alleen zolang het programma draait. Stop en ga verder wanneer je wilt – de voortgang wordt bewaard.

**Het Flutter-programma voor de pc is gestopt**
De laatste versie is v4.7.0 en blijft beschikbaar op [een eigen pagina](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app). Een geïnstalleerde kopie blijft werken, maar krijgt geen updates meer. Instellingen en voortgang zijn gedeeld: installeer het programma uit deze release en ga verder. De telefoon-apps blijven en komen met elke release.

**Waar is het programma gebleven toen ik het sloot?**
Met *X-knop van het venster: naast de klok doorlopen* blijft het idlen en zit het als klein pictogram in het meldingsgebied rechtsonder op de taakbalk (misschien achter het ^-pijltje). Klik erop voor het overzicht; via het menu open je het venster weer of kies je *Afsluiten*. Te wijzigen onder *Instellingen → Extra's*.

**Ik heb een fout / beveiligingsprobleem gevonden.**
Fouten: open een [issue](https://github.com/Rheinwolf/steam-idle-automation/issues/new/choose). Beveiligingsproblemen: meld ze vertrouwelijk, zie het [beveiligingsbeleid](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/nl/SECURITY.md).

**Kan ik Claude, ChatGPT of een andere AI naar de stand vragen?**
Ja: *Instellingen → AI-assistenten (MCP)*, zie [AI-assistenten](nl-AI-Assistants).

**Welke talen spreekt het programma?**
Het Python-programma spreekt er 17: Engels, Duits, Frans, Spaans, Italiaans, Portugees (Brazilië), Nederlands, Pools, Russisch, Oekraïens, Turks, Japans, Chinees (vereenvoudigd en traditioneel), Koreaans, Arabisch en Hindi (3.8.3). Met *Instellingen → Taal: Auto / System* volgt het de weergavetaal van Windows en gebruikt het Engels als die taal ontbreekt. Een wijziging geldt na een herstart.

## Problemen

| Probleem | Oplossing |
|---|---|
| Test toont niets in Steam | Draait Steam en ben je ingelogd? Zelfde Windows-gebruiker? Kijk in het 📜 Logboek. |
| „Steam init failed” (code 3) | Steam draait niet, of deze game weigert (sommige games). Hij wordt overgeslagen. |
| „DLL-probleem” (code 2) | Steams `steamclient64.dll` niet gevonden → controleer de Steam-map in de instellingen, of zet `steam_library` op `game` en installeer een kleine Steam-game. |
| Maar ~600 games in plaats van alle | Update naar 2.8.1+ (Steams nieuwe appinfo-delen). Voeg een API-key toe voor volledige nauwkeurigheid. |
| Speeltijden te hoog weergegeven | Alleen weergave – opgelost in 3.2.3. Steams eigen getal klopt. |
| Free Packages: „rate limited” | Steams limiet (≈30 per 90 min). Het programma wacht vanzelf. |
| Free Packages: HTTP 403 | Pakket geblokkeerd voor je account/regio; wordt overgeslagen. Als *alles* mislukt: opnieuw inloggen. |
| Loginvenster sluit meteen | Edge/Chrome-update; opnieuw proberen of andere browser. |
| Venster bevriest bij *Naar updates zoeken* (Python, 3.6.8–3.8.6) | Opgelost in 3.8.7. Installeer 3.8.7 één keer met de Windows-Setup van de releasepagina (niet via het updatevenster). |
| Steam-profielcontrole begint steeds opnieuw bij mijn bibliotheek | Opgelost in 3.8.9: antwoorden blijven minstens 7 dagen vers. *Thema's & instellingen → Cache & Steam-catalogus* ③ toont beide etappes. |
| Te hoog aantal prestaties tijdens een run (Python, t/m 4.6.0) | Opgelost in 4.6.1. Alleen de weergave was fout, er is niets extra ontgrendeld. |
| Cache 'App-details' heeft maar een paar dozijn items | Normaal: hij vult zich alleen wanneer nodig bij het claimen van gratis pakketten, voor apps waarop de Steam-catalogus geen antwoord heeft. |
| Telefoon maakt geen verbinding | Zelfde wifi? Firewall toegestaan? Bediening aan? Juist adres (niet 127.0.0.1)? Onderweg: *Onderweg: via Cloudflare (zonder VPN)* / Tailscale. |
| Browser waarschuwt over certificaat | Normaal (zelfgemaakt certificaat). Eén keer doorgaan. |
| Defender / SmartScreen / virusscanner waarschuwt ("Trojan", "Wacatac") | Vals alarm: het programma is niet code-ondertekend en verpakt met PyInstaller. Download alleen van de officiële Releases-pagina en vergelijk de SHA-256 die daar staat. Daarna *Toestaan* in Windows-beveiliging en melden op [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „app is beschadigd” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logs

📜 Logboek → *Logbestand openen*. Zet het niveau op *Alles* (`debug_log_level: all`) om elke stap te zien. Geheimen worden automatisch verborgen, dus je kunt logfragmenten delen in een [issue](https://github.com/Rheinwolf/steam-idle-automation/issues).
