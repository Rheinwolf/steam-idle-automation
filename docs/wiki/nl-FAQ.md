# FAQ en probleemoplossing

## Vragen

**Kan ik verbannen worden?**
Ja, dat kan gebeuren. Artikel 4 van de [Steam-abonneeovereenkomst](https://store.steampowered.com/subscriber_agreement/) verbiedt geautomatiseerde programma's en noemt voorgewende speeltijd als voorbeeld. Valve mag een account daarom beperken of sluiten, ook zonder waarschuwing. Ook losse games kunnen eigen regels hebben. Gebruik het programma dus alleen met **je eigen** account en **nooit met games die anti-cheatbeveiliging hebben**: daar kan het tot een ban leiden. Achievements ontgrendelen staat standaard uit.

**Moet de game geïnstalleerd zijn?**
Nee. Alleen *één* geïnstalleerde game is nuttig, omdat zijn `steam_api64.dll` wordt geleend – en zelfs dat is sinds 0.7.3 niet meer nodig (Steams eigen `steamclient64.dll`).

**Kan ik ondertussen gewoon spelen?**
Ja. Sinds 0.7.2 pauzeert het idlen terwijl je zelf speelt. Vrienden zien de geïdlede game mogelijk als „speelt nu”. Sinds 1.5.2 ook als je op een ander apparaat speelt, bijv. een Steam Deck.

**Kan ik meerdere Steam-accounts gebruiken?**
Ja, sinds 1.5.9: *Instellingen → Steam-accounts* wisselt zonder wachtwoord tussen accounts die Steam al onthoudt. Er is altijd maar één account ingelogd, dus er idlet ook maar één tegelijk.

**Waarom 30 games en niet meer?**
Steam staat 32 tegelijk per account toe. 30 laat ruimte voor jou.

**Moet de pc aan blijven?**
Ja, speeltijd telt alleen zolang het programma draait. Stop en ga verder wanneer je wilt – de voortgang wordt bewaard.

**Het Flutter-programma voor de pc is gestopt**
De laatste versie is v2.2.8 en blijft beschikbaar op [een eigen pagina](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Een geïnstalleerde kopie blijft werken, maar krijgt geen updates meer. Instellingen en voortgang zijn gedeeld: installeer het programma uit deze release en ga verder. De telefoon-apps blijven en komen met elke release.

**Waar is het programma gebleven toen ik het sloot?**
Met *X-knop van het venster: naast de klok doorlopen* blijft het idlen en zit het als klein pictogram in het meldingsgebied rechtsonder op de taakbalk (misschien achter het ^-pijltje). Klik erop voor het overzicht; via het menu open je het venster weer of kies je *Afsluiten*. Te wijzigen onder *Instellingen → Extra's*.

**Ik heb een fout / beveiligingsprobleem gevonden.**
Fouten: schrijf ons, zie [Hulp en contact](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/nl/SUPPORT.md). Beveiligingsproblemen: meld ze vertrouwelijk, zie het [beveiligingsbeleid](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/nl/SECURITY.md).

**Kan ik Claude, ChatGPT of een andere AI naar de stand vragen?**
Ja: *Instellingen → AI-assistenten (MCP)*, zie [AI-assistenten](nl-AI-Assistants).

**Welke talen spreekt het programma?**
Het Python-programma spreekt er 17: Engels, Duits, Frans, Spaans, Italiaans, Portugees (Brazilië), Nederlands, Pools, Russisch, Oekraïens, Turks, Japans, Chinees (vereenvoudigd en traditioneel), Koreaans, Arabisch en Hindi (1.4.0). Met *Instellingen → Taal: Auto / System* volgt het de weergavetaal van Windows en gebruikt het Engels als die taal ontbreekt. Een wijziging geldt na een herstart. **Bedenk je wanneer je wilt:** onder "Instellingen → Talen → Talen beheren" haal je met één klik meer talen op of verwijder je wat je niet nodig hebt, zonder nieuwe Setup en zonder beheerder. Een gekozen taal die ontbreekt, wordt vanzelf opgehaald; dat kun je uitzetten. (3.6.0) **35 talen in plaats van 17:** het programma spreekt nu ook Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. De apps voor Android en iPhone en de browserextensie ook, en elke taal heeft een eigen README. (3.6.3) **Erin leggen en het is er:** leg een taalbestand in `languages` of een lettertype in `fonts` en je kunt het na de volgende start kiezen. Verwijder het en het is weg. Verder hoeft er niets te veranderen. (3.6.5)

## Problemen

| Probleem | Oplossing |
|---|---|
| Twee live-activiteiten op de iPhone, waarvan één bevroren | Open de app één keer, dan verdwijnt de oude. (3.9.9) |
| Ontbrekende kaarten kopen: prijs onbekend | De pc leest nu stap voor stap de prijzen van alle passende sets, of de telefoon nu open is of niet. Hij vraagt langzaam genoeg voor Steam, dus een lange lijst duurt een paar uur. Na een herstart gaat hij verder waar hij was gebleven. (3.9.8) |
| Het venster kan niet worden verplaatst nadat een monitor is aangezet | Het komt na ongeveer drie seconden vanzelf terug. Zo niet: Esc, daarna Windows + pijl-links. (3.9.4) |
| Het venster bedekt het hele scherm | **Volledig scherm verlaten** – Terug naar het venster: deze knop, F11, Esc, dubbelklikken op de titelbalk of aan de titelbalk trekken. (3.7.7) |
| Test toont niets in Steam | Draait Steam en ben je ingelogd? Zelfde Windows-gebruiker? Kijk in het 📜 Logboek. |
| „Steam init failed” (code 3) | Steam draait niet, of deze game weigert (sommige games). Hij wordt overgeslagen. |
| „DLL-probleem” (code 2) | Steams `steamclient64.dll` niet gevonden → controleer de Steam-map in de instellingen, of zet `steam_library` op `game` en installeer een kleine Steam-game. |
| Maar ~600 games in plaats van alle | Update naar 0.5.4+ (Steams nieuwe appinfo-delen). Voeg een API-key toe voor volledige nauwkeurigheid. |
| Speeltijden te hoog weergegeven | Alleen weergave – opgelost in 0.7.9. Steams eigen getal klopt. |
| Free Packages: „rate limited” | Steams limiet (≈30 per 90 min). Het programma wacht vanzelf. |
| Free Packages: HTTP 403 | Pakket geblokkeerd voor je account/regio; wordt overgeslagen. Als *alles* mislukt: opnieuw inloggen. |
| Loginvenster sluit meteen | Edge/Chrome-update; opnieuw proberen of andere browser. |
| Venster bevriest bij *Naar updates zoeken* (Python, 1.2.5–1.4.3) | Opgelost in 1.4.4. Installeer 1.4.4 één keer met de Windows-Setup van de releasepagina (niet via het updatevenster). |
| Steam-profielcontrole begint steeds opnieuw bij mijn bibliotheek | Opgelost in 1.4.6: antwoorden blijven minstens 7 dagen vers. *Thema's & instellingen → Cache & Steam-catalogus* ③ toont beide etappes. |
| Te hoog aantal prestaties tijdens een run (Python, t/m 2.1.7) | Opgelost in 2.1.8. Alleen de weergave was fout, er is niets extra ontgrendeld. |
| Cache 'App-details' heeft maar een paar dozijn items | Normaal: hij vult zich alleen wanneer nodig bij het claimen van gratis pakketten, voor apps waarop de Steam-catalogus geen antwoord heeft. |
| Telefoon maakt geen verbinding | Zelfde wifi? Firewall toegestaan? Bediening aan? Juist adres (niet 127.0.0.1)? Onderweg: *Onderweg: via Cloudflare (zonder VPN)* / Tailscale. |
| Browser waarschuwt over certificaat | Normaal (zelfgemaakt certificaat). Eén keer doorgaan. |
| Defender / SmartScreen / virusscanner waarschuwt ("Trojan", "Wacatac") | Vals alarm: het programma is niet code-ondertekend en verpakt met PyInstaller. Download alleen van de officiële Releases-pagina en vergelijk de SHA-256 die daar staat. Daarna *Toestaan* in Windows-beveiliging en melden op [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „app is beschadigd” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logs

📜 Logboek → *Logbestand openen*. Zet het niveau op *Alles* (`debug_log_level: all`) om elke stap te zien. Geheimen worden automatisch verborgen, dus je kunt logfragmenten meesturen, zie [Hulp en contact](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/nl/SUPPORT.md).
