# Telefoonbediening 📱

Bedien het pc-programma vanaf je telefoon – geen cloud, geen account. De telefoon praat rechtstreeks met je pc.

## Twee manieren

| | Browserpagina | Telefoon-app |
|---|---|---|
| Installatie | niets – pagina openen, *Zet op beginscherm* | Android-`.apk` / iPhone-`.ipa` uit de release |
| Meerdere pc's | nee | ja |
| Meldingen op de achtergrond | beperkt | ja |

## Aanzetten (pc)

*Instellingen → Telefoonbediening* (2.8.9)

**1. Aanzetten**

Bekijk en bedien dit programma vanaf je telefoon. Drie stappen en je bent klaar.

**2. Waar wil je je telefoon gebruiken?**

- **Alleen thuis:** Telefoon en pc zitten op dezelfde wifi. Meer hoef je niet in te stellen.
- **Thuis en onderweg:** Thuis blijft alles via je wifi lopen. Onderweg komt je eigen gratis Cloudflare-postbus erbij. Je koppelt de telefoon maar één keer, daarna wisselt hij vanzelf.

## Koppelen (telefoon)

### Alleen thuis

1. De telefoon moet op dezelfde wifi zitten als deze pc.  
2. Open de app, tik op ‘Pc toevoegen’ en scan deze QR-code. Zonder app: scan hem met de camera en open de link in de browser.  
3. Vraagt Windows naar de firewall, klik dan op ‘Toegang toestaan’.  
Dit doe je maar één keer per telefoon.  

### Thuis en onderweg

1. Open de telefoon-app. Waar je bent maakt niet uit, mobiele data en een VPN zijn geen probleem.  
2. Tik op “Pc toevoegen” en scan deze QR-code.  
Eén keer per telefoon is genoeg. Daarna wisselt hij vanzelf: thuis je wifi, onderweg je postbus.  
Laat de code aan niemand anders zien, want hij laat een telefoon binnen.  

## De app installeren

- **Android:** download `SteamIdleAutomation-vX.Y.Z-Android.apk`, open het, sta één keer *Onbekende apps installeren* toe. Updates installeren over de oude versie heen.
- **iPhone:** download `…-iOS-unsigned.ipa` en installeer het met [Sideloadly](https://sideloadly.io/) en je gratis Apple ID. Apple laat zulke apps 7 dagen draaien; Sideloadly vernieuwt ze zolang het op de pc draait.

## Wat je kunt doen

Overzicht met voortgang en resterende tijd; Speeltijd, Prestaties en Free Packages starten/stoppen; lijsten met zoeken; losse games starten; aantal tegelijk wijzigen; het logboek lezen; meldingen (doel bereikt, pakketten toegevoegd, run klaar). Prestaties starten pas na bevestiging op de telefoon.

**Offline-alarm:** is een pc 30 minuten onbereikbaar (15–240, per pc instelbaar), dan meldt de telefoon dat één keer, en nog eens als hij terug is.

## Beveiliging

- **Standaard uit.**
- Elk verzoek heeft de koppelcode nodig; 10 foute codes blokkeren dat adres een minuut. *Nieuwe code* koppelt alle telefoons los.
- **Versleuteld (0.7.7):** HTTPS met een certificaat dat de pc zelf maakt. De QR-code bevat de vingerafdruk, dus de app accepteert alleen *jouw* pc (pinning) – niemand op dezelfde wifi kan meeluisteren. Sinds 0.8.2 wordt het certificaat gemaakt met de beproefde bibliotheek `cryptography`/OpenSSL.
- **Nieuw certificaat:** nooit / bij elke start (standaard) / elke X dagen of weken. Gekoppelde telefoons nemen het vanzelf over.
- Een browser waarschuwt één keer per certificaat (zelfgemaakt) – dat is normaal.

## Blijft gekoppeld (1.2.2)

- Koppelcode, koppelwachtwoord, Steam-API-sleutel, IsThereAnyDeal-sleutel en AI-sleutel staan **versleuteld** in `config.json` (Windows-DPAPI – alleen jouw Windows-account op deze pc kan ze openen). Platte tekst van oudere versies wordt bij de eerste start versleuteld. Na een herstart van de app of de pc maakt de telefoon gewoon weer verbinding.
- De telefoonapp bewaart de koppelingen in de beveiligde opslag van de telefoon (Keystore / Keychain).
- **Nieuw IP-adres?** De app vraagt in het thuisnetwerk naar zijn pc (met een ID uit het koppelwachtwoord) en neemt het nieuwe adres zelf over. iPhone: via sideloading geïnstalleerde apps mogen deze zoekopdracht mogelijk niet versturen – typ het nieuwe adres dan één keer in.

## Eenmalige codes (1.2.2)

- De app stuurt niet meer de vaste code, maar een **eenmalige code van 8 cijfers** (TOTP, RFC 6238, HMAC-SHA256) die elke 30 seconden wisselt en uit het koppelwachtwoord ontstaat. Een onderschepte code is een halve minuut later waardeloos.
- Een nieuwe koppeling krijgt een willekeurig **wachtwoord van 128 tekens**. *🔑 Wachtwoord voor eenmalige codes …* maakt een nieuw of neemt je eigen (16–128 zichtbare tekens). Wijzigen verbreekt alle telefoons – scan de QR-code opnieuw.
- De klokken van telefoon en pc mogen iets verschillen; de app corrigeert dat zelf. De browserpagina blijft de koppelcode gebruiken.

## App-instellingen (1.2.2)

Tandwiel in de app: **Startscherm** – automatisch (direct naar de pc als er maar één wordt getoond), altijd het overzicht, de laatst geopende pc of een vaste pc. **Getoonde pc's** – verberg pc's die je niet gebruikt; ze blijven gekoppeld.

## Telefoon-app: meteen naar de hoofd-pc (2.2.4)

- **Het overzicht kan uit:** Uitgeschakeld opent de app altijd met je hoofd-pc en verdwijnt de pijl linksboven. Je andere pc's en het toevoegen van een pc staan dan op het tabblad met instellingen. De schakelaar staat bovenaan in de app-instellingen bij het startscherm; daar kies je ook de hoofd-pc.
- **De weg is zichtbaar:** Onder de naam van de pc zie je nu hoe de telefoon verbonden is: thuisnetwerk, Tailscale of Cloudflare.

## Telefoon-app: ping en wijzigingen (2.2.6)

- **Pingknop:** In het overzicht, onder de kaarten. Druk, wacht, en de milliseconden voor de hele reis van de telefoon naar de pc en terug verschijnen, samen met de gebruikte weg. Een tik op de kaart toont de laatste metingen, wat er gemeten wordt en de opties.
- **Wijzigingen in de app:** Tik in de instellingen op de app-versie: alle versies, de nieuwste eerst, in jouw taal, met zoeken en markeringen voor de versie op de telefoon en op de pc. Een kopie blijft op de telefoon, dus ook zonder internet te lezen.

## Telefoon-app: pinggeschiedenis (2.3.3)

- **Elke ping wordt bewaard:** De pc schrijft elke meting in zijn cachedatabase en de telefoon laadt de geschiedenis daarvandaan, voor een dag, een week of alles. Een nieuwe telefoon of een opnieuw geïnstalleerde app toont de oude metingen meteen. Op de pc kun je dit uitzetten of instellen hoelang pings blijven.
- **Twee richtingen:** Van telefoon naar pc klokt de telefoon, van pc naar telefoon de pc. Beide zijn heen- en terugreizen, want voor alleen de heenweg moeten twee klokken op de milliseconde gelijklopen.

## Telefoonapp: het log als mini-terminal (2.4.8)

- **Laden als in een hackerfilm:** Open *Log* en het echte log van de pc raast regel voor regel voorbij. Elke statusregel is gemeten: de weg naar de pc, de versleuteling, hoe snel de pc antwoordde en hoeveel regels er al zijn, als getal en in procenten.
- **Blijft live:** Nieuwe regels verschijnen vanzelf onderaan. Scrol omhoog om rustig te lezen, en één tik brengt je terug naar de nieuwste regel. Het hele log is te kopiëren. Na een herstart van het programma toont de pc ook de laatste regels van daarvoor.
- **Niet meer ten onrechte “leeg”:** De pagina zei “Het log is leeg”, ook terwijl ze nog laadde of de pc niet antwoordde. Nu staat er wat er gebeurt en waarom. Op de iPhone vult de achtergrond bovendien weer de hele breedte.
- **Alles instelbaar:** Snelheid (of helemaal geen show), één keer per bezoek of elke keer, groen, amber, wit of de kleur van de app, aantal regels, lettergrootte en regelafbreking.

### Het logboek op de telefoon is live en zo lang als je wilt (2.7.4)

- **In realtime:** een nieuwe regel staat op je telefoon op het moment dat de pc hem schrijft, ook onderweg via je Cloudflare-postbus. Tot nu toe kwamen er om de paar seconden hele pakketten regels.
- **Zoveel regels als je wilt:** kies 100, 200, 500, 1000, 2000, 5000 of alles uit het logbestand, bovenaan de logpagina. Alles raast voorbij, en zelfs een enorm bestand staat snel op het scherm.
- **Het hele logbestand:** de telefoon toont nu wat de pc in zijn logbestand schrijft, niet alleen de regels in het programmavenster. Je kunt terugschakelen en kiezen tussen live, elke 3, 5 of 15 seconden, of alleen met de hand.
- **Wat je nodig hebt:** pc en telefoon-app vanaf deze versie. Bij een oudere pc zoekt de pagina elke 3 seconden naar nieuwe regels.

### Het logboek breekt niet meer af tijdens het laden (2.8.3)

- **Alles komt echt aan:** bij “Alles” kon het logboek na een paar duizend regels stoppen, omdat één enkel verloren antwoord het hele laden beëindigde. Via mobiele data, een VPN of je Cloudflare-postbus gebeurt dat snel. Nu vraagt de app vanzelf opnieuw en gaat ze op precies dezelfde regel verder, zonder gaten en zonder dubbele regels.
- **Het past zich aan de verbinding aan:** de stukken groeien bij een snelle verbinding en krimpen bij een slechte. Blijft de verbinding langer weg, dan blijft alles wat al geladen is staan, en gaat het vanzelf verder zodra ze terug is, of met “Verder laden”. Alleen de telefoon-app moet hiervoor nieuw zijn.

## Zeg je pc wat hij moet doen: spraakopdrachten in de telefoon-app (3.1.1)

- **Zeggen of typen:** een microfoonknop in het overzicht opent de pagina. “Start Portal 2”, “Stop alles” en “12 spellen tegelijk” werken, en de pc vindt het spel ook als de naam maar half is verstaan.
- **Eerst tonen, dan uitvoeren:** je ziet wat er is gehoord en wat de pc zou doen, en pas jouw tik voert het uit. Als je wilt gebeurt het na 3 seconden of wordt alleen bij twijfel gevraagd. Prestaties ontgrendelen vraagt altijd een eigen tik.
- **Geen nieuwe dienst, geen kosten:** de spraakherkenning van de telefoon luistert, je pc begrijpt de zin, in 35 talen. De Android-app krijgt geen toegang tot de microfoon; de iPhone vraagt het één keer.
- **iPhone: ook met Siri en Opdrachten:** “Opdracht voor GAMING-PC” vraagt om de zin, herhaalt wat is begrepen en voert het dan uit.

## Android-app: van de grond af opnieuw gebouwd in Pixel-stijl (2.5.0)

- **Googles eigen bouwstenen:** De Android-app gebruikt nu Googles nieuwste ontwerp, Material 3 Expressive: de kleuren van je achtergrond, grote getallen, bewegende voortgangsgolven en echte spelafbeeldingen. Hij ziet eruit en beweegt als de apps op een Pixel.
- **Alles is er weer:** Elke pagina, melding en instelling is meegekomen, plus de totale uren live met twee decimalen en een tegel voor de snelle instellingen. De download krimpt van 58 MB naar minder dan 4 MB.
- **Nog één keer koppelen:** Installeer hem over de oude app heen en scan de QR-code van je pc opnieuw. De app herinnert je eraan. Op de pc verandert niets. Android 17 vraagt ook of de app met apparaten in je thuisnetwerk mag praten.
- **Twee echte apps:** Beide telefoon-apps zijn nu geschreven in de taal van hun telefoon, de gedeelde Flutter-code is weg. Het extra iPhone-bestand voor iOS ouder dan 17 stopt daarom met v2.4.9.

## Het jaaroverzicht staat nu ook op je telefoon (2.7.7)

- **Het personeelsdossier van je pc om doorheen te vegen:** omslag, prikkaart, diensten, taken, eervolle vermeldingen en getuigschrift, met dezelfde cijfers als in de desktop-app. Ook hier komt de stempel neer, en je voelt hem.
- **Met Steam Replay:** de cijfers van Steam staan naast die van je pc. De pc vraagt ze aan Steam, dus je aanmelding blijft op de pc.
- **Waar je het vindt:** het hele jaar op de pagina ‘Bibliotheek’ en rond Nieuwjaar meteen op de eerste pagina van de telefoon-app. Ook eerdere jaren kun je bekijken.
- **Wat je op de pc hebt gekozen, geldt ook hier:** verborgen namen, het nuchtere getuigschrift en de pagina met Steam Replay worden overgenomen. Pc en telefoon-app hebben deze of een nieuwere versie nodig.

## Infobord na een internetstoring (2.5.1)

- **Infobord op de telefoon:** De volgende keer dat je de telefoon-app opent, ligt er één keer een bord overheen: hoe lang de pc weg was, wat doorliep en wat is aangekomen. Een melding vertelt wanneer de pc terug is en hoe de vergelijking afliep.

### Internetstoringen afvinken, later terugkijken en alle IP-adressen zien (2.8.5)

- **Afgevinkt is weg:** de melding over een storing heeft een knop “Markeren als gelezen”. Daarna verdwijnt ze uit het overzicht, op de pc en op elke telefoon. Eerst bleef ze een hele dag staan.
- **Geschiedenis van de storingen:** de pc schrijft op wanneer het internet weg was, hoelang, en of daarna alles bij Steam aankwam. Pc en telefoon tonen het onder “Internet en IP-adressen”, met het aantal, de totale duur en de langste. Hoelang het bewaard blijft, of korte storingen meetellen en of er iets wordt opgeslagen, bepaal jij (*Instellingen → Cache*).
- **Welk apparaat heeft welk IP:** dezelfde pagina noemt de adressen van de pc en van je telefoons: thuisnetwerk, mobiel netwerk, VPN en het adres dat het internet ziet, met het land. Tikken kopieert. Het adres op het internet komt van Cloudflare; dat kan uit.
- **Cloudflare blijft Cloudflare:** de telefoon-app zei soms “thuisnetwerk” terwijl ze via Cloudflare verbonden was. Ze hield “nog niet bekend” voor “thuis”. Nu toont ze de weg die het laatste antwoord echt nam, en niets zolang er geen was.

### Struikeldraad: hoeveel er ontbreekt, waarom, en wat helpt (2.8.6)

- **Geen “er klopt iets niet” meer:** de struikeldraad noemt elk getroffen spel, met de uren in de app, de uren bij Steam, het verschil ertussen en het moment sinds wanneer Steam niet meer telt. Daaronder staat de waarschijnlijke oorzaak, bijvoorbeeld een internetstoring met tijden, op de pc en op de telefoon.
- **Repareren met één tik:** “Spel herstarten” sluit het spel af, start het opnieuw en haalt de ontbrekende tijd in. Met “Vanzelf repareren” doet de app dat alleen, hooguit twee keer per spel; daarna zegt ze wat er nog meer helpt. Beide kun je uitzetten, en de pagina toont wat er gerepareerd is en of Steam weer telt.
- **Eerder alarm:** een update van de app laat het wachten niet meer opnieuw beginnen. Bij een al beëindigd spel zijn 30 ontbrekende minuten genoeg voor een melding in plaats van drie uur. Beide grenzen staan in de instellingen.

## De Android-app werkt zichzelf bij (2.5.2)

- **Updates vanzelf (Android):** De app zoekt op GitHub naar een nieuwe versie, downloadt en installeert die. Sta hem één keer toe om apps te installeren; vanaf Android 12 vraagt hij daarna niets meer. Op oudere telefoons vraagt Android het elke keer. De knop om het meteen te doen staat bovenaan bij het nieuws.
- **Zoals jij wilt:** Vanzelf installeren, downloaden en vragen, alleen melden of uit. Onder "Geavanceerd": hoe vaak hij kijkt, alleen via wifi, wanneer hij mag installeren, alleen tijdens het opladen.
- **Gecontroleerd vóór de installatie:** De app vergelijkt de controlesom van het bestand met die van GitHub en de handtekening met zijn eigen. Een bestand dat niet klopt wordt verwijderd.
- **iPhone:** Apple staat niet toe dat een app die vanaf een computer is geïnstalleerd zichzelf vervangt. De app meldt een nieuwe versie en leidt naar het bestand.

## Android-app: terug naar een oudere versie, en een nieuwe naam (2.7.5)

- **Terug naar een oudere versie:** open een oudere versie in de wijzigingenlijst van de Android-app en tik op de knop om terug te gaan. Een waarschuwing zegt wat er mis kan gaan en wat je kwijtraakt. ‘Doorgaan’ blijft 10 seconden vergrendeld. De app controleert het bestand van GitHub voordat ze het gebruikt.
- **Vanaf v2.7.5 blijft alles:** deze versies vervangen elkaar in beide richtingen, met gekoppelde pc's, instellingen en berichten. De app noteert eerst je instellingen en vult bij terugkeer aan wat de oude versie kwijtraakte.
- **Ouder dan v2.7.5:** Android staat dit alleen toe na verwijderen, en dat wist de gekoppelde pc's, instellingen en berichten op de telefoon. De app zet het gecontroleerde bestand in ‘Downloads’ en toont de drie stappen die nog nodig zijn. Op de pc verandert niets.
- **Automatische updates daarna:** standaard meldt de app nieuwe versies alleen en klimt ze niet vanzelf weer omhoog. Je kiest dit bij de geavanceerde update-instellingen van de app.
- **Nieuwe naam:** de telefoon-app heet nu *SIA: Remote Control* op Android en iPhone, kort *SIA Remote* onder het pictogram. SIA staat voor Steam Idle Automation. Je gekoppelde pc's blijven. Op de iPhone bestaat de weg terug niet, omdat Apple dat niet toestaat.

## Android: een widget voor het startscherm (3.1.0)

- **Je pc op het startscherm:** de widget toont voortgang, resterende tijd en de lopende spellen met hun cover, die zich met kleur vult naarmate het doel dichterbij komt. Hij past zich aan zijn grootte aan, van een smalle strook tot een hele lijst. Een tik opent de juiste pagina of het spel, één knop vraagt opnieuw, een andere start of stopt. Prestaties kan de widget alleen stoppen, omdat de app vóór het ontgrendelen om bevestiging vraagt.
- **Elke widget met eigen instellingen:** welke pc, speeltijd, prestaties, gratis pakketten of alles in één oogopslag, licht of donker, doorzichtigheid, tekstgrootte, aantal en volgorde van de spellen en nog veel meer. Voeg hem toe in de app-instellingen of door een vrije plek op het startscherm ingedrukt te houden; vanaf Android 12 houd je de widget ingedrukt om hem te wijzigen.
- **Spaart de batterij, ook onderweg:** hij vraagt elke 30 minuten (instelbaar, of alleen bij aantikken), pauzeert bij een bijna lege batterij en werkt ook via je Cloudflare-postvak. Zolang de app of ‘Meteen melden’ aan staat, luistert hij gewoon mee. Is de pc niet bereikbaar, dan blijven de laatste getallen met hun tijd staan. In de demo toont hij alleen de verzonnen pc.
- **Android: ‘Spelafbeeldingen tonen’ kan uit:** dan laden app noch widget afbeeldingen van Steam. Het privacybeleid beloofde deze schakelaar al, maar tot nu toe had alleen de iPhone-app hem.

## iPhone: de widget haalt Android in (3.1.3)

- **Grote versie, resterende tijd en knoppen:** de widget is er nu ook in groot, en op de iPad extra groot, met een lijst van de lopende spellen waarvan de cover zich met kleur vult. Hij toont de resterende tijd. Eén knop vraagt opnieuw, een andere start of stopt, zonder de app te openen. Prestaties kun je daar alleen stoppen, omdat de app het vraagt voordat ze worden vrijgespeeld.
- **Elke widget met eigen instellingen:** houd hem ingedrukt en kies ‘Wijzig widget’. Welke pc, welk onderdeel of alles in één oogopslag, licht of donker, kleur, tekstgrootte, aantal en volgorde van de spellen, hoe vaak hij vraagt en nog veel meer.
- **Hij vraagt de pc zelf:** elke 30 minuten of zoals je kiest, ook via je Cloudflare-postvak. In de energiebesparingsmodus pauzeert hij. Is de pc niet bereikbaar, dan blijven de laatste getallen met hun tijd staan.
- **Een lege widget zegt waarom:** een tik leidt naar een nieuwe pagina in de app met de reden, uitleg en een voorbeeld. Het iPhone-bestand noemt nu het gedeelde vak van app en widgets, zodat AltStore en SideStore het kunnen aanmaken. Met Sideloadly en een gratis Apple ID blijft de widget waarschijnlijk leeg.

## Telefooninstellingen opnieuw geordend, vanaf het begin overal gelijk (3.1.5)

- **Alle pc-instellingen op één plek:** helemaal onderaan de pagina van de pc in de app staat nu “Alle pc-instellingen”. Daar zit ook de ontwerppagina van de pc, en veel knoppen werken daar ook, bijvoorbeeld een nieuwe controle of een testbericht. Wat alleen op de pc kan, zoals sleutels invoeren, aanmelden en verwijderen, staat daar met naam in plaats van gewoon te ontbreken.
- **Overal dezelfde instellingen, vanaf het begin aan:** direct erboven kies je of en wat er wordt gedeeld. Je pc en zijn telefoons zijn het nu vanzelf eens. De telefoon meldt het één keer, en één tik draait het terug en haalt zijn eigen instellingen terug. Wie eerder nee zei, blijft met rust.
- **Nieuwe schakelaar op de pc:** “Telefoons mee synchroniseren” in de instellingen van de afstandsbediening, vanaf het begin aan. Telefoons die geen instellingen mogen wijzigen, blijven erbuiten.
- **Nog steeds nooit gedeeld:** ontwerp, kleuren en alles wat geheim is. Waarmee een telefoon zichzelf kan buitensluiten, wijzig je nog steeds alleen op de pc.

## Android- en iPhone-app op gelijke hoogte (3.1.4)

- **Android, zonder de app te openen:** de live voortgang is te beperken tot speeltijd, prestaties of gratis pakketten, stopt alles met één knop en toont een aftelling tot het volgende spel dat klaar is. Houd het app-pictogram ingedrukt voor status, speeltijd, gratis pakketten en stoppen.
- **Android, in de app:** start en stop een spel direct vanuit de lijst, deel de winkelpagina, filter de prestaties en zie wanneer je ze hebt ontgrendeld. Nieuwe instellingen: hoe vaak de cijfers verversen, een vraag voor het stoppen, trillen en een verborgen voorbeeld in het app-overzicht (vanaf Android 13).
- **iPhone:** lijsten laden vanzelf verder als je het einde bereikt. Blokkeert iOS de camera of de meldingen, dan zegt de app dat nu en brengt je naar de juiste instelling in plaats van een zwart beeld of niets te tonen.
- **In de pas:** deze instellingen reizen nu tussen Android en iPhone, ook welke uren voor de ranglijst tellen. Kleuren en vormgeving blijven op elk apparaat eigen. Wat maar één systeem toestaat, blijft daar, zoals zichzelf bijwerken op Android.

## Een knop Opslaan in plaats van alles meteen te wijzigen (3.1.6)

- **Knop Opslaan:** instellingen die de lopende lijst opnieuw opbouwen (minuten per game, doel, volgorde, uitsluitingen en meer) wachten nu tot je op ‘Opslaan’ drukt. Opslaan stopt alle draaiende games en begint opnieuw met de nieuwe instellingen. De gedraaide tijd telt mee.
- **Android en iPhone:** dezelfde instellingen hebben daar dezelfde knop. Meerdere wijzigingen gaan samen naar de pc.

## Achievements vergelijken (3.2.6)

- **Ook op Android en iPhone:** ‘Achievements vergelijken’ op de statistiekpagina van de app en op de pagina van elk spel: de ranglijst, één vriend en elke prestatie van een spel met datum. Op de pc bepaal je welke telefoons het mogen zien (`remote_friend_achievements`): zoals bij de uren, alle, die met ‘Bedienen’, alleen beheerderstelefoons of geen. Onderweg is het versleuteld en de telefoon bewaart er niets van.

## De hele telefoonapp in realtime (3.7.1)

- **Wat er op de pc gebeurt, staat meteen op je telefoon:** elke pagina die iets van je pc toont, loopt vanzelf mee, tot één keer per seconde. Dat geldt voor het overzicht, de lijsten, de statistieken, de downloads en alle andere. Tot nu toe vroeg elke pagina om de paar seconden opnieuw.
- **Alleen wijzigingen gaan op reis:** de pc wacht tot er iets anders is en stuurt dan alleen dat deel. Zolang er niets gebeurt, wordt er bijna niets verstuurd.
- **Ook onderweg gratis:** via je Cloudflare-postbus houdt de app nu een lijn open zolang je kijkt. Cloudflare telt twintig berichten daarop als één verzoek. De pc telt zelf ook mee: na vele uren op één dag stuurt hij minder vaak, om de 5 en later om de 30 seconden, zodat de gratis limiet genoeg is.
- **Stel je postbus nog één keer in:** de open lijn heeft de nieuwe versie ervan nodig. De pc meldt het, het zijn een paar klikken, en geen telefoon hoeft opnieuw gekoppeld te worden. Tot die tijd vraagt de app onderweg om de paar seconden, net als voorheen.
- **Android en iPhone:** beide apps kunnen het. In de instellingen van de app biedt ‘Realtime bijwerken’ de keuze uit ‘Altijd’, ‘Alleen via de directe weg’ en ‘Uit’. Op een echte iPhone is het nog niet geprobeerd.

## Een spelavond met je Steam-vrienden (3.6.7)

- **Op Android en iPhone:** dezelfde groepen, filters en loting, ook in de demo. Op de pc bepaal je welke telefoons het mogen zien (`remote_night`): zoals bij de uren, alle, die met ‘Bedienen’, alleen beheerderstelefoons of geen. De namen reizen versleuteld en de telefoon bewaart er niets van.
- Namen van je vrienden en welke spellen ze hebben gaan dan van deze pc naar de telefoon, altijd over de versleutelde lijn. Steam toont beide toch al aan iedereen, en de telefoon slaat er niets van op.

## Speeltijd ook op de telefoon met vrienden vergelijken (3.2.1)

- **Android en iPhone:** de vergelijking met je Steam-vrienden open je nu vanaf de statistiekenpagina van de app: jouw plaats, wie er net boven en onder je staat, iedereen op volgorde en elk spel naast de vriend die het het meest speelde. Alle uren of de laatste twee weken, met een zoekveld.
- **Eén vriend:** tik op een naam om elk spel dat jullie allebei hebben naast elkaar te zien, alles of alleen waar een van jullie voorligt. ‘Opnieuw lezen’ vraagt het via de pc opnieuw aan Steam.
- **De namen blijven in jouw handen:** ze gaan alleen naar gekoppelde telefoons en alleen over de versleutelde lijn, en de telefoon bewaart er niets van. Op de pc kies je welke telefoons ze mogen zien: allemaal, die met bediening, alleen beheerderstelefoons of geen enkele (`remote_friends`).

## Beide tijden op de telefoon: voor de huidige games en met alle gratis pakketten (3.7.2)

- **Halverwege, maar dan eerlijk:** zolang Free Packages draait, toont de pagina Speeltijd op de telefoon twee tijden, elk met een eigen percentage, op Android en iPhone gelijk: tot de huidige games klaar zijn, en tot ook alles klaar is wat Free Packages nog binnenhaalt. Daaronder staat hoeveel pakketten er nog komen en wanneer alles klaar zou moeten zijn. De browserpagina toont het ook.
- **Eén schatting voor alles:** de desktop-app, de telefoons en de browserpagina rekenen nu met dezelfde cijfers. Tot nu toe wisten de telefoons niet dat Free Packages steeds games toevoegt of dat achievements plaatsen afsnoepen van de speeltijd.

## Aanmelden bij Steam met de telefoon werkt weer, met een waarschuwing vooraf (3.7.3)

- **Steam wil het met eigen ogen zien:** de Steam-app accepteert geen aanmeldlink meer die een andere app opent, hij staat op scannen. Daarom toont de pc de QR-code nu groot op de voorgrond en brengt de telefoonapp je naar de scanner van Steam, op Android en iPhone gelijk. Staat de Steam-app op een tweede apparaat, dan kan de telefoon de code zelf tonen.
- **Gewaarschuwd voordat het licht uitgaat:** kan de aanmelding zichzelf niet meer vernieuwen, bijvoorbeeld na een nieuwe Windows, dan melden pc en telefoon dat zolang ze nog geldt, met het aantal resterende uren. Tot nu toe stopte ze gewoon een dag later. Beide zijn uit te schakelen.

## Speeltijd bestaat uit blokken, op een eigen pagina (3.1.7)

- **Blokken in plaats van een lange lijst instellingen:** wat er draait, hoe lang en in welke volgorde stel je nu in op de speeltijdpagina zelf. Een plan bestaat uit blokken die na elkaar draaien, bijvoorbeeld: eerst betaalde games tot 36 à 384 uur, daarna alle gratis games tot 10 uur. Je kunt meerdere plannen bewaren en ertussen wisselen.
- **Android en iPhone:** dezelfde blokken open je daar op de speeltijdpagina van de app.

## Kaartenwacht (3.3.1)

- **Ook op Android en iPhone:** de pagina met ruilkaarten toont wanneer de pc voor het laatst keek, wanneer hij weer kijkt en waarop hij wacht. Alle instellingen staan daar ook.

## Je Workshop-mods in de gaten houden en bewaren (3.5.9)

- **Op Android en iPhone:** dezelfde lijst met zoeken en filters, ook in de demo. Je kunt daar opnieuw laten kijken of kopiëren; de bestanden blijven altijd op de pc en mappen worden nooit verstuurd.
- Telefoons zien de mods met hun stand en grootte, nooit een map van deze pc. Kopieën komen altijd op de pc terecht. Verborgen games blijven verborgen.

## Programma's die met je games starten en stoppen (3.5.8)

- **Op Android en iPhone:** je ziet welke programma's open zijn en wat er het laatst gebeurde, ook in de demo, en je kunt elk programma aan- of uitzetten. Een telefoon kan geen programma toevoegen of starten en ziet nooit een bestand of map.
- De telefoon ziet de namen van de programma's, of ze open zijn en wat er laatst gebeurde, nooit een bestand of map. Telefoons die mogen bedienen kunnen een programma aan- of uitzetten, maar niets toevoegen of starten.

## Je games uit andere winkels, vergeleken met Steam (3.5.6)

- **Op Android en iPhone:** dezelfde lijst met zoeken en filters, ook in de demo. Mappen worden nooit verstuurd, verborgen games blijven eruit en jij bepaalt welke telefoons hem zien.
- De telefoon krijgt de namen, de winkels, of een game geïnstalleerd is, je uren en de overeenkomst met Steam. Nooit een map. Verborgen games blijven erbuiten.

## Je eigen notities, cijfers en status voor elke game (3.5.5)

- **Op Android en iPhone:** lezen, schrijven, beoordelen en vastzetten vanaf de bank, ook in de demo. Is de notitie intussen op de pc gewijzigd, dan wordt niets overschreven en hoor je het. De telefoon bewaart geen kopie, en jij bepaalt welke telefoons de notities zien.
- De telefoon krijgt alles wat je geschreven hebt, je cijfers, de standen en je uren, altijd versleuteld. Hij bewaart er niets van. Telefoons die mogen bedienen, kunnen ook schrijven. Verborgen games blijven erbuiten.

## De savegames in je Steam Cloud bekijken en naar je pc kopiëren (3.5.3)

- **Op Android en iPhone:** dezelfde lijst met zoeken en filter, ook in de demo, en een knop waarmee de pc één game of alle games kopieert. De kopieën komen altijd op de pc, en de telefoon ziet geen bestandsnamen.
- Telefoons zien de games met aantal en grootte van de bestanden, nooit bestandsnamen of inhoud. De kopieën komen altijd op de pc. Verborgen games blijven buiten beeld.

## Hoeveel mensen jouw games nu spelen (3.5.2)

- **Op Android en iPhone:** dezelfde lijst met zoeken en filter, ook in de demo. Verborgen games blijven erbuiten.
- De telefoon krijgt de namen van je games, hoeveel mensen ze spelen en je eigen uren. Verborgen games blijven erbuiten.

## De opstartopties van al je games zien, wijzigen en terughalen (3.5.0)

- **Op Android en iPhone alleen om te lezen:** een opstartoptie kan elk programma starten, dus geen telefoon kan er een wijzigen. De pc maakt wachtwoorden en sleutels zwart voordat hij ze verstuurt.
- Alleen lezen: een opstartoptie kan elk programma starten, dus wijzigen kan alleen op de pc. Wachtwoorden en sleutels zijn zwartgemaakt, verborgen games blijven buiten beeld.

## Zien welke DLC's je games missen en wat ze kosten (3.4.9)

- **Ook op Android en iPhone:** de pagina ‘DLC's van je games’ in de bibliotheek toont dezelfde lijsten. De telefoon slaat er niets van op.
- De telefoon krijgt de namen en prijzen van de ontbrekende DLC's en hoeveel DLC's je per game hebt. Verborgen games blijven buiten beeld.

## Zien welke van je games niet meer te koop zijn (3.4.7)

- **Ook op Android en iPhone:** de pagina ‘Niet meer te koop’ in de bibliotheek toont dezelfde lijst. De telefoon bewaart er niets van.
- De telefoon krijgt de namen van deze games, sinds wanneer ze weg zijn en jouw uren erin, desgewenst ook die van je verlanglijst. Verborgen games blijven buiten beeld.

## De downloads van Steam in één oogopslag (3.4.6)

- **Ook op Android en iPhone:** de pagina ‘Steam-downloads’ in de bibliotheek toont hetzelfde. Een telefoon die mag bedienen kan het idlen plaats laten maken of verder laten gaan. De telefoon slaat er niets van op.
- De telefoon krijgt de naam en grootte van wat Steam downloadt en heeft gedownload, de snelheid en of het idlen plaatsmaakt. Geen mappen. Een telefoon die mag besturen, kan het idlen laten plaatsmaken of verdergaan.

## De stapel der schaamte wegwerken (3.4.4)

- **Ook op Android en iPhone:** de pagina ‘Stapel der schaamte’ in de bibliotheek toont dezelfde lijsten. Een telefoon die mag bedienen, kan ook de staat van een game instellen. De telefoon bewaart er niets van.
- De telefoon krijgt de namen van je games met hun status, je eigen uren, de speelduur en wanneer je voor het laatst echt speelde. Hij kan ook de status van een game instellen.

## Een prijzenkast met je zeldzaamste prestaties (3.4.3)

- **Ook op Android en iPhone:** de pagina ‘Prijzenkast’ in de bibliotheek toont dezelfde lijsten en de schakelaar. De telefoon slaat er niets van op.
- De telefoon krijgt de namen van je zeldzaamste prestaties met hun game, de punten en de totalen. Verborgen games blijven erbuiten.

## Een dagboek van wat je echt hebt gespeeld (3.4.1)

- **Ook op Android en iPhone:** de pagina “Speeldagboek” in de bibliotheek toont dezelfde lijsten. De telefoon bewaart er niets van en kan niets verwijderen.
- De telefoon krijgt wanneer je welke game hoelang hebt gespeeld, en de echte uren van je bibliotheek. Vanaf de telefoon kan niets worden veranderd of verwijderd.

## Welke games weg kunnen als een schijf vol is (3.4.0)

- **Ook op Android en iPhone:** de pagina “Ruimte maken” in de bibliotheek toont elke schijf en dezelfde lijst. Telefoons die de pc mogen bedienen, kunnen een game beschermen. Vanaf de telefoon kun je niets verwijderen.
- De telefoon krijgt de korte naam van elke schijf, de vrije ruimte en per game naam, grootte, eigen uren, laatste keer spelen en leeftijd van de savegame-back-up. Geen mappen. Vanaf de telefoon kan niets worden verwijderd.

## Screenshots komen vanzelf in je eigen map terecht (3.3.8)

- **Ook op Android en iPhone:** de pagina ‘Screenshots’ in de bibliotheek toont hoeveel afbeeldingen elke game heeft en hoeveel daarvan gekopieerd zijn. Telefoons die de pc mogen bedienen, kunnen nieuwe laten kopiëren. Kleine voorbeelden op de telefoon staan uit tot je ze op de pc toestaat, want op screenshots kunnen chats of namen te zien zijn.
- Alleen de namen van de games, aantallen, datums en groottes gaan naar die telefoons. Een telefoon die mag bedienen kan nieuwe afbeeldingen ook laten kopiëren.
- Uit tot je het aanzet, want op screenshots kunnen chats of namen te zien zijn. Alleen het kleine voorbeeld van Steam wordt verstuurd, ongeveer 200 pixels breed, via de versleutelde verbinding en pas als je in de app een game opent. De telefoon slaat het niet op.

## De Steam-controle merkt het als Steam iets verandert (3.3.7)

- **Ook op Android en iPhone:** de pagina “Steam-check” in de bibliotheek toont elke regel, met bovenaan wat aandacht nodig heeft. Telefoons die de pc mogen bedienen, kunnen een controle starten. Op de pc kies je welke telefoons dit zien.
- De pagina toont alleen welke antwoorden zoals verwacht zijn, nooit wat erin staat.

## Je Steam-level en de goedkoopste weg omhoog (3.3.5)

- **Ook op Android en iPhone:** de pagina “Steam-level” in de bibliotheek toont level, doel en lijst. Telefoons die de pc mogen bedienen, kunnen hem opnieuw bij Steam laten kijken en goedkopere sets laten zoeken. Op de pc kies je welke telefoons dit zien.
- Je level, je XP en de badges van de goedkoopste weg gaan naar die telefoons. Een telefoon die mag bedienen kan de pc ook opnieuw bij Steam laten kijken.

## Savegames maken vanzelf een back-up (3.3.4)

- **Ook op Android en iPhone:** de pagina “Savegames” in de bibliotheek laat zien welke spellen back-ups hebben, van wanneer en hoe groot. Telefoons die de pc mogen bedienen, kunnen daar een back-up starten. Er gaat nooit een bestand naar de telefoon, en terugzetten kan alleen op de pc.
- Alleen de namen van de games en de datum en grootte van de back-ups gaan naar die telefoons, nooit een bestand. Een telefoon die mag bedienen kan ook een back-up starten.

## Wensprijzen voor je verlanglijst (3.3.3)

- **Ook op Android en iPhone:** de pagina “Verlanglijst en aanbiedingsalarm” in de bibliotheek toont prijzen, laagste prijzen en het einde van aanbiedingen, met zoeken en filters. Telefoons die de pc mogen bedienen, kunnen daar wensprijzen instellen. Op de pc kies je welke telefoons de lijst zien, en de telefoon bewaart niets.
- De lijst, de prijzen en je wensen gaan dan van deze pc naar die telefoons, alleen via de versleutelde lijn. Een wens wijzigen kan alleen een telefoon die mag bedienen.

## Ontbrekende kaarten kopen (3.2.7)

- **Ook op Android en iPhone:** ‘Ontbrekende kaarten kopen’ bij de statistieken en op de pagina van de ruilkaarten. De pc rekent, de telefoon opent Steams pagina in de browser, waar je ingelogd moet zijn.
- Controleer bij Steam de prijzen en druk daar op de knop. Steam plaatst kooporders en heeft genoeg saldo in je Steam Wallet nodig. Gekochte kaarten kun je een week lang niet verkopen of ruilen. Kooporders die nog openstaan zijn hier niet meegeteld.
- **Allemaal, niet alleen de eerste tien:** de pc leest nu stap voor stap de prijzen van alle passende sets, of de telefoon nu open is of niet. Hij vraagt langzaam genoeg voor Steam, dus een lange lijst duurt een paar uur. Na een herstart gaat hij verder waar hij was gebleven. (3.9.8)
- **Een oude prijs blijft zichtbaar, met datum:** eerder verdween die na zes uur en werd het weer ‘prijs onbekend’. Het mandje wordt nog steeds nooit met oude prijzen gevuld; de pc vraagt het eerst opnieuw aan Steam. (3.9.8)
- **Je ziet hoe ver het is:** pc en telefoon tonen bijvoorbeeld ‘120 van 507’ en zeggen waarom een prijs nog ontbreekt. (3.9.8)
- **Eerst afmaken wat begonnen is:** de lijst toont nu alleen wat de volgende badge van elke set nog mist, dus 22 kaarten per set worden een handvol. De telling tot het gekozen badgelevel is één tik verwijderd. (4.0.1)
- **Sorteren zoals jij wilt:** minste ontbrekende kaarten, goedkoopste, meest gespeeld of op naam, nu ook op de telefoon. (4.0.1)
- **Wat het oplevert:** de pagina zegt hoeveel badges, en ongeveer hoeveel geld, het volgende Steam-level kost en hoeveel XP alle open sets samen geven. Volledige sets en kaarten die nog gratis kunnen vallen, worden apart geteld. (4.0.1)

## Onzichtbaar voor vrienden (3.2.9)

- **Ook op Android en iPhone:** de pagina's voor speeltijd en achievements laten zien of je verborgen bent, en ‘Nu tonen’ of ‘Weer verbergen’ verandert dat voor deze sessie. Alle instellingen staan ook op de telefoon.
- Terwijl er spellen draaien, toont Steam je als offline aan je vrienden. Daarna komt je oude status terug. Aan je profiel verandert niets: de uren en recent gespeelde spellen blijven daar zichtbaar, volgens je privacy-instellingen.

## Betaalde prijzen (3.3.0)

- **Ook op Android en iPhone:** de pagina “Betaalde prijzen” in de bibliotheek toont totalen, aankopen en termijnen, met zoeken en filters. Alleen beheerderstelefoons zien die zolang je op de pc niets anders kiest, en de telefoon bewaart niets.
- Wat je kocht en wat het kostte gaat dan van deze pc naar die telefoons, alleen via de versleutelde lijn. Betaalgegevens worden niet gelezen of verstuurd.

## De hele inventaris verkopen in je eigen tempo (3.2.5)

- **Android en iPhone:** terwijl de pc verkoopt, toont de startpagina hetzelfde met pauze, stop en tempo. De telefoon start nooit een verkoop en bevestigt er ook geen.
- **Zodat Steam Guard het bijhoudt:** als je wilt een langere pauze na een aantal items, wachten zolang te veel aanbiedingen onbevestigd zijn, en zelf de volgorde kiezen (zoals in de lijst, duurste of goedkoopste eerst, spel voor spel). Bevestigen doe je nog steeds zelf, in de Steam-app.

## Losse games in alle lijsten verbergen (3.2.2)

- **Android en iPhone:** tik op een game en dan op ‘Game verbergen’. De pagina *Lijsten* toont hoeveel er verborgen zijn en haalt er één of alle terug.
- **Hij blijft draaien:** een verborgen game draait nog steeds en telt nog mee in de totalen. Dat is het verschil met de uitsluitlijst, die een game stopt maar hem wel blijft tonen.

## Android-app: uitproberen zonder pc (2.9.0)

- **Demo:** *Demo proberen* op de lege startpagina (of helemaal onderaan de app-instellingen) opent een verzonnen pc met verzonnen games. Elke pagina kun je openen en gebruiken, er wordt niets verstuurd. De iPhone-app had dit al langer.
- **Wat de app doet, op één plek:** Helemaal onderaan de app-instellingen staat nu waar de app voor is, wat de regels van Steam erover zeggen, het privacybeleid en de broncode.
- **Klaar voor Google Play:** Elke release bevat nu ook het bestand voor de winkel (`Google-Play.aab`). De app daarin werkt zichzelf niet bij, omdat Google Play dat daar doet. De app van GitHub blijft zichzelf bijwerken.
- **In de demo zie je alleen de demo:** zolang die open is, gaan de meldingen, het vaste bericht, de tegel en de widgets alleen over de verzonnen pc. Je echte pc draait gewoon door, maar de telefoon meldt er niets over. Verlaat je de demo, dan is hij vanzelf terug, en de tijd in de demo telt niet als storing. Laat je de demo open en leg je de telefoon weg, dan meldt je pc zich na ongeveer een uur weer. (2.9.9)
- **Android: ‘Voortgang live’ gaat meteen uit:** de voortgang in de statusbalk bleef na het uitschakelen tot vier minuten staan, omdat de telefoon nog op een antwoord van de pc wachtte. Nu verdwijnt hij direct en blijft hij weg, ook als je de meldingen uit- en weer inschakelt. Het kleine stille bericht hoort bij ‘Meteen melden’; Android eist het zolang de lijn open is. (2.9.9)

## Telefoons beheren: elke telefoon met eigen sleutel en eigen rechten (2.5.7)

- **Elke telefoon apart:** *Instellingen → Telefoonbediening* toont alle gekoppelde telefoons met naam, apparaat, wanneer ze het laatst gezien zijn en via welke weg. Elke telefoon is apart te hernoemen en af te melden, de andere blijven gekoppeld.
- **Rechten:** Alleen kijken, Bedienen of Beheerder voor elke telefoon. Alleen een beheerderstelefoon mag de andere beheren. De pc controleert de rechten bij elk verzoek; de app verbergt alleen wat niet mag.
- **Afgemeld is buiten, ook onderweg:** Elke telefoon heeft nu een eigen sleutel voor de pc en voor de Cloudflare-postbus. Tot nu toe sloot een nieuwe code de postbus niet voor oude telefoons. Een oudere postbus laat de pc één keer opnieuw instellen; de telefoons merken er niets van.
- **Niet opnieuw koppelen:** Al gekoppelde telefoons werken gewoon door en halen hun sleutel met de nieuwe app vanzelf op. Een afgemelde telefoon zegt het vriendelijk en biedt aan opnieuw te koppelen.
- **Ook zonder venster:** `steam-idle phones` doet hetzelfde op de opdrachtregel, een beheerderstelefoon in de app.

## De instellingen van het programma op de telefoon (2.9.8)

- **Bijna elke schakelaar, elk getal en elke keuze van het pc-programma staat nu op de telefoon:** onder *Instellingen → Instellingen van het programma*, met dezelfde pagina’s als in het venster. Wat je wijzigt, geldt meteen op de pc, thuis en onderweg.
- **Zoeken in plaats van scrollen:** één zoekveld gaat door alle pagina’s. Elke instelling zegt wat ze doet en wat wordt aanbevolen, en één tik zet de aanbeveling terug.
- **Jij bepaalt wie mag:** telefoons die alleen mogen lezen, kijken alleen mee. *Telefoons met "Bedienen" mogen de instellingen van het programma wijzigen* kan uit. Pagina’s over toegang, aanmeldingen en andere diensten vereisen altijd een beheerderstelefoon.
- **Nog alleen op de pc:** tabellen, aanmeldingen, knoppen, het uiterlijk en een paar dingen waarmee je jezelf zou kunnen buitensluiten. Wachtwoorden en sleutels reizen nooit mee, de telefoon ziet alleen of er een is opgeslagen. De rest volgt stap voor stap.

## Naam van dit apparaat (2.7.3)

- **Geen naamloze “iPhone” meer:** de pc toont nu vanzelf het exacte model, bijvoorbeeld “iPhone 17 Pro”. Al gekoppelde telefoons melden het zodra ze de pc weer bereiken, opnieuw koppelen is niet nodig.
- **De naam uit de iPhone-instellingen:** Apple verbergt die voor apps. De app Opdrachten mag hem lezen en doorgeven: *Instellingen → Naam van dit apparaat* in de telefoon-app toont de vier stappen. Met een automatisering blijft hij vanzelf actueel.
- **Of een eigen naam:** op dezelfde plek kunt u er een typen of altijd het model tonen. Een naam die op de pc is gegeven, gaat voor.

### Android-telefoons tonen hun model (2.8.7)

- **“Galaxy S24 Ultra” in plaats van “SM-S928B”:** in de lijst met telefoons staat een Android-telefoon nu vanzelf onder de modelnaam waaronder hij wordt verkocht. De app brengt daarvoor meer dan 12.000 telefoons en tablets uit de openbare lijst van Google mee, er wordt niets online opgezocht.
- **Jij beslist:** *App-instellingen → Naam van dit apparaat* biedt het model (aanbevolen), de naam uit de Android-instellingen of een eigen naam. Een naam die op de pc is gegeven, gaat voor.
- **Met fabrikant, als je wilt:** een nieuwe schakelaar maakt van “Pixel 8” een “Google Pixel 8” en van “iPhone 17 Pro” een “Apple iPhone 17 Pro”. Hij is er op Android en op de iPhone en staat eerst uit.
- **Niet opnieuw koppelen:** al gekoppelde telefoons melden het zodra ze de pc weer bereiken. Vanaf nu melden ze ook een nieuwe naam of een nieuwe Android-versie.
- **iPhone: schakelaar voor de fabrikant in het zicht:** ‘Fabrikant vóór het model tonen’ staat nu direct in *App-instellingen*, niet alleen achter ‘Naam van dit apparaat’. Heeft je telefoon een eigen naam, dan zegt de schakelaar dat hij nu niets verandert. Android zegt dat ook. (2.9.3)

## Messenger tussen pc en telefoons, end-to-end versleuteld (2.5.8)

- **Schrijf elkaar:** De nieuwe pagina *Messenger* stuurt berichten van de pc naar een telefoon en terug. Met meerdere telefoons zijn er losse chats en groepen, ook van telefoon naar telefoon. Thuis via wifi, onderweg via je eigen Cloudflare-postbus.
- **End-to-end versleuteld:** Het apparaat van de afzender verzegelt elk bericht en alleen de ontvangers krijgen het open. Cloudflare kan niet meelezen en tussen twee telefoons de pc in het midden ook niet. Oude sleutels worden regelmatig weggegooid, en een afgemelde telefoon krijgt geen nieuwe berichten.
- **Topgeheim:** Bedek berichten tot iemand erop tikt, laat ze zichzelf na het lezen vernietigen, vergelijk een veiligheidsnummer van 60 cijfers of vernietig alles met één knop.
- **Jij beslist:** Wat een melding verraadt, of anderen zien dat je iets gelezen hebt, hoe lang berichten blijven en hoe vaak de sleutels wisselen. ‘Wat beschermd is’ zegt in de app wat veilig is en wat niet.

**Wat beschermd is**

- Elk bericht wordt op het apparaat van de afzender verzegeld en gaat alleen bij de ontvanger open (HPKE met X25519 en AES-256, ondertekend met Ed25519). Noch Cloudflare, noch de pc tussen twee telefoons kan meelezen.
- De pc ziet wie wie schrijft, wanneer en ongeveer hoeveel. Cloudflare ziet alleen dat er iets langskomt.
- De briefsleutels worden regelmatig vervangen en weggegooid. Wat iemand vandaag onderschept, gaat over een paar weken niet meer open, ook niet met een gestolen apparaat.
- Niet beschermd: een ontgrendeld of besmet apparaat, schermafbeeldingen, iemand die over je schouder meekijkt. Tot je het veiligheidsnummer vergelijkt, geldt de eerste sleutel op vertrouwen. Toekomstige kwantumcomputers kunnen opgenomen brieven misschien openen.
- Bij dezelfde instellingen op alle apparaten geven de deelnemende apparaten hun instellingen aan elkaar door, verzegeld zoals elk bericht. Geen enkel apparaat doet mee zonder een ja op het apparaat zelf. Wie meedoet, kan ook voor de andere iets wijzigen, bijvoorbeeld wanneer oude berichten worden verwijderd.
- Geen externe expert heeft deze messenger gecontroleerd. Gebruik voor echte lanceercodes liever de rode telefoon.

**Messenger: dezelfde instellingen op alle apparaten (2.9.5)**

- **Eén schakelaar en alle apparaten zijn het eens:** zet “Dezelfde instellingen op alle apparaten” aan in de instellingen van de messenger. Verander je iets op één apparaat, bijvoorbeeld hoe lang berichten blijven, dan verandert het ook op de pc en op elke telefoon die meedoet, in gesprekken met z’n tweeën en in groepen.
- **Eén keer gevraagd, daarna nooit meer:** elk ander apparaat stelt de vraag één keer, en vóór jouw ja verandert daar niets. Daarna gaat het vanzelf, ook onderweg. Een apparaat dat uit stond, haalt alles in zodra het weer online is.
- **Ook groepen:** je kunt een groep hernoemen en veranderen wie erin zit vanaf elk apparaat dat meedoet, niet alleen vanaf het apparaat dat de groep heeft gemaakt.
- **Jij bepaalt wat wordt gedeeld:** onder “Wat dit apparaat met de andere deelt” kan elk apparaat losse instellingen voor zichzelf houden of op elk moment weer stoppen. De instellingen reizen verzegeld zoals elk bericht. Alle apparaten hebben deze versie nodig.

**Dezelfde instellingen op alle apparaten, niet alleen in de messenger (2.9.7)**

- **Eén wijziging, en die geldt overal:** “Dezelfde instellingen op alle apparaten” heeft nu een eigen pagina in de instellingen van de pc en de telefoons. Naast de messenger horen daarbij waarover je meldingen krijgt, het logboek, de ping, de wijzigingen per versie, updates, de weg naar de pc en meer. De pc doet mee met de instellingen die hij met de telefoons gemeen heeft.
- **Wat bij elk apparaat blijft:** uiterlijk, kleuren, tekstgrootte, aanmeldingen, sleutels en mappen worden nooit gedeeld. Onder “Gedeeld uit de overige instellingen” kan elk apparaat ook hele onderwerpen weglaten.
- **Al ingeschakeld?** Dan vraagt elk apparaat nog één keer of ook de andere instellingen mogen meedoen. Tot jouw ja wordt alleen de messenger gedeeld. Alle apparaten hebben deze versie nodig.

## iPhone-app met Liquid Glass (1.4.2)

- Sinds 1.4.2 is de iPhone-app native (SwiftUI). Op **iOS 26** verschijnt ze in Apples *Liquid Glass*, op iOS 17–18 in matglas. Installeer `…-iOS-unsigned.ipa` zoals altijd met Sideloadly – je gekoppelde pc's blijven.
- **Instellingen → Uiterlijk** kiest de stijl (automatisch, Liquid Glass, matglas, effen kaarten), helder of normaal glas, accentkleur, achtergrond (noorderlicht, verloop, spelafbeelding, effen), donker/licht en trillen. **Geavanceerd** klapt hoekradius, ruimte, samensmelten, tabbalk en statusbalk (iOS 26), afbeeldingen, ring of balk, verversen, loggrootte en *vragen voor stoppen* open. Aanbevolen waarden zijn gemarkeerd.
- Het app-icoon volgt het beginscherm: licht, donker, getint en op iOS 26 helder of getint glas. iPhones onder iOS 17 kunnen de klassieke Flutter-build gebruiken (`…-iOS-Flutter-classic.ipa` in de All-Files-ZIP van v2.4.9, de laatste).

## iPhone-app met alle details en een nieuw ontwerp (2.0.5)

- **Elke kaart gaat open:** Speeltijd, prestaties, Free Packages, bibliotheek, totale uren, struikeldraad en Steam-evenementen hebben nu elk een eigen pagina. Elk spel ook, met prijs, speelduur, ProtonDB en zijn prestaties. Geheime blijven bedekt tot je erop tikt. De Android-app heeft dezelfde pagina's.
- **Nieuw uiterlijk voor iOS 27:** De covers vullen zich van onderaf met kleur tot het doel is bereikt, grote cijfers tonen in één oogopslag wat er loopt, kaarten en knoppen zijn van Liquid Glass. Oudere iPhones vanaf iOS 17 krijgen matglas.
- **Ook buiten de app:** Live-activiteit op het toegangsscherm en in het Dynamic Island, widgets, knoppen in het bedieningspaneel, Siri en Opdrachten, en trillingen. Alles is in de instellingen uit te zetten of aan te passen.
- **Eerlijk gezegd:** Met Sideloadly geïnstalleerd tonen de widgets waarschijnlijk alleen een hint in plaats van cijfers, omdat het niet-ondertekende bestand Apples toestemming voor een gedeelde map mist. De extra's draaiden tot nu toe alleen in Apples simulator, niet op een echte iPhone.

## iPhone-app: naam, demo en AltStore (2.0.6)

- **Nieuwe naam op de iPhone:** de app heet nu *Idle Remote*. Het is geen officieel product van Valve. Het pc-programma en de Android-app houden hun naam, je gekoppelde pc's blijven.
- **Proberen zonder pc:** de demo op het startscherm of onder *Over* opent alle pagina's met een verzonnen pc en verzonnen spellen. Een banner zegt dat, er gaat niets naar Steam, en een seconde telt als een minuut.
- **TestFlight en AltStore PAL zijn voorbereid, maar nog niet open.** Daarvoor zijn een betaald Apple-account en Apples controle van elke versie nodig. Installeer tot die tijd met Sideloadly zoals voorheen. AltStore PAL bestaat alleen in de EU, Japan en Brazilië.

## Meldingen – rechtstreeks uit de telefoonapp (2.3.7)

- **Android: meteen, zonder tweede app:** De telefoonapp houdt een eigen lijn met de pc open, thuis rechtstreeks en onderweg via je eigen postbus. Android toont daarvoor een kleine stille melding, die je kunt verbergen. Jij kiest wat er gemeld wordt.
- **iPhone: voorbereid, nog niet klaar:** Echte push vraagt een betaald Apple-ontwikkelaarsaccount en een sleutel in je eigen Cloudflare-postbus. Tot die tijd bepaalt iOS wanneer de app mag kijken, dus een melding kan later komen.
- **Testknop:** Op de pc en in de telefoonapp. De app ntfy blijft als andere weg, maar is niet meer nodig.
- **Als je de postbus gebruikt:** Stel hem op de pc nog één keer in, dan komen meldingen ook onderweg meteen aan. De telefoons blijven gekoppeld.

**De telefoon-app meldt nieuwe versies (4.0.2)**

- **Je telefoon laat het weten als er een nieuwe versie is:** de melding noemt de versie en zegt in één regel wat er nieuw is, in de taal van de app. Een tik opent de lijst met wijzigingen.
- **Geen nieuwe stortvloed:** de eerste versie wordt meteen gemeld, alles wat binnen zes uur volgt komt samen in één melding. Eén keer per dag of elk apart kan ook, of helemaal niet.
- **Android en iPhone:** beide apps kunnen het. Zonder de push van Apple bepaalt iOS wanneer een iPhone mag kijken, dus daar kan de melding uren later komen. De app zegt dat naast de schakelaar.
- **Je pc vindt de versie:** de desktop-app geeft haar door zodra de bestanden klaar zijn, ook als hij zichzelf net heeft bijgewerkt. Daarvoor moet het zoeken naar updates daar aanstaan.

**Meldingen: één bericht in plaats van 29, en opgeruimde instellingen (2.9.6)**

- **Eén bericht in plaats van 29:** nieuwe gratis pakketten en voltooide spellen worden verzameld en komen samen, bijvoorbeeld “29 nieuwe gratis pakketten 💸”, met daaronder de eerste namen. Pakketten die het programma vanzelf toevoegt zodra ze verschijnen, tellen nu ook mee.
- **Eerst wat, dan wanneer:** de meldingenpagina van de telefoonapp vraagt nu in deze volgorde waarover je iets wilt horen en wanneer: zodra het rustig is, met een vaste tussentijd, één keer per dag of meteen. Het “wanneer” geldt voor alle telefoons van deze pc en is op de telefoon en op de pc te wijzigen.
- **Voor vrienden van spam:** elk pakket als eigen bericht bestaat nog steeds, als “Meteen, elk apart (veel meldingen)”. Het is alleen niet meer de standaard.
- **ntfy staat nu achteraan:** de extra app is ingeklapt en beter uitgelegd. Op Android heeft niemand hem nodig, de telefoonapp meldt zich zelf. Hij helpt alleen op de iPhone, als berichten meteen moeten komen.

## Push naar de telefoon (1.8.8)

Komt ook aan als de telefoonapp dicht is of je onderweg bent. De gratis app ntfy toont de berichten. Ze lopen via de server daarvan, die ze kan lezen en het internetadres van deze pc ziet.

1. Installeer de gratis app ntfy op de telefoon (App Store of Google Play).
2. Tik daar op + en vul de kanaalnaam hieronder in.
3. Stuur een test.

- **Zo werkt het:** Apple staat geen push toe voor apps die met Sideloadly zijn geïnstalleerd. Daarom ontvangt de gratis app *ntfy* (iPhone en Android) de berichten. Inschakelen, het privékanaal één keer in ntfy invoeren, een test sturen.
- **Alarm als de pc stilvalt:** loopt de pc vast of valt de stroom of het internet uit, dan gaat de telefoon na 30 minuten af (instelbaar). Het alarm ligt klaar op de server en de pc schuift het steeds vooruit zolang hij leeft.
- **Ook vanaf de telefoon:** de telefoon-apps hebben een nieuw onderdeel dat push inschakelt, het kanaal toont en kopieert en een test stuurt.
- **Jij beslist:** standaard uit, omdat de berichten via de ntfy-server lopen. Instelbaar zijn onder meer wat er gemeld wordt, stille uren, bundelen, belang, een daglimiet en een eigen server, ook in de servermodus zonder venster.
- ntfy.sh staat per internetadres en dag maar een beperkt aantal berichten toe. Achter een VPN deel je die met vreemden. Met een gratis ntfy-account en het token daarvan heb je je eigen tegoed.

## Goedemorgenrapport (1.9.6)

Elke ochtend een kort bericht: hoeveel uren erbij kwamen sinds het vorige rapport, nieuwe gratis games, prestaties en fouten. Wat via een vreemde pushserver gaat, bevat alleen getallen, tenzij je daar namen van games toestaat.

- **Elke ochtend op je telefoon:** hoeveel uren er sinds het vorige rapport bijkwamen en bij welke games, nieuwe gratis games, prestaties, fouten en wat er nu draait. Het rapport komt aan in de telefoon-app, en ook via ntfy als pushberichten aan staan.
- **Niets telt dubbel:** het programma onthoudt een foto van je bibliotheek en vergelijkt die de volgende ochtend. Stoppen, pauzes en updates ertussen veranderen niets.
- **Weinig verlaat je huis:** wat via de ntfy-server gaat, bevat alleen getallen. Namen van games gaan er alleen heen als je dat zelf aanzet.
- **Jij bepaalt:** tijd en dagen, wat erin staat, hoeveel namen, hoe laat het nog mag komen als de pc uit was, en geen bericht als er niets is gebeurd. Een knop toont het rapport op elk moment.

## Bij Steam aanmelden met de telefoon (2.0.3)

Als Free Packages een nieuwe aanmelding nodig heeft, start één tik in de telefoonapp die. De pc toont een QR-code, je scant hem met de officiële Steam-app en bevestigt daar. Er gaat geen wachtwoord door dit programma. Vereist de versleutelde afstandsbediening.

- **Starten op de telefoon, scannen bij de pc:** is de Steam-aanmelding verlopen, dan toont de telefoonapp welke pc erom vraagt. Eén tik en die pc toont een QR-code, je scant en bevestigt hem in de officiële Steam-app, en Free Packages gaat verder waar het was gebleven.
- **Je wachtwoord blijft bij Steam:** Het gaat nooit door dit programma. De link gaat alleen via de versleutelde verbinding naar je telefoon, nooit via ntfy en nooit in het logboek. Bevestig alleen als je net zelf hebt getikt.
- **Vernieuwt zichzelf:** De pc bewaart de bevestigde aanmelding versleuteld met AES-256 en vernieuwt die zonder browser. Dat kan uit. Ook de melding naar de telefoon, de wachttijd en de naam die Steam toont zijn instelbaar.
- **Eerlijk gezegd:** Het opvragen van de link bij Steam is echt getest. Alles na de bevestiging is tot nu toe alleen met een nagebootste Steam getest.

## Steam Deck (1.9.2)

Een plugin voor [Decky Loader](https://decky.xyz/) toont de idle-status in de Spelmodus. De Deck kijkt alleen en geeft opdrachten; het idlen gebeurt nog steeds op de pc.

1. **Decky halen:** installeer Decky Loader in de Bureaubladmodus, als je het nog niet hebt.
2. **Plugin downloaden:** download, nog in de Bureaubladmodus, `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` uit de release. Niet uitpakken.
3. **Installeren:** terug in de Spelmodus de knop **…** → Decky (stekker) → tandwiel. Zet bij de algemene instellingen de ontwikkelaarsmodus aan en kies *Developer → Install Plugin from ZIP File → Browse*.
4. **Koppelen:** zet op de pc de telefoonbediening aan. Kies in de plugin *Thuisnetwerk doorzoeken* of typ het adres, vergelijk de vingerafdruk met die op de pc en typ de code van 8 tekens.

- **Toont:** speeltijd, prestaties en gratis pakketten met voortgang en resterende tijd, de lopende spellen en waarom iets gepauzeerd is. Een stip op het pictogram zegt het in één blik: groen = bezig, geel = wacht, grijs = uit, rood = pc onbereikbaar.
- **Meldingen:** doel bereikt, alles klaar, pakketten toegevoegd, gestopt; meer bij *Instellingen*, verdere opties onder *Geavanceerd*.
- **Beveiliging:** dezelfde versleuteling, certificaatcontrole en eenmalige codes als de telefoon-app. De koppeling staat op de Deck in een bestand dat alleen de gebruiker van de Deck kan lezen; het bestand zelf is niet versleuteld. *Nieuwe code* of een nieuw wachtwoord op de pc sluit een verloren Deck buiten.
- **Updates:** Decky werkt plugins uit een ZIP-bestand niet vanzelf bij. Installeer de nieuwe ZIP op dezelfde manier; de koppeling blijft.
- **Eerlijk gezegd:** tot nu toe zonder echte Steam Deck getest. Bediening met de controller, het schermtoetsenbord en de slaapstand zijn de waarschijnlijkste plekken voor verrassingen.

## Onderweg

### Afstandsbediening onderweg (zonder VPN) (2.1.6)

Bereik deze pc overal vandaan. Telefoon en pc ontmoeten elkaar bij een postbus in je eigen gratis Cloudflare-account. Cloudflare vervoert alleen verzegelde brieven: ze zijn versleuteld, en alleen deze pc en je gekoppelde telefoons hebben de sleutel.

1. Maak een gratis account bij Cloudflare (of gebruik je bestaande).
2. Open de tokenpagina. Alles is daar al ingevuld: "Continue to summary", dan "Create Token", en kopieer het.
3. Plak het hier en stel in. Het programma gebruikt het token één keer en bewaart het niet.
4. Koppel daarna je telefoon met de QR-code. Eén keer is genoeg, voor thuis en onderweg.

- **Je pc overal bereikbaar:** telefoon en pc ontmoeten elkaar bij een kleine postbus in je eigen gratis Cloudflare-account. Je stelt het één keer met een paar klikken in, in de instellingen bij de groep telefoonbediening. De apps leren de weg vanzelf zodra je ze weer thuis opent, zonder nieuwe QR-code. Thuis praten ze gewoon rechtstreeks met de pc.
- **Niemand leest mee:** elk bericht wordt met AES-256 verzegeld voordat het de pc of telefoon verlaat. Cloudflare vervoert alleen gesloten enveloppen. Er gaat geen poort open in je router, en jij bepaalt of de telefoon onderweg mag bedienen, inloggen bij Steam en het logboek zien, of alleen mag kijken.
- **Getest op een echte iPhone:** de weg via Cloudflare werkt op mobiele data, zelfs als pc en telefoon elk in hun eigen VPN zitten (Proton VPN). Een VPN mag op beide apparaten aan blijven.
- **Eén kaart in plaats van twee:** wifi thuis en Cloudflare onderweg staan nu bij elkaar, met eenvoudigere uitleg. Is de postbus ingesteld, dan verdwijnen de instelstappen.
- **Het adres blijft:** het programma onthoudt het adres in de QR-code. Een ander geldt pas als je het bevestigt. Telefoons die al gekoppeld zijn, merken hier niets van.
- **Welke weg gebruikt hij nu?** De kaart toont of je telefoon nu via wifi, Tailscale of Cloudflare verbonden is, of wanneer dat voor het laatst was. In alle drie de pc-vensters.
- Normaal laat je dit zo. Een ander adres heb je alleen nodig voor Tailscale of een tweede netwerk, en het programma vraagt het voordat het wisselt. Cloudflare staat niet in de lijst, omdat de telefoon die weg vanzelf vindt. (2.2.3)

### Telefoon vanaf elke plek koppelen (2.7.2)

- **Geen thuisnetwerk nodig:** *Instellingen → Afstandsbediening → Thuis en onderweg* toont een QR-code. Scan hem met de app, via mobiele data, in een andere wifi of met een VPN aan. Tot nu toe moest een telefoon één keer in dezelfde wifi zijn.
- **Een uitnodiging, geen loper:** de QR-code laat één telefoon binnen, 10 minuten lang, en kan verder niets. Beide getallen zijn in te stellen. De gedeelde koppelcode staat er niet in. De telefoon krijgt meteen een eigen sleutel, dus u kunt hem rechten geven en afmelden zoals elke andere.
- **De VPN wordt bij naam genoemd:** antwoordt de pc niet en staat er een VPN aan, dan zegt de app dat nu en legt uit wat helpt, in plaats van alleen “niet bereikbaar”.
- **Wat het nodig heeft:** de postbus in uw eigen Cloudflare-account. Is die te oud en moet hij opnieuw worden ingesteld, dan zegt de pc dat.

### Een telefoon kan een andere telefoon koppelen (2.8.8)

- **Niemand hoeft bij de pc te zitten:** een telefoon met beheerdersrechten toont een QR-code onder *Telefoons beheren → Nog een telefoon koppelen*. De andere telefoon scant hem, of je stuurt hem als link. Dat werkt overal vandaan, via je eigen Cloudflare-postbus.
- **Jij bepaalt wat de nieuwe mag:** alleen kijken of bedienen, hoelang de QR-code geldt en hoeveel telefoons hij binnenlaat. Hij maakt nooit iemand beheerder; dat doe je daarna in de lijst. Verliest de uitnodigende telefoon haar beheerdersrechten, dan is haar QR-code meteen ongeldig.
- **Wat je nodig hebt:** deze versie op de pc en op de beheerderstelefoon, plus de postbus. De nieuwe telefoon heeft versie 2.7.2 of nieuwer nodig.

### Telefoonlijst: hoe oud is de beveiligingsupdate van Android? (2.9.4)

- **De echte leeftijd van een Android-telefoon:** een Pixel zegt altijd alleen ‘Android 17’, ook na grote updates. De lijst met gekoppelde telefoons op de pc toont nu ook de datum van de beveiligingsupdate. De telefoon-app stuurt die alleen naar je eigen pc, en na elke update opnieuw.
- **Achterblijvers vallen op:** is de update ouder dan 90 dagen, dan verschijnt er een ⚠. Je kunt het aantal dagen instellen (‘Beveiligingsupdates markeren die ouder zijn dan zoveel dagen’) of de datum uitzetten (‘Bij Android-telefoons de datum van de beveiligingsupdate tonen’), in het geavanceerde deel van de instellingen van de afstandsbediening. De app op de telefoon heeft deze versie ook nodig.

### De andere weg: Tailscale (VPN)

Installeer [Tailscale](https://tailscale.com/) op pc en telefoon en gebruik het adres met *Tailscale* (100.x.x.x). Open geen poort in je router.

**Proton VPN en co. helpen hier niet:** ze leiden de telefoon naar internet, niet naar je eigen apparaten, en Android draait maar één VPN tegelijk. Tailscale (gratis voor privégebruik) verbindt je eigen apparaten direct en versleuteld.

Ontwikkelaars: de API staat beschreven in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Een klein feestje als je totale speeltijd een doel bereikt, op de pc en op de telefoon (3.0.7)

- **20.000 uur bereik je maar één keer:** als je totale speeltijd een doel bereikt, melden de pc en de telefoon-app het. Elk doel wordt precies één keer gevierd, ook na een herstart. Was het tot 7 dagen voor deze update al bereikt, dan wordt het feestje ingehaald.
- **Het stoort niet:** een kleine melding met de knop “Afbeelding tonen”, meer niet. Ze wacht zolang je zelf speelt, en 's nachts tot de ochtend.
- **Een afbeelding om te delen:** je uren, de dagen achter elkaar, de datum en het aantal games, breed, vierkant of staand. Op de pc bewaar of kopieer je haar, op de telefoon deel je haar. Tot dan blijft ze op je apparaat. Alle bereikte doelen staan onder *Bereikte doelen*.
