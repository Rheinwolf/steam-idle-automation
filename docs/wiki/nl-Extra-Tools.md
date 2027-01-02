# Extra hulpmiddelen

Naast idlen heeft het programma een kleine gereedschapskist, vooral in **⚙ Instellingen** of op het tabblad **🎁 Free Packages**.

## 🃏 Ruilkaarten (0.7.1)
Idlet games die nog kaarten laten vallen en controleert je badgepagina elke 20 minuten (`cards_check_minutes`). Standaard 4 games tegelijk (`cards_parallel`). Heeft de Free Packages-login nodig.

1.6.1: **Kaarten verzamelen in jouw volgorde:** zeven volgordes (minste kaarten over, minst gespeeld, willekeurig …) en een optionele opwarming die eerst veel spellen naast elkaar laat lopen tot hun kaarten kunnen vallen.

### Alle openstaande ruilkaarten in één keer, met een melding zodra er een kaart is (3.0.4)

- **Een voor een:** de knop “Ruilkaarten” naast de speeltijdlijst werkt alle games af die nog kaarten hebben. Games onder 3 uur warmen eerst samen op, daarna draait elke game alleen tot de laatste kaart, wordt gesloten, en de volgende start. Met meerdere games tegelijk geeft Steam nauwelijks kaarten.
- **Je ziet wanneer een kaart er is:** elke game toont hoeveel kaarten er nog ontbreken en wanneer ongeveer de volgende komt. Een lijst bewaart wat er is aangekomen, met naam en tijd, en je telefoon krijgt een melding: bij elke kaart, bij elke voltooide game, alleen aan het eind of nooit. De telefoon-app heeft er een pagina voor, die ook start en stopt.
- **Speeltijd en achievements wachten zolang** en gaan daarna vanzelf verder; in die tijd verzamelen ze dus geen uren. Wil je dat niet, zet dan “Speeltijd en Prestaties zolang pauzeren” uit; de kaarten komen dan langzamer.
- **Je eigen getallen blijven:** had je het aantal games of het opwarmen al veranderd, dan is “Eigen waarden” gekozen. Alle anderen krijgen “In één keer (aanbevolen)” in plaats van vier games tegelijk.

### Kaartenwacht (3.3.1)

- Een nieuwe game brengt vaak ruilkaarten mee, en die blijven liggen tot iemand op start drukt. De kaartenwacht leest om de paar uur je badgepagina en begint zelf met halen. Daarvoor is de weblogin nodig (sessionid en steamLoginSecure). Stop je met de hand, dan blijven die games met rust tot er meer kaarten komen.
- **Uit tot je hem wilt:** kies hoe vaak hij kijkt, of hij haalt of alleen een seintje geeft, of alle open kaarten tellen of alleen nieuwe, hoeveel het er moeten zijn en of lopende speeltijd voorgaat.
- Kaarten hebben vaak meer dan twee uur speeltijd nodig, en dan kan de game niet meer terug. Staat de terugbetaalbescherming aan, dan wacht de kaartenwacht; met de hand starten neemt altijd alle games.
- **Ook op Android en iPhone:** de pagina met ruilkaarten toont wanneer de pc voor het laatst keek, wanneer hij weer kijkt en waarop hij wacht. Alle instellingen staan daar ook.

## 🛒 Inventaris & markt (1.6.1)
- **Inventaris & markt** (naast de ruilkaarten): al je Steam-voorwerpen met het goedkoopste aanbod, wat je krijgt na de kosten van Steam, hun waarde in edelstenen en of verkopen of edelstenen meer oplevert. Bij badges zie je welke kaarten ontbreken en wat ze kosten. Je eigen aanbiedingen worden vergeleken met de goedkoopste.
- **Ontbrekende kaarten bij de ruilbot:** de badgelijst toont welke ontbrekende kaarten de bot van SteamCardExchange op voorraad heeft. Open een set en bij elke ontbrekende kaart staan de voorraad en de prijs in credits. Het wordt alleen getoond en gelinkt, het programma verstuurt nooit een ruilaanbod. één verzoek geldt voor alle games en blijft 6 uur bewaard. Het gebeurt alleen als je erom vraagt, zonder inloggen en zonder accountgegevens. Filter, grenzen en automatisch opzoeken zijn instelbaar (`market_trade_*`). (1.9.1)
- **Verkopen alleen na jouw ja:** het staat uit tot je het toestaat. Daarna zie je de exacte lijst met prijzen en bevestig je die, en Steam vraagt het nog eens in de eigen telefoon-app. Eén exemplaar van elk voorwerp en alle glimmende kaarten blijven, dure voorwerpen worden alleen één voor één aangeboden, er is een daglimiet, en een verkoop waarvan het antwoord verloren ging wordt nooit herhaald.
- **Instelbaar:** prijsregel, laagste prijs, pauzes, limieten en meer (`market_*`, `cards_order`, `cards_warmup_*` in `config.json`). Getest met voorbeeldgegevens, nog niet met een echte verkoop op Steam.

### Meer voor kaarten en markt (1.8.9)
- **Hoogste kooporder:** de inventaris toont wat iemand nu meteen voor een voorwerp zou betalen. *Aan kooporders verkopen* verkoopt direct voor die prijs, maar alleen vanaf een deel van het goedkoopste aanbod dat jij instelt (standaard 70 %).
- **Nieuwe prijzen voor je eigen aanbiedingen:** het programma berekent nieuwe prijzen volgens jouw prijsregel en toont oud en nieuw naast elkaar. Alleen wat je bevestigt wordt gewijzigd. Je stelt in hoever een prijs mag dalen en vanaf welke leeftijd en welk verschil hij wordt aangepast.
- **Boosterpakketten:** een nieuw tabblad toont voor welke spellen je pakketten kunt maken, hoeveel edelstenen ze kosten en of het loont. Maken en openen kan daar meteen, na een voorbeeld en jouw ja. Omdat geen van beide ongedaan te maken is, staat het uit tot je het toestaat.
- **Alleen met voorbeeldgegevens getest:** niets hiervan is al op een echt Steam-account geprobeerd. Begin met een goedkoop voorwerp.
- **„Niet aangemeld” terwijl je dat wel bent:** Steam geeft voor zijn communitypagina's een eigen aanmelding uit. Het programma haalt die nu zelf op via zijn aanmeldvenster; eerder stuurde het de aanmelding van de winkel, die Steam daar weigert. Kaarten farmen en de telling van saleartikelen in de evenementhulp hadden dezelfde oorzaak. Heeft het programma nog geen opgeslagen aanmeldvenster, meld je dan nog één keer aan.

### De inventaris heeft een eigen pagina (1.9.3)
- **Alles in één lijst:** de nieuwe pagina *Inventaris* in het hoofdvenster toont al je Steam-inventarissen samen: kaarten, achtergronden, emoticons, boosterpacks en de items van je games. Met de waarde na Steams kosten, als lijst of opgeteld per game, en met filters voor game, soort, status en prijs.
- **Alles eruit:** *Alles wat getoond wordt verkopen* biedt aan wat je filter overlaat. Eerst zie je elk item, het aantal stuks en wat je na de kosten krijgt; zonder jouw ja wordt er niets verkocht. Afhankelijk van het account wil Steam daarna elke aanbieding bevestigd zien in de telefoon-app. Het programma zegt het je, maar kan het niet voor je doen.
- **Favorieten blijven:** *Beschermen / vrijgeven* voorkomt dat een item wordt verkocht, in edelstenen veranderd of geopend. *Items van deze game nooit verkopen* slaat een hele game over. Wat duurder is dan een prijs die jij instelt (standaard 2), wordt alleen per stuk aangeboden.
- **Eigen regels:** laagste prijs, exemplaren die blijven, soorten, daglimieten, pauzes, kolommen en dubbelklik stel je op de pagina zelf in. Het marktvenster houdt zijn eigen, voorzichtigere regels. De lijst kan als CSV-bestand worden opgeslagen.
- **Alleen met voorbeeldgegevens getest:** niets hiervan is al op een echt Steam-account geprobeerd. Begin met een goedkoop voorwerp.

### Het prijsverloop van de hele markt (2.4.4)
- **‘Prijsverloop van de hele markt’ (standaard uit):** laadt wat elk van de ongeveer 460.000 voorwerpen heeft gekost sinds het bestaat: eerst die van jou, langzaam en zonder je aanmelding. Dat kost ruwweg zes tot zeven weken looptijd en een halve gigabyte; het programma rekent beide uit voordat het begint. Het gaat na elke herstart verder, kan worden gepauzeerd en wacht zolang je inventaris of de marktlijst laadt. Bereik, volgorde, periode, tempo en grootte zijn instelbaar.
- **‘Hoe vaak bijwerken’:** je eigen voorwerpen (elke dag) en de hele markt (elke 7 dagen, eerst 30) hebben nu elk een eigen interval, van dagelijks tot jaarlijks of alleen met de hand. Voordat de hele markt elke dag wordt geladen, waarschuwt het programma met cijfers: ongeveer 14 GB download per maand.
- **Eén keer geladen, gratis aangevuld:** daarna voegt elke update van de marktlijst de nieuwe prijs toe. De marktweergave heeft een kolom van 30 dagen, en een grafiek opent zonder Steam opnieuw te vragen.

### Dubbele ruilkaarten ruilen met vrienden (2.6.5)
- **“Kaarten ruilen” in de inventaris:** het programma vergelijkt je dubbele kaarten met de openbare inventarissen van je vrienden en toont ruilen één tegen één, altijd hetzelfde spel en dezelfde soort. Andere mensen voeg je toe met hun ruillink.
- **Het kijkt alleen:** het programma verstuurt, accepteert of bevestigt nooit een aanbod. Het toont de precieze lijst en opent de ruilpagina van Steam in je browser; je stelt het aanbod zelf samen, verstuurt en bevestigt het. Een bericht voor de chat staat klaar om te kopiëren.
- **“Kaarten ruilen” in de instellingen:** wat ieder mag krijgen, hoeveel exemplaren blijven, glanskaarten, voltooide badges, prijsgrens, overgeslagen spellen en de pauze tussen twee inventarissen. In een smal venster toont de inventaris nu een lijst in plaats van afgesneden tabbladen.

### Een volglijst met prijsalarm voor de Steam-markt (2.6.1)
- **“Volglijst” in de inventaris:** zet er voorwerpen op met een rechtermuisklik, uit je inventaris of de hele markt, of met de link van een marktpagina. Per voorwerp kies je een laagste en hoogste gewenste prijs, een verandering in procenten, de periode en een eigen interval.
- **Het meldt alleen:** het alarm koopt en verkoopt nooit iets en vraagt Steam zonder je aanmelding. Het meldt zich één keer, is weer klaar als de prijs is teruggegaan en komt op de pc en de telefoon. In de stille uren wacht het tot die voorbij zijn.
- **“Prijsalarm” in de instellingen:** hoe vaak het controleert, welke prijs telt, hoeveel controles achter elkaar nodig zijn, herinneringen, stille uren en de pauze tussen twee vragen. Wordt het Steam te veel, dan gaat het vanzelf langzamer.

### De inventaris onthoudt alles (2.3.8)
- **Inhoud en prijzen blijven:** de pagina Inventaris opent meteen met de laatst bekende stand, ook zonder internet of aanmelding. Oude prijzen worden grijs in plaats van te verdwijnen. Er wordt nooit op basis van een oude prijs verkocht; eerst wordt Steam opnieuw gevraagd.
- **‘Prijsverloop’:** rechtsklikken op een voorwerp toont de grafiek met verkochte aantallen; daarnaast zijn er een kolom met de trend over 30 dagen en export als CSV. ‘Waardeverloop’ laat zien wat je inventaris van dag tot dag waard was.
- **‘Hele markt’ (standaard uit):** zet ongeveer 460.000 voorwerpen met prijs en aanbiedingen in de cache en maakt ze doorzoekbaar. Er wordt langzaam en zonder je aanmelding gevraagd, de plek wordt onthouden en pauzeren kan altijd. Alle grenzen zijn instelbaar.

### Een logboek voor de inventaris (2.4.0)
- **Elk item heeft een verloop (standaard uit):** eenmaal aan noteert elke lezing van de inventaris met datum en tijd wat nieuw, weg, meer, minder, duurder of goedkoper is. Geeft Steam de inventaris van een spel niet af, dan telt die niet als weg. De tijd daarvoor is niet in te halen.
- **‘Verloop’:** een nieuwe weergave toont alle veranderingen; ‘Wat er op een dag was’ laat zien wat je op een willekeurige dag had en wat het toen waard was. Rechtsklikken op een item en ‘Aantal en prijs in de tijd’ toont de grafiek, de lijst en de export als CSV.
- **Jij kiest hoe lang:** 3, 7, 14 of 30 dagen, 3 of 6 maanden, 1 jaar, alles of een eigen aantal dagen; voor alle items of voor één item. Bij een kortere tijd wordt gevraagd voordat oudere regels verdwijnen. De inventaris kan elke 24 uur vanzelf worden gelezen, zodat geen dag ontbreekt.
- **Grafieken** van prijzen en waarde bieden nu ook 3, 7 en 14 dagen en 6 maanden.

### De hele inventaris verkopen in je eigen tempo (3.2.5)

- **Jij bepaalt het tempo:** vóór een verkoop vraagt het voorbeeld hoe vaak een item wordt aangeboden: elke 5, 10, 15, 30 of 60 seconden, of elk getal van 2 seconden tot 1 uur (standaard 10). Je ziet meteen hoelang alles duurt en wanneer het klaar is.
- **Zodat Steam Guard het bijhoudt:** als je wilt een langere pauze na een aantal items, wachten zolang te veel aanbiedingen onbevestigd zijn, en zelf de volgorde kiezen (zoals in de lijst, duurste of goedkoopste eerst, spel voor spel). Bevestigen doe je nog steeds zelf, in de Steam-app.
- **Altijd pauzeren:** een balk toont wat is aangeboden, wanneer het volgende item komt en hoelang het nog duurt. Je kunt halverwege pauzeren, doorgaan, stoppen of het tempo wijzigen. Wat al is aangeboden, blijft aangeboden.
- **Android en iPhone:** terwijl de pc verkoopt, toont de startpagina hetzelfde met pauze, stop en tempo. De telefoon start nooit een verkoop en bevestigt er ook geen.

## 🧩 Ontbrekende kaarten kopen (3.2.7)
Rekent uit hoeveel je van elke kaart nog mist tot het gekozen badge-level en opent de Steam-pagina met de juiste aantallen. Op de knop daar druk je zelf; het programma koopt nooit iets.

- **Van elke kaart het juiste aantal:** voor een badge van niveau 5 heb je elke kaart vijf keer nodig. Met 5 van de 10 kaarten zijn dat er vijf van elke ontbrekende en vier van elke kaart die je al hebt. Dubbele kaarten en niveaus die je badge al heeft, gaan eraf.
- **Eén set of veel tegelijk:** kies sets met de hand of neem het voorstel, bijvoorbeeld alleen begonnen sets, alleen spellen vanaf een aantal uren, alleen zoveel sets of alleen tot een budget. Sets met één heel dure kaart kun je overslaan.
- Controleer bij Steam de prijzen en druk daar op de knop. Steam plaatst kooporders en heeft genoeg saldo in je Steam Wallet nodig. Gekochte kaarten kun je een week lang niet verkopen of ruilen. Kooporders die nog openstaan zijn hier niet meegeteld.
- **Waar je het vindt:** de knop ‘Ontbrekende kaarten kopen’ in de inventaris, bij de gratis hulpmiddelen en in het venster *Inventaris, badges en markt*. ‘Bij Steam in het mandje’ opent Steams pagina volledig ingevuld; past niet alles op één pagina, dan volgen de pagina's elkaar op.
- **Ook op Android en iPhone:** ‘Ontbrekende kaarten kopen’ bij de statistieken en op de pagina van de ruilkaarten. De pc rekent, de telefoon opent Steams pagina in de browser, waar je ingelogd moet zijn.
- **Allemaal, niet alleen de eerste tien:** de pc leest nu stap voor stap de prijzen van alle passende sets, of de telefoon nu open is of niet. Hij vraagt langzaam genoeg voor Steam, dus een lange lijst duurt een paar uur. Na een herstart gaat hij verder waar hij was gebleven. (3.9.8)
- **Een oude prijs blijft zichtbaar, met datum:** eerder verdween die na zes uur en werd het weer ‘prijs onbekend’. Het mandje wordt nog steeds nooit met oude prijzen gevuld; de pc vraagt het eerst opnieuw aan Steam. (3.9.8)
- **Je ziet hoe ver het is:** pc en telefoon tonen bijvoorbeeld ‘120 van 507’ en zeggen waarom een prijs nog ontbreekt. (3.9.8)
- **Eerst afmaken wat begonnen is:** de lijst toont nu alleen wat de volgende badge van elke set nog mist, dus 22 kaarten per set worden een handvol. De telling tot het gekozen badgelevel is één tik verwijderd. (4.0.1)
- **Sorteren zoals jij wilt:** minste ontbrekende kaarten, goedkoopste, meest gespeeld of op naam, nu ook op de telefoon. (4.0.1)
- **Wat het oplevert:** de pagina zegt hoeveel badges, en ongeveer hoeveel geld, het volgende Steam-level kost en hoeveel XP alle open sets samen geven. Volledige sets en kaarten die nog gratis kunnen vallen, worden apart geteld. (4.0.1)

## 🏅 Je Steam-level en de goedkoopste weg omhoog (3.3.5)

- **Waar je staat:** het venster “Steam-level” op het tabblad Free Packages toont je level, je XP en hoeveel er nog ontbreken. Het zegt ook waar je XP vandaan komen en wat een hoger level oplevert: meer plek in de vriendenlijst, elke tien levels een nieuwe vitrine en vaker boosterpacks.
- **De goedkoopste weg omhoog:** kies het volgende level, het volgende tiental of een eigen level. Het programma kiest de badges waarvan de ontbrekende kaarten het minst kosten, begint met die je gratis kunt maken met kaarten die je al hebt, en telt de prijs op.
- **Jouw regels:** een prijsgrens voor één badgelevel en een voor alles samen, hoe hoog een badge mag worden, met of zonder foilkaarten. Spellen die je nog kaarten geven blijven erbuiten, tenzij je ze erbij wilt.
- **Er wordt niets vanzelf gekocht:** Steams eigen pagina opent met de ontbrekende kaarten, en daar druk jij op de knop. Vóór de volgende aankoop wordt die set opnieuw gelezen, zodat er niets dubbel wordt gekocht.
- **Ook op Android en iPhone:** de pagina “Steam-level” in de bibliotheek toont level, doel en lijst. Telefoons die de pc mogen bedienen, kunnen hem opnieuw bij Steam laten kijken en goedkopere sets laten zoeken. Op de pc kies je welke telefoons dit zien.
- Nodig zijn je Steam Web API-sleutel en een openbaar profiel, en voor de weg met kaarten ook je aanmelding op de website van Steam. Als je wilt, kijkt het programma regelmatig en meldt het elk nieuw level; standaard staat dat uit.
- **Geen lege lijst zonder een woord meer (3.7.5):** valt er op weg naar het volgende level niets te halen, dan zeggen de desktop-app en de telefoon-app nu waarom en wat helpt, bijvoorbeeld omdat je badges af zijn of omdat games nog gratis kaarten geven. Verbouwt Steam de pagina opnieuw, dan zeggen ze dat ook.

## 🩺 De Steam-controle merkt het als Steam iets verandert (3.3.7)

- **Wat hij doet:** Steam verbouwt zijn pagina's soms zonder iets te zeggen, en dan blijft een lijst in dit programma leeg. Het venster “Steam-check” op het tabblad Free Packages stelt Steam de 26 vragen die het programma anders ook stelt, en toont bij elke vraag of het antwoord klopt en wat het nodig heeft.
- **Hij zegt wat er echt aan de hand is:** Heeft Steam iets veranderd, is je aanmelding verlopen, wordt je Web API-sleutel niet geaccepteerd, is je profiel privé of heeft Steam even een storing? Elke regel heeft uitleg in gewone woorden en wat je kunt doen.
- **Een verslag om te kopiëren:** één knop kopieert het resultaat als tekst, zodat een reparatie meteen op de juiste plek begint. Er staat geen sleutel, geen accountnaam en niets uit je antwoorden in.
- **Vanzelf, als je wilt:** het programma kijkt regelmatig en meldt het als Steam anders antwoordt, en nog eens als het weer werkt. Het meldt pas iets als een tweede controle hetzelfde vindt; een korte hapering blijft stil. Standaard staat dit uit.
- **Ook op Android en iPhone:** de pagina “Steam-check” in de bibliotheek toont elke regel, met bovenaan wat aandacht nodig heeft. Telefoons die de pc mogen bedienen, kunnen een controle starten. Op de pc kies je welke telefoons dit zien.
- Hij leest alleen: er wordt niets gekocht, verkocht of veranderd. Vragen die je sleutel of je aanmelding nodig hebben, vervallen als die er niet zijn, en je kunt elke vraag uitzetten.

## 💖 Verlanglijst en koopjesalarm (0.7.5)
*Verlanglijst …* op het tabblad Free Packages: je verlanglijst met prijzen van vandaag, kortingen en einde van de actie. Het **koopjesalarm** kijkt elke N uur (`wishlist_check_hours`) en schrijft een logregel als een game je minimale korting (`wishlist_min_discount`, standaard 50 %) of prijsgrens (`wishlist_max_price`) haalt. Elke prijs wordt één keer gemeld.

### Wensprijzen voor je verlanglijst (3.3.3)

- **Zeg wat het mag kosten:** elk spel op je verlanglijst kan een eigen prijs krijgen, een minimale korting of “alleen voor de laagste prijs”. Is dat bereikt, dan hoor je het. Alle andere spellen volgen je algemene regels, en losse spellen kun je dempen.
- **Is het echt goedkoop?** De lijst toont de laagste prijs naast die van vandaag. Met je eigen gratis IsThereAnyDeal-sleutel is dat de laagste prijs die Steam ooit vroeg; zonder gebruikt het programma de prijzen die het zelf heeft gezien.
- **Eén keer gemeld, en op tijd:** een melding op de pc, op de telefoon en desgewenst op Discord en dergelijke, elke aanbieding één keer. Als je wilt, krijg je ook een herinnering een paar uur voor het einde. Tot nu toe was er alleen een regel in het logboek. Het programma koopt nooit iets.
- **Ook op Android en iPhone:** de pagina “Verlanglijst en aanbiedingsalarm” in de bibliotheek toont prijzen, laagste prijzen en het einde van aanbiedingen, met zoeken en filters. Telefoons die de pc mogen bedienen, kunnen daar wensprijzen instellen. Op de pc kies je welke telefoons de lijst zien, en de telefoon bewaart niets.

## 📅 Releasekalender (2.8.1)
Toont wanneer de games op je Steam-verlanglijst uitkomen en waarschuwt je vooraf. Van sommige games noemt Steam de precieze dag, van andere alleen de maand, het kwartaal of het jaar; die staan onder de maand, want de kalender verzint nooit een dag. Aanmelden is niet nodig, maar de verlanglijst moet openbaar zijn of er moet een Web API-sleutel zijn ingevuld.

- **Je verlanglijst als kalender:** *Gratis pakketten → Releasekalender* toont elke game met plaatje op de dag dat hij uitkomt, maand voor maand of als lijst met aftelling. Eén klik opent de winkelpagina.
- **Meldt zich op tijd:** je krijgt een bericht op de dag ervoor, als een game uit is, als een datum bekend wordt en als die verschuift. Op de pc, op de telefoon en desgewenst op Discord en dergelijke. Losse games kun je dempen.
- **Verzint nooit een dag:** noemt Steam alleen een maand, kwartaal of jaar, dan staat de game onder de maand en niet op een verzonnen datum.
- **Om mee te nemen:** alle exacte dagen zijn op te slaan als kalenderbestand voor Google Agenda, Outlook of de telefoon. Inloggen hoeft niet, maar de verlanglijst moet openbaar zijn of er moet een Web API-sleutel zijn ingevuld.

## 📰 Nieuws over je games (3.2.4)
Patchnotes en nieuws van de makers van je games, zoals Steam ze publiceert. Aanmelden en een sleutel zijn niet nodig. Steam wordt game voor game gevraagd: vaak over wat je speelt, zelden over de rest.

- **Eén lijst voor al je games:** de knop ‘Nieuws over je games’ op de pagina *Statistieken* toont patchnotes en aankondigingen van de games die je hebt, het nieuwste eerst. Alleen patchnotes, alleen ongelezen, alleen games met een ster, of met een zoekveld. Je leest de tekst direct in de app, in jouw taal als de makers hem vertaald hebben. Rechtsklikken op een lopende game opent het eigen nieuws daarvan.
- **Geeft een seintje als je wilt:** geef je favoriete games een ster en je krijgt een melding zodra er iets nieuws is, op de pc, op de telefoon en, als je wilt, op Discord en dergelijke. Meerdere berichten worden in één melding verzameld.
- **Zuinig met Steam:** zonder aanmelding en zonder sleutel. De app vraagt game voor game, hooguit 240 keer per uur: vaak voor wat je speelt, zelden voor de rest. Bij een grote bibliotheek duurt het een tot twee dagen tot elke game één keer aan de beurt was. Hoe vaak en voor welke games is in te stellen.
- **Android en iPhone:** dezelfde lijst open je vanaf de pagina *Bibliotheek* van de app, en elke gamepagina leidt naar het eigen nieuws. Wat je op het ene apparaat leest, is overal gelezen.

## 🔑 Keys activeren (0.7.4)
Plak veel Steam-keys tegelijk; het programma activeert ze één voor één en houdt rekening met Steams limiet. De resultatenlijst (`keys_redeemed.json`) bewaart keys alleen **gemaskeerd**.

## 💾 Savegames (0.7.8)
Toont elke game met Steam Cloud-saves op deze pc. Maak een back-up van gekozen of alle games als ZIP, bewaar de nieuwste N per game (`savegame_keep`) en zet elke back-up terug. Vóór elk terugzetten worden de huidige bestanden eerst geback-upt. Naar een andere pc: kopieer de back-upmap, kies die daar, zet terug.

**Savegames buiten Steam Cloud (1.3.9):** met de Ludusavi-database (open manifest, op verzoek gedownload, in de cache, wekelijks via ETag bijgewerkt) vindt het venster ook saves in AppData, Documenten, de spelmap en het register. Elke locatie wordt overdraagbaar opgeslagen (`<winAppData>/…`). Opties: games, locaties, andere systemen, Proton, register, veiligheidsremmen – basisweergave plus „Geavanceerd”. Licentie: Ludusavi Manifest MIT, gegevens PCGamingWiki CC BY-NC-SA 3.0.

**Savegame-editor (1.4.1):** *✏ Savegame bewerken…* opent de savebestanden van het gekozen spel en wijzigt losse waarden: JSON, INI/CFG, XML, plist, SQLite, Unity-PlayerPrefs in het register en gzip/zlib-saves in hun eigen formaat, de rest als hex (zoeken naar getallen en tekst, bytes wijzigen). Alleen gewijzigde waarden worden geschreven, de rest blijft byte voor byte. Vóór elke keer opslaan wordt het bestand gekopieerd naar `savegames/editor/<AppID>/` (*Ongedaan maken* zet het terug); heeft het spel het bestand intussen gewijzigd, dan wordt er niets geschreven. Sluit eerst het spel. 22 opties (`save_editor_*`).

**Nieuw hoofdtabblad *💾 Savegames* (1.4.7):** elk spel uit je bibliotheek in één lijst, met daarnaast de savegames die op deze pc gevonden zijn (Steam Cloud-mappen en Ludusavi-locaties): bron, bestanden, grootte, laatste wijziging en de back-ups tot nu toe. Zoek op naam of AppID, toon alle spellen, alleen met of alleen zonder savegame, en sorteer op naam, laatste wijziging, grootte of AppID – wat er ook idlet. *✏ Savegame bewerken…*, *💾 Nu back-uppen*, *📂 Map openen* en *Locaties tonen* werken op het gekozen spel; *📄 Willekeurig bestand openen…* opent een savegame die de zoekfunctie niet vond. Voorheen zat de editor vier klikken diep onder *Instellingen → Extra's → Savegames*. *✏ Savegame bewerken…* opent de editor direct voor dat spel, *🗂 Savegames …* opent het back-upvenster met het spel al geselecteerd. automatisch zoeken bij het openen van het tabblad, ook savegames van spellen buiten de bibliotheek tonen, back-ups tonen en wat een dubbelklik doet (bewerken, locaties, map, back-up). Opgeslagen in `config.json` (`savetab_*`).

**Savegames in gewone taal, cheatmenu en mods (1.5.7):**
- **Geld in plaats van wartaal:** geld, ervaring, koekjes of orbs staan er als gewone waarden, met snelknoppen (+1.000.000, ×10, Max) en kant-en-klare cheats zoals ‘alles repareren’ of ‘alle vaardigheden’. Eerste games: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheats & gewone taal:** deze nieuwe knop op het tabblad Savegames toont ook de codes, consoleopdrachten en startopties van de games zelf (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 games in totaal) en zet een voltooide savegame op zijn plaats (Tomb Raider 2013, Just Cause 2).
- **Mods uit hun eigen GitHub-repository:** met één klik geïnstalleerd, bijgewerkt en verwijderd, als eerste het Buckshot Mod Menu. Een setup start alleen als de controlesom klopt met die van GitHub.
- **Alleen offline:** onlinegames en games met anti-cheat blijven vergrendeld. Elke savegame wordt vóór een wijziging gekopieerd en daarna opnieuw gelezen. De truckwaarden zijn met echte savegames gecontroleerd, maar nog niet in de draaiende game. Opties: `cheats_*` in `config.json`, ook eigen gamebeschrijvingen.

**Savegames van spellen die niet van Steam zijn, veiliger register (2.5.5):**
- **Spellen die niet van Steam zijn:** Het tabblad met savegames vindt nu ook die van spellen die je zelf aan Steam hebt toegevoegd en van spellen in mappen die je opgeeft. Het zoekt ze op in de Ludusavi-database (ongeveer 2.700 spellen die niet op Steam staan, plus spellen die ook elders bestaan).
- **Eigen spellen:** Voor alles wat geen enkele lijst kent, voer je een naam in en kies je de mappen of bestanden. Back-ups maken en terugzetten werkt zoals bij elk ander spel. Hele schijven en mappen zoals Documenten worden geweigerd.
- **Register veilig terugzetten:** Vóór het terugzetten worden nu ook de huidige registersleutels geback-upt, en de vraag noemt de sleutels. Alleen sleutels die de database aan dit spel toewijst, worden geschreven; al het andere in een back-up blijft buiten. Is een deel van de back-up beschadigd, dan verandert er helemaal niets.
- **Geen halve waarden meer:** Unity-spellen bewaren sommige getallen in een ongewone vorm die back-ups vroeger doormidden sneden. Ze blijven nu byte voor byte behouden. Nieuwe opties: ook sleutels voor alle gebruikers, nieuwere waarden houden of precies terugzetten, maximale grootte. Registersavegames van spellen die op Linux via Proton draaien, zijn nog niet inbegrepen.

### Savegames maken vanzelf een back-up (3.3.4)

- **Spelen, stoppen, veilig:** als je stopt met een spel, kopieert het programma de savegames. Eerst vergelijkt het ze met de laatste back-up, zodat er niets dubbel wordt gekopieerd als er niets is veranderd.
- **Het ruimt zelf op:** per spel blijven vijf automatische back-ups staan, of zoveel als je wilt. Je kunt ook een maximale leeftijd en een limiet voor de ruimte instellen. De nieuwste blijft altijd, en back-ups die je zelf hebt gemaakt worden hierdoor nooit verwijderd.
- **Jouw regels:** alle spellen, alleen sommige of alle behalve sommige. Als je wilt, komt er ook een back-up als een spel start of om de paar minuten terwijl je speelt. De knop “Back-up maken van wat veranderd is” doet het meteen voor alle spellen. Je hoort er alleen iets van als er iets misgaat, na elke back-up of nooit.
- **Ook op Android en iPhone:** de pagina “Savegames” in de bibliotheek laat zien welke spellen back-ups hebben, van wanneer en hoe groot. Telefoons die de pc mogen bedienen, kunnen daar een back-up starten. Er gaat nooit een bestand naar de telefoon, en terugzetten kan alleen op de pc.
- Het werkt zolang het programma draait, voor spellen die je via Steam start. Op een Mac zegt Steam niet welk spel draait, dus daar werkt alleen de knop. Standaard staat het uit; je zet het aan in de instellingen.

## 💽 Schijfruimte en installaties (0.7.6)
Elke Steam-bibliotheekmap met vrije ruimte, elke geïnstalleerde game op grootte en laatst gespeeld, *Map openen*, *Verwijderen in Steam*. **Restanten** (shader-cache, workshopbestanden, afgebroken downloads van verdwenen games) gaan alleen naar de **prullenbak** – nooit definitief verwijderd, nooit een gamemap.

### Welke games weg kunnen als een schijf vol is (3.4.0)

- **Idlen is geen spelen:** Steam schrijft bij elke geïdlede game “laatst gespeeld: vandaag”. Het programma trekt zijn eigen idlen er eerst af, zodat je ziet wat je echt al jaren niet hebt aangeraakt.
- **Alleen zoveel als nodig:** jij zegt hoeveel GB vrij moet zijn. Het programma markeert daarvoor net genoeg games, eerst grote die je lang niet hebt gespeeld, en telt daarvoor mee wat Steam vergeten is te verwijderen.
- **Steam verwijdert:** jij kiest, Steam vraagt het per game nog een keer. De lijst laat zien welke games een savegame-back-up hebben, en één knop maakt eerst de ontbrekende. Om te idlen hoeft een game niet geïnstalleerd te zijn.
- **Jouw regels:** waarschuwen onder een aantal GB of een deel van de schijf; eerst de grootste, de langst niet gespeelde of de minst gespeelde; recent gespeelde, nieuwe en veel gespeelde games blijven; losse games en schijven kun je voorgoed overslaan.
- **Ook op Android en iPhone:** de pagina “Ruimte maken” in de bibliotheek toont elke schijf en dezelfde lijst. Telefoons die de pc mogen bedienen, kunnen een game beschermen. Vanaf de telefoon kun je niets verwijderen.
- De lijst staat in het venster “Installatie en schijfruimte” op het tabblad “Ruimte maken”. De melding over een bijna volle schijf staat uit tot je hem aanzet onder “Ruimte maken op volle schijven” in de instellingen. Alleen idlen dat dit programma heeft genoteerd, kan worden afgetrokken.

## 🗂 Collecties opruimen (0.8.0, optioneel)
Maakt extra Steam-collecties volgens regels die je aanvinkt: genre, speeltijdgroepen, geïnstalleerd, gratis licenties, 100 % prestaties. **Standaard gebeurt er niets.** Je eigen collecties worden nooit aangeraakt – het programma schrijft alleen collecties met zijn eigen voorvoegsel (`SIA · `). Steam moet gesloten zijn; eerst wordt een back-up gemaakt, *Back-up terugzetten* maakt het ongedaan.

### Collecties die zichzelf vullen met regels (1.5.3)
- **“Alle demo's”, “alles met 100 % achievements”, “alles vanaf 90 % beoordeling”:** in *🏷 Collecties opruimen* houdt elke regel één Steam-collectie gevuld – of één per genre, hoofdtag, beoordeling, soort, releasejaar of ontwikkelaar.
- **Sjablonen en regeleditor:** 16 kant-en-klare regels onder *Uit sjabloon*, of eigen regels uit 28 voorwaarden (soort, genre, tags, beoordeling, achievements, speeltijd, prijs, Steam Deck, eigen collecties …), gekoppeld met “alle” of “minstens één”. Minimale grootte, “alleen de beste 20” en uitzonderingen staan onder *Geavanceerd*; hoeveel games passen, zie je live.
- **Niets zonder voorbeeld en back-up:** het voorbeeld noemt elke game die erbij komt (＋) of eruit gaat (−), alleen gewijzigde collecties worden geschreven en de back-up wordt eerst met het origineel vergeleken. Zolang storegegevens ontbreken, is schrijven geblokkeerd. Je eigen collecties worden nooit aangeraakt.
- **In de collectieregels (1.9.0):** uitspeeltijd, het deel dat je al gespeeld hebt, dagen sinds je laatst speelde en ProtonDB zijn nieuwe voorwaarden, dus “geverifieerd voor Steam Deck en onder 10 uur” is één regel. Nieuwe sjablonen zijn onder andere *Gemeesterd* (100 % achievements en langer gespeeld dan uitspelen duurt) en *Gestopt* (begonnen, niet af en maandenlang niet aangeraakt). ProtonDB wordt spel voor spel gevraagd, en alleen voor spellen die aan alle andere voorwaarden voldoen. Antwoorden blijven bewaard. Zolang een score ontbreekt, is het schrijven van collecties geblokkeerd, zodat er geen spel per ongeluk uitvalt. Uitspeeltijden komen van IGDB met je eigen gratis sleutel of uit tijden die je zelf hebt ingevuld.

## 🧹 Steam-restanten
Verwijdert lege `shadercache`-mappen en verweesde registersleutels van verwijderde games (standaard aan, `cleanup_steam_leftovers`). Knoppen *Steam-restanten nu opruimen* en *Steam herstarten*.

## 👥 Steam-accounts (1.5.9)
- **Eén klik in plaats van inloggen:** *Instellingen → Steam-accounts* toont de accounts die Steam op deze pc al onthoudt. Het programma stopt wat er loopt, sluit Steam, stelt het andere account in en start Steam opnieuw. Wachtwoorden worden nooit gelezen, gevraagd of opgeslagen.
- **Elk account houdt zijn eigen spullen:** voltooide games, geschiedenis van Free Packages, instellingen voor speeltijd en achievements, uitsluitingen, Web API-sleutel en winkellogin horen bij één account en komen ermee terug. Jij kiest wat gescheiden blijft. Wisselt het ene programma, dan volgt het andere.
- **Er gaat niets verloren:** de twee Steam-instellingen worden vóór elke wissel geback-upt en bij een fout teruggezet, een door een crash onderbroken wissel wordt bij de volgende start afgemaakt, en daarna controleert het programma wie er echt is ingelogd.
- **Na de wissel** start er standaard niets; als je wilt wat er eerder liep of wat het laatst op dat account liep. Onder *Geavanceerd*: wachttijden, aantal back-ups, offlinemodus, Steam geminimaliseerd starten, inlognamen tonen (`account_*` in `config.json`).
- Account toevoegen: kies in Steam “Van account wisselen” (niet “Afmelden”), meld je één keer aan en vink “Mij onthouden” aan.

## 🎪 Steam-evenementen (1.6.2)
- **Wat loopt er en wat staat nog open:** *Instellingen → Steam-evenementen* toont de huidige Steam-uitverkoop, hoeveel van de gratis items je al hebt, wat er vandaag is gedaan en de data van de volgende uitverkopen, festivals en Next Fest.
- **Eerst alleen een herinnering:** standaard laat het programma het je alleen weten, op deze pc en op de telefoon, en elk bericht komt één keer. Als je het toestaat, loopt het elke dag je ontdekkingslijst door, maar alleen zolang de uitverkoop er iets voor geeft en met een pauze na elk spel. Ook de gratis sticker van de dag neemt het mee, als die er is.
- **Nooit geld, punten of stemmen:** er wordt niets gekocht, er worden geen punten uitgegeven en je stem bij de Steam Awards blijft van jou. Spellen uit de lijst gelden daarna als bekeken. Verandert Steam iets, dan zegt het programma dat en stopt het in plaats van te gokken.
- **Veel opties** onder *Geavanceerd*: welke lijst, hoeveel per dag, pauze, tijdstip, welke berichten, hoeveel dagen vooraf (`event_*` in `config.json`). Beide programma's delen de voortgang, niets gebeurt dubbel. Getest met een nagebootste Steam; de stappen met login hebben nog niet op een echt account gedraaid.
- De telefoon heeft app-versie 1.6.2 nodig en toont het bericht in de taal van het pc-programma. De hulp werkt in de vensters van beide programma's, niet in de servermodus.

## 📸 Screenshots en Workshop-bestanden in één venster (1.6.3)
- **Alle screenshots op deze pc:** per spel gesorteerd, met voorbeeld, zoeken, filters en grootte. De spelnamen komen van je pc, dus het werkt ook offline.
- **Verwijderen met vangnet:** Steam moet gesloten zijn, het programma vraagt eerst en elke afbeelding gaat in een back-up-ZIP. Eén klik haalt alles terug, ook de vermelding in de lijst van Steam.
- **Exporteren en toevoegen:** bewaar afbeeldingen als ZIP of map met leesbare namen, of zet je eigen PNG- en JPG-afbeeldingen in de screenshotlijst van Steam. Het programma uploadt en publiceert niets, dat doe je zelf in Steam.
- **Workshop:** elk gedownload item met naam, grootte en toestand: actueel, nieuwere versie wacht, ontbreekt, uit de Workshop verwijderd. Resten van spellen die niet meer geïnstalleerd zijn gaan na een vraag naar de prullenbak.
- **Opties:** `shots_*` en `workshop_*` in `config.json`. Tot nu toe alleen getest met verzonnen Steam-mappen, niet met een echte.

### Screenshots komen vanzelf in je eigen map terecht (3.3.8)

- **Druk op F12, speel verder, vind hem terug:** Steam verstopt screenshots in mappen met alleen nummers als naam. Als je stopt met spelen, zet het programma van elke nieuwe een kopie in jouw map, met een leesbare naam zoals ‘Half-Life 2 2026-12-28 21-04-10.jpg’ en één map per game.
- **Meteen een back-up in je cloud:** kies een map die Proton Drive, OneDrive of een andere dienst synchroniseert, dan komen de afbeeldingen daar ook terecht. Het programma zelf uploadt niets.
- **Je originelen blijven zoals ze zijn:** de map van Steam wordt alleen gelezen en in jouw map wordt nooit iets verwijderd of vervangen. Een afbeelding die er al is, wordt niet dubbel gekopieerd, en een kopie die je weggooit komt niet terug.
- **Jouw regels:** alle games, alleen sommige of alle behalve sommige; gesorteerd per game, jaar of maand; ook de afbeeldingen die je al hebt, of alleen nieuwe. Het programma laat ruimte vrij op de schijf, standaard 1000 MB, en meldt zich alleen als er iets misgaat.
- **Ook op Android en iPhone:** de pagina ‘Screenshots’ in de bibliotheek toont hoeveel afbeeldingen elke game heeft en hoeveel daarvan gekopieerd zijn. Telefoons die de pc mogen bedienen, kunnen nieuwe laten kopiëren. Kleine voorbeelden op de telefoon staan uit tot je ze op de pc toestaat, want op screenshots kunnen chats of namen te zien zijn.
- Het werkt zolang het programma draait en staat uit tot je het aanzet, onder ‘Screenshots automatisch kopiëren’ in de instellingen of in het venster ‘Screenshots en Workshop’. Afbeeldingen van verborgen games blijven erbuiten, tenzij je ze wilt.

## 🖼️ Afbeeldingen van de hele Steam-winkel vooraf (1.7.4)
- **De hele winkel op je schijf:** een optie in de instellingen laadt de afbeeldingen van alle pagina's in de Steam-winkel in één bestand. Zoeken in de winkel en Free Packages tonen hun afbeeldingen dan meteen, ook zonder internet. Standaard uit.
- **Je kent de grootte voordat je begint:** het programma laadt een paar echte afbeeldingen en zegt hoeveel ruimte en tijd de rest nodig heeft. Gemeten in december 2026 voor de hele winkel: ongeveer 12 GB in normale grootte, 3 GB klein, 25 GB groot, enkele uren op de achtergrond.
- **Jij kiest:** de hele winkel, alleen je bibliotheek of alleen je verlanglijst; games, DLC's, demo's en meer; grootte, map, limiet in GB, snelheid en tijdstip (`spic_*`). Het pauzeert terwijl je zelf speelt.
- **Stoppen en verdergaan:** pauzeer wanneer je wilt, na een herstart gaat het verder waar het gebleven was. Beide programma's delen het bestand en laden nooit twee keer dezelfde afbeelding. Voor het verwijderen wordt altijd gevraagd.
- **Meer geheugen voor afbeeldingen:** 256 MB in plaats van 64, tot 8 GB (`qt_pic_memory_mb`).

## 🗃️ Jaaroverzicht (1.9.8)
- **Het personeelsdossier van je pc:** de knop *Jaaroverzicht* op de statistiekpagina opent een dossier met vijf bladen: Prikkaart, Diensten, Taken, Eervol, Getuigschrift. Elk blad kan als afbeelding worden opgeslagen.
- **Alleen wat bewezen is:** het telt vastgelegde sessies en de ontgrendeltijden van Steam, schat niets en vermeldt vanaf welke dag er gegevens zijn. Bij de eerste start leest het oudere sessies uit het eigen logboek van het programma. Bij meerdere Steam-accounts slaat het dat over, omdat het logboek niet zegt van wie een sessie was.
- **Beide programma's schrijven mee:** welk spel wanneer draaide en wanneer een gratis pakket is opgehaald, blijft nu voorgoed bewaard in één klein bestand per jaar in de gegevensmap (`play_history_2026.json`). Het blijft op je computer.
- **Zes opties:** bijvoorbeeld het aantal spellen op de lijst, spelnamen verbergen of nuchtere zinnen in plaats van de knipoog.

**Steam Replay (2.6.8)**

- **Een zesde pagina, ‘Steam Replay’:** het jaaroverzicht toont nu ook wat Steam zelf heeft geteld: uren, games, achievements, dagen op rij, uren per maand en de meest gespeelde games, naast wat de app heeft vastgelegd.
- **Niets geschat:** Steam telt van 1 januari tot en met 14 december op al je apparaten, de app alleen wat hij op deze pc heeft gestart. Dat staat ook op de pagina. Geeft Steam geen cijfers, dan staat er waarom, en een knop opent de Replay op de pagina van Steam.
- **Eerlijk gezegd:** het uitlezen is getest met echte openbare Replays. Een privé-Replay heeft je Steam-aanmelding of je Web API-sleutel nodig; dat is tot nu toe alleen met een nagebouwde Steam getest.

## 🏆 Een prijzenkast met je zeldzaamste prestaties (3.4.3)

- **De zeldzaamste eerst:** Steam laat alleen per game zien hoe zeldzaam een prestatie is. ‘Prijzenkast’ zet de ontgrendelde prestaties van je hele bibliotheek in één lijst, met het deel van de spelers dat elke prestatie heeft.
- **Punten:** hoe zeldzamer, hoe meer: 1 punt voor wat iedereen heeft, 100 punten bij 1 %, 1000 punten bij 0,1 % en lager. Je ziet ook hoeveel je er hebt tot 1 %, 5 %, 10 %, 25 % en 100 %.
- **Drie lijsten:** de prestaties, de games met hun punten en hun zeldzaamste, en wat er het laatst bij kwam. Je kunt erin zoeken en ze als CSV-tabel opslaan.
- **Zonder hulp van dit programma, als je wilt:** de schakelaar ‘Alleen games zonder hulp van dit programma’ laat elke game weg waarin de prestatiemodus liep. Wat overblijft heb je echt zelf verdiend.
- **Een melding bij een zeldzame, als je wilt:** je kiest vanaf hoeveel procent, en of het voor alle games geldt of alleen voor die zonder hulp. Hij staat uit tot je hem aanzet.
- **Ook op Android en iPhone:** de pagina ‘Prijzenkast’ in de bibliotheek toont dezelfde lijsten en de schakelaar. De telefoon slaat er niets van op.
- Je opent hem met de knop ‘Prijzenkast’ op de pagina ‘Statistieken’. Hij heeft je Web API-sleutel nodig, en ‘Gamedetails’ moet openbaar zijn op Steam. Een grote bibliotheek wordt stukje bij beetje met pauzes opgevraagd, later alleen nog games met nieuwe prestaties. Losse games en games met duizenden prestaties kun je weglaten.

## 📚 De stapel der schaamte wegwerken (3.4.4)

- **Wat er nog wacht:** ‘Stapel der schaamte’ verdeelt je hele bibliotheek in deze groepen: Nooit aangeraakt, Speel ik nu, Blijven liggen, Uitgespeeld, Volledig beheerst, Opgegeven, Eindigt nooit.
- **Alleen wat je echt hebt gespeeld telt:** idlen gaat eraf, en achievements die dit programma ontgrendelde tellen niet. Een game met 100 % die niemand ooit speelde, blijft op de stapel.
- **Wat je nu kunt uitspelen:** de games in de volgorde die jij kiest, elk met de resterende tijd. Je ziet ook hoeveel uur de hele stapel kost en wanneer hij in jouw tempo weg is.
- **Jouw woord telt:** je kunt de staat en de speelduur van een game zelf instellen, losse games weglaten en de lijsten als CSV-tabel opslaan.
- **Meldingen alleen als je wilt:** als je een game hebt uitgespeeld, en eens per week of maand hoe het met de stapel gaat. Beide staan uit tot je ze aanzet.
- **Ook op Android en iPhone:** de pagina ‘Stapel der schaamte’ in de bibliotheek toont dezelfde lijsten. Een telefoon die mag bedienen, kan ook de staat van een game instellen. De telefoon bewaart er niets van.
- Je opent hem met de knop ‘Stapel der schaamte’ op de pagina ‘Statistieken’. Steam wordt hiervoor niets gevraagd. De speelduren komen van IGDB met je eigen gratis sleutel, of van jou; ook zonder zie je wat je nooit hebt aangeraakt.

## 📥 De downloads van Steam in één oogopslag (3.4.6)

- **Wat er downloadt, wat wacht en waarom:** ‘Steam-downloads’ toont elke game die niet bij is met de voortgang, de snelheid en de resterende tijd, en houdt een lijst bij van wat klaar is.
- **Idlen houdt je updates niet meer tegen:** tenzij je het in Steam toestaat, downloadt het niet terwijl er een game draait, en voor Steam draait een geïdlede game. Met ‘Idlen maakt plaats voor downloads’ pauzeren speeltijd, achievements en kaarten tot alles is gedownload en gaan ze daarna vanzelf verder. Het staat uit tot je het aanzet; de knop ‘Nu plaatsmaken’ doet het één keer.
- **De pc blijft ervoor wakker:** hij gaat niet slapen voordat Steam klaar is. Wat er daarna gebeurt, bepaal je onder ‘Slaapstand pc’; als je wilt, kunnen ook alleen downloads hem uitzetten.
- **Meldingen alleen als je wilt:** voor elke game die klaar is of één keer als alles er is, en als Steam een download tegenhoudt.
- **Ook op Android en iPhone:** de pagina ‘Steam-downloads’ in de bibliotheek toont hetzelfde. Een telefoon die mag bedienen kan het idlen plaats laten maken of verder laten gaan. De telefoon slaat er niets van op.
- Je opent het met de knop ‘Steam-downloads’ op de pagina ‘Statistieken’. De bestanden van Steam worden alleen gelezen, de instellingen nooit veranderd, en online wordt Steam er niets voor gevraagd. Hoe goed het bijblijft, hangt af van hoe vaak Steam die bestanden schrijft.

## 🪦 Zien welke van je games niet meer te koop zijn (3.4.7)

- **Wat uit de winkel is verdwenen:** ‘Niet meer te koop’ toont de games uit je bibliotheek die Steam niet meer verkoopt, in drie groepen: Niet meer verkocht, Winkelpagina weg, Niet in jouw land. Je houdt ze en kunt blijven spelen.
- **Sinds wanneer:** Steam zegt niet wanneer een game verdween. Daarom kijkt het programma één keer per dag vanzelf en noteert het de dag. Bij alles wat al voor de eerste keer kijken weg was, staat ‘voor’ die dag.
- **Geen vals alarm:** een game telt pas als hij 12 uur later bij een tweede keer kijken nog steeds ontbreekt. Beweert de winkel dat ineens de meeste van je games weg zijn, dan wordt er niets genoteerd.
- **Meldingen alleen als je wilt:** als een game verdwijnt, of ook als er een terugkomt. Je verlanglijst kan ook in de gaten worden gehouden, want wat daar verdwijnt, kun je niet meer bij Steam kopen. Beide staan uit tot je ze aanzet.
- **Ook op Android en iPhone:** de pagina ‘Niet meer te koop’ in de bibliotheek toont dezelfde lijst. De telefoon bewaart er niets van.
- Je opent hem met de knop ‘Niet meer te koop’ op de pagina ‘Statistieken’. Het kost één vraag aan Steam per 200 games, zonder sleutel en zonder aanmelding. Demo's, testversies en hulpprogramma's blijven weg, tenzij je ze wilt zien. De lijst is op te slaan als CSV-tabel.

## 🧩 Zien welke DLC's je games missen en wat ze kosten (3.4.9)

- **Wat er ontbreekt:** ‘DLC's van je games’ toont de DLC's van je games die niet op je account staan, met de prijs van vandaag, de korting en de dag waarop de aanbieding afloopt. Je kunt wisselen tussen: Alle ontbrekende, In de aanbieding, Gratis, Nieuw, Games.
- **Hoe compleet elke game is:** bij de games zie je hoeveel van hun DLC's je hebt en wat de ontbrekende samen kosten, vandaag en zonder korting.
- **Er wordt niet gegokt:** wat van jou is, staat in Steams licentielijst op deze pc. Ontbreekt die, dan zegt de pagina dat in plaats van alles als ontbrekend te tonen.
- **Meldingen alleen als je wilt:** wanneer er een nieuwe DLC voor een van je games uitkomt of er een in de aanbieding is, vanaf een korting en tot een prijs naar keuze. Elke aanbieding wordt één keer gemeld. Uit totdat je het aanzet.
- **Ook op Android en iPhone:** de pagina ‘DLC's van je games’ in de bibliotheek toont dezelfde lijsten. De telefoon slaat er niets van op.
- Je opent het met de knop ‘DLC's van je games’ op de pagina ‘Statistieken’. Het kost één vraag aan Steam per 200 games en per 200 DLC's, zonder sleutel en zonder aanmelding. Het programma koopt nooit iets: dubbelklikken opent alleen de winkelpagina. De lijsten zijn als CSV-tabel op te slaan.

## 🚀 De opstartopties van al je games zien, wijzigen en terughalen (3.5.0)

- **Alles in één lijst:** Steam verstopt opstartopties zoals `-novid` in de eigenschappen van elke game apart. “Opstartopties” toont ze voor je hele bibliotheek, met een zoekveld en als CSV-tabel.
- **Alleen gewijzigd als Steam dicht is:** Steam schrijft zijn bestand zelf bij het afsluiten en zou elke wijziging ongedaan maken. Daarom wacht een wijziging en wordt ze geschreven zodra Steam dicht is. Het programma sluit Steam daar nooit voor af en maakt eerst een kopie van het bestand.
- **Er gaat niets meer verloren:** opstartopties staan niet in de Steam Cloud. Verdwijnen ze van deze pc, bijvoorbeeld na een nieuwe installatie van Steam, dan zet “Verloren opties terughalen” ze terug. Het programma noteert elke wijziging met de dag.
- **Veel games tegelijk:** kies meerdere games om iets toe te voegen, iets weg te halen of een eigen sjabloon te gebruiken. Wat op een vergissing lijkt, wordt gemarkeerd: een open aanhalingsteken, een dubbel woord, een ontbrekende `%command%`.
- **Op Android en iPhone alleen om te lezen:** een opstartoptie kan elk programma starten, dus geen telefoon kan er een wijzigen. De pc maakt wachtwoorden en sleutels zwart voordat hij ze verstuurt.
- Je opent het met de knop “Opstartopties” op de pagina “Statistieken”. Steam wordt niets gevraagd, alles gebeurt in één bestand op deze pc.

## 👥 Hoeveel mensen jouw games nu spelen (3.5.2)

- **Een blik in elke lobby:** “Spelersaantallen” toont voor je hele bibliotheek hoeveel mensen elke game op dit moment open hebben, met zoeken, een filter en als CSV-tabel.
- **Van druk tot uitgestorven:** elke game laat zien hoe levend hij is. Games zonder één levende ziel zijn gemarkeerd, en ook die waarin jouw pc de hele community is. Telt Steam een game niet, dan staat dat er in plaats van een nul.
- **Wat gebruikelijk is:** Steam noemt alleen het huidige aantal. Daarom noteert het programma het beste aantal van elke dag en laat het na drie dagen zien of er meer of minder mensen spelen dan anders, plus het hoogste aantal dat het heeft gezien.
- **Als een game wakker wordt of in slaap valt:** als je wilt krijg je een melding, op de pc, de telefoon of Discord. Die telt pas als een tweede blik uren later hetzelfde zegt, want om vier uur 's nachts is elke game stil. Standaard uit.
- **Op Android en iPhone:** dezelfde lijst met zoeken en filter, ook in de demo. Verborgen games blijven erbuiten.
- Je opent het met de knop “Spelersaantallen” op de pagina “Statistieken”. Er is geen sleutel of aanmelding nodig. Steam antwoordt per vraag voor één game, dus een grote bibliotheek wordt in kleine porties over de dag verdeeld opgevraagd; hoe vaak en hoe snel bepaal jij.

## ☁️ De savegames in je Steam Cloud bekijken en naar je pc kopiëren (3.5.3)

- **Een blik in de wolk:** “Savegames in de Steam Cloud” toont van welke games Steam bestanden van jou bewaart, hoeveel en hoe groot, ook van games die niet geïnstalleerd zijn. Met zoeken, een filter en als CSV-tabel, en per game de lijst van bestanden.
- **Kopieën thuis:** één knop zet kopieën in een map op je pc, elke game in zijn eigen map. Daarna worden alleen nieuwe en gewijzigde bestanden opgehaald. Als je wilt doet het programma dat vanzelf; standaard staat dat uit.
- **Oudere versies blijven:** als een savegame verandert, worden je eerdere kopieën bewaard, standaard drie per bestand. Wat uit de cloud verdwijnt, blijft op je pc.
- **Er wordt alleen gelezen:** in de cloud wordt niets gewijzigd, verwijderd of geüpload. Raakt de schijf te vol, dan stopt het kopiëren op tijd en krijg je dat te horen.
- **Op Android en iPhone:** dezelfde lijst met zoeken en filter, ook in de demo, en een knop waarmee de pc één game of alle games kopieert. De kopieën komen altijd op de pc, en de telefoon ziet geen bestandsnamen.
- Je opent het met de knop “Savegames in de Steam Cloud” op de pagina “Statistieken”. Het gebruikt de weblogin die je al voor de gratis pakketten hebt ingesteld. Kijken kost één vraag aan Steam, kopiëren nog één voor elke game met iets nieuws.

## 📌 Je eigen notities, cijfers en status voor elke game (3.5.5)

- **Waar was ik ook alweer?** “Gamenotities” bewaart een notitie bij elke game: waar je stopte, wat er daarna komt en welke deur je nooit meer moet openen. Met zoeken in namen en teksten, filters, vastgezette games bovenaan en als CSV-tabel.
- **Jouw cijfer, jouw oordeel:** vijf sterren met halve, 1 tot 10 of 1 tot 100; je kunt de schaal altijd wisselen zonder iets te verliezen. Op dezelfde plek zeg je of een game klaar, gepauzeerd of opgegeven is, en “Stapel der schaamte” weet het meteen. Een lijst toont wat je hebt uitgespeeld maar nooit beoordeeld.
- **Een herinnering op het juiste moment:** als je wilt verschijnt de notitie zodra je een game start, en aan het eind wordt gevraagd waar je stopte. Geïdlede games tellen niet mee. Standaard uit.
- **Privé:** de notities blijven in de map van het programma. Steam ziet ze nooit, ze staan niet in het logboek, en meldingen op de telefoon zeggen alleen dát er een notitie is, niet wat erin staat.
- **Op Android en iPhone:** lezen, schrijven, beoordelen en vastzetten vanaf de bank, ook in de demo. Is de notitie intussen op de pc gewijzigd, dan wordt niets overschreven en hoor je het. De telefoon bewaart geen kopie, en jij bepaalt welke telefoons de notities zien.
- Je opent het met de knop “Gamenotities” op de pagina “Statistieken” of met “Notitie en cijfer” in het menu van een game. Voor herinneringen moet bekend zijn welke game draait; waar Steam dat niet zegt, werken de notities toch.

## 🛍️ Je games uit andere winkels, vergeleken met Steam (3.5.6)

- **Wat heb ik waar?** “Games uit andere winkels” toont wat je bij Epic, GOG en Amazon hebt, gelezen uit de Epic Games Launcher, GOG Galaxy, Heroic en Amazon Games. Heb je in GOG Galaxy Xbox, Ubisoft of andere accounts gekoppeld, dan staan hun games er ook bij. Met zoeken, filters, je uren en als CSV-tabel.
- **Niet dubbel kopen:** de lijst laat zien wat je ook op Steam hebt en wat op je Steam-verlanglijst staat terwijl je het elders al hebt.
- **Eerlijk over namen:** er wordt op naam vergeleken. Verschilt alleen de editie, zoals “Ultimate Edition”, dan staat er “waarschijnlijk” bij, en remasters blijven aparte games. Heten twee games alleen toevallig hetzelfde, dan stopt een rechtsklik de vergelijking.
- **Een melding als je wilt:** als je een game dubbel hebt of een wens elders al bezit. Standaard uit.
- **Op Android en iPhone:** dezelfde lijst met zoeken en filters, ook in de demo. Mappen worden nooit verstuurd, verborgen games blijven eruit en jij bepaalt welke telefoons hem zien.
- Je opent het met de knop “Games uit andere winkels” op de pagina “Statistieken”. Alleen bestanden die de launchers op deze pc bewaren worden gelezen: geen aanmelding, geen internet, en er wordt daar niets veranderd. Een launcher die niet geïnstalleerd is, wordt gewoon overgeslagen.

## 🤝 Programma's die met je games starten en stoppen (3.5.8)

- **Je hulpjes gaan mee:** OBS, Discord, een modmanager of je eigen script starten vanzelf als je begint te spelen en sluiten weer als je klaar bent. Na de game wordt even gewacht, zodat een crash niet meteen alles meesleurt.
- **Voor elk programma een eigen plan:** voor alle games, alle behalve enkele of alleen bepaalde; samen met de game of erna (handig voor een back-up); met vertraging, startopties, een eigen map en geminimaliseerd (Windows).
- **Het sluit netjes af:** open laten, vragen om te sluiten of zo nodig forceren. Een programma dat al draaide, wordt nooit gesloten.
- **Alleen echt spelen telt:** games die alleen geïdled worden, starten niets.
- **Op Android en iPhone:** je ziet welke programma's open zijn en wat er het laatst gebeurde, ook in de demo, en je kunt elk programma aan- of uitzetten. Een telefoon kan geen programma toevoegen of starten en ziet nooit een bestand of map.
- Je opent het met de knop "Programma's bij je games" op de pagina "Statistieken"; "Starten met deze game" in het menu van een game koppelt er snel een. Een programma dat beheerdersrechten vraagt, wordt niet gestart; dat staat dan in de geschiedenis.

## 🧩 Je Workshop-mods in de gaten houden en bewaren (3.5.9)

- **Zie wat je mods uitspoken:** "Workshop-mods" toont elke mod uit de Steam Workshop op deze pc: welke een update heeft, welke is veranderd sinds je voor het laatst speelde en welke uit de Workshop is verdwenen. Met zoeken, filters, grootte en als CSV-tabel.
- **Bewaar wat anders weg is:** als een maker een mod verwijdert, haalt Steam die vroeg of laat ook van je pc. Als je wilt, kopieert het programma je mods eerst naar een map naar keuze: allemaal, alleen die van bepaalde games of alleen die net zijn verdwenen.
- **De weg terug na een slechte update:** bewaar tot 20 oudere versies van elke mod, voor de dag dat een update je savegame sloopt.
- **Geen vals alarm:** een verdwenen mod wordt pas na een tweede controle gemeld, en als Steam beweert dat meerdere mods, en daarmee alles wat je hebt, in één klap weg zijn, gelooft het programma dat niet. Berichten over verdwenen mods of updates staan uit tot je ze aanzet.
- **Op Android en iPhone:** dezelfde lijst met zoeken en filters, ook in de demo. Je kunt daar opnieuw laten kijken of kopiëren; de bestanden blijven altijd op de pc en mappen worden nooit verstuurd.
- Je opent het met de knop "Workshop-mods" op de pagina "Statistieken". Een sleutel of aanmelding is niet nodig. Het programma kopieert alleen wat Steam al heeft gedownload en verandert niets in de mappen van Steam.

## 📔 Een dagboek van wat je echt hebt gespeeld (3.4.1)

- **Zonder het idlen:** Steam telt spelen en idlen bij elkaar op, dus zijn uren zeggen hier weinig. Het dagboek noteert elke game die draait zonder dat dit programma hem heeft gestart, met begin en einde.
- **Je echte uren, vanaf de eerste dag:** de lijst “Echte uren van de bibliotheek” trekt het idlen dat dit programma kent af van Steams uren, per game en voor je hele bibliotheek.
- **Vier lijsten en een grafiek:** games, dagen, sessies en echte uren, voor vandaag, 7 dagen, 30 dagen, een jaar of alles, naast dezelfde periode ervoor. Je kunt erin zoeken en ze opslaan als CSV-tabel.
- **Jouw regels:** te korte sessies tellen niet, en sessies die zo lang zijn dat je de game vast vergat te sluiten ook niet; korte pauzes horen bij de sessie; een nacht spelen kan bij de avond ervoor horen; losse games blijven erbuiten. Je kunt sessies verwijderen, of oude vanzelf laten vergeten.
- **Meldingen, als je wilt:** een herinnering aan een pauze, een seintje als je daglimiet is bereikt en elke week of maand een samenvatting. Ze staan uit tot je ze aanzet.
- **Ook op Android en iPhone:** de pagina “Speeldagboek” in de bibliotheek toont dezelfde lijsten. De telefoon bewaart er niets van en kan niets verwijderen.
- Je opent het met de knop “Speeldagboek” op de pagina “Statistieken”; de opties staan onder “Speeldagboek” in de instellingen. Sessies worden op Windows en Linux genoteerd zolang het programma draait. Op een Mac zegt Steam niet welke game draait, dus daar werken alleen de echte uren. Idlen van voor de notities van het programma is niet bekend en telt als gespeeld.

## 👥 Vergelijken met vrienden (3.1.2)
Jouw speeltijd naast die van je Steam-vrienden: alle uren, de laatste twee weken en elk gezamenlijk spel. De app ziet alleen wat Steam aan iedereen toont; gesloten profielen staan als privé in de lijst. Wat ze leest, blijft op deze pc.

- **Drie weergaven:** “Vrienden” sorteert iedereen op uren, met jouw plaats en wie er vlak voor en achter je staat. “Eén vriend” zet je naast één persoon, spel voor spel. “Spel voor spel” toont jouw plaats onder alle vrienden die hetzelfde spel hebben.
- **Voor iedereen dezelfde regel:** je eigen uren worden op dezelfde manier opgevraagd als die van je vrienden, dus niemand krijgt een voorsprong. Zolang er spellen draaien, groeien je uren in de lijst mee.
- **Waar je het vindt:** de knop “Vergelijken met vrienden” op de pagina *Statistieken*. De app vraagt de vrienden één voor één op, hooguit eens per dag, tenzij je het eerder wilt. Losse personen en losse spellen kun je weglaten.

## 🏅 Achievements vergelijken (3.2.6)
Jouw achievements naast die van je Steam-vrienden: alles samen, vriend voor vriend en spel voor spel, tot op de losse achievement. De app ziet alleen wat Steam aan iedereen toont. Wat ze leest, blijft op deze pc; daarnaast kunnen alleen je gekoppelde telefoons het tonen.

- **Drie weergaven:** ‘Vrienden’ zet iedereen op volgorde van ontgrendelde achievements, spellen op 100 % of gemiddelde voortgang. ‘Eén vriend’ zet je naast één persoon, spel voor spel, en kan alleen de spellen tonen waarin een van jullie er meer heeft. ‘Spel voor spel’ toont je plaats per spel en wie de meeste heeft.
- **Tot op de losse achievement:** dubbelklik op een spel om elke achievement te zien, wat je ervoor moet doen, hoe zeldzaam hij wereldwijd is en sinds wanneer jullie hem hebben. Wat alleen je vriend heeft, staat bovenaan. Tekst van verborgen achievements blijft verborgen tot jij hem wilt zien.
- **Zuinig met Steam:** één vraag dekt tot 100 spellen, en later wordt alleen nog gevraagd naar spellen met nieuwe speeltijd, hoogstens om de drie dagen, tenzij je het eerder wilt. Pauze, aantal vrienden en ouderdom zijn in te stellen.
- **Waar je het vindt:** de knop ‘Achievements vergelijken’ op de pagina *Statistieken*. Vrienden en spellen die je bij de urenvergelijking hebt overgeslagen, ontbreken hier ook.
- **Ook op Android en iPhone:** ‘Achievements vergelijken’ op de statistiekpagina van de app en op de pagina van elk spel: de ranglijst, één vriend en elke prestatie van een spel met datum. Op de pc bepaal je welke telefoons het mogen zien (`remote_friend_achievements`): zoals bij de uren, alle, die met ‘Bedienen’, alleen beheerderstelefoons of geen. Onderweg is het versleuteld en de telefoon bewaart er niets van.

## 🎲 Een spelavond met je Steam-vrienden (3.6.7)

- **Wat kunnen we vanavond allemaal spelen?** Vink aan wie meedoet, en ‘Spelavond’ toont de multiplayerspellen van de hele groep: wie ze heeft, hoeveel uren jullie samen hebben, de recensies en de prijs. Sla de groep op, dan is één klik de volgende keer genoeg.
- **Niet alleen wat iedereen heeft:** met Remote Play Together is één exemplaar genoeg voor allemaal. Gratis spellen en spellen die maar één van jullie mist staan ook in de lijst, met naam en prijs. Het programma koopt nooit iets.
- **Op maat van jullie avond:** online, co-op, tegen elkaar, op één bank of in het lokale netwerk; nieuw voor iedereen of bekend bij allemaal; op uren, recensies, naam of prijs. Komen jullie er dan nog niet uit, dan beslist het lot, en de lijst gaat als tekst naar jullie chat.
- **Er wordt niet gegokt:** wie zijn spellen op Steam verbergt, wordt genoemd maar niet meegeteld. De winkel wordt naar spellen gevraagd, nooit naar personen. Steam zegt niet hoeveel mensen in een spel passen, dus bekijk de winkelpagina voordat iedereen het installeert.
- **Op Android en iPhone:** dezelfde groepen, filters en loting, ook in de demo. Op de pc bepaal je welke telefoons het mogen zien (`remote_night`): zoals bij de uren, alle, die met ‘Bedienen’, alleen beheerderstelefoons of geen. De namen reizen versleuteld en de telefoon bewaart er niets van.
- Je opent hem met de knop ‘Spelavond’ op de pagina ‘Statistieken’. Hij gebruikt je gratis Steam Web API-sleutel. Personen en spellen die je bij het vergelijken met vrienden weglaat, blijven ook hier weg.

## 🔎 Store zoeken (1.4.9)
Eigen hoofdtabblad na **📊 Statistieken**: doorzoekt offline de hele gecachte Steam-catalogus (~200.000 apps). Filters op soort, prijs, korting, achievements, recensies, releasedatum, platforms, Steam Deck, tags, categorieën, ontwikkelaar en uitgever – of een zoekregel als `trofeeën>=5000 prijs<=2`. **Games uit de bibliotheek verbergen** staat standaard aan. Voorinstellingen: *5000+ achievements*, *goedkoopste games voor de game-telling* (echte betaalde games, geen free-to-play, op prijs gesorteerd), *goed beoordeeld en goedkoop* en meer; eigen voorinstellingen opslaan. Kolommen, sortering en limiet onder *Weergaveopties*; export als CSV. De eerste keer haalt de catalogus de extra velden eenmalig op (ongeveer 25 minuten op de achtergrond).

**In de winkelzoekfunctie (1.9.0):** twee nieuwe kolommen, de uitspeeltijd en *ProtonDB* (hoe goed een spel draait onder Linux en op de Steam Deck). Beide kun je sorteren, in het formulier filteren en in de zoekregel typen, bijvoorbeeld `deck:verified beat<=10` of `proton:gold`. De knop *Uitspeeltijden en ProtonDB laden* vraagt de spellen van de huidige zoekopdracht op.

- **Pakketten naast Games in de winkelzoeker:** elke bundel en elk pakket op Steam (ongeveer 49.500) met het aantal games, hoeveel daarvan nieuw voor je zijn en de prijs per nieuwe game. Met kant-en-klare zoekopdrachten zoals *Goedkoopst per spel* of *Alles tot 1 €*, filters en sortering. De eerste keer laden duurt ongeveer tien minuten, daarna is de lijst er meteen. (2.1.1)
- **Aanvinken en verzamelen:** vink in beide lijsten games en pakketten aan, bijvoorbeeld alles van 49 cent, en *In de winkelwagen leggen* legt ze samen in je Steam-winkelwagentje. Eerst zie je de lijst met de prijzen van vandaag. Wat je al hebt, wat al in het wagentje ligt of in een aangevinkt pakket zit, blijft weg.
- **Het programma betaalt nooit:** het vult alleen het wagentje. De aankoop rond je zelf af op de pagina van Steam.
- **Eerlijke opmerking:** het laden van pakketten en prijzen is met het echte Steam getest. Het vullen van het wagentje met een aangemeld account is tot nu toe alleen met een nagebootst Steam getest.

- **Pakkettencatalogus:** de cache-opties hebben een nieuw blok onder de Steam-catalogus. *De hele pakkettencatalogus cachen* vraagt Steam naar elk pakketnummer dat bestaat en bewaart de antwoorden in `steam_cache.db`: naam, prijs, inhoud en korting van alles in de winkel, plus wat Steam prijsgeeft over pakketten buiten de winkel. Van veel daarvan zegt Steam alleen dat ze bestaan. (2.1.9)
- **In je eigen tempo:** je start, pauzeert en ververst hem los van al het andere. De eerste ronde duurt ongeveer vijf tot zes uur; na een pauze of herstart gaat hij op dezelfde plek verder. Hij staat uit tot je hem aanzet, en jij kiest hoeveel er wordt geladen.
- **Blijft vanzelf actueel:** pakketten die in de wijzigingenlijst van Steam staan, worden binnen enkele minuten opnieuw opgevraagd. Daarnaast zijn er korte rondes volgens de regel in de cachetabel en elke 30 dagen een volledige. Verversen wist nooit iets.
- **Pakketzoeker inbegrepen:** zolang de catalogus aanstaat, gebruikt de pakketzoeker zijn lijst en laadt hij geen eigen lijst meer.

## 🔎 Zoeken in elke kolom (0.5.9)
Elke tabel heeft een zoekveld per kolom: tekst, `!woord` (zonder), `>20`, `<5`, `5..10`, `a | b` (of).

## Berichten naar Discord, Telegram en meer (2.6.0)

Alles staat uit totdat je het aanzet, en je gebruikt je eigen toegang; er zit geen gedeelde dienst tussen. Discord en Telegram kunnen lezen wat daar aankomt. Adressen en tokens worden versleuteld opgeslagen en staan nooit in het logboek.

- **Vier nieuwe plekken voor berichten:** Discord, Telegram, Home Assistant en elke eigen webhook (n8n, Node-RED, Slack …). Voltooide spellen, stops, gratis pakketten, Steam-evenementen, internetstoringen en het ochtendrapport komen daar aan, ook zonder telefoon.
- **Iedereen gebruikt zijn eigen toegang:** er zit geen gedeelde dienst tussen en alles staat uit totdat je het aanzet. Adressen en tokens worden versleuteld opgeslagen en in het logboek onleesbaar gemaakt.
- **Elke plek heeft eigen regels:** welke berichten, met of zonder spelnamen, stil of niet. Rusttijden, verzamelen en een daglimiet gelden voor alle. Home Assistant en je eigen adres kunnen ook regelmatig een levensteken krijgen.
- **Eerst testen, dan vertrouwen:** elke plek heeft een testknop en zegt duidelijk wat er mis is. De Telegram-chat vind je met één druk op de knop. Hangt een dienst, dan gaan de andere en de spellen door.

### Discord

1. In Discord: klik met rechts op je kanaal → Kanaal bewerken → Integraties → Webhooks → Nieuwe webhook.
2. Kopieer de webhook-URL en plak die hierboven.
3. Stuur een test en zet het daarna aan.

### Telegram

1. Schrijf in Telegram /newbot aan @BotFather, kies een naam en plak het token hierboven.
2. Open je nieuwe bot, tik op Start en schrijf er iets aan.
3. Druk op ‘Mijn chat zoeken’, stuur een test en zet het daarna aan.

### Home Assistant

1. Open in Home Assistant je profiel → Beveiliging → maak een langdurig toegangstoken en plak het hierboven. De weg ‘webhook’ heeft geen token nodig, alleen de ID van de webhook-trigger.
2. Stuur een test en zet het daarna aan.
Als gebeurtenis (steam_idle_message) of webhook kunnen je automatiseringen reageren op kind, title en text.

### Eigen adres (webhook)

Voor al het andere dat een webhook aanneemt, zoals n8n, Node-RED, Slack, Mattermost of een eigen script. Buiten je thuisnetwerk moet het adres met https beginnen.

## 🌐 Een browserextensie toont op de Steam-pagina’s hoe ver een game hier is (2.7.8)

- **Een vak op de gamepagina:** in de winkel, in de community en bij de ruilkaarten zie je uren, doel, prestaties en of de game actief is. Eén klik start of stopt hem. Staat hij op je gratis lijst, dan zegt het vak dat ook.
- **Kleine tekens op de plaatjes:** bij het zoeken, in lijsten en op de startpagina draagt elke game uit je bibliotheek zijn uren. ▶ = actief, ✓ = doel bereikt.
- **Prijs en laagste prijs (3.2.3):** op de winkelpagina van een game die je nog niet hebt, toont het kader de prijs van vandaag, de laagste prijs ooit met de datum en het verschil. Bij de laagste prijs wordt het groen. Daarvoor heb je je eigen gratis IsThereAnyDeal-sleutel nodig in de prijsinstellingen van het programma.
- **Zonder sleutel:** het kader toont de laagste prijs die het programma zelf heeft gezien en sinds wanneer het kijkt. Het beweert niet dat dit de laagste ooit was.
- **Instelbaar:** zet het uit in het programma of in de extensie, toon het ook bij games die je bezit en kies hoe dicht bij de laagste prijs het kader groen wordt.
- **Wat dingen waard zijn (3.6.4):** in de marktzoekfunctie en in je inventaris toont een klein label op elk voorwerp wat je er na kosten voor krijgt en hoeveel je er hebt. De waarden komen uit wat het programma al weet, dus een volle pagina kost Steam geen enkele vraag. '≈' staat voor een geschatte waarde uit de lijst van de hele markt.
- **Het voorwerp waarvan de pagina open is:** prijs, wat je na kosten krijgt, hoeveel je er hebt, de verandering over 30 dagen en een jaar, de bandbreedte van het afgelopen jaar en de verkopen van de laatste 24 uur.
- **Je inventaris:** de inventarispagina toont hoeveel voorwerpen je hebt en wat ze na kosten opbrengen.
- **Badges:** op de pagina van een badge haalt één klik op wat de ontbrekende kaarten voor het volgende en voor het hoogste niveau kosten. De volgende knop opent Steams eigen aankooppagina met precies die kaarten.
- **Alleen kijken:** de extensie koopt, verkoopt of bevestigt nooit iets, dat doe je zelf op Steam. Elk onderdeel kan uit, en je kiest welk bedrag de labels tonen en vanaf welk bedrag ze verschijnen.
- **Het pictogram in de browser:** het toont hoeveel games actief zijn. Met een klik zie je ze, stop je er één en start of stop je de speeltijd.
- **Zo krijg je hem:** Instellingen → Browserextensie → “Extensie instellen” toont de drie stappen. Hij werkt in Chrome, Edge, Brave, Opera, Vivaldi en Firefox. Hij staat nog niet in de winkels van de browsers, dus je laadt hem uit een map; na een update van het programma vernieuwt hij zichzelf. Firefox vergeet hem bij het sluiten.
- **Privé:** hij praat alleen met het programma op dezelfde pc, met een eigen sleutel. Hij ziet geen wachtwoorden en niet je Steam-aanmelding, en kan geen prestaties ontgrendelen. Als je wilt, mag hij alleen kijken.

## 🔤 Kies je lettertype: 60 inbegrepen, ruim 1.800 andere met één klik (3.6.1)

- **Elk deel zijn eigen lettertype:** onder “Uiterlijk” → “Lettertypen” kies je waarmee tekst, koppen, lijsten en code geschreven worden. Het venster verandert meteen, en één klik haalt het gewone lettertype terug.
- **Een lijst die duizenden aankan:** elke naam staat in zijn eigen lettertype, ook al vóór het laden. Zoek, filter op soort, herkomst en schrift, en probeer je eigen zin in elke grootte.
- **Laad alleen wat je mooi vindt:** 60 families zitten erbij. Ruim 1.800 vrije van Google Fonts haal je één voor één op met “Laden”, altijd gecontroleerd en met hun licentie.
- **Je eigen verzameling:** met “Eigen mappen” wijs je het programma je lettertypemappen. Ze worden alleen gelezen, er wordt niets in gewijzigd of gekopieerd.
- **Geen lege vakjes:** wat een lettertype niet kan schrijven, zoals Arabisch, Hindi of Japans, schrijft een ander dat het wel kan. Voor 19 schriften zitten er kleine Noto-lettertypen bij, voor als je systeem er geen heeft.

## 🎲 De lettertypedobbelsteen: elke paar minuten, uren, dagen, weken of maanden een ander lettertype (3.6.6)

- **Een verrassing volgens plan:** met “Lettertype willekeurig wisselen” onder “Lettertypen” loot het venster een nieuw lettertype, elke 20 minuten, elke 3 dagen of één keer per maand, wat je maar wilt. Standaard staat het uit.
- **Jouw regels:** jij kiest welke lettertypen meedoen (meegeleverde, favorieten, die op deze pc of alle), welke soorten, en of alles wisselt, alleen de koppen of elk onderdeel apart. Geen enkel komt terug voordat alle aan de beurt waren.
- **Altijd een weg terug:** “Mijn lettertype terug” in de melding, in het systeemvakmenu of Ctrl+Shift+F haalt je eigen lettertype meteen terug. Die knoppen staan altijd in het gewone lettertype, ook als de dobbelsteen hiërogliefen gooit.
- **Het stoort niet:** alleen lettertypen die jouw taal kunnen schrijven doen mee, er wordt niets van internet geladen, en een wissel wacht zolang je typt, scrolt of een vraag beantwoordt. Het idlen merkt er niets van.
- **Test lettertypen met je eigen tekst:** onder “Lettertypen” kan je testtekst in elke rij van de lijst staan (“Ook in de lijst”), met kant-en-klare voorbeelden voor letters en dubbelgangers zoals 0 en O. De beste krijgen een ster.
- **Eigen pagina's:** de instellingen eindigen nu met “Lettertypen” en daaronder “Talen”. Talen haal en verwijder je daar meteen, zonder extra venster, en dialecten krijgen een eigen lijst.
