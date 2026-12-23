# Installatie

## 1. Het juiste bestand kiezen

Open [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) en download het bestand voor je systeem (`X.Y.Z` is de versie):

| Systeem | Bestand | Wat het is |
|---|---|---|
| Windows – beide programma's | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | één geanimeerde installer voor beide programma's en beide architecturen (x64/ARM64), vink aan wat je wilt |
| Linux – beide programma's | `…-Linux-Setup.run` | één Setup voor beide programma's: `sh <bestand>`, kies Python, Flutter of beide; toont nieuwe installatie of update; geanimeerd, kiest zelf x86_64 of ARM64 |
| macOS – beide programma's | `…-macOS-Setup.dmg` | beide apps in één schijfkopie: sleep de gewenste naar *Apps* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | installer / één bestand, zonder installatie |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | installer / één bestand, zonder installatie |
| Windows ARM64 (bijv. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | native ARM64-venster; het Steam-deel draait in de x64-emulatie van Windows |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | naar *Programma's* slepen / uitpakken en starten |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | pakket / archief met `install.sh` / één bestand |
| Linux arm64 | hetzelfde met `arm64` | |
| Android | `…-Android.apk` | telefoon-app, zie [Telefoonbediening](nl-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | installeren met Sideloadly |
| Broncode | `steam-idle-automation-….zip` | starten met `start.bat` / `./start.sh` |
| Steam Deck | `…-Steam-Deck.zip` | plugin voor Decky Loader, niet uitpakken, zie [Steam Deck](nl-Phone-Remote#steam-deck-435) |

**Setup of Portable?** Setup = geïnstalleerd zoals elk programma, met Startmenu-item en verwijderprogramma. Portable = één bestand dat je overal kunt neerzetten (ook op een USB-stick); verwijderen en het is weg.

## 2. Installeren

- **Windows-Setup:** dubbelklik, bevestig de Windows-vraag (UAC), klik *Volgende* tot *Voltooien*. Een nieuwere Setup werkt het programma later gewoon bij: hij slaat de licentie- en mappagina over en toont alleen *Bureaubladsnelkoppeling behouden* (aangevinkt als de snelkoppeling nu op het bureaublad staat – uitvinken verwijdert hem). Draait het programma, dan vraagt de Setup eerst en sluit het (netjes, na 6 seconden geforceerd).
- **Windows-Setup (geanimeerd):** `…-Windows-Setup.exe` toont per programma of het nieuw wordt geïnstalleerd of bijgewerkt, sluit eerst een draaiend programma en kopieert met een live bestandslijst. Kan de animatie niet starten (of met `/VERYSILENT`), dan draait de klassieke wizard. Alle andere bestanden uit de tabel – losse Setups, Portables, macOS, Linux – zitten in `…-All-Files.zip` op de releasepagina.
- **Overzichtelijkere releasepagina (3.9.4):** elk platform heeft één rij met een vak voor Setup en een voor Portable. Nieuw is één `…-Portable.zip` per platform met beide programma's. Bestanden voor Mac en iPhone volgen na de release.
- **Linux-Setup (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. Sinds 4.0.3 één bestand voor x86_64 en ARM64 met hetzelfde geanimeerde venster als onder Windows. Zonder bureaublad, of als het venster niet kan openen, vraagt een eenvoudig menu (`--classic` gebruikt dat altijd). Toont per programma nieuwe installatie of update, vraagt welk(e) je wilt (venster of tekstmenu), sluit eerst een draaiend programma en installeert in je thuismap (geen `sudo`). Zonder vragen: `--yes --all` (of `--python` / `--flutter`).
- **Windows-portable:** dubbelklik op de `.exe`. SmartScreen kan waarschuwen („onbekende uitgever”) – *Meer informatie → Toch uitvoeren*.
- **macOS:** open de `.dmg`, sleep de app naar *Programma's*. Eerste start: rechtsklik → **Open** (de app is niet door Apple ondertekend). Of in Terminal: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** uitpakken, dan `./install.sh` (geen `sudo` nodig).
- **Linux AppImage:** maak het uitvoerbaar met `chmod +x` (of *Eigenschappen → Uitvoeren toestaan*), dan dubbelklikken.

## 3. Wat je verder nodig hebt

- De **Steam-client**, gestart en ingelogd (voor speeltijd en prestaties).
- Optioneel: een **Steam Web API-key** voor exacte cloud-speeltijden – zie [Aan de slag](nl-Getting-Started).
- Het programma gebruikt **automatisch** Steams eigen `steamclient64.dll` (`steamclient.so` / `steamclient.dylib`) – er hoeft geen game geïnstalleerd te zijn. De `steam_api64.dll` van een game is alleen nog een debugoptie in de instellingen.

## Updates

Elk programma zoekt bij het starten naar een nieuwere release (uit te zetten: `check_updates`). Het toont eerst de gezamenlijke wijzigingen van beide programma's, daarna de eigen, en downloadt alleen zijn eigen bestanden.

**Sinds 3.6.8 – update in seconden, zonder installer:** een gevonden update wordt op de achtergrond gedownload (`…-Update.zip`, instelling `update_mode`). Daarna verschijnt **⟳ Update now**; één klik vervangt de programmabestanden en start de app in een paar seconden opnieuw. Lopende Speeltijd- en Prestatie-games blijven lopen en worden door de nieuwe versie overgenomen. Een portable kopie verhuist bij de eerste update naar een map `Steam Idle Automation (Python)` / `(Flutter)` ernaast.

**Sinds 3.9.3 – ook bij installatie voor alle gebruikers (Program Files):** Windows vraagt één keer of het programma wijzigingen mag aanbrengen; na *Ja* verloopt de update net zo, zonder Setup en met doorlopende spellen. Een kopie met de gegevens direct naast het programma en een kopie vanuit de broncode gebruiken nog steeds de Setup of de downloadpagina.

**4.2.0 – Automatische updates, zoals op je telefoon:** **Drie niveaus:** uit, alleen downloaden en melden (zoals voorheen) of vanzelf installeren. Draaiende games gaan door; het venster is een paar seconden weg en komt terug waar het was, of blijft verborgen als het dat was. **Een goed moment:** vanzelf installeren wacht tot je het programma een tijdje niet hebt gebruikt. Je kunt ook kiezen: niemand achter de pc, geen game bezig, alleen direct na het starten of meteen, en alleen op bepaalde uren. Eerst komt er een melding met *Later*, en een versie die niet lukte wordt nooit vanzelf opnieuw geprobeerd. **Wanneer en hoe vaak er wordt gezocht:** van elke minuut tot om de paar maanden, of op een vaste tijd en dag. Bij korte tussenpozen wordt alleen het nummer van de nieuwste versie gelezen, zodat de limiet van GitHub niet wordt bereikt. **Geen vraag van Windows meer:** is het programma voor alle gebruikers geïnstalleerd, dan kun je updates één keer toestaan in de instellingen. Een taak van de Windows Taakplanner doet dan maar één ding: de nieuwste voltooide versie van dit programma van GitHub downloaden, controleren en op zijn plek zetten. Je kunt de toestemming altijd intrekken, en het programma zelf draait nog steeds zonder beheerdersrechten. **Eén laatste klik:** voor de stap naar 4.2.0 ben jij nog nodig. Alle opties staan in `config.json` (`update_mode`, `update_check_*`, `update_install_when` en meer).

**4.2.3 – Automatische updates en Free Packages:** **Free Packages houdt updates niet meer tegen:** een draaiend Free Packages gold ook als bezig wanneer het alleen op het einde van de pauze van Steam wachtte, en dat duurt vaak uren. Een automatische update kwam daardoor nooit aan de beurt. Die wordt nu tijdens die pauze geïnstalleerd; worden er net pakketten opgehaald, dan wacht hij hoogstens tien minuten. **Het gaat verder waar het was:** na de update loopt Free Packages vanzelf door, met de rest van de pauze en het aantal al opgehaalde pakketten.

**4.2.4 – Free Packages na een update:** **Gaat ook zonder opgeslagen aanmelding verder:** stond het onthouden van de Steam-aanmelding uit, dan kon Free Packages na een update uitgeschakeld blijven, omdat twee delen van het programma de aanmelding op hetzelfde moment uit de minibrowser lazen en elkaar in de weg zaten. Nu wacht de een op de ander. **Een trage start kan geen kwaad:** de Flutter-app wacht tot de bibliotheek en de aanmelding er zijn in plaats van Free Packages stilletjes over te slaan.

**4.2.5 – Speeltijd wordt één keer geteld:** **Na een update:** spellen die tijdens een update doorlopen, tonen weer de juiste uren. Eerder kon de al gespeelde tijd dubbel tellen, zodat een spel 29,5 uur toonde terwijl het er pas 22 had. Spellen stopten altijd op het juiste moment; alleen de weergave klopte niet. In de Flutter-app gold dit alleen voor spellen die op 0 uur begonnen. **Na stoppen of pauzeren:** een sessie wordt niet meer opgeteld bij uren die Steam al heeft bijgewerkt. Eerder golden zulke spellen als klaar en werden ze bij de volgende start overgeslagen, tot het programma opnieuw werd gestart.

**4.2.6 – Eén plek voor alle mappen:** **Elke map op zijn eigen plek:** instellingen en voortgang, caches, winkelafbeeldingen, back-ups van savegames, screenshots en logbestanden staan in één overzicht. Elk kan een eigen plek hebben, of alles gaat in één map. *Standaard* haalt elk ervan op elk moment terug. **Kopiëren, vergelijken en pas dan wissen:** kies de nieuwe plekken en bevestig. Het programma kopieert elk bestand, vergelijkt de kopie met het origineel en wist het origineel pas daarna. Gaat er iets mis, dan blijft alles waar het was. Voor instellingen en caches start het programma één keer opnieuw; lopende games gaan door. **Klaar voor een nieuwe installatie:** staan er in de gekozen map al instellingen of caches van het programma, dan vraagt het of het die moet gebruiken of opzij moet leggen. Zo zijn caches op een andere schijf na een nieuwe installatie van Windows weer te gebruiken.

**4.1.6 – De Setup werkt bij terwijl games draaien:** **Games lopen door:** je kunt een nieuwe Windows- of Linux-Setup starten terwijl games draaien. Het programma geeft zijn games over en sluit alleen zijn venster, de Setup vervangt de bestanden, en het programma komt vanzelf terug in de nieuwe versie en neemt de games weer over. **Veilige terugweg:** antwoordt het programma niet of zijn er twee vensters open, dan vraagt de Setup het en sluit hij het programma eerst, zoals voorheen. Wordt de Setup geannuleerd of loopt hij vast, dan komt het programma toch terug. **Vanaf de volgende update:** het draaiende programma moet daarvoor 4.1.6 of nieuwer zijn. De stap naar 4.1.6 met de Setup sluit het nog één keer.

**4.1.4 – Updatevenster met het hele wijzigingslogboek:** Geen lege update meer: een nieuwe release staat 10 tot 30 minuten eerder op GitHub dan de Windows-bestanden. In die tijd kon het programma alleen de downloadpagina aanbieden. Nu neemt het de nieuwste voltooide versie, meldt dat er een nog nieuwere wordt gebouwd en kijkt vanzelf opnieuw. Groot venster met alle versies: eerst alle versies sinds die van jou, daaronder de oudere, met een zoekveld. Het opent ook zonder update (Instellingen, ‘Wijzigingen’). In jouw taal: de tekst komt uit de vertaalde logboeken op GitHub, in het Engels waar een vertaling ontbreekt. Hij blijft in de cachemap en is offline leesbaar.

**4.2.8 – Updates melden zich (push):** **Bericht krijgen in plaats van vragen:** nieuwe keuze onder *Instellingen → Updates → Tijdens het draaien*: “Zodra er een versie uitkomt (push)”. Het programma houdt een lijn open met de gratis dienst ntfy.sh en krijgt bericht zodra een versie klaar is. Kijken, downloaden en controleren gebeurt nog steeds bij GitHub, en één keer per dag kijkt het zelf, voor het geval een bericht verloren ging. Uit totdat je het kiest, want ntfy.sh ziet je IP-adres. **Elke 5 minuten betekent elke 5 minuten:** het vaste tijdstip met dag, uur en minuut is weg. Had je dat gekozen, dan geldt nu de tussentijd die ernaast staat. **Alleen wat telt:** het klassieke venster verbergt update-opties die bij jouw keuze niets doen.

**4.2.9 – Het venster komt terug zoals het was:** **Na een update terwijl het geminimaliseerd was:** was het venster geminimaliseerd toen een update werd geïnstalleerd, dan kwam het klein terug in plaats van gemaximaliseerd. Het programma onthoudt nu hoe het venster eruitzag voordat het werd geminimaliseerd. **Verplaatst of verborgen:** een gemaximaliseerd venster dat met Win + Shift + pijltoets naar een andere monitor is verplaatst, opent daar de volgende keer, en een venster dat naast de klok is verborgen houdt zijn laatste plek.

**4.3.1 – Pushberichten naar de telefoon:** **Komt ook aan als de telefoon-app dicht is:** een spel heeft zijn doel bereikt, alles is klaar, iets is gestopt, er zijn nieuwe gratis pakketten. Het bericht bereikt je nu ook onderweg, zonder dat de telefoon-app draait. **Zo werkt het:** Apple staat geen push toe voor apps die met Sideloadly zijn geïnstalleerd. Daarom ontvangt de gratis app *ntfy* (iPhone en Android) de berichten. Inschakelen, het privékanaal één keer in ntfy invoeren, een test sturen. **Alarm als de pc stilvalt:** loopt de pc vast of valt de stroom of het internet uit, dan gaat de telefoon na 30 minuten af (instelbaar). Het alarm ligt klaar op de server en de pc schuift het steeds vooruit zolang hij leeft. **Ook vanaf de telefoon:** de telefoon-apps hebben een nieuw onderdeel dat push inschakelt, het kanaal toont en kopieert en een test stuurt. **Jij beslist:** standaard uit, omdat de berichten via de ntfy-server lopen. Instelbaar zijn onder meer wat er gemeld wordt, stille uren, bundelen, belang, een daglimiet en een eigen server, ook in de servermodus zonder venster.

**4.3.5 – Idle-status op de Steam Deck:** **Direct in de Spelmodus:** een plugin voor Decky Loader toont in het snelmenu (knop …) wat je pc doet: speeltijd, prestaties, gratis pakketten, resterende tijd en de spellen die nu lopen. Hij kan ze starten en stoppen en meldt het als iets klaar is. **Versleuteld zoals de telefoon-app:** dezelfde controle van het certificaat van de pc en dezelfde eenmalige codes. Je vergelijkt één keer de vingerafdruk en typt de code van 8 tekens. **Zoals jij wilt:** wat er te zien is, welke meldingen komen, hoe vaak er gekeken wordt en de taal zijn instelbaar, met aanbevolen waarden. **Nog niet op een echte Steam Deck geprobeerd:** getest met het echte deel van het pc-programma en een nagebootst Steam-scherm. Meld wat er op jouw Deck niet klopt.

## Verwijderen

Windows: *Instellingen → Apps → Steam Idle Automation (…) → Verwijderen*. Instellingen en voortgang in `Documenten/Steam Idle Automation` blijven; verwijder die map handmatig als je alles weg wilt.
