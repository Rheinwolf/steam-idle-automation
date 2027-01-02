# Wijzigingslog – Steam Idle Automation (Desktop-app)

> 🌍 [English](../../CHANGELOG-Python.md) · Nederlands

Een versie die hier ontbreekt, bevat geen wijzigingen aan dit programma.

## [4.1.4] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Nieuw – Demo's blijven buiten en hebben een eigen vinkje
- **Apps, tools en demo's apart:** overal waar je ze eerst samen koos, heeft elk nu een eigen vinkje. Demo's staan standaard uit, en er verschijnt een kleine melding zodra iets ze aanzet.
- **Een echte controle:** Steams eigen gegevens zeggen wat een demo is, niet de naam. Zolang demo's uit staan, krijgt geen enkele speeltijd, hoe hij ook gestart zou worden. Titels die Steam niet indeelt wachten ook, en je ziet hoeveel het er zijn.
- **Gratis pakketten:** elk pakket wordt vóór het toevoegen gecontroleerd op demo's.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Opgelost – Het programma loopt niet meer vast
- **Geen stilstand meer:** sinds v4.0.0 konden de levende knoop en het laden van gameafbeeldingen eeuwig op elkaar wachten. Het venster liep vast, de processor draaide op bijna 100 % en de telefoon-app dacht dat de pc offline was. Nu wacht geen van beide nog op de ander.
- **Knoop daarom uitgezet?** Je kunt hem weer aanzetten.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Nieuw – Ontbrekende kaarten kopen: begonnen sets afmaken en zien wat dat voor je Steam-level doet
- **Eerst afmaken wat begonnen is:** de lijst toont nu alleen wat de volgende badge van elke set nog mist, dus 22 kaarten per set worden een handvol. De telling tot het gekozen badgelevel is één tik verwijderd.
- **Sorteren zoals jij wilt:** minste ontbrekende kaarten, goedkoopste, meest gespeeld of op naam, nu ook op de telefoon.
- **Wat het oplevert:** de pagina zegt hoeveel badges, en ongeveer hoeveel geld, het volgende Steam-level kost en hoeveel XP alle open sets samen geven. Volledige sets en kaarten die nog gratis kunnen vallen, worden apart geteld.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Nieuw – Levende knoop op het overzicht
- **In één oogopslag zien wat er draait:** elke actieve game is een lichtpunt dat langs de staaldraden reist, oranje voor uren en blauw voor prestaties. Een groen punt is onderweg zolang er gratis pakketten worden toegevoegd. Zolang er iets draait, deint de knoop zelf in de ruimte; draait er niets, dan staat hij stil als koud staal en kost hij geen rekenkracht.
- **Nieuws als licht:** elke nieuwe prestatie stuurt een blauwe lichtring één keer door de hele knoop, elk nieuw gratis pakket een groene.
- **Jij kiest:** in de instellingen onder ‘Ontwerp’ kan de knoop bewegen, stilstaan of uit zijn. In een klein venster schuift hij in de tegel ‘Nu bezig’, zodat de lijst geen rij verliest.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Opgelost – Ontbrekende kaarten kopen: de pc leest de prijzen van alle sets
- **Allemaal, niet alleen de eerste tien:** de pc leest nu stap voor stap de prijzen van alle passende sets, of de telefoon nu open is of niet. Hij vraagt langzaam genoeg voor Steam, dus een lange lijst duurt een paar uur. Na een herstart gaat hij verder waar hij was gebleven.
- **Een oude prijs blijft zichtbaar, met datum:** eerder verdween die na zes uur en werd het weer ‘prijs onbekend’. Het mandje wordt nog steeds nooit met oude prijzen gevuld; de pc vraagt het eerst opnieuw aan Steam.
- **Je ziet hoe ver het is:** pc en telefoon tonen bijvoorbeeld ‘120 van 507’ en zeggen waarom een prijs nog ontbreekt.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Opgelost – Het venster blijft bereikbaar als monitoren uit- en aangaan
- **Terug op zijn plek:** als monitoren uit- of aangaan, gooit Windows het venster heen en weer. Ongeveer drie seconden nadat de rust is teruggekeerd, zet het programma het terug waar het stond, op dezelfde monitor.
- **De titelbalk blijft op het scherm:** sommige pagina’s maakten het venster hoger dan de monitor, en het groeide naar boven tot niemand meer bij de titelbalk kon. Geen enkele pagina kan dat nu nog.
- **F11 ingedrukt houden telt één keer:** eerder wisselde het tot 31 keer per seconde tussen volledig scherm en venster, en de taakbalk flikkerde mee.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Nieuw – Twaalf kleine dingen uit het oude venster zijn terug
- **Eerst vragen:** ‘Aanmeldprofiel wissen’ vraagt het nu eerst. En wis je de Steam-catalogus, dan zegt de vraag vooraf dat opnieuw laden ongeveer een half uur duurt.
- **Het zwijgt niet meer:** kunnen de instellingen niet worden opgeslagen, dan blijft er een melding staan tot het lukt, en het programma probeert het elke minuut opnieuw. In het logboek staat nu wanneer een run in stand-by gaat en waarom een start nog op prijzen of uitspeeltijden wacht.
- **Gratis pakketten:** zet ‘Zoekfunctie van de Steam Store gebruiken’ onder ‘Soorten’ uit en alleen je geplakte SteamDB-lijst wordt afgewerkt. Onder de lijst zie je welke rijen op het scherm staan.
- **Uitleg en een toets:** de hints zijn terug op de startknoppen, bij de back-ups, in de Store-zoekfunctie en boven het systeemvakpictogram. De Delete-toets haalt een game uit een speellijst, en het logboek noteert weer meer wijzigingen.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Nieuw – Jij bepaalt hoeveel willekeurige pakketten na een weigering worden getest
- **Willekeurige pakketten testen na een weigering:** na een weigering beslissen 1, 2, 3, 5 of 10 willekeurige pakketten, of zoveel als nodig tot er één lukt. Standaard zijn het er 2. Je vindt het bij de instellingen voor gratis pakketten.
- **Eén instelling in plaats van drie:** “Tot er één lukt” probeert ook tijdens de pauze door, met steeds langere tussenpozen van 1 tot 10 minuten en telkens een ander pakket. Dat vervangt de oude test tijdens de cooldown, de tussentijd daarvan en het automatisch overslaan na fouten.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Opgelost – Eén geweigerd pakket houdt niet langer alle andere gratis pakketten op
- **De rij beweegt weer:** weigerde Steam een pakket, dan vroeg het programma een tweede keer naar de reden, kwam op een inlogpagina uit en zag dat aan voor de activeringslimiet van Steam. Nu telt het eerste antwoord van Steam. Na een weigering beslissen twee willekeurige pakketten: lukt er één, dan valt alleen het geweigerde af, anders pauzeert het programma. Elke controle trekt andere.
- **De woorden van Steam zijn terug:** bij het pakket staat wat Steam echt heeft gezegd. Ontbreekt het basisproduct, dan gaat het pakket meteen naar de overgeslagen pakketten, zonder pauze.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Opgelost – Volledig scherm heeft een zichtbare uitgang, en een tweede start opent geen tweede programma
- **Een deur met een klink:** na F11 wisselde de maximaliseerknop alleen tussen volledig scherm en gemaximaliseerd. Nu staat in de titelbalk ‘Volledig scherm verlaten’. Ook Esc, dubbelklikken, de maximaliseerknop en aan de titelbalk trekken leiden naar buiten, terug naar de grootte van daarvoor.
- **Eén is genoeg:** draait het programma al, dan haalt een nieuwe start zijn venster naar voren in plaats van een tweede programma te openen dat dezelfde games nog eens start. Is het zich net aan het sluiten, dan wacht het nieuwe. In het logboek staat nu wie het heeft gestart en hoe het venster verandert.
- **Krimpt niet meer:** een venster dat gemaximaliseerd werd gesloten, verloor bij elke start ongeveer 16 pixels. Nu houdt het zijn grootte.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Gewijzigd – Elke lijst vult het venster, hoe groot het ook is
- **Geen dode ruimte meer:** elke grote lijst loopt nu door tot de onderrand, in Speeltijd, Achievements, Free Packages en op alle andere pagina’s, bij elke venstergrootte. Tot nu toe bepaalde de volste pagina de hoogte van de andere, en daaronder lag het land braak.
- **De zoom blijft binnen het kader:** groter of kleiner verandert alleen rijen, tekst en afbeeldingen. Het kader van de lijst beweegt niet. Rijen worden nog steeds nooit half afgesneden.
- **Drie opties minder:** dezelfde hoogte, welke lijsten die delen en het vaste aantal rijen zijn weg. Oude waarden in je instellingen doen niets meer.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Opgelost – Stille updates behouden de snelkoppeling op het bureaublad, een mislukte Setup zegt het
- **Je bureaublad blijft zoals het is:** draait de Windows-Setup zonder venster, bijvoorbeeld vanuit een script of pakketbeheerder, dan verwijdert een update de snelkoppeling op het bureaublad niet meer. Eentje die je zelf hebt verwijderd, komt ook niet terug. Updates vanuit het programma hebben deze fout nooit gehad.
- **Mislukt heet mislukt:** lukt de installatie niet, dan eindigt de Windows-Setup zonder venster nu met een foutcode in plaats van succes te melden. Het Setup-venster onder Linux doet hetzelfde.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Nieuw – De lettertypedobbelsteen: elke paar minuten, uren, dagen, weken of maanden een ander lettertype
- **Een verrassing volgens plan:** met “Lettertype willekeurig wisselen” onder “Lettertypen” loot het venster een nieuw lettertype, elke 20 minuten, elke 3 dagen of één keer per maand, wat je maar wilt. Standaard staat het uit.
- **Jouw regels:** jij kiest welke lettertypen meedoen (meegeleverde, favorieten, die op deze pc of alle), welke soorten, en of alles wisselt, alleen de koppen of elk onderdeel apart. Geen enkel komt terug voordat alle aan de beurt waren.
- **Altijd een weg terug:** “Mijn lettertype terug” in de melding, in het systeemvakmenu of Ctrl+Shift+F haalt je eigen lettertype meteen terug. Die knoppen staan altijd in het gewone lettertype, ook als de dobbelsteen hiërogliefen gooit.
- **Het stoort niet:** alleen lettertypen die jouw taal kunnen schrijven doen mee, er wordt niets van internet geladen, en een wissel wacht zolang je typt, scrolt of een vraag beantwoordt. Het idlen merkt er niets van.
- **Test lettertypen met je eigen tekst:** onder “Lettertypen” kan je testtekst in elke rij van de lijst staan (“Ook in de lijst”), met kant-en-klare voorbeelden voor letters en dubbelgangers zoals 0 en O. De beste krijgen een ster.
- **Eigen pagina's:** de instellingen eindigen nu met “Lettertypen” en daaronder “Talen”. Talen haal en verwijder je daar meteen, zonder extra venster, en dialecten krijgen een eigen lijst.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Nieuw – Talen en lettertypen hangen alleen nog aan hun mappen
- **Erin leggen en het is er:** leg een taalbestand in `languages` of een lettertype in `fonts` en je kunt het na de volgende start kiezen. Verwijder het en het is weg. Verder hoeft er niets te veranderen.
- **Iets kwijt is geen drama:** wat kapot is of ontbreekt, wordt zonder een woord overgeslagen, alleen het logboek noteert het. Ontbreekt de gekozen taal, dan spreekt het programma Engels en anders een taal die het vindt; ontbreekt het lettertype, dan neemt het het standaardlettertype. Het start zelfs als beide mappen leeg zijn.
- **Elk bestand spreekt voor zichzelf:** een taalbestand noemt zijn naam, schrijfrichting en getalnotatie. De centrale lijst is weg, dus één bestand laat de andere niet meer struikelen.
- **Je eigen bestanden blijven:** Setup, updates en ophalen laten ze met rust. Heb je een taalbestand van het programma aangepast, dan wordt jouw versie in de gegevensmap bewaard voordat een update die vervangt.
- **Meteen naar de map:** “Talen beheren” heeft de nieuwe knop “Map openen”. De talen staan nu op alfabet, met Engels bovenaan.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Toegevoegd – Browserextensie: marktwaarden op de pagina's van Steam
- **Wat dingen waard zijn:** in de marktzoekfunctie en in je inventaris toont een klein label op elk voorwerp wat je er na kosten voor krijgt en hoeveel je er hebt. De waarden komen uit wat het programma al weet, dus een volle pagina kost Steam geen enkele vraag. '≈' staat voor een geschatte waarde uit de lijst van de hele markt.
- **Het voorwerp waarvan de pagina open is:** prijs, wat je na kosten krijgt, hoeveel je er hebt, de verandering over 30 dagen en een jaar, de bandbreedte van het afgelopen jaar en de verkopen van de laatste 24 uur.
- **Je inventaris:** de inventarispagina toont hoeveel voorwerpen je hebt en wat ze na kosten opbrengen.
- **Badges:** op de pagina van een badge haalt één klik op wat de ontbrekende kaarten voor het volgende en voor het hoogste niveau kosten. De volgende knop opent Steams eigen aankooppagina met precies die kaarten.
- **Alleen kijken:** de extensie koopt, verkoopt of bevestigt nooit iets, dat doe je zelf op Steam. Elk onderdeel kan uit, en je kiest welk bedrag de labels tonen en vanaf welk bedrag ze verschijnen.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Opgelost – Talen blijven, losgekoppelde mods zijn niet kwijt, programma's starten betrouwbaar
- **Een kapot taalbestand maakt plaats:** het programma neemt dan het volgende goede in plaats van gaten te tonen. Een mislukte download houdt de andere niet meer op, een fout wordt één keer gemeld en niet steeds opnieuw, en het verwijderen van de taal op het scherm laat het venster niet meer crashen.
- **“Programma's bij je games” blijft niet hangen:** een programma dat niet wil starten houdt de andere niet meer tegen, en een dat net sluit start weer voor de volgende game. Een geleegde geschiedenis blijft leeg. Op Linux starten ook snelkoppelingen en eenvoudige scripts.
- **Losgekoppeld is niet verdwenen:** “Workshop-mods” meldt je mods niet meer als verdwenen alleen omdat er een schijf ontbreekt. Een mod die niet past of niet te lezen is, breekt het kopiëren van de rest niet meer af.
- **“Lettertypen” vergeet niets:** lettertypen met een apostrof in hun naam werken, een lettertype op een losgekoppelde schijf blijft gekozen, en een volle schijf kost je de lijst met geladen lettertypen niet meer.
- **Bezet is alleen maar bezet:** als “Stapel der schaamte”, “Speeldagboek”, “Steam-downloads” of de speelgeschiedenis hun bestand even niet kunnen lezen, zetten ze er geen oudere back-up meer voor in de plaats. Op Windows wacht het venster minder vaak terwijl er iets wordt opgeslagen.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Nieuw – Kies je lettertype: 60 inbegrepen, ruim 1.800 andere met één klik
- **Elk deel zijn eigen lettertype:** onder “Uiterlijk” → “Lettertypen” kies je waarmee tekst, koppen, lijsten en code geschreven worden. Het venster verandert meteen, en één klik haalt het gewone lettertype terug.
- **Een lijst die duizenden aankan:** elke naam staat in zijn eigen lettertype, ook al vóór het laden. Zoek, filter op soort, herkomst en schrift, en probeer je eigen zin in elke grootte.
- **Laad alleen wat je mooi vindt:** 60 families zitten erbij. Ruim 1.800 vrije van Google Fonts haal je één voor één op met “Laden”, altijd gecontroleerd en met hun licentie.
- **Je eigen verzameling:** met “Eigen mappen” wijs je het programma je lettertypemappen. Ze worden alleen gelezen, er wordt niets in gewijzigd of gekopieerd.
- **Geen lege vakjes:** wat een lettertype niet kan schrijven, zoals Arabisch, Hindi of Japans, schrijft een ander dat het wel kan. Voor 19 schriften zitten er kleine Noto-lettertypen bij, voor als je systeem er geen heeft.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Opgelost – Notities worden nooit overschreven, en geen launcher raakt zijn games kwijt
- **Niemand overschrijft je notitie:** voordat “Gamenotities” opslaat, kijkt het wat er inmiddels in het bestand staat. Heeft een andere pc of je telefoon de notitie intussen gewijzigd, dan zegt het programma dat en blijft je tekst in het venster staan.
- **Dicht is opgeslagen:** het venster van een notitie sluit pas als die echt bewaard is. Een bestand dat even bezet is of een ander Steam-account kost je de tekst niet meer, en die komt nooit bij het verkeerde account terecht.
- **Herinneringen tellen goed:** slaapstand en een verzette klok vervalsen de speeltijd niet meer, en een herschreven notitie wordt opnieuw getoond.
- **Eén kapot bestand houdt niemand tegen:** is een bestand van een launcher onleesbaar, dan toont “Games uit andere winkels” toch alles uit de andere en houdt de rest van de vorige keer. Tot nu toe konden alle games van die launcher ontbreken.
- **Alleen nieuws is nieuws:** een launcher die voor het eerst gelezen wordt, een andere manier van vergelijken of een tweede pc met dezelfde map geeft geen meldingen meer over games die je al jaren hebt.
- **Verborgen blijft verborgen:** een verborgen game duikt niet meer op in “Games uit andere winkels” als hij alleen uit de gezinsbibliotheek komt of je bibliotheek nog laadt. Uren hebben nu een decimaal, dus een halfuur is niet langer “0 h”.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Opgelost – De Steam Cloud wordt echt gekopieerd, en spelersaantallen weten wat normaal is
- **Kopieën komen echt vanzelf:** wie ‘Savegames in de Steam Cloud’ om de paar dagen opende, stelde het automatisch kopiëren steeds uit. En na een fout, een stop of het afsluiten gaat het nu na een paar uur of bij de volgende start verder, niet pas dagen later.
- **Eén kapotte pagina houdt niemand op:** kan Steam de bestanden van één game niet tonen, dan worden alle andere toch gekopieerd. En als Steam zijn pagina verbouwt, beweert het programma niet meer dat de kopie compleet is.
- **Twee accounts, twee mappen:** hebben twee accounts op één pc dezelfde game, dan krijgt elk een eigen map. Tot nu toe kon het ene de savegames van het andere uit de oudere versies verdringen.
- **Vreemde namen, diepe mappen:** bestanden met accenten of spaties in hun adres komen aan, en heel lange paden in Windows ook.
- **Geen eindeloos wachten:** een netwerkschijf die nooit antwoordt, houdt de pc niet meer aan. En een game die je opent terwijl Steam nog wordt gevraagd, toont nu zijn bestanden in plaats van een lege lijst.
- **‘Spelersaantallen’ leert ook bij zelden kijken:** bij een blik om de vijf dagen of minder werd nooit bekend wat normaal is. Games zonder antwoord houden de andere niet meer op, en een game die vanaf nul ontwaakt, staat bovenaan.
- **Uit is uit:** zet je ‘Spelersaantallen’ tijdens het kijken uit, dan stopt het meteen. Grote bibliotheken houden het venster bij het opslaan niet meer op, en bij het afsluiten gaat niets verloren.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Opgelost – Opstartopties blijven heel, wachtwoorden verborgen en er ontbreekt geen DLC meer
- **Wachtwoorden blijven op de pc:** ‘Opstartopties’ verbergt ze voor de telefoon nu ook als ze tussen enkele aanhalingstekens, na een puntkomma of in een webadres staan.
- **Alleen wat ontbreekt komt erbij:** een sjabloon met `-novid -nojoy` schrijft `-novid` niet meer dubbel. Variabelen zoals `PROTON_LOG=1` blijven helemaal vooraan, anders was de game niet gestart.
- **Niets wordt per ongeluk gewist:** bewerk je meerdere games met verschillende opties en druk je op OK bij de lege regel, dan blijft alles zoals het is. Iets weghalen raakt geen games meer die het nooit hadden.
- **Meteen klaar:** de opstartopties openen ook voordat je bibliotheek geladen is. Wat je in Steam zelf wijzigt, valt ook op terwijl een andere wijziging nog wacht.
- **‘DLC's van je games’ op een server:** zonder venster stond er altijd dat er geen verbinding met Steam was. Nu verschijnen je DLC's daar ook.
- **Elke DLC telt:** games met meer dan 500 DLC's werden afgekapt, Train Simulator heeft er bijna 900. En bij duizenden aanbiedingen staat het venster niet meer secondenlang stil.
- **Geen vals alarm:** wissel je het land van de winkel, dan wordt niet meer elke DLC als nieuwe aanbieding gemeld. Een optie die je tijdens een controle wijzigt, raakt niet meer kwijt.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Opgelost – Idlen komt na een download altijd terug, en ‘Alles stoppen’ bereikt elke vraag aan Steam
- **Plaatsmaken eindigt altijd:** als een Steam-map niet meer antwoordde, zoals een uitgeschakelde netwerkschijf, kon het idlen voorgoed gepauzeerd blijven. Nu geldt de ingestelde maximale duur in elk geval.
- **‘Steam-downloads’ mist minder:** een kleine update die tussen twee controles begon en klaar was, staat nu in de lijst. Genegeerde games tellen toch mee als het programma kijkt of Steam bezig is, en een teruggezette klok brengt de snelheid niet meer in de war.
- **Opties werken meteen:** zet je het volgen uit, dan eindigt ook het plaatsmaken en blijft de pc daar niet meer wakker voor. Hoelang de lijst bewaard blijft, geldt direct, en een controle met de hand toont haar resultaat ook als het volgen uit staat.
- **‘Alles stoppen’ bereikt alles:** ook de vragen voor ‘Niet meer te koop’ stoppen nu. Een andere gewijzigde optie start de vragen over je Steam-level niet meer opnieuw. Terwijl je van account wisselt of offline bent, wordt de winkel met rust gelaten.
- **‘Niet meer te koop’ vraagt minder:** laat de winkel een game weg uit het antwoord, dan wordt er op zijn vroegst na een uur weer gevraagd in plaats van elke 30 seconden. Een winkel die maar weinig van je games kent, geldt niet meer als veranderd.
- **Notities blijven:** ontbreekt een game even in je bibliotheek, dan blijft de dag waarop hij uit de winkel verdween 90 dagen bewaard.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Opgelost – ‘Prijzenkast’ vult zich zonder de prestatiemodus, en ‘Stapel der schaamte’ kent je echte tempo
- **‘Prijzenkast’ blijft niet meer leeg:** hij kende alleen games waarvan de prestatiemodus de prestaties al had geteld. Nu vraagt hij naar elke game, en bij elke controle opnieuw naar games die je pas hebt gespeeld.
- **De eerste telt ook:** de eerste prestatie van een game, en alles uit een game die je net bent begonnen, staat nu bij de nieuwste en in de meldingen. Eerst kon dat alleen bij games die er al een hadden.
- **Minder vals alarm:** één game waarover Steam niets zegt, laat je profiel niet meer privé lijken. Een lege bibliotheek maakt de kast niet meer leeg, en een game met vijftig prestaties op 0,0 % verbergt de andere niet meer.
- **‘Alles stoppen’ blijft gelden:** een gewijzigde optie start de vragen aan Steam niet meer opnieuw. Wat voor het stoppen is gelezen, wordt toch gemeld.
- **‘Stapel der schaamte’ houdt accounts uit elkaar:** wissel je van SteamID terwijl de lijst wordt gelezen, dan komen de uren van het ene account niet meer in de notities van het andere.
- **Een eerlijker tempo:** wat je op een Steam Deck of een andere pc speelde, telt nu mee voor ‘Stapel der schaamte’. Nieuw opgenomen games krijgen meteen hun speelduur, en een duur die je tijdens het lezen invult gaat niet meer verloren.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Opgelost – ‘Ruimte maken’ en ‘Speeldagboek’ zeggen hetzelfde, en niets gaat weg zonder vraag
- **Overal dezelfde echte uren:** ‘Ruimte maken’, ‘Speeldagboek’ en ‘Wat speel ik vandaag?’ trekken het idlen nu op dezelfde manier af. Een game die sinds het laden van de bibliotheek was geïdled had te weinig echte uren, of leek net gespeeld.
- **Eerst gespeeld, daarna geïdled:** Steam bewaart alleen de laatste datum. ‘Ruimte maken’ vraagt nu aan het dagboek wanneer je echt hebt gespeeld, en zo'n game wordt niet meer als vergeten voorgesteld.
- **Altijd eerst een vraag:** beide lijsten met geïnstalleerde games vragen het nu voordat ze iets aan Steam geven, ook als er een back-up is. Een onvolledige back-up van savegames telt niet meer. Steam vraagt het daarna nog steeds zelf.
- **‘Alles stoppen’ blijft gelden:** een open pagina op de telefoon start het lezen niet meer meteen opnieuw. Een lijst ouder dan tien minuten wordt opnieuw gelezen als je kijkt, en een bibliotheek die Steam onder twee namen kent telt één keer.
- **Het dagboek** vindt je account ook als dat pas later bekend wordt, laat te oude sessies meteen weg en vult zich zodra de bibliotheek is geladen.
- **Telefoons:** een telefoon die een pagina niet mag zien, kan nu ook de knoppen ervan niet meer gebruiken. Dat geldt voor ‘Ruimte maken’, ‘Speeldagboek’, savegames, screenshots, Steam-level, Steam-check, prijzen en verlanglijst.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Opgelost – Veiligere kopieën van screenshots en een rustigere Steam-check
- **Er wordt nooit iets vervangen:** een kopie wordt naast haar plek geschreven, met het origineel vergeleken en krijgt pas dan haar naam. Zet een ander programma daar op hetzelfde moment een bestand met die naam neer, dan blijven beide.
- **Eén kapotte afbeelding houdt niets tegen:** een screenshot die niet te lezen is, of een game waarvan de map bestanden weigert, houdt de afbeeldingen van de andere games niet meer op. Een volle schijf wordt nu als reden genoemd.
- **De map:** ‘Ontbrekende opnieuw kopiëren’ controleert eerst of de map bereikbaar is voordat er iets wordt vergeten. Een map binnen die van Steam wordt ook onder een andere naam herkend, bijvoorbeeld via een koppeling.
- **De Steam-check vraagt rustig:** tussen twee verzoeken zit altijd een pauze. Zegt Steam dat het te veel wordt, dan wordt dat adres 15 minuten met rust gelaten, ook als je de check met de hand start.
- **De tweede blik** vraagt alleen wat twijfelachtig was, niet alles opnieuw. Een vraag die halverwege is afgebroken, telt niet meer als ‘Steam heeft iets veranderd’.
- **‘Alles stoppen’** houdt de Steam-check ook gestopt als je direct daarna een van de opties wijzigt.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Opgelost – Savegames die veilig blijven
- **Eerst gecontroleerd, dan geteld:** elke voltooide back-up wordt nog eens gelezen voordat die blijft. Een lege of beschadigde gaat niet meer door voor een back-up, en onleesbare bestanden worden genoemd.
- **Terugzetten is alles of niets:** de back-up wordt eerst gecontroleerd, en je savegames worden pas vervangen als elk bestand klaarstaat. Een volle schijf laat geen halve savegame meer achter.
- **Opruimen:** de zojuist gemaakte back-up blijft altijd, onvolledige verdringen geen volledige meer, en twee Steam-accounts op één pc verdringen elkaar niet meer.
- **Uitschakelen en verhuizen:** de pc gaat pas slapen of uit als de net gespeelde game is veiliggesteld. Terwijl de map met back-ups verhuist, wachten nieuwe back-ups.
- **‘Alles stoppen’** beëindigt nu ook een met de hand gestarte back-up, na de game waar die mee bezig is. Een gestopte blik op je Steam-level begint niet meer een halve minuut later opnieuw.
- **Wensprijzen:** weggegeven games worden gemeld, een wens van vóór de eerste bekende prijs houdt zijn waarde, en na een wisseling van land hoor je weer van aanbiedingen. Lange verlanglijsten krijgen de laagste prijs voor elke game.
- **Steam-level:** is op de website van Steam een ander account aangemeld, dan worden de kaarten daarvan niet meer met jouw level vermengd.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Opgelost – Gestopt blijft gestopt
- **Kaartenwacht:** games die je met de hand of met ‘Alles stoppen’ hebt gestopt, rusten nu echt tot er nieuwe kaarten bij komen. Eerder kon de wacht ze meteen weer starten.
- **‘Alles stoppen’ en afsluiten** beëindigen nu ook de controle op verloren 100 % en het lezen van de betaalde prijzen. Een afgebroken ronde wordt later ingehaald in plaats van als klaar te gelden, en de melding over een terugbetaaltermijn gaat niet meer verloren.
- **Van Steam-account wisselen:** betaalde prijzen en kaarten van het ene account duiken niet meer op bij het andere, en je status bij vrienden wordt hersteld voordat Steam sluit.
- **Bescherming van de terugbetaling:** gaat de kaartenwacht na een accountwissel verder, dan laat die games die je nog kunt teruggeven nog steeds met rust.
- **Een eerlijke melding:** heeft de kaartenwacht games overgeslagen, dan zegt die niet meer dat alle kaarten verzameld zijn.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Opgelost – Een verkoop wordt niet meer afgebroken
- **Inventaris verkopen:** zolang je spullen te koop worden gezet, blijft de pc aan, wachten updates en komt er bij het afsluiten een vraag. Voor een wissel van Steam-account wordt de verkoop netjes beëindigd.
- **Resterende tijd van een verkoop:** die staat stil zolang je de verkoop pauzeert of eerst aanbiedingen moet bevestigen. Eerder liep hij gewoon door.
- **Verborgen games blijven uit de meldingen:** nieuws en verloren 100 % noemen ze niet meer, en de getallen op de knoppen kloppen met de lijsten.
- **Prestaties van vrienden:** vrienden die hun uren verbergen, worden weer volledig gelezen, zodat nieuwe prestaties verschijnen. Een leeg antwoord van Steam telt niet meer als ‘geen prestaties’.
- **Nieuws:** een oud bericht kan weer op ongelezen, ook bij duizenden berichten.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Opgelost – De wijzigingen tonen weer de juiste teksten
- **Na de overstap vanaf een oude 5.x:** het venster toonde de teksten van oudere versies die vroeger hetzelfde nummer hadden. Het programma herkent zulke resten nu zelf en laadt de juiste teksten. Ook automatische updates blijven niet meer uitgeschakeld door een oude notitie.
- **De melding “staat er in het Engels”** verschijnt alleen nog bij versies waar echt iets in het Engels staat.
- **Nieuwe knop “Wissen en opnieuw opbouwen”** onder de lijst met versies: hij wist alleen de opgeslagen teksten van de wijzigingen en laadt ze opnieuw. Instellingen en speeltijden blijven onaangeroerd, en zonder internet blijven de oude teksten staan.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Toegevoegd – Browserextensie: prijs en laagste prijs op winkelpagina's
- **Prijs en laagste prijs:** op de winkelpagina van een game die je nog niet hebt, toont het kader de prijs van vandaag, de laagste prijs ooit met de datum en het verschil. Bij de laagste prijs wordt het groen. Daarvoor heb je je eigen gratis IsThereAnyDeal-sleutel nodig in de prijsinstellingen van het programma.
- **Zonder sleutel:** het kader toont de laagste prijs die het programma zelf heeft gezien en sinds wanneer het kijkt. Het beweert niet dat dit de laagste ooit was.
- **Instelbaar:** zet het uit in het programma of in de extensie, toon het ook bij games die je bezit en kies hoe dicht bij de laagste prijs het kader groen wordt.
- **Valuta:** prijzen in zloty, frank, Canadese dollar en vele andere worden nu herkend en niet meer voor euro's of Amerikaanse dollars aangezien.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Opgelost – Speeltijdplannen blijven niet meer hangen
- **Blokken met “Zoals de playlist zegt”:** had de playlist een prijs per uur of het uitspelen als doel, dan wachtte het blok eeuwig en startte er niets. Nu loopt het, en de instellingen tonen de juiste opties.
- **Een nieuw doel geldt voor elke game:** na meer uren, een ander plan of opnieuw dobbelen bleven games die al klaar waren “klaar”. Nu gaan ze door tot het nieuwe doel.
- **Oudere telefoon-apps en de opdrachtregel:** wie de uren wijzigt, wijzigt alleen de uren. Eerder kon het blok een ander soort worden.
- **Zonder venster (server):** een plan van de telefoon met een prijs als doel laadt zijn prijzen nu meteen.
- **Inhaalrekenaar:** Steam-links met een “=” erin worden geaccepteerd.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Beveiliging – Beveiligingsmeldingen gecontroleerd en lekken gedicht
- **Mappen (Linux):** een relatief pad in `XDG_CONFIG_HOME` of `XDG_DATA_HOME` wordt nu genegeerd, zoals de standaard voorschrijft. Eerder konden instellingen en de sleutel belanden in de map van waaruit het programma werd gestart.
- **Paden van buitenaf:** mappen uit systeemvariabelen, de Steam-map en de Steam-bibliotheek gaan nu door één gezamenlijke controle die alleen volledige paden accepteert. Je gegevens blijven waar ze zijn.
- **Aanmeldbrowser (Linux, macOS):** vóór het aanmelden wordt alleen een achtergebleven aanmeldbrowser van dit programma gesloten. Eerder kon ook een ander programma met een vergelijkbaar pad in de opdracht worden geraakt.
- **AppImage:** de opdrachtregel start zichzelf alleen opnieuw vanuit een echt `.AppImage`-bestand.
- **Steam Deck-plug-in:** twee gemelde lekken in een bouwhulpmiddel zijn gedicht. De plug-in zelf is ongewijzigd.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Nieuw – Lijsten in elke modus even groot, en alleen hele rijen
- **Eén grootte:** de lijsten van speeltijd, prestaties en gratis pakketten zijn nu precies even hoog, er verspringt niets meer bij het wisselen. Als je wilt, geldt dat voor alle pagina's met een grote lijst.
- **Zoom die vastklikt:** elke stap toont precies één rij meer of minder, en de rijen vullen de lijst. Onderaan wordt geen rij meer afgesneden, hoe groot het venster ook is.
- **Rij voor rij:** scrollen stopt altijd op een hele rij, nu ook na het slepen van de schuifbalk. Ook het einde van de lijst is een hele rij.
- **Op één plek ingesteld:** *Instellingen → Uiterlijk → Grootte van de lijsten en hele rijen*. Daar kies je ook een vast aantal rijen voor alle modi, de rijen per zoomstap en de rijen per wielklik.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Gewijzigd – Ranglijstjager: plaatsen en uren in één lijst, cijferkaarten bovenaan
- **Eén lijst in plaats van twee:** de volgende plaatsen en de doelen in uren staan in één lijst, gesorteerd op uren. Elke rij toont plaats en uren naast elkaar. Bij een doel als 20.000 h zie je ook naar welke plaats het leidt (≈ = geschat).
- **Makkelijker tot rechts te lezen:** om de andere rij is gekleurd en de rij onder de muis valt op. *Instellingen → Ranglijstjager → Lijst met plaatsen en doelen afwisselend kleuren* biedt rijen, kolommen, beide of niets.
- **Eerst het overzicht:** de kaarten met titels, totale speeltijd, accountwaarde en achievements staan nu boven de ranglijstjager. Dat kan uit (*Cijferkaarten boven de ranglijstjager tonen*).
- **Betere schatting:** een snelle of trage klim vertekent de plaatsen vlak onder de top 100 niet meer, en elke rij gebruikt het tempo dat boven de lijst staat.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Toegevoegd – Installatieassistent: stap voor stap door de belangrijkste instellingen
- **Bij de eerste start** stelt hij in negen korte stappen één vraag tegelijk: taal, Steam-account, speeltijd, uiterlijk, telefoon, AI, afbeeldingen en wat er gebeurt als je het venster sluit. Goede voorstellen zijn al gekozen of gemarkeerd met “aanbevolen”.
- **Niets is verplicht:** “Overslaan” sluit hem op elk moment, en alles is later in de instellingen te veranderen. Wie het programma al gebruikt, wordt niet gestoord. Je vindt hem altijd terug in de instellingen onder “Algemeen”.
- **Arabisch:** de rondjes van keuzes staan nu rechts en hun tekst wordt niet meer afgesneden.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Gewijzigd – Telefoonbediening: alles op één overzichtelijke pagina, met één QR-code
- **Drie stappen van boven naar beneden:** aanzetten, kiezen waar je de telefoon wilt gebruiken, koppelen. Direct daaronder staan je gekoppelde telefoons. Alles wat je zelden nodig hebt, staat gesorteerd onder “Geavanceerd”.
- **“Alleen thuis” of “Thuis en onderweg”:** Cloudflare is geen tweede wereld meer naast je wifi, maar komt erbovenop. Thuis blijft alles via de wifi lopen.
- **Eén QR-code in plaats van twee:** de pagina toont altijd de code die bij je keuze past. Bij “Thuis en onderweg” scan je hem één keer, daarna wisselt de telefoon vanzelf tussen wifi en postbus.

## [2.8.8] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Gewijzigd – Ranglijstjager: eenvoudige aftellingen, een tweede doel en het totaal in dagen
- **Aftellen zonder tegels:** de tijd tot de volgende etappe staat er nu net zo als de totale speeltijd, als één eenvoudige regel: 3 dagen · 21 h · 47 min · 49 s. Het hele gedeelte is compacter.
- **Twee doelen tegelijk:** naast de volgende etappe loopt een tweede aftelling naar een ver doel, 100.000 uur als je niets anders kiest (*Instellingen → Ranglijstjager → Tweede doel ernaast, in uren*, 0 = uit). In een smal venster staan ze onder elkaar.
- **Het totaal in dagen:** onder de totale speeltijd staat “= 730,4 dagen in totaal”. Dat is dezelfde tijd omgerekend, niets om op te tellen. Als je wilt wordt die opgesplitst in dagen, uren, minuten en seconden, of uitgezet (*Totale speeltijd eronder in dagen omrekenen*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Toegevoegd – Een browserextensie toont op de Steam-pagina’s hoe ver een game hier is
- **Een vak op de gamepagina:** in de winkel, in de community en bij de ruilkaarten zie je uren, doel, prestaties en of de game actief is. Eén klik start of stopt hem. Staat hij op je gratis lijst, dan zegt het vak dat ook.
- **Kleine tekens op de plaatjes:** bij het zoeken, in lijsten en op de startpagina draagt elke game uit je bibliotheek zijn uren. ▶ = actief, ✓ = doel bereikt.
- **Het pictogram in de browser:** het toont hoeveel games actief zijn. Met een klik zie je ze, stop je er één en start of stop je de speeltijd.
- **Zo krijg je hem:** Instellingen → Browserextensie → “Extensie instellen” toont de drie stappen. Hij werkt in Chrome, Edge, Brave, Opera, Vivaldi en Firefox. Hij staat nog niet in de winkels van de browsers, dus je laadt hem uit een map; na een update van het programma vernieuwt hij zichzelf. Firefox vergeet hem bij het sluiten.
- **Privé:** hij praat alleen met het programma op dezelfde pc, met een eigen sleutel. Hij ziet geen wachtwoorden en niet je Steam-aanmelding, en kan geen prestaties ontgrendelen. Als je wilt, mag hij alleen kijken.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Opgelost – De Setup geeft niet meer op vanwege een programma dat al gestopt is
- **Restanten houden de Setup niet meer tegen:** soms houdt Windows een gestopt programma tot de volgende herstart in de lijst. De Setup wilde het sluiten, kon dat niet en stopte zonder iets te wijzigen. Nu merkt hij dat het programma gestopt is en gaat verder.
- **Een fout ziet er ook zo uit:** de laatste pagina toont een kruis, zegt “Mislukt” in plaats van “Klaar” en noemt de reden en wat u kunt doen.
- **Kortere bestandsnamen:** de downloads hebben geen “Python-Tkinter” meer in hun naam. Alleen de twee updatebestanden houden het, omdat oudere versies ernaar zoeken. De releasepagina toont ze zonder.
- **Nieuwe installaties** komen in de map “Steam Idle Automation”. Bestaande blijven waar ze zijn.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Opgelost – Eén vermelding in de taakbalk en het Startmenu van Windows
- **Geen restanten meer in de taakbalkinstellingen:** vermeldingen zoals “SteamIdleAutomation.exe.sia-old7” worden verwijderd. Ze kwamen van updates van het oude venster. Vermeldingen van andere programma’s blijven onaangeroerd.
- **Het pictogram blijft ingeschakeld:** heb je het in de taakbalkinstellingen ingeschakeld en vergeet Windows dat, dan schakelt het programma het weer in. Schakel je het uit, dan blijft het uit. Nieuwe instelling: “Pictogram ingeschakeld houden in de taakbalkinstellingen”.
- **Eén snelkoppeling, “Steam Idle Automation”:** geen “Python/Tkinter” meer in het Startmenu, op het bureaublad en bij “Geïnstalleerde apps”. Geïnstalleerde kopieën hernoemen zichzelf. Verwijderen doe je via “Geïnstalleerde apps”.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Opgelost – Zelfvernietigingsmodus op de Mac
- **Het geheugen van de Mac is er:** de rode waarschuwing en het logboek tonen nu ook op een Mac het vrije en totale geheugen en de processorbelasting. Eerst stond er alleen een streepje, en de grens “Noodrem” werkte nooit.
- **Na een crash:** de app ziet nu ook op een Mac of de hele computer opnieuw is gestart of alleen de app was gecrasht.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Toegevoegd – Steam Replay in het jaaroverzicht
- **Een zesde pagina, ‘Steam Replay’:** het jaaroverzicht toont nu ook wat Steam zelf heeft geteld: uren, games, achievements, dagen op rij, uren per maand en de meest gespeelde games, naast wat de app heeft vastgelegd.
- **Niets geschat:** Steam telt van 1 januari tot en met 14 december op al je apparaten, de app alleen wat hij op deze pc heeft gestart. Dat staat ook op de pagina. Geeft Steam geen cijfers, dan staat er waarom, en een knop opent de Replay op de pagina van Steam.
- **Eerlijk gezegd:** het uitlezen is getest met echte openbare Replays. Een privé-Replay heeft je Steam-aanmelding of je Web API-sleutel nodig; dat is tot nu toe alleen met een nagebouwde Steam getest.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Opgelost – Verkeerde koppen in de instellingen
- **De juiste namen zijn terug:** “Gekoppelde telefoons” heette “Prijsverloop” en “Bij Steam aanmelden met de telefoon” heette “Playlists”, met de verkeerde uitleg. Twee delen van de app gebruikten dezelfde interne naam voor verschillende teksten.
- **Gebeurt niet nog eens:** een nieuwe test vindt interne namen die dubbel gebruikt zijn.
- **Zelfvernietigingsmodus:** sluit je de rode waarschuwing, dan vervalt de startsleutel meteen. Tot nu toe bleef die geldig tot het venster was vervaagd.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Toegevoegd – Dubbele ruilkaarten ruilen met vrienden
- **“Kaarten ruilen” in de inventaris:** het programma vergelijkt je dubbele kaarten met de openbare inventarissen van je vrienden en toont ruilen één tegen één, altijd hetzelfde spel en dezelfde soort. Andere mensen voeg je toe met hun ruillink.
- **Het kijkt alleen:** het programma verstuurt, accepteert of bevestigt nooit een aanbod. Het toont de precieze lijst en opent de ruilpagina van Steam in je browser; je stelt het aanbod zelf samen, verstuurt en bevestigt het. Een bericht voor de chat staat klaar om te kopiëren.
- **“Kaarten ruilen” in de instellingen:** wat ieder mag krijgen, hoeveel exemplaren blijven, glanskaarten, voltooide badges, prijsgrens, overgeslagen spellen en de pauze tussen twee inventarissen. In een smal venster toont de inventaris nu een lijst in plaats van afgesneden tabbladen.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Opgelost – Zeldzame crash bij het openen of sluiten van het venster
- **Het geheugen wordt altijd op de juiste plek opgeruimd:** Sinds 2.2.8 ruimt bij een open venster alleen de thread op die het venster tekent. Bij het starten en afsluiten kon een andere thread dat nog doen en een venster afbreken dat niet van hem is. Nu geldt de regel van het eerste venster tot het allerlaatst.
- **Waarom dat voor updates telt:** Terwijl de oude versie sluit, draagt ze over aan de nieuwe. Een crash op dat moment had de overdracht kunnen verhinderen.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Toegevoegd – Een volglijst met prijsalarm voor de Steam-markt
- **“Volglijst” in de inventaris:** zet er voorwerpen op met een rechtermuisklik, uit je inventaris of de hele markt, of met de link van een marktpagina. Per voorwerp kies je een laagste en hoogste gewenste prijs, een verandering in procenten, de periode en een eigen interval.
- **Het meldt alleen:** het alarm koopt en verkoopt nooit iets en vraagt Steam zonder je aanmelding. Het meldt zich één keer, is weer klaar als de prijs is teruggegaan en komt op de pc en de telefoon. In de stille uren wacht het tot die voorbij zijn.
- **“Prijsalarm” in de instellingen:** hoe vaak het controleert, welke prijs telt, hoeveel controles achter elkaar nodig zijn, herinneringen, stille uren en de pauze tussen twee vragen. Wordt het Steam te veel, dan gaat het vanzelf langzamer.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Sets met achievements en doelen
- **Tabblad “Sets”:** Rechtsklik op een spel → achievements → “Sets”. Elke update, DLC of klasse die Steam als set toont, krijgt een eigen rij met een balk, wat nog ontbreekt en wat onbereikbaar is.
- **Een doel per set:** 50%, een getal of 0 om een set dicht te laten. “Tot het doel ontgrendelen” ontgrendelt precies zoveel, standaard de meest voorkomende eerst.
- **De automatische modus houdt zich eraan:** Zijn alle sets op hun doel, dan wordt het spel afgevinkt en gaat de plek naar het volgende. Een nieuw doel opent het weer.
- **Ook met de hand:** Achievements van een ontbrekende DLC en gearchiveerde krijgen een 🧩 en worden overgeslagen als je zelf ontgrendelt, zoals de automatische modus al deed.
- **Een eerlijk resultaat:** Na het opslaan kijkt het programma nog eens en zegt hoeveel Steam er oversloeg, weigerde of terugdraaide.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Toegevoegd – Savegames van spellen die niet van Steam zijn, veiliger register
- **Spellen die niet van Steam zijn:** Het tabblad met savegames vindt nu ook die van spellen die je zelf aan Steam hebt toegevoegd en van spellen in mappen die je opgeeft. Het zoekt ze op in de Ludusavi-database (ongeveer 2.700 spellen die niet op Steam staan, plus spellen die ook elders bestaan).
- **Eigen spellen:** Voor alles wat geen enkele lijst kent, voer je een naam in en kies je de mappen of bestanden. Back-ups maken en terugzetten werkt zoals bij elk ander spel. Hele schijven en mappen zoals Documenten worden geweigerd.
- **Register veilig terugzetten:** Vóór het terugzetten worden nu ook de huidige registersleutels geback-upt, en de vraag noemt de sleutels. Alleen sleutels die de database aan dit spel toewijst, worden geschreven; al het andere in een back-up blijft buiten. Is een deel van de back-up beschadigd, dan verandert er helemaal niets.
- **Geen halve waarden meer:** Unity-spellen bewaren sommige getallen in een ongewone vorm die back-ups vroeger doormidden sneden. Ze blijven nu byte voor byte behouden. Nieuwe opties: ook sleutels voor alle gebruikers, nieuwere waarden houden of precies terugzetten, maximale grootte. Registersavegames van spellen die op Linux via Proton draaien, zijn nog niet inbegrepen.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Opgelost – Het venster stond stil terwijl alleen de achtergrond bezig was
- **Free Packages:** De pagina las Steams lange pakketlijst steeds opnieuw in het venster zelf. Dat gebeurt nu op de achtergrond, en alleen als Steam de lijst heeft gewijzigd.
- **Inventaris en statistieken:** Prijzen na kosten worden één keer per prijs berekend in plaats van één keer per regel. De statistieken worden naast het venster geteld.
- **Geen spel verloren bij een update:** Had Windows of een opruimprogramma de tijdelijke map geleegd, dan konden losse spellen niet aan de nieuwe versie worden overgedragen. De map wordt nu gewoon opnieuw aangemaakt.
- **Het logboek noemt de schuldige:** Reageert het venster langer dan 1,5 seconde niet, dan staat in het logboek ook welk ander deel van het programma bezig was.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Opgelost – “19 nog niet geladen”, terwijl alles er al was
- **Goed geteld:** Pakketten uit de livestroom en gratis DLC's stonden in de lijst, maar niet in het aantal *geladen*. De pagina vroeg dus om pakketten die geen klik kon laden. Nu telt alles wat in de lijst staat, en ontbreekt er alleen iets zolang het zoeken echt niet klaar is.
- ***ALLES laden* antwoordt:** Terwijl er pakketten werden toegevoegd of het programma op Steam wachtte, liet een klik helemaal niets zien. Nu meldt een kort bericht het resultaat.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nieuw – Elke game brengt zijn gratis DLC's mee
- **Eerst de game, meteen daarna de DLC's:** telkens als er een game bij komt, vraagt het programma aan Steam welke DLC's gratis zijn en zet die als volgende klaar. De basisgame is er dan al, en ‘heeft de basisgame nodig’ gebeurt bij hen niet meer.
- **Games die je al hebt:** die worden op de achtergrond doorlopen, en na 14 dagen opnieuw. Wat wordt gevonden, staat in de lijst met het aantal achievements. Wat geld kost, valt af.
- **Gratis, maar alleen via Steam:** sommige gratis DLC's hebben geen pakket op het web, alleen Steam zelf kan ze toevoegen. Ze blijven bij de overgeslagen items staan, een rechtsklik opent ze in Steam, en op verzoek doet het programma dat zelf.
- **Jij kiest:** negen opties in het nieuwe vak *Gratis DLC's van je games*: welke games, wat vooraan komt, wat zonder start wordt toegevoegd, meldingen en hoe vaak opnieuw wordt gekeken.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Opgelost – Vast op 244 van 1001: de rest hoort bij een DLC
- **De run gaat verder:** Steam ontgrendelt geen achievements van een DLC die niet op je account staat, en toch klopte het programma op elke deur. Nu vraagt het Steam eerst, laat ze weg, vinkt het spel af zodra de rest klaar is en geeft de plek aan het volgende. Door de ontwikkelaar gearchiveerde achievements worden ook overgeslagen.
- **‘Ontbrekende DLC's’:** een knop boven de achievementlijst toont elke DLC met het spel, het aantal achievements en de prijs. Een gratis DLC opent met één klik in Steam; het programma koopt of haalt nooit iets vanzelf.
- **Komt vanzelf terug:** zodra de DLC op het account staat, 10 minuten nadat je hem in Steam hebt geopend of na 7 dagen, is het spel weer open. Alles is instelbaar en uit te zetten.
- **Geen pauze na een weigering:** weigert Steam een achievement, dan wacht het programma niet meer voor het volgende.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Toegevoegd – Het prijsverloop van de hele markt
- **‘Prijsverloop van de hele markt’ (standaard uit):** laadt wat elk van de ongeveer 460.000 voorwerpen heeft gekost sinds het bestaat: eerst die van jou, langzaam en zonder je aanmelding. Dat kost ruwweg zes tot zeven weken looptijd en een halve gigabyte; het programma rekent beide uit voordat het begint. Het gaat na elke herstart verder, kan worden gepauzeerd en wacht zolang je inventaris of de marktlijst laadt. Bereik, volgorde, periode, tempo en grootte zijn instelbaar.
- **‘Hoe vaak bijwerken’:** je eigen voorwerpen (elke dag) en de hele markt (elke 7 dagen, eerst 30) hebben nu elk een eigen interval, van dagelijks tot jaarlijks of alleen met de hand. Voordat de hele markt elke dag wordt geladen, waarschuwt het programma met cijfers: ongeveer 14 GB download per maand.
- **Eén keer geladen, gratis aangevuld:** daarna voegt elke update van de marktlijst de nieuwe prijs toe. De marktweergave heeft een kolom van 30 dagen, en een grafiek opent zonder Steam opnieuw te vragen.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Gewijzigd – Alle cache-instellingen op één plek
- **Alles onder Instellingen → “Cache & Steam-catalogus”:** de opties voor inventaris, verloop, marktprijzen, gamebundels, ProtonDB, speelduur, prestatiepercentages, familie, ranglijsten, pings en afbeeldingen stonden verspreid over andere pagina's en vensters. Ze staan nu hier, gesorteerd op onderwerp; al je waarden blijven zoals ze waren.
- **Snel gevonden:** knoppen bovenaan springen naar elk onderwerp. De zoekfunctie vindt ook het verloop van je voorwerpen, en een resultaat brengt je direct naar de juiste plek.
- **Het verloop is makkelijker te laden:** naast de opties staan knoppen om het te bekijken, de inventaris nu te lezen en prijsverlopen te laden. Op de oude plekken blijft een knop naar de cache-instellingen.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Opgelost – Vastlopers tijdens het laden van de inventaris
- **Geen stilstand meer:** bij een grote inventaris kon het venster telkens secondenlang stilstaan terwijl prijzen of prijsverlopen werden geladen. In onze meting met 1.137 regels vult de lijst zich nu ongeveer 14 keer zo snel, en zolang een andere pagina open is, wordt er niets berekend.
- **De Steam-markt zegt waarom hij wacht:** hij pauzeert zolang je inventaris vragen stelt aan Steam, maar toonde alleen dat hij vroeg welke games een markt hebben. Nu staat er dat hij wacht en dat er niets verloren gaat.
- **Meteen verder na een herstart:** hij gaat direct verder op de bewaarde plek, zonder de gamelijst opnieuw op te vragen.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Duidelijkere instellingen:** ‘Alles vanzelf opnieuw laden’ heet nu ‘Automatisch bijwerken’, bij de Steam-markt en bij de bundels. Bij de Steam-markt wordt niets verwijderd. De marktkaart zegt ook welk spel wordt gelezen: het begint met Steam zelf.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Toegevoegd – Een logboek voor de inventaris
- **Elk item heeft een verloop (standaard uit):** eenmaal aan noteert elke lezing van de inventaris met datum en tijd wat nieuw, weg, meer, minder, duurder of goedkoper is. Geeft Steam de inventaris van een spel niet af, dan telt die niet als weg. De tijd daarvoor is niet in te halen.
- **‘Verloop’:** een nieuwe weergave toont alle veranderingen; ‘Wat er op een dag was’ laat zien wat je op een willekeurige dag had en wat het toen waard was. Rechtsklikken op een item en ‘Aantal en prijs in de tijd’ toont de grafiek, de lijst en de export als CSV.
- **Jij kiest hoe lang:** 3, 7, 14 of 30 dagen, 3 of 6 maanden, 1 jaar, alles of een eigen aantal dagen; voor alle items of voor één item. Bij een kortere tijd wordt gevraagd voordat oudere regels verdwijnen. De inventaris kan elke 24 uur vanzelf worden gelezen, zodat geen dag ontbreekt.
- **Grafieken** van prijzen en waarde bieden nu ook 3, 7 en 14 dagen en 6 maanden.

### Opgelost – Een zeldzame crash
- **Zoeken naar een vastloper kon zelf een crash veroorzaken:** Sinds v2.3.9 noteert het logboek waar het venster vastzat. Daarbij kon een half getekend deel van het venster te lang blijven bestaan, en het programma kon crashen. Nu leest het alleen mee.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Opgelost – Het venster wachtte op de cache
- **Wijzigingenlijst zonder pauze:** hij stond al in de cache, maar bij het openen moest het venster wachten tot een ander deel van het programma een grote lijst had opgeslagen. Kort na de start kon dat seconden duren. Nu wordt hij naast het venster gelezen.
- **Lezen wacht niet meer op opslaan:** dat geldt voor alle lijsten in de cache, zoals prijzen, pakketten en bibliotheek.
- **Het logboek zegt waar het haperde:** reageert het venster langer dan 1,5 seconde niet, dan noteert het logboek wat het aan het doen was.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Toegevoegd – De inventaris onthoudt alles
- **Inhoud en prijzen blijven:** de pagina Inventaris opent meteen met de laatst bekende stand, ook zonder internet of aanmelding. Oude prijzen worden grijs in plaats van te verdwijnen. Er wordt nooit op basis van een oude prijs verkocht; eerst wordt Steam opnieuw gevraagd.
- **‘Prijsverloop’:** rechtsklikken op een voorwerp toont de grafiek met verkochte aantallen; daarnaast zijn er een kolom met de trend over 30 dagen en export als CSV. ‘Waardeverloop’ laat zien wat je inventaris van dag tot dag waard was.
- **‘Hele markt’ (standaard uit):** zet ongeveer 460.000 voorwerpen met prijs en aanbiedingen in de cache en maakt ze doorzoekbaar. Er wordt langzaam en zonder je aanmelding gevraagd, de plek wordt onthouden en pauzeren kan altijd. Alle grenzen zijn instelbaar.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Opgelost – Gevonden in het logboek van dagelijks gebruik
- **Een bestand in gebruik telt niet meer als beschadigd:** hield een virusscanner of synchronisatieprogramma een instellingenbestand even vast, dan nam het programma de oudere reservekopie. Nu wacht het kort en leest het bestand opnieuw.
- **Spellen die Steam weigert:** zonder licentie op je account mislukten ze bij elke run met een fout. Weigert Steam een spel twee keer terwijl het online is, dan blijft het nu een tijdje buiten beschouwing en wordt het later opnieuw gevraagd.
- **Inventaris en markt:** herkent de Steam-community je aanmelding niet, dan toont de inventarispagina nu de knop die je erheen brengt. Het programma wacht ook niet meer steeds opnieuw tot 20 seconden.
- **Evenementenhulp:** na het laatste spel van de lijst geeft hij Steam even de tijd om het sale-item toe te voegen voordat hij voor die dag stopt.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Gewijzigd – Nog maar één venster
- **Het klassieke venster is weg:** het werd met Tkinter getekend en haperde. Wie het gebruikte, krijgt na de update vanzelf het nieuwe venster (Qt); instellingen en lopende spellen blijven. Terug kan met de oudere versies in het updatevenster of met de afscheidsrelease.
- **Nu ook in het nieuwe venster:** een knop voor de gratis IsThereAnyDeal-sleutel, “32/32 vol” bovenaan, een hint bij een API-sleutel met de verkeerde lengte, een melding als opslaan mislukt en meer regels in het logboek.
- **Zeldzame crash direct na de start:** het geheugen wordt nu alleen nog opgeruimd in de thread die het venster tekent, nooit midden in het tekenen. Dat was de waarschijnlijkste oorzaak.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Opgelost – Pakketten zoeken
- **Oude pakketten verdwijnen:** Was de pakkettencatalogus voor het eerst compleet, dan kon de zoekfunctie verouderde pakketten blijven tonen. Nu verdwijnen ze meteen.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Opgelost
- **Instellingen in het nieuwe venster:** opties onder een ingeklapt blok *Geavanceerd* verdwenen mee, bijvoorbeeld de cachetabel. Ze zijn weer zichtbaar.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Nieuw – De speeltijdlijst filteren
- **Tabbladen boven de speeltijdlijst:** *Alle*, *Open*, *Klaar* en *Overgeslagen*, elk met het aantal games, net als bij Achievements en Free Packages. In het klassieke en het nieuwe venster.
- **Altijd live:** een game die zijn doel bereikt, gaat vanzelf van *Open* naar *Klaar*. De gekozen volgorde blijft, en Speeltijd en Achievements onthouden elk hun eigen tabblad.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Nieuw – Pc-verlichting in de kleuren van het venster
- **Toetsenbord, muis, ventilatoren en geheugen doen mee:** ze tonen dezelfde bewegende kleuren als het rondlopende licht van het venster, in dezelfde maat. Een langzame komeet glijdt van lampje naar lampje in plaats van te springen.
- **Twee wegen, niets te installeren:** via OpenRGB als je dat al gebruikt (zet daar ‘SDK Server’ aan), anders via dynamische verlichting van Windows, die alleen werkt zolang het venster vooraan staat.
- **De oude verlichting komt terug:** bij uitschakelen, bij afsluiten en na een crash bij de volgende start. De kleuren worden nooit in het geheugen van de apparaten geschreven.
- **Standaard uit, met veel opties:** effect, kleuren, richting, snelheid, helderheid, één licht door alle apparaten of een hele ronde op elk, alleen zolang er games draaien, en een vinkje per apparaat. In beide vensters.
- Experimenteel: nog niet getest met echte RGB-apparaten. Of het bij jou werkt of niet, laat het ons weten in een GitHub-issue.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Verbeterd – Het nieuwe venster loopt soepel
- **Thema’s en pagina’s:** een nieuw thema bevriest het venster niet meer. Wat je ziet verandert meteen, de rest volgt. Pagina’s en menu’s openen zonder trage animatie, en grote groepen instellingen worden stukje bij beetje opgebouwd.
- **Looplicht:** een langzame komeet glijdt nu gelijkmatig in plaats van schokkerig.
- **Lijsten:** alle actieve games zijn groen. Een klik op een lege plek heft de selectie op, en die blijft bij haar game als de lijst korter of langer wordt. Enter opent de geselecteerde game, het gamemenu meldt een ontbrekende licentie en het kopiëren van een AppID wordt bevestigd.
- **Tests:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Verbeterd – Eerst het venster, dan de rest
- **Het venster blijft na de start niet meer hangen:** de onzichtbare instellingenpagina werd bij elke start opgebouwd en blokkeerde het venster zolang de bibliotheek werd gelezen. Dat gebeurt nu pas als je de pagina opent. In een test met een bibliotheek van 8 seconden daalde de langste blokkade van 8 seconden naar een halve seconde (Linux).
- **Na elkaar:** lopende spellen en het overzicht komen eerst. De Steam-aanmelding, de Steam-catalogus en de profielcontrole volgen één voor één. De bibliotheek wacht ook niet meer tot 20 seconden op de onzichtbare browser die de aanmelding vernieuwt. Bij de algemene instellingen kun je *Alles tegelijk* kiezen en de pauzes instellen.
- **Opgelost – een start vlak voor een update ging verloren:** wie op Start drukte terwijl de bibliotheek nog werd gelezen en het programma voor een update herstartte, had daarna geen run. Nu start de nieuwe versie die. Na een update wordt de bibliotheek één keer gelezen in plaats van twee keer.
- **Opgelost – het gesloten venster stopt nu echt:** op één pc bleef het programma van het klassieke venster na het sluiten onzichtbaar achter en hield het urenlang 2 GB gereserveerd. Het stopt nu direct na het opslaan, net als het nieuwe venster.
- **Tests:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Verbeterd – Een kwart van het geheugen
- **Veel minder RAM:** met de hele Steam-catalogus (317.000 apps) gebruikte het venster 1.393 MB, nu 331 MB (gemeten op Linux).
- **Jij kiest:** onder ‘Cache en Steam-catalogus’ staan *Automatisch*, *Alles in het RAM* en *Alleen het actieve deel* (210 MB in dezelfde test). *Automatisch* houdt alles vast vanaf 24 GB ingebouwd RAM; de grens en het aantal apps dat blijft zijn instelbaar. Met *Alleen het actieve deel* duurt zoeken met filters in de winkel een paar seconden.
- **Lichtere spelprocessen:** het kleine proces van elk spel laadt de instellingen niet meer. Bij 32 spellen tegelijk telt dat op.
- **Tests:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Opgelost
- **Nieuw venster en servermodus:** wie een lopende servermodus met “Ja” wilde beëindigen, kreeg alleen de melding dat die beëindigd was. Nu stopt hij echt.

## [2.0.1] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Opgelost – Qt
- **Het nieuwe venster (Qt) hangt veel minder vaak:** werk op de achtergrond gaat opzij zolang het venster tekent.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Nieuw – Jaaroverzicht
- **Het personeelsdossier van je pc:** de knop *Jaaroverzicht* op de statistiekpagina opent een dossier met vijf bladen: Prikkaart, Diensten, Taken, Eervol, Getuigschrift. Elk blad kan als afbeelding worden opgeslagen.
- **Alleen wat bewezen is:** het telt vastgelegde sessies en de ontgrendeltijden van Steam, schat niets en vermeldt vanaf welke dag er gegevens zijn. Bij de eerste start leest het oudere sessies uit het eigen logboek van het programma. Bij meerdere Steam-accounts slaat het dat over, omdat het logboek niet zegt van wie een sessie was.
- **Zes opties:** bijvoorbeeld het aantal spellen op de lijst, spelnamen verbergen of nuchtere zinnen in plaats van de knipoog.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Opgelost – Cachelijst
- Een klik op de tagnamen of Workshop-namen in de cachelijst toont weer waar de cache voor is, in plaats van niets.
- **Tests:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Opgelost – Het venster blijft op zijn monitor
- **Na een update terwijl het geminimaliseerd was:** een klein venster kon daarna op de hoofdmonitor openen. Het wordt nu eerst op zijn plek gezet en dan geminimaliseerd.
- **Verplaatst of verborgen:** een gemaximaliseerd venster dat met Win + Shift + pijltoets naar een andere monitor is verplaatst, opent daar de volgende keer, en een venster dat naast de klok is verborgen houdt zijn laatste plek.
- **Tests:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Opgelost – Speeltijd wordt één keer geteld
- **Na stoppen of pauzeren:** een sessie wordt niet meer opgeteld bij uren die Steam al heeft bijgewerkt. Eerder golden zulke spellen als klaar en werden ze bij de volgende start overgeslagen, tot het programma opnieuw werd gestart.
- **Tests:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Gewijzigd – Een opgeruimd nieuw venster met zoom
- **Elke taak heeft een eigen menu-item:** speeltijd, achievements en *Gratis pakketten* staan nu gelijkwaardig naast elkaar, gesorteerd onder *Idlen*, *Games* en *Overzicht*. Het menu toont de namen en hoeveel games er draaien.
- **Wisselen wisselt echt:** na een klik op achievements blijft de oude speeltijdlijst niet meer staan terwijl het programma bezig is. De zoekvakken staan weer boven hun kolommen.
- **Zoom:** maak de lijsten groter of kleiner met de knoppen naast het zoekveld, Ctrl + muiswiel of Ctrl + en Ctrl − (70–250 %). Ook het hele venster kan groter (80–200 %, na een herstart).
- **Instellingen zoals in Windows:** compact, in het midden en gesorteerd in vijf gebieden in plaats van uitgerekt over het hele scherm. Updates hebben een eigen pagina.
- **Tests:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nieuw – Regelnummers in elke spellenlijst
- **Nummers helemaal links:** de lijsten *Speeltijd* en *Achievements* tellen nu hun regels, zoals Free Packages al deed: gewone nummers die tijdens het scrollen laten zien waar je in de lijst bent. Na elke nieuwe volgorde, elk tabblad en elke zoekopdracht begint het tellen weer bij 1.
- **Alleen houvast:** de nummers sorteren niets; de volgorde komt nog steeds uit het menu. Een klik op “#” verandert niets, en het nutteloze zoekveld erboven bij Free Packages is weg.
- **Uit te zetten:** nieuwe optie in de instellingen van beide vensters, opgeslagen als `row_numbers` in `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

- **Tests:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Opgelost – Het nieuwe venster is vloeiend en toont zijn lijsten
- **Filters tonen hun spellen weer:** *Nog open*, *Klaar* en de andere filters bij prestaties bleven leeg na een klik. *Free Packages*, het opslagbeheer en de markt hadden dezelfde fout. Een wissel duurt nu enkele honderdsten van een seconde.
- **Scrollen opnieuw gebouwd:** één glijbeweging die het wiel meteen volgt en niet langer duurt als het programma bezig is. Touchpads en vrij draaiende wielen glijden ook. Regels worden één keer getekend en daarna alleen verschoven.
- **Afbeeldingen zijn er al:** opgeslagen afbeeldingen van de hele bibliotheek komen na de start in het geheugen. Ontbrekende worden rustig bij Steam opgehaald.
- **Speeltijd en prestaties wisselen meteen,** en een traag antwoord van Steam na een mislukt spel houdt het venster niet meer op.
- **Instelbaar:** gevoel bij het glijden, getekende regels, vooruitlezen, vooraf ophalen en geheugen voor afbeeldingen (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` in `config.json`).
- **Tests:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Opgelost – Kleine vensters
- **Nieuw venster:** in een smal venster gaan rijen knoppen verder op een tweede regel, klapt het filterpaneel in en blijven spelnamen leesbaar in plaats van te krimpen tot drie letters.
- **Klassiek venster:** de statusregel onderaan en de knoppen van de SteamDB-import waren uit beeld geduwd en zijn weer zichtbaar. Rijen knoppen gaan verder op een tweede regel, en de filters van *Free Packages* klappen in een laag venster in tot één regel (een klik op de titel opent ze).
- **Opdrachtregel en server:** gewijzigde familie- en doelinstellingen worden ook opgemerkt terwijl de bibliotheek laadt.
- **Tests:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Gewijzigd – Nieuw venster (Qt)
- **Vloeiend en modern:** het programma opent met een nieuw venster. Lijsten scrollen vloeiend en stoppen op hele rijen, en het ziet er op Windows, macOS en Linux hetzelfde uit. Alle pagina's en alle opties zijn verhuisd.
- **Designs en rondlopend licht:** kant-en-klare designs of eigen kleuren, plus een gekleurd licht dat rond het venster, de kaarten of de tabel loopt. Alles is instelbaar en kan uit.
- **Geen grafische overlay:** het venster tekent zonder Direct3D en OpenGL, dus MSI Afterburner en RivaTuner blijven buiten beeld.
- **Het klassieke venster blijft voorlopig:** *Klassiek venster* linksonder start het programma daarmee opnieuw, *Nieuw venster (Qt)* in de instellingen daarvan brengt je terug. Lopende games gaan door.
- **Goed om te weten:** de download is groter omdat Qt wordt meegeleverd. Waar het nieuwe venster niet kan openen (bijvoorbeeld macOS vóór 14), opent vanzelf het klassieke.
- **Opgelost – na een pauze:** had het programma gepauzeerd omdat je zelf speelde, een ander apparaat in gebruik was of een schema dat vroeg, dan stopten de gepauzeerde spellen direct na de herstart weer en vielen ze uit de sessie. Nu gaan ze verder.
- **Tests:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Opgelost – Herstart na een update
- **Het venster is meteen bruikbaar:** de winkelcatalogus en de prijslijst worden op de achtergrond gelezen. Voorheen kon het programma na de start zo'n tien seconden “reageert niet” tonen.
- **Lopende games lijken niet meer gestopt:** tot de nieuwe versie ze heeft overgenomen, staat dat erbij. *Start* blijft zo lang geblokkeerd, zodat geen game dubbel draait.
- **Juiste monitor:** een gemaximaliseerd venster opent op de monitor waar het stond, niet op de hoofdmonitor.
- **Tests:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Toegevoegd – Opdrachtregel en servermodus
- **Typen in plaats van klikken:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` en meer besturen het draaiende programma, met `--json` en afsluitcodes voor scripts.
- **Servermodus:** `steam-idle serve` draait zonder venster, met dezelfde instellingen, schema's, pauzes, telefoonbediening en AI-toegang. Hij wacht op Steam, pauzeert als Steam weg is en stopt netjes.
- **Docker-image:** `ghcr.io/rheinwolf/steam-idle-automation:server` met Steam en een browservenster om je aan te melden. Aanmelden doe je zelf. Aanmelden en idlen in de container zijn nog niet met een echt account getest.
- **Instelbaar:** nieuwe groep *Opdrachtregel en servermodus* (`cli_*`, `server_*` in `config.json`). Prestaties vragen elke keer `--yes`.
- **Tests:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Opgelost – Muiswiel scrolde twee vensters tegelijk
- **Alleen het venster onder de muis scrolt:** met het tabblad *Instellingen* open scrolde het muiswiel in een tweede venster (savegames, prestaties, lijsten, elk dialoogvenster) ook de instellingenpagina erachter. De pagina luisterde naar elke muiswielbeweging van het hele programma. Nu scrolt ze alleen als de muis boven de pagina zelf staat; een tekstvak of lijst in de pagina die nog kan scrollen houdt het muiswiel, en een keuzelijst of getalveld verschuift de pagina niet meer terwijl de waarde verandert.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Opgelost – Venster bevroor bij "Naar updates zoeken"
- **Geen bevriezing meer:** als Windows het programma niet in zijn eigen map laat schrijven (meestal een installatie voor alle gebruikers in Program Files), bevroor *Naar updates zoeken* – en de automatische controle elke 6 uur – het hele venster zodra er een nieuwe versie was. De games liepen op de achtergrond door tot het programma werd gesloten. De oorzaak was de schrijftest van de ingebouwde updater: Windows antwoordt "toegang geweigerd" en de tijdelijke-bestandenfunctie van Python leest dat als "naam al bezet" en probeert de volgende naam – tot zo'n twee miljard keer. De test schrijft nu één proefbestand en antwoordt meteen.
- **Belangrijk voor 1.3.8–1.4.3:** installeer 1.4.4 één keer met de `…-Windows-Setup.exe` van de releasepagina; het updatevenster van de oude versie zou weer bevriezen.
- **Tests:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Toegevoegd – Het programma spreekt 17 talen
- **15 nieuwe talen:** Frans, Spaans, Italiaans, Portugees (Brazilië), Nederlands, Pools, Russisch, Oekraïens, Turks, Japans, Chinees (vereenvoudigd), Chinees (traditioneel), Koreaans, Arabisch en Hindi komen bij Engels en Duits – alle ongeveer 1.530 teksten van het programma, met dezelfde plaatsaanduidingen (een test controleert ze allemaal).
- **Volgt de systeemtaal:** *Instellingen → Taal* begint op *Auto / System* (aanbevolen). Het programma gebruikt dan de weergavetaal van Windows (op macOS/Linux de systeemlocale) en valt terug op Engels als die taal niet bij de 17 hoort. Elke taal kan ook met de hand worden gekozen; `config.json` bewaart ze als `language` (leeg = automatisch). Een wijziging geldt na een herstart, en het programma meldt dat.
- **Getallen en Steam-teksten passen erbij:** talen die 1,5 schrijven krijgen een decimale komma, en Steam-pagina's en prestatienamen worden in de gekozen taal opgevraagd (Hindi gebruikt Engels, omdat Steam geen Hindi heeft).
- Arabisch wordt van links naar rechts getoond, omdat Tkinter geen rechts-naar-links-opmaak kent. Het Flutter-programma spreekt nog steeds Engels en Duits.
- **Tests:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Geen eigen wijzigingen – zie het [gezamenlijke wijzigingslogboek](CHANGELOG.md).
- **Tests:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Toegevoegd – De hele Steam-catalogus cachen, caches in een eigen map
- **Hele Steam-catalogus (optioneel, standaard uit):** *Instellingen → Hele Steam-catalogus cachen* laadt de app-lijst en het aantal prestaties van **elke app op Steam** (Web API-sleutel + SteamID64) en voert de Steam-profielcontrole ("Steam is learning about this game") uit voor elk spel met prestaties – je eigen spellen eerst. Een nieuw spel is dan al bekend als het binnenkomt. Opgeslagen, gesorteerd 0 tot ∞, in `steam_catalog.json`.
- **Bijwerken of opnieuw opbouwen:** *Catalogus bijwerken* vraagt alleen nieuwe en gewijzigde apps op (ook automatisch één keer per dag); *Catalogus opnieuw opbouwen …* verwijdert na een vraag `steam_catalog.json` en `profile_features_cache.json` en begint bij nul. De eerste volledige profielcontrole duurt ongeveer twee dagen op de achtergrond (één winkelpagina per 2,5 seconden), daarna komen alleen nieuwe spellen erbij.
- **Free Packages** gebruikt de prestatie-aantallen van de catalogus en vraagt ze niet meer aan Steam.
- **Cachemap:** alle caches staan nu in een eigen map, los van instellingen en voortgang – standaard `<gegevensmap>\cache`, elke andere map is te kiezen in de instellingen. Bestaande caches verhuizen er één keer heen, niets wordt overschreven of opnieuw geladen; updates raken ze nooit aan. Beide programma's gebruiken dezelfde map (`config.json`-sleutel `cache_dir`).
- **Tests:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Toegevoegd – Native Windows ARM64-downloads
- **Windows ARM64:** nieuwe downloads voor ARM-laptops (bijv. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Het venster draait als native ARM64-code in plaats van in de x64-emulatie van Windows.
- **Steam-deel blijft x64:** Valve levert de Steam-bibliotheek (`steam_api64.dll`) alleen voor x64, en een ARM64-programma kan die niet laden. Daarom blijft de kleine worker per spel x64 en draait die in de emulatie van Windows, net als Steam zelf op ARM-laptops. Hij zit in de ARM64-download als `steam_worker_x64.exe`.
- **Updates blijven ARM64:** de ARM64-versie werkt zich alleen bij met ARM64-bestanden, de x64-versie kiest ze nooit.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Gewijzigd – Elk JSON-bestand is leesbaar en gesorteerd
- **Gesorteerd van A tot Z en van 0 tot oneindig:** elk gegevensbestand dat het programma schrijft (instellingen, lijsten met voltooide games, Steam-profielcontrole, winkelcaches, prijzen …) toont zijn items nu in leesvolgorde: namen alfabetisch, AppID's op waarde (9 vóór 10 vóór 100). Een nieuw gecontroleerde game komt op zijn plek in plaats van onderaan.
- **Overal leesbaar:** alle JSON-bestanden gebruiken nu de leesbare opmaak met één item per regel; geen enkel bestand is nog één eindeloze regel. Het logbestand blijft zoals het is.
- **Volgorde met betekenis blijft:** lijsten waarvan de volgorde ertoe doet (collectieregels, zoekvolgorde, tijdlijnen) houden die. AppID-lijsten (uitsluitingslijst, extra AppID's, pauze-uitzonderingen) worden gesorteerd opgeslagen.
- **Gelijk in beide apps:** Python en Flutter schrijven precies hetzelfde bestand. Bestaande bestanden worden bij de volgende keer opslaan gesorteerd.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Toegevoegd – Elke release heeft een package
- **Packages voor elke release:** de workflow *Record a deployment* controleert nu ook of de versie zijn package op ghcr.io heeft. Ontbreekt het, dan bouwt hij het één keer vanaf de tag van die versie en publiceert het. Alleen 0.0.3 ontbrak; alle andere releases hadden er al een.
- **Deployments voor elke release:** alle 111 releases, van 0.0.3 tot 1.1.4, staan nu als GitHub-deployments geregistreerd met een link naar hun releasepagina.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Gewijzigd – Windows-.exe-bestanden lijken voor Microsoft Defender niet meer op malware
- **Eigen bootloader:** de machine learning van Microsoft Defender zag de Portable van v1.1.4 aan voor een "Trojaans paard" – vals alarm. De oorzaak is de kant-en-klare PyInstaller-bootloader (de kleine uitpakker aan het begin van de .exe), die duizenden malwarebestanden byte voor byte delen. Elke release bouwt nu zijn eigen bootloader uit de broncode, en een controle stopt de release als de standaardversie terugkomt.
- **Bestandsdetails:** elke Windows-.exe vermeldt nu uitgever (Rheinwolf), product, versie en copyright (rechtsklik → *Eigenschappen* → *Details*).
- **FAQ:** wat te doen als Defender of een andere virusscanner het programma meldt.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Toegevoegd – Volledige roadmap, elke release wordt een deployment
- **Roadmap weer volledig:** de roadmap in de README (Engels en alle 16 vertalingen) toont weer elke uitgebrachte versie, van 0.0.2 tot 1.1.4. Een nieuwe test zorgt ervoor dat geen versie verschijnt zonder haar regel.
- **Deployments:** elke voltooide release wordt nu vastgelegd als GitHub-deployment (omgeving *release*) met een link naar de releasepagina, pas als alle bestanden zijn geüpload. Oudere versies kunnen worden vastgelegd met de nieuwe workflow *Record a deployment*.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Toegevoegd – Steam-profielcontrole: uitgelegd in de instellingen + opnieuw beginnen
- **De instellingen tonen de controle:** onder *Zoals het Steam-profiel* zegt een live regel hoe ver ze is (bijv. *1.514 van 2.600 games gecontroleerd – bezig, hooguit nog ongeveer 45 min*; daarna: hoeveel tellen, hoeveel Steam weglaat, hoeveel geen winkelpagina hebben), plus een eenvoudige uitleg waarom het getal als schatting begint en game na game exact wordt.
- **Controle opnieuw starten …** (vraagt eerst) verwijdert `profile_features_cache.json` volledig, inclusief reservekopie, en controleert alle games opnieuw – handig als het getal vreemd lijkt of de controle met fouten stopte. Een controle die nog loopt stopt en kan het oude bestand niet terugschrijven.
- **Opgelost – Steam-profielgetal te hoog:** de snelkoppelingen „meer dan 100 achievements” en „Steam-ruilkaarten” golden als „telt voor het profiel” – fout bij oudere games („18+”: 5.000 achievements, „Deuterium Wars”: kaarten, beide laat Steam weg). Nu wordt de winkelpagina van elke game gelezen; oude caches vergeten hun „telt”-antwoorden eenmalig en controleren ze opnieuw.
- **Tests:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Toegevoegd – Naast de klok doorlopen + venstergeheugen
- **Wat de X doet:** *Instellingen → Extra's → X-knop van het venster*: elke keer vragen, naast de klok doorlopen of afsluiten. De vraag heeft *Keuze onthouden*.
- **Pictogram naast de klok (meldingsgebied):** linksklik = klein overzicht in de kleuren van de app (Speeltijd, Prestaties, Free Packages met status, voortgangsbalk, aantallen en resterende tijd), dubbelklik = venster openen, rechtsklik = menu met status, *Venster openen*, Speeltijd en Prestaties starten/stoppen en *Afsluiten*. De tooltip toont een samenvatting. Optioneel verbergt ook de minimaliseerknop het venster daar. Praat rechtstreeks met Windows, zonder extra pakketten.
- **Venstergeheugen:** monitor, positie, grootte en gemaximaliseerd/volledig scherm (**F11**) komen bij de volgende start terug. Is die monitor weg, dan opent het venster op de hoofdmonitor in plaats van buiten beeld.
- **Autostart *geminimaliseerd*** gaat naast de klok als het pictogram in gebruik is.
- **Tests:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Opgelost – *Claude Desktop verbinden* met nieuwere Claude Desktop-versies
- **Weer het juiste bestand:** nieuwere Claude Desktop-versies hebben hun gegevens verhuisd naar `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. De knop schreef nog in de oude map, waar alleen een verhuisbriefje ligt, dus Claude zag het programma nooit. Nu vindt hij de nieuwe map (direct of via het briefje) en schrijft daar; na de verhuizing blijven de oude mappen ongemoeid.
- **„Verbonden” klopt weer:** een oude vermelding in een map die Claude niet meer leest, telt niet meer als verbonden.
- 🔒 Nog steeds alleen bestanden met de naam `claude_desktop_config.json`, in een map `Claude` of in een map `claude_<id>` direct in `Claude-Data`. Uit het briefje wordt alleen de mapnaam overgenomen, nooit een pad.
- **Tests:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Toegevoegd – AI-assistenten (MCP)
- **AI-assistenten (MCP):** Het programma spreekt **MCP** (Model Context Protocol), de open standaard die Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio en vele andere begrijpen. Eén koppeling voor elke AI – geen enkele heeft een eigen nodig.
- *Instellingen → AI-assistenten (MCP) → AI-assistenten toestaan.* Klik op **Claude Desktop koppelen** – of **Andere AI-apps…**, kies je app en kopieer de getoonde tekst.
- **Altijd (alleen lezen):** stand van alle drie de modi met resterende tijd · de grote lijsten (duizenden games) doorzoeken op naam, status, voortgang, uren of open prestaties · statistieken van een lijst · één game overal vinden · het logboek (geheimen gefilterd) · gebeurtenissen (ronde klaar, doel bereikt, pakketten toegevoegd) · deze handleiding in 17 talen.
- **Alleen met *Besturen toestaan*:** Speeltijd, Prestaties en Free Packages starten/stoppen · bibliotheek herladen · games tegelijk · één game starten/stoppen. Prestaties vragen bovendien jouw *ja* in de chat: de AI moet eerst vragen.
- 🔒 Luistert **alleen op 127.0.0.1** – niets in je netwerk of op internet kan erbij. Vereist een **eigen sleutel** (niet de telefooncode). 10 foute sleutels blokkeren een minuut. *Nieuwe sleutel* koppelt apps los die de URL gebruiken; via `--mcp` gekoppelde apps lezen de sleutel zelf. Geeft nooit de Steam Web API-sleutel, inlogcookies, de telefooncode of het geheim ervan prijs. Logregels worden gefilterd.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Toegevoegd – Prestaties tellen zoals het Steam-profiel
- **Twee tellingen, elk aan of uit te zetten:** *Hele bibliotheek* telt elke prestatie van elk spel dat je bezit op (zoals voorheen). *Zoals het Steam-profiel* laat de spellen weg waarvan de winkelpagina "Steam is learning about this game" zegt – Steam telt die niet mee in de prestatie- en voltooid-cijfers van het profiel, daarom toonde het profiel er minder. Beide schakelaars staan in de Instellingen naast *Natuurlijk ontgrendelen*; *Waarom twee getallen?* legt het uitgebreid uit.
- **Hoe de app het uitzoekt:** meer dan 100 prestaties of Steam-ruilkaarten tellen altijd; anders wordt de winkelpagina één keer gelezen (één pagina per 2 seconden, zodat Steam nooit blokkeert) en onthouden in `profile_features_cache.json` (gedeeld door beide programma's).
- **Tests:** 9 nieuwe tests (`test_profile_features.py`), 579 in totaal.

## [1.0.8] – 2026-12-20

### Toegevoegd – Gecombineerd doel: betaalde games op prijs, de rest op speeltijd
- **Nieuwe doelmodus *Gecombineerd*:** games met een prijs idlen tot hun prijs-per-uur-doel (bijvoorbeeld 0,00 €/u), gratis games, gratis licenties, apps, tools en games zonder prijs tot de vaste doelspeeltijd – allebei in één run.
- **Veilige start:** zolang de prijzen laden start er niets; met doelspeeltijd 0 draaien alleen games met een prijs.
- **Doel tijdens een run wijzigen:** wisselen tussen vaste speeltijd, eindeloos, prijs per uur en gecombineerd (of uren of het €/u-doel wijzigen) terwijl Playtime loopt, vraagt nu eerst om bevestiging. Na een ja wordt de wachtrij opnieuw opgebouwd en herstarten lopende games waarvan de resttijd verandert meteen met de nieuwe resttijd – de al gelopen tijd telt mee.
- **Tests:** 6 nieuwe tests (`test_price_target.py`, `test_live_retarget.py`), 570 in totaal.

## [1.0.7] – 2026-12-20

### Toegevoegd – Totale resterende tijd voor alle drie modi
- **Eén eindtijd voor alles:** Een nieuwe balk *Totale resterende tijd (alle modi)* bovenaan het overzicht vertelt hoe lang het duurt tot Free Packages alles heeft opgehaald, alle prestaties ontgrendeld zijn en elk spel zijn doeluren heeft bereikt. De modi draaien naast elkaar, dus het is niet de som van de drie ETA's maar het moment waarop de traagste modus klaar is – de *bottleneck*, direct naast de datum vermeld.
- **Bewust parallel berekend:** opgehaalde spellen komen binnen in het gemeten Free Packages-tempo, een spel met prestaties wordt eerst ontgrendeld en daarna geïdled, Prestaties en Speeltijd houden hun eigen limieten en delen de 32 plaatsen van Steam. Je dagritme maakt van de looptijd een echte datum. Draait er nog niets, dan toont het een voorbeeld van de aangevinkte Free Packages-stappen. Beweeg de muis erover voor de berekening stap voor stap.
- **Tests:** 13 nieuwe tests (`test_total_eta.py`, gevallen gedeeld met het Flutter-programma), 564 in totaal.

## [1.0.6] – 2026-12-20

### Gewijzigd – de instellingenpagina benut de breedte van grote schermen
- **Tot drie kolommen:** in een breed venster (vanaf ongeveer 2100 px, bijv. een 32"-scherm op volledig scherm) toont het tabblad Instellingen zijn groepen in drie kolommen, vanaf ongeveer 1300 px in twee, daaronder zoals voorheen in één. Welke groep in welke kolom staat ligt vast, zodat niets verspringt.
- **Rijen lopen door in plaats van afgekapt te worden:** rijen met knoppen en velden die niet meer in een smallere kolom passen gaan verder op de volgende regel, en lange hinttekst past zich aan de kolombreedte aan.
- **Tests:** 3 nieuwe tests (`test_settings_layout.py`), 551 in totaal.

## [1.0.5] – 2026-12-19

### Opgelost – ‘sessie verlopen’ terwijl je ingelogd was
- **Geen valse ‘sessie verlopen’ meer:** na zo’n 30 pakketten in een paar minuten stuurde Steam de volgende naar zijn inlogpagina, terwijl de login gewoon in orde was (de controle zei elke keer *ingelogd*). De app zag dat als een verlopen sessie, vernieuwde die steeds opnieuw en vroeg uiteindelijk om nieuwe cookies. Nu controleert hij de login: ingelogd maar toch naar de inlogpagina gestuurd = activatielimiet van Steam, dus start de normale wachttijd en blijft de sessie ongemoeid.

### Gewijzigd – Free Packages voegt alleen nog pakketten toe
- **Geen automatische pipeline meer:** *Start* bij Free Packages voegt nu alleen pakketten toe – met de wachttijd (cooldown) en, als die aanstaat, de doorlopende lus die na de wachttijd de volgende pakketten haalt. De schakelaars *Bibliotheek herladen*, *Prestaties ontgrendelen* en *Speeltijd idlen* zijn weg: Prestaties en Speeltijd start je op hun eigen tabbladen, en Free Packages neemt ze niet meer over. Oude instellingen worden automatisch uitgeschakeld.
- **Tests:** 7 nieuwe tests (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 in totaal.

## [1.0.4] – 2026-12-19

### Opgelost – Elke release bevat precies zijn eigen versie
- **Release bouwt de juiste commit:** elke buildstap van een release haalt nu precies de commit op die hem startte. Eerst nam hij waar `main` bij de start naar wees, waardoor een tijdens de build samengevoegde pull request onder het vorige versienummer kon belanden, of een versie werd overgeslagen (v1.0.0 kreeg zo geen downloads).
- **Tests:** 3 nieuwe tests (`test_release_workflow.py`), 541 in totaal.

## [1.0.3] – 2026-12-19

### Opgelost – pakketten worden toegevoegd in de volgorde van de lijst
- **De zichtbare top eerst:** met *Store-zoektocht: nieuwste* en de lijst gesorteerd op prestaties pakte de app de nieuwste titels (vaak zonder bekend aantal prestaties, dus ver onderaan) terwijl de top van de lijst niet bewoog. Nu pakt hij pakketten precies in de volgorde van de lijst: de bovenste titel wordt gecontroleerd, toegevoegd en verdwijnt uit *Open*, daarna schuift de volgende op.
- **Tests:** 3 nieuwe tests (`test_claim_follows_view.py`), 538 in totaal.

## [1.0.2] – 2026-12-19

### Opgelost – Crashbestendig opslaan, beide programma's tegelijk
- **Geen verloren of half geschreven bestanden meer:** elk gegevensbestand (instellingen, voltooide spellen, geschiedenis van gratis pakketten, caches, certificaat van de afstandsbediening …) wordt naar een tijdelijk bestand met unieke naam geschreven, gecontroleerd en pas dan omgewisseld. Een crash, stroomuitval of volle schijf laat de vorige versie staan.
- **Automatisch herstel:** de laatste goede versie blijft als `<bestand>.bak`. Een beschadigd bestand wordt bij het starten daaruit hersteld, het beschadigde blijft als `<bestand>.corrupt`, en het programma laat het je weten.
- **Python en Flutter tegelijk:** bij opslaan worden alleen de gewijzigde instellingen geschreven en blijft behouden wat het andere programma intussen wijzigde (zelfde instelling: de latere opslag wint); lijsten met voltooide spellen worden samengevoegd.
- **Mislukt opslaan wordt getoond:** een volle schijf of ontbrekende schrijfrechten geven nu een duidelijke melding in plaats van stil te mislukken.
- **Meer geheimen verborgen in het logboek:** token en koppelcode van de afstandsbediening en de IsThereAnyDeal-sleutel worden ook gemaskeerd.
- **Release alleen met groene tests:** een release wordt pas gebouwd als alle Python- en Flutter-tests geslaagd zijn.
- **Documentatie:** inleiding, banner en koppen van de README gecorrigeerd in alle 17 talen; de wikipagina *Gegevens en privacy* legt veilig opslaan uit.
- **Tests:** 35 nieuwe tests (veilig opslaan, compatibiliteit van instellingen met het Flutter-programma via gedeelde testgegevens, interfaceteksten, Setup-AppIds), 535 in totaal.

## [1.0.1] – 2026-12-19

### Gewijzigd – Design Alpha: lijst van gekopieerde bestanden in plaats van de draaier
- **Design Alpha-Setup – live bestandslijst:** op de installatiepagina toont de Design Alpha-Setup nu elk bestand dat zojuist is gekopieerd, in een meescrollende lijst, met een teller (*123 bestanden gekopieerd*). De draaiende komeet is weg. De normale Setup blijft ongewijzigd.
- **Tests:** Setup-tests aangepast, 500 in totaal.

## [1.0.0] – 2026-12-19

### Opgelost – Early Access werd niet herkend, een onterechte cooldown
- **Early Access wordt nu herkend:** 0.9.8 schreef bij Idle Medieval Tavern nog "geen gratis SubID". De oorzaak: elke Steam-winkelpagina bevat een stijlregel die het koopvak noemt, ook als de pagina helemaal geen koopvak heeft, en de controle zag dat aan voor een koopvak. Nu telt alleen een echt koopvak, dus de lijst zegt *Early Access zonder koopoptie – wordt niet meer aan nieuwe spelers verkocht*. Als `/api/appdetails` niets over een app weet (uit de winkel gehaalde games), wordt ook de winkelpagina zelf gelezen in plaats van "geen winkelpagina voor je account".
- **Gesloten playtests:** Gridiron, NightSpawn en soortgelijke pagina's bieden alleen *Toegang aanvragen* – de lijst zegt nu *gesloten playtest – alleen via "Toegang aanvragen" op de winkelpagina*.
- **Steam beslist over de limiet, niet onze teller:** de eigen teller (ongeveer 30 per 90 minuten) schat Steams limiet alleen; handmatig toevoegen en de andere app kunnen hem laten voorlopen (hij toonde 32/30 terwijl handmatig toevoegen nog werkte). Zegt hij "vol", dan wordt het volgende pakket toch geprobeerd: accepteert Steam het, dan beslist Steam vanaf dan tot het zelf de limiet meldt – pas dan begint de cooldown.
- **Tests:** 8 nieuwe tests (`test_store_page_reason_real.py`), 500 in totaal.

## [0.9.9] – 2026-12-19

### Gewijzigd – Slimmere Setup, optioneel nieuwe look
- **Draaiend programma wordt eerst gesloten:** vóór de installatie controleert de Windows-Setup of het programma vanuit zijn installatiemap draait en vraagt of het gesloten moet worden. Eerst netjes (zoals met het kruisje, zodat het idlen schoon stopt), en geforceerd als het na 6 seconden nog draait. Portable-kopieën elders blijven draaien.
- **Bureaubladsnelkoppeling bij een update:** een update toont nu het vakje *Bureaubladsnelkoppeling behouden*, aangevinkt als de snelkoppeling op je bureaublad staat. Vink het uit en de snelkoppeling wordt verwijderd. De combo-Setup doet hetzelfde voor beide programma's.
- **Design Alpha:** een extra Setup `…-Setup-Design-Alpha.exe` in een nieuwe donkere look (achtergrondafbeelding, welkomstpagina, invloeien, animatie tijdens het installeren). Hij installeert precies hetzelfde programma.
- **Tests:** 5 nieuwe Setup-tests (`test_combo_installer.py`), 492 in totaal; de Windows-proefrun controleert nu ook het sluiten en de snelkoppeling.

## [0.9.8] – 2026-12-19

### Gewijzigd – Een duidelijke reden voor elke titel zonder gratis licentie
- **Duidelijke redenen in plaats van "geen gratis SubID":** als een winkelpagina niets aanbiedt om toe te voegen, zegt de lijst nu waarom: *kost geld (17,49€, -75%)* voor games die alleen in de aanbieding zijn of een gratis weekend hebben, *Early Access zonder koopoptie – wordt niet meer aan nieuwe spelers verkocht*, *uit de verkoop gehaald*, *nog niet verschenen (binnenkort)*, *free-to-play alleen via de Steam-client* of *geen koopoptie op de winkelpagina – verwijderd of niet verkocht in jouw regio*. Betaalde titels komen in de groep *kost geld* en worden na een week opnieuw gecontroleerd. Eerder overgeslagen items houden hun oude tekst tot je *Overgeslagen opnieuw proberen* gebruikt.
- **Tests:** 10 nieuwe tests (`test_no_free_sub_reason.py`), 487 in totaal.

## [0.9.7] – 2026-12-19

### Opgelost – Tellers tijdens het zoeken, vensters op de juiste monitor
- **Tellers tijdens het zoeken:** *Geladen / Totaal* toont het totaal van Steam met een *~* tot alle pagina's geladen zijn (Steam schat het alleen), en *open* telt alleen titels die al geladen zijn – hetzelfde getal als het tabblad *Open*, bv. *10.530 open · ~13.104 nog niet geladen*. Eerder telden nog niet geladen titels als open (23.634 in plaats van 10.530). De voortgangsregel luidt *Geladen: 11.600 / ~24.704*.
- **Vensters openen op de juiste monitor:** extra vensters (Herladen-venster, geschiedenis, licenties opruimen …) en meldingen openen gecentreerd boven het programmavenster, op dezelfde monitor. Eerder zette Windows ze linksboven op de hoofdmonitor – met het programma schermvullend op een tweede monitor leek dat op een crash.
- **Tests:** 8 nieuwe tests (`test_dialog_place_and_counts.py`), 477 in totaal.

## [0.9.6] – 2026-12-19

### Gewijzigd – Beschermde prestaties opnieuw proberen
- **Knop verplaatst:** *Beschermde opnieuw proberen* staat niet meer tussen de Prestaties-tabbladen alsof het een extra tabblad is. Hij verschijnt alleen op het tabblad *Gecontroleerd – beschermd*, met wat ruimte en zonder getal: *🔁 Opnieuw proberen ▾* opent een menu met *Alle beschermde titels (n)*. Eén titel gaat terug naar *Open* via rechtsklik › *🔁 Deze beschermde titel opnieuw proberen*.
- **Tests:** 4 nieuwe tests (`test_retry_protected_menu.py`), 469 in totaal.

## [0.9.5] – 2026-12-19

### Gewijzigd – Free Packages-cache is leesbaar
- **Leesbare cachebestanden:** `free_cache.json` (Free Packages-zoektocht) en `appdetails_cache.json` (prijzen, basisspellen) worden nu als nette lijst opgeslagen: ingesprongen, één item per regel, in plaats van één eindeloze regel. Je kunt ze in elke teksteditor openen en naar beneden scrollen. Bestaande bestanden worden leesbaar bij de volgende keer opslaan (elke zoektocht of *🔄 Herladen*). Het programma leest beide vormen.
- **Tests:** 3 nieuwe tests (`test_readable_json.py`), 465 in totaal.

## [0.9.4] – 2026-12-19

### Toegevoegd – Beschermde prestaties opnieuw proberen, echt herladen bij Free Packages, markering
- **Beschermde opnieuw proberen:** de Prestaties-tabbladen hebben een nieuwe knop *🔁 Beschermde opnieuw proberen (n)*, net als *Overgeslagen opnieuw proberen* bij Free Packages. Hij stuurt elke titel uit *Gecontroleerd – beschermd* terug naar *Open*, en de volgende Prestaties-ronde controleert hem opnieuw tegen de huidige lijst van Steam. Prestaties die Steam als beschermd markeert (alleen de server) kan nog steeds geen enkele tool vrijspelen – opnieuw proberen helpt als een spel is bijgewerkt of er eerder iets misging.
- **🔄 Herladen begint echt bij nul:** een kort venster vraagt wat gewist moet worden: zoekcache (lijst, totaal, aantal prestaties), app-detailscache (prijzen, basisspellen), automatisch overgeslagen (kost geld, basisspel ontbreekt, geen gratis pakket …) en desgewenst je eigen overgeslagen titels. De keuze wordt onthouden. Al toegevoegde titels blijven altijd staan. De tellers beginnen bij 0 en groeien weer terwijl de hele Store wordt doorzocht. *⚡ ALLES laden* houdt daarentegen alles en gaat alleen verder waar de laatste zoektocht stopte.
- **Markering verdwijnt:** een klik ergens buiten een lijst (erboven, op een knop, in een andere lijst) of op een lege plek in de lijst haalt de gemarkeerde rij nu weg. Een item uit het rechtsklikmenu kiezen houdt hem.
- **Updatefouten weer zichtbaar:** als het downloaden van een update mislukt, toont het venster nu de foutmelding in plaats van stil vast te lopen.
- **Tests:** 12 nieuwe tests (`test_retry_protected_reload.py`), 462 in totaal.

## [0.9.3] – 2026-12-19

### Opgelost – Free Packages: gratis basisspellen, betaalde spellen, knop Opnieuw proberen
- **Eerst het gratis basisspel:** als een DLC een basisspel nodig heeft dat zelf gratis is (free-to-play of een -100 %-actie), voegt het programma eerst het basisspel en dan de DLC toe, in plaats van de DLC voorgoed over te slaan. Sommige free-to-play-spellen (bijv. *Simutrans*) kun je alleen in de Steam-client toevoegen – dan meldt de DLC dat, en rechtsklik › *Basisspel in Steam toevoegen (client)* opent het installatievenster van Steam (gewoon sluiten, het spel blijft in je bibliotheek).
- **Overgeslagen komt vanzelf terug:** DLC's die op een basisspel wachten, staan weer onder *Open* zodra je het basisspel hebt.
- **Betaalde spellen worden niet meer geprobeerd:** Steams "gratis"-zoekopdracht toont ook spellen in een gratis weekend of proefversie (bijv. *Battlefield 6* voor 17,49 €). Die worden nu als *Kost geld* overgeslagen voordat het programma zelfs maar naar een licentie zoekt.
- **Knop Opnieuw proberen gerepareerd:** *Overgeslagen opnieuw proberen ▾* opent een menu: alle overgeslagen pakketten (behalve al bezeten en handmatig overgeslagen) of één soort, elk met aantal. Eerder haalde hij alleen "geweigerde" terug en leek hij niets te doen. "Kost geld" wordt na een week opnieuw gecontroleerd.
- **Tests:** 13 nieuwe tests (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Opgelost – DLC en mods zonder basisspel
- **Basisspel wordt goed herkend:** communitymods (bijv. *Turok 2: Rok Match*) worden nu ook gecontroleerd – Steams storegegevens noemen voor hen geen basisspel, dus leest het programma het van de storepagina. Is Steams app-details-dienst overbelast (ongeveer 200 verzoeken per 5 minuten), dan wordt de storepagina gevraagd; een DLC glipt er zo niet meer doorheen.
- **Een kale HTTP 500 is geen "mogelijke cooldown" meer:** Steam weigert een DLC zonder basisspel met een lege HTTP 500. Het programma controleert dan meteen de store; ontbreekt het basisspel, dan wordt het pakket definitief overgeslagen (*needs the base game … – Steam refused the claim*) en telt het niet mee voor het cooldown-vermoeden. Stuurt Steam een eigen zin, dan wordt die letterlijk getoond.
- **Overgeslagen blijft overgeslagen:** pakketten die als overgeslagen zijn opgeslagen, verschijnen na *Alle geweigerde opnieuw proberen* niet meer bovenaan het tabblad *Open* met een oud *Fout*-label. Eén pakket handmatig ophalen gebruikt dezelfde controles.
- **Tests:** 13 nieuwe tests (`test_dlc_base_game.py`), 437 in totaal.

## [0.9.1] – 2026-12-19

### Toegevoegd – Starten met de pc en doorgaan na een herstart
- **Autostart:** *Instellingen › Starten met de pc* maakt een aanmeldingsitem voor deze editie (Windows-register *Run*, Linux-autostartmap, macOS-LaunchAgent; geen beheerdersrechten nodig). Opties: *daarna doorgaan met idlen* (aan) wacht tot Steam draait plus een marge (60 s, instelbaar) en herstart Speeltijd en/of Achievements als die vóór de herstart liepen; *geminimaliseerd* (aan). De Stop-knop wist het briefje (`resume.json`, gedeeld door beide edities); het venster sluiten niet – een stroomstoring of herstart door Windows Update beëindigt een lange sessie dus niet meer.
- **Tests:** 13 nieuwe tests (`test_autostart.py`), in totaal 424.

## [0.9.0] – 2026-12-19

### Docs – Volledige wiki
- **12 wikipagina's in 17 talen:** installatie, aan de slag, speeltijd, prestaties, Free Packages, extra hulpmiddelen, telefoonbediening, instellingenoverzicht (elke instelling met standaardwaarde), gegevens en privacy, FAQ en probleemoplossing, ontwikkelaarsgids.
- **Altijd actueel:** elke wijziging aan een functie of instelling werkt de wiki bij in dezelfde pull request; een nieuwe test (`tests/test_wiki.py`) controleert dat elke pagina in alle talen bestaat en dat de wikilinks werken.
- **Aan het programma zelf verandert niets.**

## [0.8.9] – 2026-12-19

### Opgelost – Free Packages gaat door na een internetstoring
- **Geen valse fouten meer:** valt het internet weg, dan worden pakketten niet meer als mislukt gemarkeerd ("store page network error"). Het programma merkt dat Steam helemaal niet bereikbaar is, toont "📡 Geen internet 0:12:34" en wacht.
- **Gaat zelf verder:** het controleert elke 10–60 seconden en gaat verder met hetzelfde pakket zodra de verbinding terug is; het logboek zegt wanneer ze wegviel en terugkwam. Een storing telt niet meer als weigering door Steam en kan dus geen nep-cooldown veroorzaken of goede pakketten overslaan.
- **Store-scan:** een storing verbruikt niet meer de herhaalpogingen van de scan – hij pauzeert en gaat verder waar hij was.
- **Tests:** 10 nieuwe tests (`test_offline_resume.py`), 406 in totaal.

## [0.8.8] – 2026-12-19

### Docs – Wiki voorlopig teruggetrokken
- **Kwam te vroeg:** de wiki uit v0.8.7 is er voorlopig weer uit, zodat v0.8.9 eerst kan komen. In v0.9.0 komt hij compleet terug.
- **Aan het programma zelf verandert niets.**

## [0.8.7] – 2026-12-19

### Docs – Volledige wiki
- **12 wikipagina's in 17 talen:** installatie, aan de slag, speeltijd, prestaties, Free Packages, extra hulpmiddelen, telefoonbediening, instellingenoverzicht (elke instelling met standaardwaarde), gegevens en privacy, FAQ en probleemoplossing, ontwikkelaarsgids.
- **Altijd actueel:** elke wijziging aan een functie of instelling werkt de wiki bij in dezelfde pull request; een nieuwe test (`tests/test_wiki.py`) controleert dat elke pagina in alle talen bestaat en dat de wikilinks werken.
- **Aan het programma zelf verandert niets.**

## [0.8.6] – 2026-12-19

### Documentatie – Communitystandaarden en wiki
- **Communitybestanden:** nieuwe gedragscode, handleiding om bij te dragen, beveiligingsbeleid (hoe je een kwetsbaarheid vertrouwelijk meldt), toegankelijkheidsverklaring en ondersteuningspagina – allemaal in 17 talen.
- **GitHub-sjablonen:** formulieren voor foutmeldingen en functieverzoeken, een link voor privé beveiligingsmeldingen en een checklist voor pull requests.
- **Wiki:** startpagina, installatie en FAQ in 17 talen; de pagina's staan in `docs/wiki/` en worden bij elke push automatisch naar de GitHub-wiki gekopieerd.
- **Aan het programma zelf verandert niets.**

## [0.8.5] – 2026-12-19

### Toegevoegd – Statistiekendashboard
- **Nieuwe pagina Statistieken:** titels, gespeeld vs. nooit gestart, totale speeltijd, gemiddelde en mediaan per gespeeld spel, een grafiek van de speeltijdverdeling en je meest gespeelde spellen. Achievements: ontgrendeld van totaal, perfecte spellen, begonnen spellen en gemiddelde voortgang.
- **Accountwaarde zoals bij SteamDB:** waarde van je bibliotheek tegen normale prijs, huidige prijs en laagste prijs ooit (IsThereAnyDeal-sleutel), waarde van nooit gespeelde spellen, je totale prijs per uur, hoeveel spellen al op 0,00 €/u afronden en twee lijsten: duurste uren en spellen bijna op 0,00 €/u. *Prijzen laden* haalt winkelprijzen zonder API-sleutel op; eigen prijzen winnen altijd.
- **Tests:** 6 nieuwe tests (`test_stats_dashboard.py`), in totaal 396.

## [0.8.4] – 2026-12-19

### Beveiliging – Veiligere updates en telefoonbediening
- **Gecontroleerde updates:** de ingebouwde updater downloadt alleen nog via HTTPS van GitHub, controleert de SHA-256-controlesom die GitHub voor elk bestand publiceert en weigert een bestand dat niet klopt – voordat de Setup met beheerdersrechten start. Downloads komen nu in een nieuwe, eigen tijdelijke map en een bestandsnaam kan er niet meer buiten wijzen.
- **Telefoonbediening:** foutantwoorden bevatten geen interne fouttekst meer (die kon mapnamen op de pc verraden) en de lijst met foute codepogingen is begrensd, zodat veel radende adressen het geheugen niet vullen.
- **Codescan nagekeken:** alle 118 meldingen van GitHubs code scanning (CodeQL) zijn bekeken. Het zijn vals alarmen: de "ongecontroleerde" paden komen uit je eigen instellingen, omgevingsvariabelen, tests en buildscripts, en programma's worden altijd zonder shell gestart. Het ene punt dat versterking waard was, is opgelost: de locatie van de Linux-AppImage telt alleen als die echt naar een `.AppImage`-bestand wijst.
- **Tests:** 6 nieuwe tests voor het downloaden van updates (verkeerde controlesom, vreemde servers, omleidingen, onveilige bestandsnamen).

## [0.8.3] – 2026-12-19

### Toegevoegd – Idle-doel "prijs per uur"
- **Nieuw doel per spel:** in plaats van één vaste doelspeeltijd kan elk spel draaien tot zijn prijs per uur een doel bereikt (Instellingen › Doel). Standaard 0,00 €: het spel draait tot prijs ÷ uren afgerond 0,00 € is (onder 0,005 €), bv. 0,49 € → 98 u, 1,79 € → 358 u. Een optionele bovengrens voorkomt dat dure spellen duizenden uren nodig hebben. Gratis spellen en spellen zonder prijs doen niet mee.
- **Vier prijsbronnen:** normale Steam-prijs (standaard), huidige prijs met korting, laagste Steam-prijs ooit (IsThereAnyDeal, vraagt je eigen gratis sleutel; zonder geldt de normale prijs) of alleen je eigen prijzen. Winkelprijzen komen zonder API-sleutel en worden een dag bewaard in `prices_cache.json`.
- **Eigen prijzen:** rechtsklik op een spel › *Mijn eigen prijs invullen* of een CSV importeren (`AppID;prijs` of `naam;prijs`). Een eigen prijs wint altijd en staat in `own_prices.json`, gedeeld door beide apps. Het overzicht toont het eigen doel van elk spel (bv. 12,3 / 98).
- **Tests:** 8 nieuwe tests (`test_price_target.py`), in totaal 384.

## [0.8.2] – 2026-12-19

### Beveiliging – Certificaten uit beproefde bibliotheken
- **Geen eigen cryptografie meer:** sleutel en certificaat van de telefoonbediening maakt nu het pakket `cryptography` (OpenSSL) in plaats van onze eigen curve-berekening.
- **Voor jou verandert er niets:** dezelfde bestanden, gekoppelde telefoons blijven werken, de vingerafdruk verandert alleen als er toch een nieuw certificaat aan de beurt is.
- **Starten vanuit de broncode:** `start.bat` / `start.sh` installeren `cryptography` zelf als het ontbreekt; zonder werkt de bediening onversleuteld en meldt dat in het logboek.
- **Tests:** certificaattests herschreven (gecontroleerd met OpenSSL), 376 in totaal.

## [0.8.1] – 2026-12-19

### Gewijzigd – Slimmere tijdschatting (ETA)
- **Free Packages in stappen:** de schatting splitst de open lijst in verwachte claims en snelle overslagen (geleerd van je runs) en begint bij Steams echte limiet van ongeveer 30 licenties per 90 minuten (≈ 20 per uur) in plaats van de eigen tellerinstelling. Daarna neemt je gemeten tempo het over; recente dagen tellen zwaarder.
- **Dagritme:** het programma leert op welke uren het echt draait. De eindtijd is nu een echte kalenderdatum in plaats van „als de pc nooit slaapt”.
- **Uitleg bij aanwijzen:** wijs een ETA-kaart aan om elke stap te zien: open pakketten, verwachte claims en overslagen, gemeten tempo, pure looptijd, je ritme en een realistische marge.
- **Speeltijd & prestaties:** terwijl Free Packages draait, toont de kaart ook de tijd inclusief de games die nog binnenkomen. Prestaties leren de opstarttijd en de seconden per prestatie (een piepklein lineair model – één kunstmatig neuron).
- **Gedeeld leerbestand:** beide programma's lezen en schrijven hetzelfde `eta_stats.json` (versie 2) en bewaren elkaars gegevens.
- **Tests:** 5 nieuwe tests, 376 in totaal.

## [0.8.0] – 2026-12-19

### Toegevoegd – Optioneel bibliotheek opruimen, slimmer opruimen van gratis licenties
- **Collecties opruimen (optioneel):** een nieuwe knop in Instellingen maakt extra Steam-collecties volgens de regels die je aanvinkt: hoofdgenre in de winkel, speeltijd (nooit / onder 1 u / 1–10 u / boven 10 u), geïnstalleerd op deze pc, gratis licenties / apps en 100 % prestaties. Standaard gebeurt er niets. Je eigen collecties en sortering worden nooit aangeraakt: de app schrijft en verwijdert alleen collecties die hij zelf maakte (herkenbaar aan een voorvoegsel). Steam moet gesloten zijn, elke schrijfactie maakt eerst een back-up en *Back-up terugzetten* zet die terug.
- **Gratis licenties opruimen weet wat er in een pakket zit:** nieuwe kolommen *Soort* (spel, demo, DLC, software, overig) en *Prestaties*, uit de Steam-winkel gelezen en 30 dagen bewaard, plus een filter op soort, bv. alleen *Demo*.
- **Spellen met prestaties zijn beschermd:** *Spellen met prestaties beschermen* staat standaard aan. Zulke licenties zijn grijs, kunnen niet gekozen worden en worden bij verwijderen overgeslagen: gratis spellen met prestaties blijven, demo's mogen weg.
- **Tests:** 12 nieuwe tests (`test_collections_tidy.py, test_license_cleanup.py`), in totaal 371.

## [0.7.9] – 2026-12-19

### Opgelost – Uren van lopende spellen te hoog getoond
- **Uren van lopende spellen:** terwijl een spel idlede, telde het overzicht de hele looptijd bij het getal van Steam op. De bibliotheek wordt echter om de paar minuten herladen en het getal van Steam bevat al een deel van de sessie – die werd dus dubbel geteld. Een spel toonde bijv. 30,8 / 26 u terwijl het echt 25,9 u had, en het leek alsof de doelstop niet werkte. De stop zelf was altijd juist (elk spel loopt alleen tot doel + 6 min). Nu toont de lijst *uren bij start + verstreken tijd* (het getal van Steam wint alleen als het hoger is).
- **Tests:** 3 nieuwe tests (`test_live_hours.py`), 348 in totaal.

## [0.7.8] – 2026-12-19

### Toegevoegd – Savegame-beheer
- **Savegames:** een nieuwe knop in Instellingen toont elk spel met Steam Cloud-saves op deze pc (bestanden, grootte, laatste wijziging). Maak een back-up van gekozen spellen of alle spellen als ZIP-bestanden in een map naar keuze, bewaar de nieuwste N per spel en zet elke back-up terug. Naar een andere pc: kopieer de map, kies hem daar en zet terug. Beide apps gebruiken hetzelfde ZIP-formaat.
- **Veilig terugzetten:** voor elke terugzetting worden de huidige bestanden eerst geback-upt (deze veiligheidskopieën worden nooit opgeruimd), bestanden die niet in de back-up staan blijven staan, onveilige paden in een ZIP worden geweigerd en de app waarschuwt als Steam nog draait.
- **Opgelost:** de knop *Openen* naast de gegevensmap toonde sinds v0.7.6 de tekst van de schijfruimteknop.
- **Tests:** 12 nieuwe tests (`test_savegames.py`), in totaal 345.

## [0.7.7] – 2026-12-19

### Beveiliging – Versleutelde telefoonbediening
- **HTTPS met eigen pc-certificaat:** de telefoonbediening is nu versleuteld (TLS). Het programma maakt bij de eerste start zijn eigen certificaat; beide programma's delen het (`remote_tls_cert.pem` naast `config.json`).
- **Pinning:** de QR-code bevat de vingerafdruk van het certificaat. De app accepteert alleen dat certificaat, dus niemand op hetzelfde wifi kan meeluisteren of zich voordoen als je pc. *Instellingen → Telefoonbediening* toont de vingerafdruk.
- **Nieuw certificaat – jij kiest:** *nooit*, *bij elke start* (standaard) of *elke X dagen/weken*. Gekoppelde telefoons nemen het nieuwe zelf over, beveiligd met een geheim uit de QR-code – geen nieuwe scan nodig.
- **Browser:** de webbediening waarschuwt één keer per certificaat (zelf gemaakt); dat is normaal. Versleuteling kan uit.
- **Tests:** 11 nieuwe tests, 344 in totaal.

## [0.7.6] – 2026-12-19

### Toegevoegd – Schijfruimte en installaties
- **Schijfruimte & installaties:** een nieuwe knop in Instellingen opent een venster met elke Steam-bibliotheekmap (vrije ruimte en vulbalk), elk geïnstalleerd spel op grootte met laatst gespeeld, en de knoppen *Map openen* en *Verwijderen in Steam* (Steam doet het verwijderen).
- **Restanten:** shadercache en Workshop-bestanden van spellen die niet meer geïnstalleerd zijn, plus afgebroken downloads en tijdelijke mappen, met hun grootte. Gemarkeerde restanten gaan alleen naar de prullenbak (Windows, macOS, Linux) – nooit definitief gewist en nooit een spelmap.
- **Tests:** 7 nieuwe tests (`test_storage.py`), in totaal 333.

## [0.7.5] – 2026-12-19

### Toegevoegd – Verlanglijst en aanbiedingsalarm
- **Verlanglijst:** een nieuwe knop *Verlanglijst …* op het tabblad Free Packages toont je Steam-verlanglijst met de prijzen van vandaag, kortingen en wanneer elke aanbieding eindigt – grootste korting eerst. Dubbelklikken opent de winkelpagina.
- **Aanbiedingsalarm:** stel een minimale korting (standaard 50 %) en/of een prijsgrens in en hoe vaak gecontroleerd wordt (uren, 0 = uit). Nieuwe aanbiedingen komen één keer per prijs in het logboek; eindigt een aanbieding, dan wordt het spel vergeten zodat de volgende weer gemeld wordt (`wishlist_alerts.json`). Werkt zonder Free Packages-login – de verlanglijst moet openbaar zijn of er moet een Web API-sleutel ingevuld zijn.
- **Tests:** 8 nieuwe tests (`test_wishlist.py`), in totaal 326.

## [0.7.4] – 2026-12-19

### Toegevoegd – Veel Steam-keys tegelijk inwisselen
- **Keys inwisselen:** een nieuwe knop *Keys inwisselen …* op het tabblad Free Packages opent een venster. Plak willekeurige tekst (mail, bundelpagina, lijst) – de app vindt elke Steam-key erin en wisselt ze een voor een in op je account, met een paar seconden pauze, via de Free Packages-login.
- Elke key toont zijn resultaat (ingewisseld, al in bezit, ongeldig, al gebruikt, basisspel ontbreekt, regio geblokkeerd …). Bij Steams uurlimiet stopt de app en blijft de rest *wachtend*. Het geschiedenisbestand `keys_redeemed.json` bewaart keys alleen ingekort (`ABCDE-*****-*****`).
- **Tests:** 8 nieuwe tests (`test_key_redeem.py`), in totaal 318.

## [0.7.3] – 2026-12-19

### Toegevoegd – Steams eigen steamclient64.dll
- **Steams eigen bibliotheek:** naast de `steam_api64.dll` van een spel kan de app nu via de `steamclient64.dll` van de Steam-client zelf met Steam praten (zoals Steam Achievement Manager). Die past altijd bij je Steam-versie en heeft helemaal geen geïnstalleerd spel nodig.
- *Automatisch* (standaard) blijft de `steam_api64.dll` van een spel gebruiken en schakelt alleen over op Steams eigen bibliotheek als er geen gevonden wordt. *Altijd die van Steam* (Instellingen) gebruikt hem elke keer.
- **Tests:** 8 nieuwe tests (`test_steamclient.py`), in totaal 310.

## [0.7.2] – 2026-12-19

### Toegevoegd – Pauze als je zelf speelt
- **Pauze als je zelf speelt:** elke 10 seconden kijkt de app welke Steam-apps draaien (Windows-register, registry.vdf op Linux). Draait er een spel dat de app niet zelf startte, dan pauzeren Speeltijd, Prestaties en kaarten farmen – hun spellen stoppen en afgebroken spellen gaan met de al gedraaide tijd weer vooraan in de wachtrij.
- Zo'n 20 seconden nadat je spel dicht is, gaat alles vanzelf verder. Tools die altijd draaien (Wallpaper Engine, SteamVR, redistributables, Linux-runtimes) tellen niet mee; voeg meer AppID's toe bij *Telt niet als spelen*. Standaard aan, uit te zetten in Instellingen.
- **Tests:** 8 nieuwe tests (`test_play_detect.py`), in totaal 302.

## [0.7.1] – 2026-12-19

### Toegevoegd – Ruilkaarten farmen
- **Ruilkaarten farmen:** een nieuwe knop *Ruilkaarten* in de speeltijdweergave leest je badgepagina op steamcommunity.com (met de login uit het tabblad Free Packages) en toont elk spel dat nog kaartdrops over heeft, die met de minste eerst.
- *Farmen starten* laat tot N van deze spellen tegelijk draaien (standaard 4), leest de badgepagina om de paar minuten opnieuw (standaard 20), stopt spellen zonder drops en start de volgende tot er geen drops meer over zijn. Uitgesloten spellen worden overgeslagen; farmen deelt Steams limiet van 32 spellen met de andere modi.
- **Tests:** 10 nieuwe tests (`test_card_farming.py`), in totaal 294.

## [0.7.0] – 2026-12-19

### Toegevoegd – Gratis licenties opruimen
- **Gratis licenties opruimen:** een nieuwe knop *Gratis licenties opruimen …* in het tabblad Free Packages toont de gratis licenties op je Steam-account die Steam laat verwijderen – dezelfde lijst als Steam › Account › Licenties – met zoeken en het filter *alleen die deze app heeft geclaimd*.
- Selecteer regels, bevestig, en ze worden een voor een met een korte pauze verwijderd. Er wordt niets vanzelf verwijderd. Verwijderde pakketten worden niet opnieuw geclaimd door Free Packages of de wachter; terughalen kan alleen zolang een pakket nog gratis is.
- **Tests:** 6 nieuwe tests (`test_license_cleanup.py`), in totaal 289.

## [0.6.9] – 2026-12-19

### Toegevoegd – Wachter voor tijdelijke gratis acties
- **Wachter:** een nieuwe regel in het tabblad Free Packages vraagt de Steam Store om de paar uur (jij kiest hoe vaak, 0 = uit) welke betaalde games nu 100 % korting hebben – gratis om te houden – en claimt de nieuwe vanzelf zolang de app open is. Free-to-play-titels blijven erbuiten.
- Hij houdt zich aan je activeringslimiet, slaat over wat je al hebt, al geclaimd of overgeslagen hebt, en meldt de vondsten alleen als automatisch claimen uit staat of je niet ingelogd bent. *Nu controleren* start hem meteen; de regel toont de volgende en de laatste controle. Standaard uit; beide apps delen het bestand free_watch.json.
- **Tests:** 7 nieuwe tests (`test_free_watch.py`), in totaal 283.

## [0.6.8] – 2026-12-19

### Toegevoegd – Prestaties natuurlijk ontgrendelen
- **Natuurlijk ontgrendelen:** een nieuwe schakelaar in de instellingen ontgrendelt eerst de meest voorkomende prestaties – gesorteerd op hoeveel spelers wereldwijd ze hebben – zodat je profiel zich vult zoals bij een echte speler in plaats van in de interne volgorde van het spel.
- **Willekeurige pauzes:** naast *Vertraging* staat nu een veld *tot*. Is dat groter dan de vertraging, dan duurt elke pauze tussen twee prestaties willekeurig lang, ergens daartussen (bijv. 5–30 minuten). Voorbeeld en bevestiging vermelden dat. Beide staan standaard uit; het oude gedrag blijft hetzelfde.
- **Tests:** 4 nieuwe tests (`test_natural_unlock.py`), in totaal 276.

## [0.6.7] – 2026-12-19

### Toegevoegd – Prestatieoverzicht per spel (losse prestaties ontgrendelen of weer vergrendelen)
- **Rechtsklik op een spel → Prestaties tonen:** een venster toont alle prestaties van dat spel met status, beschrijving, de datum waarop je ze ontgrendelde en hoeveel spelers wereldwijd ze hebben. Met zoeken en filter *Alle / Ontgrendeld / Vergrendeld*. De teksten komen in de taal van je Steam-client.
- **Precies ontgrendelen of weer vergrendelen wat je selecteert** – met bevestiging, meteen op Steam opgeslagen. Weer vergrendelen (zoals Steam Achievement Manager) wist ook de ontgrendeldatum. Beschermde 🔒 prestaties (alleen de server van het spel mag ze wijzigen) worden overgeslagen. De automatische runs raken prestaties nog steeds nooit uit zichzelf aan.
- **Hoe het werkt:** de worker heeft twee nieuwe modi, `--list-achievements` en `--unlock` / `--lock` met prestatienamen; Steam toont het spel een paar seconden als actief tijdens lezen of opslaan.
- **Tests:** 8 nieuwe tests (`test_achievement_view.py`), in totaal 272.

## [0.6.6] – 2026-12-19

### Toegevoegd – Free Packages: alleen weggeefacties, demo's echt uit
- **Alleen weggeefacties (−100 %):** een nieuw filter laat spellen weg die altijd gratis zijn (free to play) en houdt alleen tijdelijke weggeefacties over, die je na het activeren voor altijd houdt. De app vraagt het vlak voor het activeren aan de Steam Store (antwoorden een week bewaard in `appdetails_cache.json`).
- **Demo's echt uit:** staat *Demo's* uit, dan worden demo's die door de zoekfunctie van Steam glippen nu aan hun winkelgegevens herkend en ook weggelaten. Beide filters verbergen alleen pakketten en slaan niets op als overgeslagen; uitzetten brengt alles terug.
- **Tests:** 5 nieuwe tests (`test_cost_filter.py`), in totaal 264.

## [0.6.4] – 2026-12-19

### Beveiliging – Steam-inlogcookies in Windows Referentiebeheer
- **Geen cookies meer als platte tekst:** op Windows staan de twee Steam-cookies voor Free Packages (`sessionid`, `steamLoginSecure`) nu in Windows Referentiebeheer (*Configuratiescherm › Referentiebeheer › Windows-referenties*, item `SteamIdleAutomation/FreePackagesCookies`), versleuteld met je Windows-login. `config.json` bevat alleen nog lege velden, dus een gekopieerde of gesynchroniseerde datamap draagt je Steam-login niet meer mee.
- **Automatisch verhuisd:** cookies die een oudere versie in `config.json` achterliet, gaan bij de volgende start daarheen en worden uit het bestand verwijderd. Beide programma's delen het item, één keer inloggen is genoeg. *Cookies opslaan* uitzetten verwijdert het. macOS en Linux houden voorlopig het oude gedrag.
- **Tests:** 7 nieuwe tests (`test_credstore.py`), in totaal 259.

## [0.6.3] – 2026-12-19

### Toegevoegd – Beschermde prestaties en terugbetalingsbescherming
- **Beschermde prestaties worden overgeslagen:** sommige prestaties kan alleen de server van het spel zelf toekennen (Steam Achievement Manager noemt ze *beschermd*). De app leest ze uit de lokale cache van Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), probeert ze niet meer te ontgrendelen en telt een spel als klaar als alleen beschermde over zijn. De lijst toont ze als `🔒 n`.
- **Terugbetalingsbescherming:** Steam betaalt een spel terug binnen 14 dagen na aankoop als het minder dan 2 uur gespeeld is. Spellen die de app voor het eerst ziet, blijven nu met rust tot 14 dagen voorbij zijn of 2 uur bereikt is, dus idlen kost je nooit je terugbetaling. De app onthoudt wanneer hij elk spel voor het eerst zag (`first_seen.json`, gedeeld door beide programma's); bij de allereerste start telt elk spel als oud, dus er wordt niets tegengehouden. Gratis licenties tellen niet mee, en een spel met de hand starten werkt nog steeds. Instelling: *Terugbetalingsbescherming* (aan), dagen en uren instelbaar.
- **Tests:** 8 nieuwe tests (`test_refund_protected.py`), in totaal 252.

## [0.6.2] – 2026-12-19

### Toegevoegd – Free Packages: controles vóór het activeren
- **Bezit rechtstreeks van je Steam-account:** één verzoek aan Steam (`/dynamicstore/userdata`) geeft alle apps en pakketten die je bezit, plus je verlanglijst en negeerlijst. Wat je al hebt wordt niet meer geprobeerd. Instelling: *Bezit van Steam-account* (aan).
- **Voorcontrole:** vóór een activering vraagt de app de Steam Store of het pakket een DLC of soundtrack is waarvan je het basisspel niet hebt, of dat er voor je account geen winkelpagina is (regioslot, verwijderd). Die worden meteen overgeslagen en met reden opgeslagen, dus ze kosten geen van de ~30 activeringen per 90 minuten. Antwoorden worden een week bewaard (`appdetails_cache.json`). Instelling: *Voorcontrole* (aan).
- **Nieuwe filters:** *Genegeerde spellen weglaten* (aan) en *Alleen verlanglijst* (uit). Ze verbergen alleen pakketten en slaan niets op als overgeslagen; uitzetten brengt alles terug.
- **Tests:** 9 nieuwe tests (`test_store_userdata.py`), in totaal 244.

## [0.6.1] – 2026-12-19

### Toegevoegd – portable versies voor Linux en macOS
- **Linux-AppImage:** elke release bevat nu `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` en `…-linux-arm64-Portable.AppImage` – één bestand, `chmod +x`, dubbelklik. Er wordt niets geïnstalleerd; de `.tar.gz` en `.deb` blijven zoals ze waren.
- **macOS-portable-ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` bevat dezelfde ad-hoc ondertekende `SteamIdleAutomation.app` als de `.dmg`, plus een korte *First Launch*-notitie. Uitpakken, neerzetten waar je wilt, starten (eerste keer: rechtsklik → *Open*).
- **Gegevensmap naast de AppImage:** een AppImage draait vanuit een tijdelijke map die bij elke start verandert. Het programma gebruikt nu de map waarin het `.AppImage`-bestand staat als eigen map, dus *Gegevensmap → Naast het programma* en een `libsteam_api.so` daarnaast werken.
- **Gecontroleerd in elke pull request:** een nieuwe check bouwt en test de AppImage (x86_64 + ARM64) en de macOS-ZIP. 4 nieuwe tests (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Opgelost – Free Packages: de echte limiet van Steam en duidelijke foutmeldingen
- **Geen inloglus meer:** HTTP 403 van Steam betekent nu *dit pakket is geblokkeerd voor je account* (regioslot of stopgezet), niet *uitgelogd*. Eerder liet één zo'n pakket (bijv. SubID 105502) de app de login duizenden keren vernieuwen. Daarnaast stopt een noodrem de pijplijn na 3 sessievernieuwingen binnen 10 minuten.
- **De echte limiet van Steam:** ongeveer 30 gratis licenties per 90 minuten, niet 50 per uur. De app telt zijn eigen activaties (gedeeld door beide programma's) en pauzeert zelf voordat Steam weigert. Instellingen: *Steam-limiet: max. activaties* en *per (min)*, 0 = uit, vrij instelbaar. Nieuwe installaties beginnen met 30 / 90; bestaande installaties houden 50 / 60 tot je het wijzigt.
- **Alle 84 resultaatcodes van Steam:** elk antwoord wordt eerst op nummer ingedeeld (in bezit, limiet, basisspel ontbreekt, niet beschikbaar, tijdelijk, account), en de kolom Opmerking toont het bericht van Steam in de taal van de app – woord voor woord als Steam een foutpagina stuurt. Pakketten die een basisspel nodig hebben of een regioslot hebben, worden meteen overgeslagen in plaats van opnieuw geprobeerd.
- **Kleiner logboek:** boven 10 MB wordt het logbestand hernoemd naar `.1` (hooguit 3 oude bestanden blijven bewaard).
- **Loglimieten naar keuze (tabblad Log):** het log bij elke gewenste grootte splitsen of nooit, zoveel oude delen bewaren als je wilt (0 = alle, het oudste gaat eerst). Een tip legt uit dat zonder splitsen niets automatisch wordt verwijderd en alleen "Bestand legen" ruimte vrijmaakt. "Bestand legen" verwijdert nu ook de oude delen; het logniveau is van Instellingen naar het tabblad Log verhuisd.
- **Tests:** 21 nieuwe tests (`test_claim_limits.py`), 231 in totaal.

## [0.5.9] – 2026-12-18

### Toegevoegd – een zoekvak in elke kolom
- **Zoeken per kolom:** elke tabel heeft nu een rij zoekvakken direct bij de kolomkoppen – typ in *Naam*, *AppID*, *Speeltijd*, *Status* … en alleen passende rijen blijven over. Meerdere vakken werken samen.
- **Kleine zoektaal:** gewone tekst (hoofdletters en woordvolgorde maken niet uit), `!demo` verbergt treffers, `>20`, `<5`, `>=`, `<=`, `=` en `5..10` vergelijken het eerste getal in de cel (uren, %, achievements), `a | b` vindt allebei. *Esc* maakt een vak leeg; actieve vakken zijn gemarkeerd.
- **Waar:** de bibliotheektabel (⏱ Speeltijd / 🏆 Achievements) en de 🎁 Free Packages-tabel. Lopende spellen blijven bijwerken terwijl een filter actief is; de kolom *#* houdt de positie in de volledige lijst.
- **Tests:** 10 nieuwe tests (`test_column_filter.py`), 209 in totaal.

## [0.5.8] – 2026-12-18

### Toegevoegd – Combi-Setup voor Windows
- **Eén Setup voor beide programma's:** de nieuwe `SteamIdleAutomation-v…-Combo-Setup.exe` installeert Python/Tkinter en Flutter/Dart in één keer. Elk programma houdt eigen naam, map, Startmenu-item, verwijderprogramma en updatecontrole – de combi-Setup start alleen de twee normale Setups stil na elkaar.
- **Ook de updater:** opnieuw gestart werkt hij de al geïnstalleerde programma's bij in hun huidige map en voor dezelfde gebruiker(s). De pagina *Gereed* toont wat er gebeurt, bijv. *update 0.5.7 → 0.5.8* of *nieuwe installatie*.
- **Kiezen:** beide zijn aangevinkt; vink uit wat je niet wilt. Bureaubladpictogrammen en *Starten na installatie* zijn optioneel.
- **Elke Setup is ook de updater:** de Python/Tkinter- en de Flutter/Dart-Setup herkennen nu een bestaande installatie en vragen alleen het nodige – geen licentie-, map-, Startmenu- of takenpagina's meer. Ze behouden map, snelkoppelingen en installatiemodus, sluiten het draaiende programma en tonen *Update 0.5.7 → 0.5.8* voordat ze ter plekke bijwerken. Instellingen en voortgang blijven.
- **Gecontroleerd in elke pull request:** een Windows-test bouwt de combi-Setup met vervangende Setups, voert hem twee keer uit (installatie, update) en controleert op twee aparte programma's in twee mappen.

## [0.5.7] – 2026-12-18

### Toegevoegd – Afstandsbediening via telefoon
- **Bediening vanaf de telefoon:** *Instellingen → Afstandsbediening via telefoon*. Inschakelen, QR-code scannen en de browser van de telefoon toont het overzicht: voortgang, resterende tijd, lopende games en starten/stoppen voor ⏱ Speeltijd, 🏆 Prestaties en 🎁 Free Packages.
- **Als een app op het beginscherm:** iPhone *Deel → Zet op beginscherm*, Android *App installeren*. Donkere Steam-look, Engels en Duits.
- **Lijsten en losse games:** Speeltijd, Prestaties en Free Packages met zoeken en filters; één game starten of stoppen met een tik; aantal parallelle games wijzigen; logboek lezen.
- **Meldingen:** run gestart, klaar of gestopt, game heeft doel bereikt, pakketten toegevoegd.
- **Veilig:** standaard uit. Elk verzoek vraagt de koppelcode van 8 tekens; 10 foute codes blokkeren het adres een minuut; *Nieuwe code* koppelt alle telefoons los. Prestaties starten pas na bevestiging op de telefoon. Onderweg: Tailscale.
- **Eén afstandsbediening voor beide programma's:** Python/Tkinter en Flutter/Dart leveren dezelfde pagina en dezelfde API.
- **Klaar voor een native app:** gedocumenteerde, geversioneerde API (`docs/REMOTE_API.md`) met mogelijkhedenlijst, gebeurtenisfeed voor pushmeldingen en een QR-formaat dat een app kan lezen.
- **Tests:** 13 nieuwe tests (`test_remote_server.py`), 191 in totaal.

## [0.5.6] – 2026-12-18

### Opgelost – Eén lijst in startvolgorde en tabbladen voor prestaties
- **Geen verborgen games bij de start:** met een doel-speeltijd bepalen alleen de echte uren van Steam wat klaar is. Games uit `done.json` van een eerdere run stonden als open, maar werden bij de start stil overgeslagen (bijv. 30 games met 25,x van 26 u).
- **Eén lijst, van boven naar beneden:** in ⏱ Speeltijd delen lopende, wachtende en open games één lijst in de gekozen volgorde. Een lopende game springt niet meer naar een blok bovenaan; hij staat waar zijn uren hem zetten en stijgt live.
- **Prestatie-tabbladen:** *Alle / Open / Klaar / Gecontroleerd – beschermd / Overgeslagen* boven de tabel, zoals bij Free Packages. Ze vervangen het aparte venster *Lijst tonen*.
- **Free Packages:** de link *Overgeslagen* opent het tabblad *Overgeslagen* in plaats van een apart venster; *Afgewezen opnieuw proberen* staat naast de tabbladen.
- **Tests:** 178 in totaal.

## [0.5.5] – 2026-12-18

### Toegevoegd & opgelost – Speeltijdvolgorde en betrouwbare stop bij het doel
- **Volgorde voor ⏱ Speeltijd:** nieuw veld *Volgorde* boven de tabel: *minste resterende tijd eerst* (standaard – de games die het dichtst bij het doel zitten starten eerst), *meeste resterende tijd eerst*, *naam A → Z / Z → A* en *willekeurig* (met *Opnieuw schudden*). Het sorteert tabel en startwachtrij op dezelfde manier en wordt opgeslagen als `playtime_order`.
- **Wachtende games in echte startvolgorde:** de tabel toonde ze op naam, waardoor de volgende games willekeurig leken. De volgende game die start staat nu altijd bovenaan.
- **Nieuwe games houden de volgorde:** games die de automatische verversing vindt, voegen zich in de gekozen volgorde in in plaats van achteraan te komen.
- **Nooit voorbij het doel:** wachtende games krijgen bij elke verversing hun actuele speeltijd, dus een game die elders speeltijd kreeg start niet meer met zijn oude, te lange resterende tijd. Games die het doel al bereikten worden verwijderd en nooit gestart.
- **Tests:** 12 nieuwe tests (`test_playtime_order.py`), 175 in totaal.

## [0.5.4] – 2026-12-18

### Opgelost – de hele bibliotheek wordt weer gevonden (1.500+ titels in plaats van ~600)
- **Nieuw Steam-cacheformaat:** recente Steam-clients bewaren de lokale app-lijst niet meer in één bestand (`appcache/appinfo.vdf`), maar in 256 kleine bestanden (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). De app kende dit formaat niet, vond geen lokale titels en toonde alleen wat de Steam Web API teruggeeft (ongeveer 600 gekochte en gespeelde games). Gratis licenties, nooit gespeelde free-to-play-games, tools en software uit de lokale Steam-client zijn terug.
- Oudere Steam-clients met het ene bestand blijven werken.
- **Tests:** 2 nieuwe tests, 163 in totaal.

## [0.5.3] – 2026-12-18

### Toegevoegd – eigen programma met eigen naam, wijzigingslog en updatecontrole
- **Duidelijke naam overal:** venstertitel, Windows *Apps en onderdelen*, Startmenu en bureaubladsnelkoppeling tonen nu *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Oude snelkoppelingen "(Python)" worden bij de update vervangen.
- **Eigen wijzigingslog:** dit bestand. Het Flutter/Dart-programma heeft een eigen log (`CHANGELOG-Flutter.md`).
- **Updatecontrole:** bij het starten zoekt de app naar een nieuwere release en toont alleen de wijzigingen van dit programma. *Nu bijwerken* downloadt en start de eigen Setup; portable kopieën openen de downloadpagina. Instellingen: *Bij starten naar een nieuwe versie zoeken* en *Nu naar updates zoeken*.
- **Nieuwe bestandsnamen:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tests:** 7 nieuwe tests (`test_updater.py`), 161 in totaal.

## [0.5.2] – 2026-12-16

### Opgelost – schone Windows-pakketten, echte prestatieaantallen en het juiste versienummer
- **Python en Flutter overschrijven elkaar niet meer:** beide installers gebruikten dezelfde AppId, map en snelkoppelingsnaam; de ene installeren verving de andere en de snelkoppeling kon de verkeerde app starten. De Python-editie heeft nu een eigen AppId, map en snelkoppeling *Steam Idle Automation (Python)*; de Flutter-editie installeert als *Steam Idle Automation (Flutter)* en ruimt oude Python-resten in haar map op.
- **Duidelijke bestandsnamen:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` en `…-Python-Portable.exe`.
- **Prestatieaantallen laden voor de hele bibliotheek:** de Flutter-app vroeg Steam per spel (ongeveer 1.800 verzoeken tegelijk); Steam remde de meeste af en die spellen bleven *open (?)*. Nu vraagt ze 100 spellen per verzoek zoals de Python-app, herhaalt afgeremde verzoeken met pauze en herkent spellen zonder prestaties (dedicated servers, tools).
- **Overal de juiste versie:** venstertitel en zijbalk toonden vast *v2.2* / *v2.3*; de versie komt nu uit één constante.
- **Tests:** 2 nieuwe Flutter-tests (`ach_counts_test.dart`), 43 in totaal.

## [0.5.0] – 2026-12-15

### Toegevoegd – Python-app: lijstvolgorde, statustabbladen en klikbare tegels bij Free Packages
- **Lijstvolgorde** met dezelfde 8 keuzes als de Flutter-app: prestaties (meeste/minste eerst), naam A–Z / Z–A, AppID (nieuwste/oudste eerst), status en willekeurig. Sorteert alleen wat al geladen is – geen nieuwe Store-scan.
- **Statustabbladen** boven de Free Packages-tabel: *Alle*, *Open*, *Toegevoegd* en *Overgeslagen*, elk met aantal.
- **Klikbare tegels:** *Treffers* toont alles, *Toegevoegd* springt naar de toegevoegde, *Resterende tijd* naar de open pakketten.
- **Aparte Store-scanvolgorde** (relevantie, nieuwste, beste beoordelingen), opgeslagen als `free_store_sort_by`. Oude instellingen worden automatisch overgezet, zodat beide apps `free_sort_by` hetzelfde lezen (lijstvolgorde).
- **Opslaan behoudt instellingen van de andere app:** de Python-app gooit bij het opslaan van `config.json` geen sleutels meer weg die alleen de Flutter-app kent.
- **Tests:** 8 nieuwe tests (`test_free_view.py`), in totaal 154 Python-tests.

## [0.4.1] – 2026-12-14

### Opgelost
- **Doorklikken op gemaximaliseerd venster erachter bij sluiten (X) op Windows 10/11 HiDPI & multi-monitor (`src/steam_idle/app.py`):**
  - Native Windows **Per-Monitor V2 DPI Awareness** ingeschakeld vóór `tk.Tk()` met automatische schaling van venster- en rijhoogtes (`get_ui_scale()`). Dit verhelpt de Windows 10/11 mixed-DPI hit-test bug waarbij klikken op **X** rechtsboven het gemaximaliseerde venster erachter (bijv. de browser) kon sluiten, en maakt de UI haarscherp op 4K-schermen.
  - Re-entry-beveiliging (`_closing`) en 50 ms uitgestelde `root.destroy()` in `on_close()` zodat Windows `WM_NCLBUTTONUP` afrondt vóór het venster verdwijnt.

## [0.4.0] – 2026-12-14

### Toegevoegd en verbeterd
- **Realtime doorgifte van Gratis pakketten naar Speeltijd & Prestaties (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Elk pakket dat succesvol wordt geclaimd door de **🎁 Free Packages**-thread (continue pipeline, vroege cooldown-probe of enkel pakket via rechtermuisklik) wordt **direct in realtime (0 ms)** doorgezet naar de overzichten, tellers en ETA's van **⏱ Playtime** en **🏆 Achievements** – ook in rust, zonder te wachten op de Steam Web API-cache.
  - Actieve planners voegen het nieuwe spel direct toe aan hun live wachtrijen (met behoud van de actieve Prestaties-sortering), terwijl planners in **⏸ Standby** na een korte wachttijd van 2,5 s automatisch ontwaken zodra Steam de licentie lokaal heeft geregistreerd.
  - `_merge_live_library()` behoudt realtime toegevoegde spellen bij vertraagde Steam Web API-antwoorden, en SubID-only imports plannen automatisch een achtergrond-synchronisatie in.

## [0.3.9] – 2026-12-14

### Toegevoegd & Verbeterd
- **Donkere Windows 10/11-titelbalk, ook zonder focus (`src/steam_idle/app.py`):** Native DWM-attributen (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) voor hoofdvenster en alle dialoogvensters.
- **Schone keuzelijsten zonder blijvende blauwe markering (`src/steam_idle/app.py`):** `TCombobox`-selectiekleuren aangepast en automatische selectie-opschoning na keuze.
- **Individueel starten / claimen per rechtermuisklik in alle 3 modi (`app.py`, `scheduler.py`):** **⏱ Speeltijd**, **🏆 Achievements** en **🎁 Free Packages** (*Dit pakket nu toevoegen*).

## [0.3.8] – 2026-12-14

### Toegevoegd – Eerste stabiele cross-platform release (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Volledige ondersteuning voor macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64):**
  - **Cross-platform Steamworks-detectie (`steamworks.py`):** vindt en valideert automatisch `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, ook in `.app`/`.bundle`) en `libsteam_api.so` (Linux ELF64 `x86_64` & `aarch64`).
  - **Steam-mappen, instellingen, opschoning & login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** ondersteunt macOS (`~/Library/Application Support/Steam`) en Linux (native, Flatpak & Snap), Steam herstarten op macOS/Linux en POSIX-opschoning van de mini-browser.
  - **macOS- & Linux-UI-afwerking (`virtual_table.py`, `app.py`, `start.sh`):** macOS-rechtermuisklik (`<Button-2>` / `Ctrl+Klik`), vloeiend trackpad- & X11-scrollen, PNG-pictogram en `start.sh`.
- **Multi-platform packaging & 4-OS CI:** genereert `.ico`/`.png`/`.icns` en publiceert **8 bestanden** per release: Windows (`.exe` portable & setup), macOS ARM64 (`.dmg`), Linux x86_64 & ARM64 (`.tar.gz` + `install.sh` & `.deb`), bron-ZIP en GHCR-pakket.

## [0.3.7] – 2026-12-14

### Opgelost
- **Achievements-tabel en startwachtrij komen nu 1:1 overeen (geen verspringen bij starten) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Voorheen bleven spellen uit `achievements_done.json` met beschermde/DLC-achievements bovenaan staan als **`○ open`**, waarna ze bij starten werden overgeslagen en de lijst versprong.
  - Deze spellen krijgen nu de eigen status **`✔ gecontroleerd (beveiligd)`** (`ROW_CHECKED`) onder de echt open spellen, zodat tabel en wachtrij exact gelijk blijven.
- **Rechtermuisklik-menu in de overzichtstabel (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Rechtsklikken op een gecontroleerd/voltooid spel in **🏆 Achievements** biedt **↻ Opnieuw controleren op achievements** (ook live in de lopende wachtrij), naast Steam-pagina openen en AppID kopiëren.

## [0.3.6] – 2026-12-14

### Toegevoegd
- **Instelbare volgorde voor prestatie-overzicht en ontgrendeling (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nieuwe keuzelijst **Volgorde** direct boven de tabel **🏆 Achievements** (gesynchroniseerd in **Instellingen → Extra's**), opgeslagen als `achievements_order` in `config.json`, met **7 sorteerstanden**:
    - **📈 Voortgang (dichtst bij 100 %)** *(standaard)*
    - **🏆 Meeste achievements eerst (hoog → laag)**
    - **🏆 Minste achievements eerst (laag → hoog)**
    - **🎯 Meeste open achievements eerst**
    - **🔤 Naam (A → Z)** en **🔤 Naam (Z → A)**
    - **🎲 Willekeurig** – stabiel bij verversen met een eigen **🔀 Opnieuw schudden**-knop
  - **Live hersorteren en exacte synchronisatie:** Het wijzigen van de volgorde werkt meteen de tabel, wachtrij-voorvertoning en elke **lopende** achievements-wachtrij bij (`Scheduler.reorder_pending`) zonder actieve spellen te onderbreken.

## [0.3.5] – 2026-12-14

### Opgelost
- **Mislukte willekeurige en cooldown-probes keren direct terug naar hun oorspronkelijke plaats (geen vastzittende groene rijen meer) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Voorheen zetten willekeurige controles in `run_deep_sanity_probe()` de status op `CLAIM_CLAIMING` (groen bovenaan vastgezet) zonder die bij een fout te resetten, waardoor mislukte probes zich bovenaan bleven opstapelen.
  - Mislukte willekeurige probes (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) en mislukte achtergrond-cooldown-probes geven nu direct `waiting` af, zodat elk pakket meteen terugkeert naar zijn oorspronkelijke gesorteerde rang (`○ Wachtend`).
  - Een race-condition tussen worker en UI in `_upsert_free_row(..., update_state=False)` is opgelost en overgebleven `CLAIM_CHECKING`-/ `CLAIM_CLAIMING`-statussen worden bij herstart na cooldown of stoppen opgeruimd.
- **Duidelijkere statuskleuren in de Free Packages-tabel (`src/steam_idle/app.py`):**
  - **Amber (`#f0b429`)** wordt nu gebruikt voor lopende verzoeken (`⏳ Controleren…` / `▶ Toevoegen…`), terwijl **Groen (`#a4d007`)** uitsluitend geldt voor **daadwerkelijk toegevoegde** pakketten (`✔ Toegevoegd`).

## [0.3.4] – 2026-12-14

### Verbeterd
- **Willekeurige catalogus-check tegen clusters van 3+ geblokkeerde pakketten (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Test voor het starten van een cooldown na 3 opeenvolgende `HTTP 500`-afwijzingen tot **2 nieuwe willekeurige pakketten uit de hele lijst** (slaagt er één, dan is er geen cooldown en lopen de 3×-skip-tellers direct op); ook cooldown-probes kiezen willekeurig uit de hele lijst.

## [0.3.3] – 2026-12-14

### Toegevoegd
- **Rechtermuisklik-menu om pakketten handmatig over te slaan (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Klik met rechts op een rij in **🎁 Free Packages** voor **⏭ Pakket overslaan** (of ongedaan maken), Steam-pagina openen of AppID/SubID kopiëren; werkt direct zelfs tijdens een actieve cooldown en verschijnt als **👤 Handmatig overgeslagen** onder **`X overgeslagen ↗`**.

## [0.3.2] – 2026-12-14

### Verbeterd
- **Altijd zichtbare, grotere scrollbalken met hoog contrast (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Minimale duimhoogte van 10 % zelfs bij 25.000–100.000+ rijen, permanente breedte (~19 px) in staalblauw met griplijnen, rechts vast verankerd zonder wegvallen en vervanging van de automatisch verbergende scrollbalk in **📜 Logboek**.

## [0.3.1] – 2026-12-14

### Toegevoegd
- **Automatisch overslaan van niet-claimbare gratis pakketten na 3 bevestigde afwijzingen (`src/steam_idle/freepackages.py`):**
  - Als één pakket 3× individueel mislukt buiten een echte cooldown (bevestigd doordat een volgend pakket wel lukt, bijv. regioblokkade `HTTP 500`, instelbaar onder **Instellingen → Free Packages**), wordt het automatisch overgeslagen en roteren cooldown-probes verder.
- **Klikbare «X overgeslagen ↗»-link onder «Toegevoegd» (`src/steam_idle/app.py`):**
  - Opent een doorzoekbaar overzicht met alle overgeslagen pakketten, categorie, reden, dubbelklik naar Steam en knoppen **↻ Opnieuw proberen**.

## [0.3.0] – 2026-12-14

### Toegevoegd
- **Instelbare doorlopende debug-logging (`src/steam_idle/debug_log.py`):**
  - **Drie logniveaus** kiesbaar onder **Instellingen → Extra's** en direct in de balk van het tabblad **📜 Logboek** (`off` geen bestand, `important` standaard voor belangrijke meldingen/fouten, en `all` voor volledige trace van alle subsystemen incl. `worker --debug`, HTTP, CDP, 32-slot-pool en crash-hooks).
  - **Eén doorlopend logbestand met lege regels bij elke herstart:** Alles wordt doorlopend toegevoegd aan `steam_idle.log` (nooit overschreven) met **3 lege regels** en een sessiebanner bij iedere start.
  - **Automatische redactie van geheimen** (API-sleutel, `sessionid`, `steamLoginSecure`) en uitgebreide **📜 Logboek**-werkbalk (bestand/map openen, live debug-regels tonen, bestandsgrootte en legen).

## [0.2.9] – 2026-12-14

### Opgelost
- **Cookie-overname van de Mini-Browser met Microsoft Edge op Windows 11 (`src/steam_idle/steam_login.py`):**
  - Lost vroegtijdig afbreken door Edge’s compat-layer relauncher op (`--edge-skip-compat-layer-relaunch`), controleert via CDP of het venster open is, sluit netjes af met `Browser.close` (geen achterblijvende processen) en stuurt naar de Steam Store-startpagina i.p.v. `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Toegevoegd
- **Ingebouwde Steam Mini-Browser-login & automatische 24-uurs sessievernieuwing (`src/steam_idle/steam_login.py`):**
  - **Eén-klik-knop `🌐 Steam Login`** in **🎁 Free Packages** en **Instellingen** – nooit meer handmatig `sessionid` en `steamLoginSecure` uit F12 kopiëren!
  - Opent een strakke mini-browser (Edge/Chrome/Brave) op `store.steampowered.com/login/` met geïsoleerd profiel (`steam_login_profile`), leest en verifieert beide cookies automatisch en sluit zelf af.
  - **Automatische nachtelijke 24-uurs vernieuwing:** Met “Onthoud mij” vernieuwt de pipeline verlopen cookies stil op de achtergrond (`--headless=new`). Inclusief knop om het inlogprofiel te wissen.

## [0.2.7] – 2026-12-14

### Toegevoegd
- **Rijmarkering bij klikken & dubbelklikken naar de Steam-pagina (`VirtualTable`):**
  - Klikken op een rij in **🎁 Free Packages**, **⏱ Speeltijd** of **🏆 Prestaties** markeert de hele rij (`#2e5c8a`) en blijft dat spel volgen tijdens scrollen en live sorteren.
  - Dubbelklikken (of `Enter`) opent direct de bijbehorende Steam Store-pagina (`/app/<appid>/` of `/sub/<subid>/`).

### Opgelost
- **Worker-crash `UnicodeEncodeError: 'charmap'` in de `.exe` (`entry.py` & `worker.py`):** Forceert UTF-8 (`errors="replace"`) op `stdout`/`stderr` zodat Unicode-/emoji-prestaties nooit meer een foutvenster tonen.
- **Volledige 100%-dekking bij Free Packages-scan:** Gebruikt deterministische `Released_DESC`-paginering (geen 15–35 % duplicaten meer uit Relevantie-sortering) en vult oudere onvolledige caches automatisch aan.
- **Niet-blokkerende melding bij verlopen sessie ’s nachts & auto-refresh van `sessionid`:** Controleert eerst `verify_session()` en toont een inline waarschuwing zonder de UI te blokkeren.

## [0.2.6] – 2026-12-14

### Opgelost
- **Free Packages-scan stopt niet meer na een paar duizend items (`src/steam_idle/freepackages.py`):**
  - **Automatisch hervatten bij `HTTP 429` met live aftelklok:** Slaat de cache direct op, past het paginatempo adaptief aan (`0,4 s` basis), wacht de Steam-limiet automatisch af (`15 s → 30 s → 60 s …`) met live aftelklok en gaat door tot 100 %.
  - **Herstel bij `5xx`, `IncompleteRead` en lege tussenpagina’s:** Vangt `http.client.HTTPException` op, herprobeert tijdelijke netwerk-/JSON-fouten en lege pagina’s midden in de catalogus zonder stil af te breken.

## [0.2.5] – 2026-12-14

### Toegevoegd
- **Automatisch vernieuwen (bij start & tijdens uitvoering) + Stand-by-/Pauzemodus voor nieuwe games:**
  - **Altijd vers bij starten:** Klikken op **▶ Start** in **⏱ Speeltijd** of **🏆 Prestaties** laadt altijd eerst je nieuwste Steam-bibliotheek (inclusief prestatie-voortgang).
  - **Periodiek live vernieuwen (`auto_refresh_minutes`, standaard `3 min`, `0 = uit`):** Tijdens het draaien of in stand-by wordt de bibliotheek op de achtergrond vernieuwd en worden nieuwe games direct toegevoegd.
  - **Direct wakker via Free Packages:** Zodra **🎁 Free Packages** nieuwe games claimt, wekt een achtergrondvernieuwing meteen **🏆 Prestaties** en **⏱ Speeltijd**.
  - **Stand-by-/Pauzemodus (`watch_for_new_games`, standaard aan):** Als alle open games klaar zijn, blijft de modus in **⏸ Stand-by** (amberkleurige badge + aftelklok) wachten op nieuwe games tot je handmatig op **■ Stop** klikt. **Herladen** werkt nu ook live.

## [0.2.4] – 2026-12-14

### Toegevoegd
- **Gevirtualiseerde volledige tabellen (`src/steam_idle/virtual_table.py`) – ALLE pakketten vloeiend met 60 FPS scrollbaar:**
  - **🎁 Free Packages:** De oude weergavelimiet van 450 rijen is volledig verwijderd. Elk geladen en geïmporteerd pakket (10.000–66.000+ items) staat nu in de scrollbare lijst – Actief → alle Open/Wachtend → alle Toegevoegd/Overgeslagen → alle Al in bezit – met een nieuwe **`#`**-rangkolom en live bereikindicator.
  - **⏱ Speeltijd & 🏆 Prestaties:** Ook het bibliotheekoverzicht gebruikt nu `VirtualTable`, zodat bibliotheken met meer dan 10.000 titels vloeiend blijven.
  - **Gecachte eigendomscontrole:** Lokale `packageinfo.vdf`-opzoekingen worden 30 s gecachet zodat live streamen van 66.000+ pakketten de interface nooit vertraagt.

## [0.2.3] – 2026-12-14

### Toegevoegd
- **Zelflerende ETA in alle 3 modi (`eta.py` + `eta_stats.json`):**
  - **⏱ Speeltijd:** Resterende duur en verwachte eindtijd zowel vooraf als live, rekening houdend met de 32-slotpool (of `∞` in eindeloze modus).
  - **🏆 Achievements:** Gebaseerd op open achievements, ingestelde pauze en geleerde Steam-overhead (`grof` → `lerend` → `precies`).
  - **🎁 Free Packages:** Eigen **ETA**-kaart met grove startschatting, burst-bescherming voor de eerste 90 s en meerdaagse ritme-kalibratie opgeslagen in `eta_stats.json` + live scan-ETA.

## [0.2.2] – 2026-12-13

### Toegevoegd
- **Gedeelde 32-slotpool (`SteamSlotPool`) & onafhankelijk starten/stoppen:** **⏱ Speeltijd**, **🏆 Achievements** en **🎁 Free Packages** zijn nu volledig los van elkaar te starten en te stoppen, met live waarschuwing bij `32 / 32` dat extra echte spellen geen speeltijd meer opslaan.
- **Max. uren per ronde `0 = uit` & eindeloze modus (`∞`):** Bij `0` geldt alleen de doelspeeltijd; bij beide `0` draait het oneindig door tot Stop (met duidelijke waarschuwing).
- **ALLE Free Packages realtime streamen & lokaal cachen (`free_cache.json`):** Geen 250-limiet en geen `x/50` meer: streamt en sorteert alle pakketten live in de tabel met lokale cache in Documenten.

### Gewijzigd
- **Oud vinkje „Achievements ontgrendelen“ verwijderd uit Instellingen → Extra's.**

## [0.2.1] – 2026-12-13

### Toegevoegd
- **Automatische cooldown-test (`free_cooldown_probe_enabled`, standaard elke 60 s):**
  - Test regelmatig het eerste afgewezen pakket tijdens Steam's 50/uur-limiet zodat het claimen direct hervat zodra er eerder ruimte vrijkomt in plaats van 61 minuten te wachten.
- **Verliesvrij herstarten vanaf het begin na cooldown:** Alle door cooldown (of opeenvolgende HTTP 500-fouten) afgewezen spellen blijven bewaard en worden vanaf het begin op aflopende achievements opnieuw geprobeerd.

### Gewijzigd
- **🎁 Free Packages verplaatst naar Overzicht (`⏱` / `🏆` / `🎁`):** Compacter overzicht en zoekfilters; websessie- en pipeline-instellingen verplaatst naar **Instellingen** (met snelknop **⚙ Session & Pipeline**).

## [0.2.0] – 2026-12-13

### Toegevoegd
- **Uitgebreid live-overzicht in 🎁 Free Packages:** 6-koloms kleurtabel met exacte reden/detail, voortgangsbalk en cooldown-banner.
- **Sortering `🏆 Meeste achievements eerst`:** haalt exacte achievement-aantallen op en sorteert aflopend.
- **Knop ✔ Sessie testen:** controleert `sessionid` + `steamLoginSecure` op `store.steampowered.com/account/licenses/`.

### Opgelost
- **Echte `CookieJar`-sessie:** verhelpt de 302-redirectlus waardoor winkelpagina's werden overgeslagen.
- **Betrouwbare 50/uur cooldown-detectie:** herkent HTTP 429, codes 53/84 en 3 opeenvolgende weigeringen zonder ze blijvend in `claimed_free.json` te verbergen.

## [0.1.9] – 2026-12-13

### Toegevoegd
- **Tabblad 🎁 Free Packages & Auto-Pipeline (draait op de achtergrond door zonder browsertab-pauze):**
  - Uitgebreide Steam Store-zoekfunctie met presets (**ALLE pakketten**, **Alle zonder demo's**, **Zonder demo's + achievements**, **Spellen + achievements**), type-/optiefilters, trefwoord en live voorbeeld.
  - **SteamDB**-import (`steamdb.info/freepackages/`) waarbij reeds gekochte/geclaimde pakketten direct via `packageinfo.vdf` worden overgeslagen.
  - Koppelt **1. Free Packages toevoegen (50/uur-limiet + cooldown) → 2. Bibliotheek herladen → 3. Achievements → 4. Speeltijd** met optionele doorlopende lus; cookies standaard alleen in RAM.

## [0.1.8] – 2026-12-13

### Toegevoegd
- **Automatisch opruimen van Steam-resten (`cleanup_steam_leftovers`, standaard aan):** verwijdert na elk niet-geïnstalleerd spel automatisch de lege map `steamapps/shadercache/<appid>` (0 bestanden) en de verweesde registersleutel `HKCU\Software\Valve\Steam\Apps\<appid>` zonder ooit echt geïnstalleerde spellen aan te raken.
- **Onderhoudsknoppen in Instellingen:** **🧹 Steam-resten nu opruimen** en **🔄 Steam herstarten** (netjes herstarten zonder uitloggen om de tijdelijke status 'geïnstalleerd' direct te resetten).
- Duidelijke tip in dashboard, instellingen en log dat niet-geïnstalleerde spellen 0 bytes innemen en na een Steam-herstart direct weer op 'Installeren' staan.

### Gewijzigd
- Workers zetten `SteamOverlayGameId` niet langer, zodat Steam Overlay niet onnodig aankoppelt.

## [0.1.7] – 2026-12-13

### Toegevoegd
- **Optionele API-key & SteamID64 (werkt direct zonder instellen):**
  - Zonder Steam Web API-key detecteert de app automatisch het actieve account via `config/loginusers.vdf` (of `userdata/`), laadt de hele bibliotheek lokaal uit de Steam-client en leest gecachte achievements uit `appcache/stats/*.bin` in <1 s.
  - Met API-key blijft de **hybride modus** (Web API + lokale cache) actief voor nauwkeurige cloud-speeltijden en volledige achievement-tellingen.
- Live indicator voor de **actieve modus**, dialoogvenster **ℹ️ Voor- en nadelen** in Instellingen en vergelijkingstabel in `README.md`.

### Gewijzigd
- Bij de eerste start zonder API-key wordt niet langer geforceerd naar Instellingen gegaan – de lokale bibliotheek laadt direct.

## [0.1.6] – 2026-12-13

### Toegevoegd
- Aparte instelling **Games tegelijk (1–32)** voor de achievements-modus (`achievements_max_parallel`, standaard: **1**), volledig los van de limiet voor speeltijd.
- Live voorbeeld, bevestigingsvenster en de tegel **Actief** tonen nu de eigen parallelle limiet voor achievements.

## [0.1.5] – 2026-12-13

### Opgelost
- Klikken op **Start** in het **🏆 Achievements**-overzicht start nu direct de achievements-modus (in plaats van terug te springen naar speeltijd) en de knoptekst past zich automatisch aan.
- Live voorbeeld toegevoegd onder **Instellingen → Achievement-tempo** zodat `Max. per game (0 = alle)` en `Pauze (sec.)` direct duidelijk zijn.
- Speeltijd-idlen met achievements ingeschakeld slaat games zonder open achievements nu over en server-beveiligde achievements blokkeren voltooiing niet langer permanent.

## [0.1.4] – 2026-12-13

### Toegevoegd
- Compleet **Achievements-overzicht** naast het speeltijdoverzicht, direct om te schakelen (**⏱ Speeltijd** | **🏆 Achievements**):
  - Toont elke titel in je bibliotheek (actief, met open achievements, 100% voltooid, zonder achievements, uitgesloten en uitgefilterd) met `ontgrendeld / totaal`, voortgangsbalk en status.
  - Totale achievement-voortgangsbalk geladen op de achtergrond via Steam's batch-API (`GetTopAchievementsForGames`), met live updates bij elke ontgrendeling.
- **Lijst tonen** past zich nu aan de actieve weergave aan (speeltijdwachtrij of games met open achievements).

### Gewijzigd
- **🏆 Alleen achievements** slaat games die al op 100% staan (en games met 0 achievements) automatisch over zonder onnodige workers en schakelt direct naar **🏆 Achievements**.

## [0.1.3] – 2026-12-13

### Toegevoegd
- Instelbaar achievement-tempo (voor zowel **Alleen achievements** als speeltijd-idlen):
  - **Max. per game** (`--achievements-max`, `0 = alle`): beperkt hoeveel achievements per game in één run worden ontgrendeld; games met resterende achievements worden nog niet als klaar gemarkeerd in `achievements_done.json`.
  - **Pauze (sec.)** (`--achievements-delay`, `0 = direct`): wacht het ingestelde aantal seconden tussen elke achievement en roept na elke ontgrendeling `StoreStats()` aan voor aparte tijdstempels, terwijl Stop direct reageert.
- Kiesbare gedeelde **Gegevensmap** in Instellingen (standaard: `Documents\Steam Idle Automation`, gedeeld door Installer, Portable `.exe` en broncode), met keuze uit **Documenten (gedeeld)**, **Naast het programma (portable)**, **AppData** en **Eigen map…** incl. **Bladeren** en **Openen** en automatische eenmalige import.

### Gewijzigd
- Het tabblad Instellingen is nu schuifbaar zodat Opslaan en Resetten altijd bereikbaar blijven op kleinere schermen of bij hoge DPI-schaling.

## [0.1.2] – 2026-12-13

### Opgelost
- Achievements werken nu ook met `steam_api64.dll`-kopieën uit SDK 1.35–1.49 die geen `SteamAPI_SteamUserStats_v011` of `SteamUserStats()` exporteren: de wrapper haalt `ISteamUserStats` nu op via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` met de exacte ABI-versie uit de DLL-exports.
- `load_stats()` wacht nu tot de echte achievement-status van de gebruiker door Steam is geladen (niet alleen het aantal), probeert `StoreStats()` zo nodig nog eenmaal en slaat bij automatisch zoeken zeer oude DLL's zonder flat API over.

## [0.1.1] – 2026-12-13

### Opgelost
- De Windows-releaseworkflow voert de rooktest van de `.exe`-bestanden nu uit via `python packaging/build.py --smoke-test` (`subprocess.run`) in plaats van PowerShell, zodat de portable `.exe` en `Setup.exe` betrouwbaar naar GitHub Releases worden geüpload.

## [0.1.0] – 2026-12-13

### Toegevoegd
- Lokale lezer voor de Steam-clientcache (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` en `userdata/<id>/config/localconfig.vdf`): vindt gratis licenties, ongespeelde of kort gespeelde games en apps/tools die de Steam Web API weglaat, inclusief echte lokale speeltijd en achievement-informatie.
- Kant-en-klare Windows-uitvoerbare bestanden – geen Python-installatie meer nodig:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): één losse `.exe` die instellingen, voortgang en logboek naast zichzelf opslaat.
  - **Installer** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup-installatieprogramma met Startmenu-snelkoppeling, optioneel bureaubladpictogram, verwijderprogramma en gebruikersgegevens netjes in `%APPDATA%\Steam Idle Automation`.
- Automatische detectie van `steam_api64.dll` in geïnstalleerde Steam-games (met voorkeur voor een moderne 64-bits DLL met achievement-ondersteuning; een handmatig naast het programma geplaatste DLL heeft nog steeds voorrang).
- App-pictogram (`assets/icon.ico`), lokaal buildscript (`packaging/build.py`) en automatische Windows-builds in GitHub Actions.

### Gewijzigd
- Verpakte `.exe`-bestanden starten achtergrondworkers via `--worker` in plaats van `python -m steam_idle.worker`.
- De bibliotheeksamenvatting in het logboek telt nu alle lokaal gevonden apps en tools, niet alleen de geïnstalleerde.

## [0.0.9] – 2026-12-13

### Toegevoegd
- Meer bronnen: gratis licenties (`include_free_sub`), titels die Valve nog niet heeft beoordeeld, alle apps/tools/software in elke Steam-bibliotheekmap en je eigen AppID's.
- Filters in het overzicht: Games, Gratis, Apps & tools, Eigen AppID's, plus zoeken op naam. Alleen titels die door de filters komen worden geïdled.
- Knop 🔄 Opnieuw laden; de bibliotheek laadt automatisch bij het openen van het venster.

### Gewijzigd
- Het overzicht toont altijd de hele bibliotheek: type, uren (gespeeld / doel), voortgang in procent en status (loopt, wacht, open, klaar, uitgesloten, uitgefilterd) per titel. Lopende titels staan bovenaan.
- De totale voortgangsbalk geldt nu voor de hele bibliotheek (uitgesloten en uitgefilterde titels tellen niet mee).

### Opgelost
- Een foutmelding bij het laden van de bibliotheek kon het venster laten crashen in plaats van getoond te worden.

## [0.0.8] – 2026-12-13

### Toegevoegd
- Knop ‘🏆 Alleen prestaties’: ontgrendelt alle prestaties van elke game die ze heeft, zonder speeltijd te verzamelen. Elke game is maar enkele seconden open, tot het ingestelde aantal tegelijk. De uitsluitingslijst blijft gelden; games zonder prestaties worden overgeslagen.
- Eigen voortgangsbestand `achievements_done.json`; de klaarlijst toont de ontgrendelde prestaties per game en het logboek het totaal van de ronde.
- Worker-optie `--achievements-only`.

## [0.0.7] – 2026-12-13

### Gewijzigd
- ‘Overslaan boven’ is nu de **doelspeeltijd**: elke game loopt alleen tot net voorbij het doel (+6 minuten marge), bijv. 12,5 u gespeeld en doel 13 u → loopt 0,6 u. ‘Uren per game’ is nu de bovengrens voor één ronde.
- De wachtrij begint met de games die het dichtst bij het doel zitten. De lijst toont hoelang elke game loopt en de resterende-tijdschatting gebruikt de looptijd per game.
- Een game die door de bovengrens wordt afgebroken, telt niet als klaar en gaat de volgende ronde verder.

## [0.0.6] – 2026-12-13

### Toegevoegd
- Live-overzicht: tabel met lopende games met status, verstreken tijd, resterende tijd en voortgangsbalk; kaarten voor lopend, wachtend, klaar en totale resterende tijd; totale voortgangsbalk; lijsten ‘Hierna’ en ‘Klaar in deze ronde’.
- Modern donker ontwerp met tabbladen (Overzicht, Instellingen, Logboek).

### Gewijzigd
- Instellingen zijn gegroepeerd en uitgelegd; het test-AppID-veld is duidelijk alleen voor de Test-knop, en het overzicht vermeldt dat Start de hele bibliotheek automatisch laadt.

## [0.0.5] – 2026-12-13

### Toegevoegd
- Grafische interface (`start.bat`): velden voor API-sleutel (verborgen), SteamID64, uren per spel, spellen tegelijk, speeltijdgrens, uitsluitingslijst, prestaties en taal; knoppen Test, Lijst tonen, Start, Stop en Klaar-lijst wissen; live log en statusregel.
- Bibliotheek laden via `IPlayerService/GetOwnedGames` inclusief gespeelde free-to-play-spellen, met duidelijke meldingen bij een verkeerde sleutel of een privéprofiel.
- Wachtrij met tot 32 spellen tegelijk die klaar, uitgesloten en veel gespeelde spellen overslaat; voortgang in `done.json`, instellingen in `config.json`.
- Geschatte totale duur in de lijstweergave.
- Alle spellen netjes stoppen bij Stop en bij het sluiten van het venster.
- Logbestanden `steam_idle.log` (interface) en `test_worker.log` (testscript).

## [0.0.4] – 2026-12-13

### Toegevoegd
- Achtergrondproces `steam_idle.worker`: meldt zich via `steam_api64.dll` (ctypes) met de AppID van een spel aan bij Steam, draait een ingestelde tijd en sluit netjes af.
- Ondersteuning voor verschillende SDK-versies (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 en de oude toegang; optioneel `RequestCurrentStats`).
- Optioneel ontgrendelen van alle prestaties (`--achievements`, standaard uit).
- Stoppen via een stopbestand, bewaking van het ouderproces of Ctrl+C.
- `test_worker.bat`: dubbelkliktest met AppID 480 (Spacewar) voor 2 minuten.
- Automatische tests met nagebootste Steam-bibliotheken en een testworkflow.

## [0.0.3] – 2026-12-13

### Opgelost
- De release-workflow haalt de code nu op met gewone git, omdat `actions/checkout` geen SHA-256-repositories ondersteunt.

## [0.0.2] – 2026-12-13

### Toegevoegd
- Projectgeraamte: README, MIT-licentie, `.gitignore`, wijzigingslogboek.
- Automatische release- en pakketworkflow (GitHub Actions).
- Installatiehandleiding en roadmap.
- Vertalingen van README en wijzigingslogboek in 16 talen (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Toegevoegd
- Eerste commit: de repository met de README.
