# Endringslogg – Steam Idle Automation (dataprogram)

> 🌍 [English](../../CHANGELOG-Python.md) · Norsk bokmål

En versjon som mangler her, inneholder ingen endringer i dette programmet.

## [4.1.4] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Lagt til – Demoer blir utenfor og har sin egen avkrysningsboks
- **Apper, verktøy og demoer hver for seg:** overalt der de før ble valgt sammen, har hver nå sin egen boks. Demoer er av som standard, og en liten merknad dukker opp når noe slår dem på.
- **En ekte sjekk:** Steams egne data sier hva som er en demo, ikke navnet. Så lenge demoer er av, får ingen spilletid, uansett hvordan den ville blitt startet. Titler Steam ikke plasserer, venter også, og du ser hvor mange det er.
- **Gratispakker:** hver pakke sjekkes for demoer før den legges til.
- **Tester:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Rettet – Programmet fryser ikke lenger
- **Ikke mer stillstand:** siden v4.0.0 kunne den levende knuten og innlastingen av spillbilder vente på hverandre i all evighet. Vinduet frøs, prosessoren gikk på nesten 100 %, og telefonappen trodde at PC-en var frakoblet. Nå venter ingen av dem på den andre.
- **Slo du av knuten på grunn av dette?** Du kan slå den på igjen.
- **Tester:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Lagt til – Kjøp kort som mangler: fullfør påbegynte sett og se hva det gir for Steam-nivået ditt
- **Først det som er påbegynt:** listen viser nå bare hva det neste merket i hvert sett mangler, så 22 kort per sett blir en håndfull. Utregningen opp til valgt merkenivå er ett trykk unna.
- **Sorter som du vil:** færrest manglende kort, billigst, mest spilt eller etter navn, nå også på telefonen.
- **Hva det gir:** siden sier hvor mange merker, og omtrent hvor mye penger, det neste Steam-nivået krever, og hvor mange XP alle åpne sett gir til sammen. Komplette sett og kort som fortsatt kan falle gratis, telles for seg.
- **Tester:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Lagt til – Levende knute på oversikten
- **Ett blikk viser hva som kjører:** hvert spill som kjører, er et lyspunkt som vandrer langs ståltrådene, oransje for timer og blått for prestasjoner. Et grønt punkt er på vei mens gratispakker legges til. Så lenge noe kjører, gynger selve knuten i rommet; kjører ingenting, står den stille som kaldt stål og bruker ingen regnekraft.
- **Nytt som lys:** hver ny prestasjon sender en blå lysring gjennom hele knuten, hver ny gratispakke en grønn.
- **Du velger:** i innstillingene under «Design» kan knuten bevege seg, stå stille eller være slått av. I et lite vindu flytter den inn i flisen «Kjører nå», så listen ikke mister en eneste rad.
- **Tester:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Rettet – Kjøp kort som mangler: PC-en leser prisene på alle sett
- **Alle, ikke bare de ti første:** PC-en leser nå litt etter litt prisene på alle sett som passer, enten telefonen er åpen eller ikke. Den spør sakte nok for Steam, så en lang liste tar noen timer. Etter en omstart fortsetter den der den slapp.
- **En gammel pris blir stående, med dato:** før forsvant den etter seks timer og ble «ukjent pris» igjen. Kurven fylles fortsatt aldri etter gamle priser; PC-en spør Steam på nytt først.
- **Du ser hvor langt den er:** PC og telefon viser for eksempel «120 av 507» og sier hvorfor en pris fortsatt mangler.
- **Tester:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Rettet – Vinduet holder seg innen rekkevidde når skjermer slås av og på
- **Tilbake på plassen sin:** Når skjermer slås av eller på, kaster Windows rundt på vinduet. Omtrent tre sekunder etter at det har roet seg, setter programmet det tilbake der det var, på den samme skjermen.
- **Tittellinjen blir på skjermen:** Noen sider gjorde vinduet høyere enn skjermen, og det vokste oppover, til ingen kunne nå tittellinjen lenger. Det kan ingen side nå.
- **F11 holdt nede teller én gang:** Før vekslet den opptil 31 ganger i sekundet mellom fullskjerm og vindu, og oppgavelinjen blinket med.
- **Tester:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Lagt til – Tolv små ting fra det gamle vinduet er tilbake
- **Det spør før det gjør vondt:** «Slett innloggingsprofilen» spør nå først. Og hvis du sletter Steam-katalogen, sier spørsmålet på forhånd at det tar omtrent en halvtime å laste den inn igjen.
- **Det sier fra:** Hvis innstillingene ikke kan lagres, blir en melding stående til det lykkes, og programmet prøver på nytt hvert minutt. Loggen sier nå når en kjøring går i beredskap, og hvorfor en start fortsatt venter på priser eller gjennomspillingstider.
- **Gratispakker:** Slå av «Bruk søket i Steam-butikken» under «Typer», og bare den innlimte SteamDB-listen din arbeides gjennom. Under listen ser du hvilke rader som er på skjermen.
- **Forklaringer og en tast:** Det er igjen verktøytips på startknappene, ved sikkerhetskopiene, i Butikksøk og over ikonet ved klokken. Delete-tasten fjerner et spill fra en spilleliste, og loggen noterer igjen flere endringer.
- **Tester:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Lagt til – Du bestemmer hvor mange tilfeldige pakker som sjekkes etter et avslag
- **Tilfeldige pakker som sjekkes etter et avslag:** Etter et avslag avgjør 1, 2, 3, 5 eller 10 tilfeldige pakker saken, eller så mange som trengs til en virker. Det starter med 2. Du finner det under Innstillinger › Gratispakker.
- **Én bryter i stedet for tre:** «Til en virker» fortsetter også å prøve i pausen, med stadig lengre mellomrom fra 1 til 10 minutter og alltid med en annen pakke. Det erstatter den gamle testen i ventetiden, intervallet dens og den automatiske hoppingen etter feil.
- **Tester:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Rettet – Én avslått pakke holder ikke lenger igjen alle de andre gratispakkene
- **Køen beveger seg igjen:** Hvis Steam avslo en pakke, spurte programmet en gang til om grunnen, havnet på en innloggingsside og tok den for Steams aktiveringsgrense. Nå gjelder Steams første svar. Etter et avslag avgjør to tilfeldige pakker saken: Hvis en går gjennom, droppes bare den avslåtte pakken; hvis ikke, tar programmet pause. Hver sjekk trekker noen andre.
- **Steams egne ord er tilbake:** Pakken viser hva Steam virkelig sa. Hvis grunnproduktet mangler, flyttes pakken med en gang til «Hoppet over», uten pause.
- **Tester:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Rettet – Fullskjerm har en synlig vei ut, og en ny start åpner ikke et program til
- **En dør med håndtak:** etter F11 byttet maksimerknappen bare mellom fullskjerm og maksimert. Nå viser tittellinjen «Gå ut av fullskjerm». Esc, et dobbeltklikk, maksimerknappen og å dra i tittellinjen fører også ut, tilbake til størrelsen fra før.
- **Ett er nok:** kjører programmet allerede, henter en ny start vinduet frem i stedet for å åpne et program til som starter de samme spillene en gang til. Er det akkurat i ferd med å lukke, venter det nye. Loggen sier nå hvem som startet det, og hvordan vinduet endrer seg.
- **Krymper ikke lenger:** et vindu som ble lukket maksimert, mistet omtrent 16 piksler ved hver start. Nå beholder det størrelsen.
- **Tester:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Endret – Hver liste fyller vinduet, uansett størrelse
- **Ikke mer død plass:** hver stor liste går nå helt ned til nederste kant, i Spilletid, Prestasjoner, Gratispakker og på alle andre sider, i hver vindusstørrelse. Til nå bestemte den fulleste siden høyden for de andre, og under dem lå det brakk.
- **Zoomen holder seg innenfor:** større eller mindre endrer bare rader, tekst og bilder. Rammen rundt listen flytter seg ikke. Rader kuttes fortsatt aldri på midten.
- **Tre valg færre:** samme høyde, hvilke lister som deler den, og et fast antall rader er borte. Gamle verdier i innstillingene dine gjør ikke noe lenger.
- **Tester:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Rettet – Stille oppdateringer beholder snarveien på skrivebordet, en mislykket installasjon sier fra
- **Skrivebordet ditt blir som det er:** når Windows-installasjonsprogrammet kjører uten vindu, for eksempel fra et skript eller en pakkebehandler, sletter ikke en oppdatering lenger snarveien på skrivebordet. En du har slettet selv, kommer heller ikke tilbake. Oppdateringer fra programmet selv hadde aldri denne feilen.
- **En feil kalles en feil:** virker ikke installasjonen, avslutter Windows-installasjonsprogrammet uten vindu nå med en feilkode i stedet for å melde at det gikk bra. Installasjonsvinduet på Linux gjør det samme.

- **Tester:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Lagt til – Skriftterningen: en annen skrift med noen få minutters, timers, dagers, ukers eller måneders mellomrom
- **En overraskelse etter timeplanen:** med «Bytt skrift tilfeldig» under «Skrifter» trekker vinduet en ny skrift hvert 20. minutt, hver 3. dag eller én gang i måneden, som du vil. Det er av til du slår det på.
- **Dine regler:** velg hvilke skrifter som er med (de medfølgende, favoritter, de på denne PC-en eller alle), hvilke typer, og om alt endres, bare overskriftene, eller hver del for seg. Ingen skrift kommer to ganger før alle har hatt sin tur.
- **Alltid en vei tilbake:** «Hent tilbake skriften min» i merknaden, i menyen i systemstatusfeltet eller Ctrl+Shift+F henter tilbake din egen skrift med en gang. De knappene er alltid skrevet med den vanlige skriften, selv om terningen slo hieroglyfer.
- **Den er ikke i veien:** bare skrifter som kan skrive språket ditt, er med, ingenting lastes ned fra internett, og et bytte venter mens du skriver, ruller eller svarer på et spørsmål. Idlingen merker ingenting av det.
- **Prøv skrifter med din egen tekst:** under «Skrifter» kan testteksten din vises i hver rad i listen («I listen også»), med ferdige prøver for bokstaver og tvillinger som 0 og O. Merk de beste med en stjerne.
- **Egne sider:** innstillingene slutter nå med «Skrifter» og, under den, «Språk». Språk hentes og fjernes rett der, uten et vindu til, og dialekter får sin egen liste.

- **Tester:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Lagt til – Språk og skrifter bor bare i mappene sine
- **Legg den inn, så er den der:** legg en språkfil i `languages` eller en skrift i `fonts`, så kan du velge den etter neste start. Slett den, så er den borte. Ikke noe annet må endres.
- **Å mangle er ikke noe drama:** det som er ødelagt eller ikke finnes, hoppes over uten et ord, bare loggen gjør et notat. Mangler det valgte språket, snakker programmet engelsk, ellers et hvilket som helst språk det finner; mangler skriften, tar det standarden. Det starter til og med når begge mappene er tomme.
- **Hver fil taler for seg selv:** en språkfil sier selv navnet sitt, skriveretningen og tallformatet. Den sentrale listen er borte, så én fil kan ikke få de andre til å snuble.
- **Dine egne filer blir:** installasjonsprogrammet, oppdateringer og henting lar dem være i fred. Har du endret en språkfil fra programmet, beholdes din utgave i datamappen før en oppdatering erstatter den.
- **Rett til mappen:** «Behandle språk» har den nye knappen «Åpne mappen». Språkene står nå i alfabetisk rekkefølge, med engelsk først.

- **Tester:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Lagt til – Nettleserutvidelse: markedsverdier på sidene til Steam
- **Hva ting er verdt:** i markedssøket og i lageret ditt viser et lite merke på hver gjenstand hva du ville fått for den etter gebyrer, og hvor mange du har. Verdiene kommer fra det programmet allerede vet, så en full side koster ikke Steam et eneste spørsmål. «≈» markerer en grov verdi fra listen over hele markedet.
- **Gjenstanden du har siden til åpen:** pris, hva du får etter gebyrer, hvor mange du eier, endringen over 30 dager og et år, spennet det siste året og salgene de siste 24 timene.
- **Lageret ditt:** lagersiden viser hvor mange gjenstander du har, og hva de innbringer etter gebyrer.
- **Merker:** på siden til et merke henter et klikk hva de manglende kortene til neste nivå og til det høyeste nivået koster. Den neste knappen åpner Steams egen kjøpsside med de kortene.
- **Bare å se på:** utvidelsen kjøper, selger eller bekrefter aldri noe, det gjør du på Steam. Hver del kan slås av, og du velger hvilket beløp merkene viser, og fra hvilket beløp de dukker opp.

- **Tester:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Rettet – Språk blir, frakoblede modder går ikke tapt, programmer starter pålitelig
- **En ødelagt språkfil går til side:** programmet tar da den neste som er i orden, i stedet for å vise hull. Én nedlasting som mislykkes, holder ikke lenger opp de andre, en feil meldes én gang og ikke om og om igjen, og å fjerne språket som er på skjermen, får ikke lenger vinduet til å krasje.
- **«Programmer til spillene dine» setter seg ikke fast:** ett program som ikke vil starte, stopper ikke lenger de andre, og ett som akkurat er i ferd med å lukke, starter igjen for det neste spillet. En tømt historikk forblir tømt. På Linux starter også snarveier og enkle skript.
- **En frakoblet disk er ingen forsvinning:** «Workshop-modder» melder ikke lenger moddene dine som borte bare fordi en disk mangler. Én modd som ikke får plass eller ikke kan leses, avslutter ikke lenger kopieringen av resten.
- **«Skrifter» glemmer ingenting:** skrifter med apostrof i navnet virker, en skrift på en frakoblet disk forblir valgt, og en full disk koster deg ikke lenger listen over nedlastede skrifter.
- **En fil i bruk er bare i bruk:** kan «Skambunken», «Spilldagbok», «Steam-nedlastinger» eller spillhistorikken ikke lese filen sin et øyeblikk, legger de ikke lenger en eldre sikkerhetskopi i stedet. På Windows venter vinduet sjeldnere mens noe lagres.

- **Tester:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Lagt til – Velg skriften din: 60 følger med, over 1 800 til ved behov
- **Hver del sin egen skrift:** under «Utseende» → «Skrifter» velger du hva tekst, overskrifter, lister og kode skrives med. Vinduet endrer seg med en gang, og ett klikk henter tilbake den vanlige skriften.
- **En liste som takler tusener:** hvert navn er skrevet med sin egen skrift, til og med før du laster den ned. Søk og filtrer etter type, opphav og skriftsystem, og prøv din egen setning i hvilken som helst størrelse.
- **Last bare ned det du liker:** 60 familier følger med programmet. Over 1 800 gratis fra Google Fonts kan lastes ned én om gangen med «Last ned», alltid kontrollert og med lisensen sin.
- **Din egen samling:** med «Egne mapper» viser du programmet skriftmappene dine. De leses bare, ingenting i dem endres eller kopieres.
- **Ingen tomme firkanter:** det en skrift ikke kan skrive, som arabisk, hindi eller japansk, skrives av en annen som passer. For 19 skriftsystemer følger små Noto-skrifter med i tilfelle systemet ditt ikke har noen.

- **Tester:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Rettet – Notater overskrives aldri, og ingen launcher mister spillene sine
- **Ingen overskriver notatet ditt:** før «Spillnotater» lagrer, ser det etter hva som står i filen nå. Har en annen PC eller telefonen din endret notatet i mellomtiden, sier programmet fra, og teksten din blir i vinduet.
- **Lukket betyr lagret:** vinduet til et notat lukkes først når notatet virkelig er lagret. En fil som er i bruk et øyeblikk, eller en annen Steam-konto koster deg ikke lenger teksten, og den havner aldri hos feil konto.
- **Påminnelser teller riktig:** hvilemodus og en endret klokke ødelegger ikke lenger spilletiden, og et notat du har skrevet om, vises igjen.
- **Én ødelagt fil stopper ingen:** har en launcher en fil som ikke kan leses, viser «Spill fra andre butikker» likevel alt fra de andre filene og beholder resten fra sist. Til nå kunne alle spillene fra den launcheren mangle.
- **Bare nyheter er nyheter:** en launcher som leses for første gang, en annen måte å sammenligne på eller en PC til med samme mappe gir ikke lenger meldinger om spill du har hatt i årevis.
- **Skjult forblir skjult:** et skjult spill dukker ikke lenger opp i «Spill fra andre butikker» når det bare kommer fra familiebiblioteket, eller biblioteket ditt fortsatt lastes inn. Timer vises med én desimal, så en halvtime er ikke lenger «0 t».

- **Tester:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Rettet – Steam Cloud blir virkelig kopiert, og spillertall vet hva som er vanlig
- **Kopier kommer virkelig av seg selv:** den som åpnet «Spillagringer i Steam Cloud» med noen dagers mellomrom, utsatte den automatiske kopieringen hele tiden. Og etter en feil, et stopp eller når programmet avsluttes, fortsetter den nå etter noen timer eller ved neste start, ikke først flere dager senere.
- **Én ødelagt side stopper ingen:** kan Steam ikke vise filene til ett spill, kopieres alle de andre likevel. Og bygger Steam om siden sin, påstår programmet ikke lenger at det har en komplett kopi.
- **To kontoer, to mapper:** eier to kontoer på én PC det samme spillet, får hver sin egen mappe. Til nå kunne den ene skyve lagringene til den andre ut av de eldre versjonene.
- **Rare navn, dype mapper:** filer med spesialtegn eller mellomrom i adressen kommer frem, og det gjør også veldig lange stier på Windows.
- **Ingen endeløs venting:** en nettverksdisk som aldri svarer, holder ikke lenger PC-en på. Og et spill du åpner mens Steam fortsatt spørres, viser nå filene sine i stedet for en tom liste.
- **«Spillertall» lærer selv når det sjelden ser etter:** med en titt hver femte dag eller sjeldnere ble det vanlige tallet aldri kjent. Spill uten svar holder ikke lenger opp alle de andre, og et spill som våkner fra null, står øverst.
- **Av betyr av:** slår du av «Spillertall» under en titt, avsluttes den med en gang. Store biblioteker stopper ikke lenger vinduet under lagring, og ingenting går tapt når du avslutter.

- **Tester:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Rettet – Startalternativer forblir hele, passord forblir skjult, og ingen DLC utelates
- **Passord blir på PC-en:** «Startalternativer» skjuler dem nå for telefonen også når de står i enkle anførselstegn, etter et semikolon eller inne i en nettadresse.
- **Å legge til legger bare til det som mangler:** en mal med `-novid -nojoy` setter ikke lenger inn `-novid` to ganger. Variabler som `PROTON_LOG=1` blir stående helt foran, ellers ville ikke spillet startet.
- **Ingenting slettes ved en feil:** redigerer du flere spill med ulike startalternativer og trykker OK på den tomme linjen, blir alle som de er. Å ta noe ut rører ikke lenger spill som aldri hadde det.
- **Klar med en gang:** startalternativene åpnes også før biblioteket ditt er lastet inn. Det du endrer i selve Steam, oppdages også mens en annen endring fortsatt venter.
- **«DLC-er til spillene dine» på en server:** uten vindu sa siden alltid at det ikke var noen forbindelse til Steam. Nå viser den DLC-ene dine der også.
- **Hver DLC teller:** spill med mer enn 500 DLC-er ble kuttet av, Train Simulator har nesten 900. Og med tusenvis av salg står ikke vinduet lenger stille i sekundvis.
- **Ingen falsk alarm:** endrer du butikklandet, meldes ikke lenger hver DLC som et nytt tilbud. Et valg du endrer under en titt, blir ikke lenger glemt.

- **Tester:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Rettet – Idlingen kommer alltid tilbake etter en nedlasting, og «Stopp alt» når hvert spørsmål til Steam
- **Å gjøre plass tar alltid slutt:** sluttet en Steam-mappe å svare, for eksempel en nettverksdisk som ble slått av, kunne idlingen bli stående på pause for godt. Nå gjelder alltid den lengste tiden du har satt.
- **«Steam-nedlastinger» går glipp av mindre:** en liten oppdatering som begynte og sluttet mellom to titter, dukker nå opp i listen. Spill du ignorerer, teller fortsatt når programmet kontrollerer om Steam er opptatt, og en klokke som stilles tilbake, forvirrer ikke lenger hastigheten.
- **Valg virker med en gang:** slår du av overvåkingen, avsluttes også «Gjør plass», og PC-en holdes ikke lenger våken. Hvor lenge listen beholdes, gjelder straks, og «Se etter nå» viser resultatet sitt også mens overvåkingen er av.
- **«Stopp alt» når alt:** det stopper nå også spørsmålene til «Ikke lenger til salgs». Å endre et annet valg starter ikke lenger spørsmålene til Steam-nivået ditt igjen. Mens du bytter konto eller er frakoblet, får butikken være i fred.
- **«Ikke lenger til salgs» spør mindre:** utelater butikken et spill fra svaret sitt, spørres det igjen tidligst etter en time i stedet for hvert 30. sekund. En butikk som bare kjenner noen få av spillene dine, tas ikke lenger for en endret.
- **Notater blir:** mangler et spill i biblioteket ditt en kort stund, beholdes dagen det forsvant fra butikken, i 90 dager.

- **Tester:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Rettet – «Troféskap» fylles uten prestasjonsmodusen, og «Skambunken» kjenner det virkelige tempoet ditt
- **«Troféskap» forblir ikke lenger tomt:** det kjente bare spill der prestasjonsmodusen hadde telt prestasjonene før. Nå spør det om hvert spill, og spill du har spilt i det siste, spørres det om igjen ved hver titt.
- **Den første teller også:** den første prestasjonen i et spill, og alt i et spill du akkurat har begynt på, dukker nå opp under de nyeste og i meldingene. Før gjaldt det bare spill som allerede hadde en.
- **Færre falske alarmer:** ett enkelt spill Steam ikke sier noe om, får ikke lenger profilen din til å se privat ut. Et tomt bibliotek tømmer ikke lenger skapet, og et spill med femti prestasjoner på 0,0 % skjuler ikke lenger de andre sine.
- **«Stopp alt» varer:** å endre et valg starter ikke lenger spørsmålene til Steam igjen. Det som ble lest før stoppet, meldes likevel.
- **«Skambunken» holder kontoer fra hverandre:** endrer du SteamID-en mens listen leses, havner ikke lenger timene til den ene kontoen i notatene til den andre.
- **Et sannere tempo:** det du har spilt på en Steam Deck eller en annen PC, teller nå for «Skambunken». Nye spill i listen får gjennomspillingstiden sin med en gang, og en tid du skriver inn mens listen leses, går ikke lenger tapt.

- **Tester:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Rettet – «Frigjør plass» og «Spilldagbok» sier det samme, og ingenting forsvinner uten et spørsmål
- **De samme ekte timene overalt:** «Frigjør plass», «Spilldagbok» og «Hva spiller jeg i dag?» trekker nå fra idlingen på samme måte. Et spill som ble idlet etter at biblioteket ble lastet inn, hadde før for få ekte timer eller så ut som om det nettopp var spilt.
- **Spilt først, idlet senere:** Steam beholder bare den siste datoen. «Frigjør plass» spør nå dagboken når du virkelig spilte, så et slikt spill ikke lenger foreslås som urørt.
- **Alltid et spørsmål først:** begge listene over installerte spill spør nå før de sender noe til Steam, selv om det finnes en sikkerhetskopi. En ufullstendig sikkerhetskopi av spillagringer teller ikke lenger som en. Steam spør fortsatt selv etterpå.
- **«Stopp alt» varer:** en åpen side på telefonen starter ikke lenger lesingen igjen med en gang. En liste eldre enn ti minutter leses på nytt når du ser på den, og et bibliotek Steam kjenner under to navn, teller én gang.
- **Dagboken** finner kontoen din selv om den først blir kjent senere, kaster økter som er for gamle, med en gang, og fyller seg så snart biblioteket er lastet inn.
- **Telefoner:** en telefon som ikke får se en side, kan heller ikke trykke på knappene der lenger. Det gjelder «Frigjør plass», «Spilldagbok», spillagringer, skjermbilder, Steam-nivå, Steam-sjekk, priser og ønskeliste.

- **Tester:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Rettet – Tryggere kopier av skjermbilder og en mildere Steam-sjekk
- **Ingenting erstattes noen gang:** en kopi skrives ved siden av plassen sin, sammenlignes med originalen og får først da navnet sitt. Legger et annet program en fil med det navnet der i samme øyeblikk, blir begge.
- **Ett dårlig bilde stopper ingenting:** et skjermbilde som ikke kan leses, eller et spill der mappen nekter å ta imot filer, holder ikke lenger opp bildene fra de andre spillene. En full disk nevnes nå som årsak.
- **Mappen:** «Kopier manglende igjen» forsikrer seg først om at mappen kan nås, før det glemmer noe. En mappe inne i Steams egen gjenkjennes også når den har et annet navn, for eksempel gjennom en lenke.
- **Steam-sjekken spør varsomt:** det er en pause mellom to og to forespørsler. Sier Steam at det blir for mye, får den adressen være i fred i 15 minutter, selv om du starter en sjekk for hånd.
- **Den andre titten** spør bare om det som var i tvil, ikke om alt på nytt. Et spørsmål som ble stoppet halvveis, teller ikke lenger som «Steam har endret noe».
- **«Stopp alt»** holder Steam-sjekken stoppet selv om du endrer et av valgene dens rett etterpå.

- **Tester:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Rettet – Spillagringer som forblir trygge
- **Kontrollert før den teller:** hver ferdige sikkerhetskopi leses på nytt før den beholdes. En tom eller skadet en går ikke lenger for å være en sikkerhetskopi, og filer som ikke kunne leses, nevnes ved navn.
- **Gjenoppretting er alt eller ingenting:** sikkerhetskopien kontrolleres først, og lagringene dine erstattes først når hver fil er klar. En full disk etterlater deg ikke lenger med en halv lagring.
- **Opprydding:** sikkerhetskopien som nettopp ble laget, blir alltid, ufullstendige sikkerhetskopier skyver ikke lenger ut komplette, og to Steam-kontoer på én PC skyver ikke lenger ut hverandres.
- **Å slå av og flytte:** PC-en går først i dvale eller slår seg av når spillet du nettopp spilte, er sikkerhetskopiert, og mens mappen for sikkerhetskopier er på vei til et annet sted, venter nye sikkerhetskopier.
- **«Stopp alt»** avslutter nå også en sikkerhetskopi du startet for hånd, etter spillet den holder på med. En stoppet titt på Steam-nivået ditt starter ikke lenger igjen et halvt minutt senere.
- **Ønskepriser:** spill som gis bort, meldes, et ønske satt før den første prisen beholder verdien sin, og etter et bytte av land hører du om tilbud igjen. Lange ønskelister får den laveste prisen for hvert spill.
- **Steam-nivå:** er en annen konto logget inn på nettstedet til Steam, blandes ikke lenger kortene dens med nivået ditt.

- **Tester:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Rettet – Stoppet forblir stoppet
- **Kortvakt:** spill du stoppet for hånd eller med «Stopp alt», hviler nå virkelig til det kommer flere kort. Før kunne vakten starte dem igjen med en gang.
- **«Stopp alt» og avslutning** avslutter nå også kontrollen av tapte 100 % og lesingen av betalte priser. En titt som ble avbrutt, tas igjen senere i stedet for å telle som gjort, og meldingen om en refusjonsfrist går ikke lenger tapt.
- **Bytte av Steam-konto:** betalte priser og åpne kort fra den ene kontoen dukker ikke lenger opp i den andre, og statusen din hos venner settes tilbake før Steam lukkes.
- **Refusjonsvern:** fortsetter kortvakten etter et kontobytte, lar den fortsatt spill du kan levere tilbake, være i fred.
- **En ærlig melding:** utelot kortvakten spill, sier den ikke lenger at alle kort er samlet inn.

- **Tester:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Rettet – Et salg blir ikke lenger avbrutt
- **Å selge lageret:** mens tingene dine legges ut, holder PC-en seg på, oppdateringer venter, og avslutning spør først. Før du bytter Steam-konto, avsluttes salget ordentlig.
- **Gjenværende tid for et salg:** den står stille mens du setter salget på pause eller må bekrefte annonser først. Før fortsatte den å telle ned.
- **Skjulte spill holdes utenfor meldinger:** nyheter og tapte 100 % nevner dem ikke lenger, og tallene på knappene stemmer med listene.
- **Prestasjonene til venner:** venner som skjuler timene sine, leses helt på nytt, så nye prestasjoner dukker opp. Et tomt svar fra Steam teller ikke lenger som «ingen prestasjoner».
- **Nyheter:** et gammelt innlegg kan settes tilbake til ulest, også med tusenvis av innlegg.

- **Tester:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Rettet – Endringsloggen viser de riktige tekstene igjen
- **Etter byttet fra en gammel 5.x:** endringsloggvinduet viste tekstene til eldre versjoner som en gang hadde samme nummer. Programmet oppdager nå slike rester av seg selv og laster inn de riktige tekstene. Automatiske oppdateringer forblir heller ikke lenger slått av på grunn av et gjenglemt notat.
- **Merknaden «vises på engelsk»** dukker nå bare opp for versjoner der noe virkelig er på engelsk.
- **Den nye knappen «Slett og bygg på nytt»** under listen over versjoner: den sletter bare de lagrede tekstene til endringsloggen og laster dem inn igjen. Innstillinger og spilletider røres ikke, og uten internett blir de gamle tekstene stående.
- **Tester:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Lagt til – Nettleserutvidelse: pris og laveste pris på butikksider
- **Pris og laveste pris:** på butikksiden til et spill du ikke eier ennå, viser boksen dagens pris, den laveste prisen noensinne med dagen den gjaldt, og hvor langt de er fra hverandre. Ved den laveste prisen blir den grønn. Dette trenger din egen gratis IsThereAnyDeal-nøkkel i prisinnstillingene til programmet.
- **Uten nøkkel:** boksen viser den laveste prisen programmet selv har sett, og siden når det har fulgt med. Den påstår ikke at dette var den laveste noensinne.
- **Kan stilles inn:** slå den av i programmet eller i utvidelsen, vis den også for spill du eier, og velg hvor nær den laveste prisen boksen blir grønn.
- **Valutaer:** priser i zloty, franc, kanadiske dollar og mange flere gjenkjennes nå som det de er, i stedet for å bli tatt for euro eller amerikanske dollar.
- **Tester:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Rettet – Spilletidsplaner setter seg ikke lenger fast
- **Blokker med «Som spillelisten sier»:** siktet spillelisten mot en pris per time eller mot å fullføre et spill, ventet blokken for alltid, og ingenting startet. Nå kjører den, og innstillingene viser de valgene som passer.
- **Et nytt mål gjelder for hvert spill:** etter at timene ble økt, planen byttet eller terningen kastet på nytt, ble spill som allerede var gjennom, stående som «Ferdig». Nå fortsetter de opp til det nye målet.
- **Eldre telefonapper og kommandolinjen:** å endre timene endrer bare timene. Før kunne det gjøre en blokk om til en annen type.
- **Uten vindu (server):** en plan fra telefonen med en pris som mål laster nå inn prisene sine med en gang.
- **Innhentingskalkulator:** Steam-lenker med «=» i godtas.

- **Tester:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Sikkerhet – Sikkerhetsfunn gjennomgått og hull tettet
- **Mapper (Linux):** en relativ sti i `XDG_CONFIG_HOME` eller `XDG_DATA_HOME` ignoreres nå, slik standarden sier. Før kunne innstillingene og nøkkelen havne i den mappen programmet tilfeldigvis ble startet fra.
- **Stier utenfra:** mapper fra systemvariabler, Steam-mappen og Steam-biblioteket går nå gjennom én felles kontroll som bare godtar fullstendige stier. Dataene dine blir der de er.
- **Innloggingsnettleser (Linux, macOS):** før innlogging lukkes bare en gjenglemt innloggingsnettleser fra dette programmet. Før kunne et annet program med en lignende sti i kommandoen sin også bli truffet.
- **AppImage:** kommandolinjen starter seg selv på nytt bare fra en ekte `.AppImage`-fil.
- **Steam Deck-plugin:** to meldte hull i et byggeverktøy er tettet. Selve pluginen er uendret.

- **Tester:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Lagt til – Lister i samme størrelse i hver modus, og bare hele rader
- **Én størrelse:** listene i Spilletid, Prestasjoner og Gratispakker har nå nøyaktig samme høyde, så ingenting hopper når du bytter. Hvis du vil, gjelder det for alle sider med en stor liste.
- **Zoom som smetter på plass:** hvert trinn viser nøyaktig én rad mer eller én rad mindre, og radene fyller listen. Ingen rad kuttes lenger på midten nederst, uansett størrelsen på vinduet.
- **Rad for rad:** rullingen stopper alltid på en hel rad, nå også etter at du har dratt i rullefeltet. Slutten av en liste er også en hel rad.
- **Stilles inn på ett sted:** *Innstillinger → Utseende → Størrelsen på listene og hele rader*. Der velger du også et fast antall rader for alle modusene, radene per zoomtrinn og radene per hakk på hjulet.
- **Tester:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Endret – Ranglistejeger: plasser og timer i én liste, og tallkortene øverst
- **Én liste i stedet for to:** de neste plassene og målene i timer står i én liste, sortert etter timer. Hver rad viser plassen og timene ved siden av hverandre. For et mål som 20 000 t ser du også hvilken plass det fører til (≈ = anslått).
- **Lettere å lese bortover:** annenhver rad er skyggelagt, og raden under musen skiller seg ut. *Innstillinger → Ranglistejeger → Skyggelegg listen over plasser og mål* tilbyr rader, kolonner, begge eller ingen.
- **Oversikten først:** kortene med titler, samlet spilletid, kontoverdi og prestasjoner står nå over ranglistejegeren. Det kan slås av (*Vis tallkortene over ranglistejegeren*).
- **Bedre anslag:** en rask eller langsom klatring forvrenger ikke lenger plassene nær topp 100, og hver rad bruker tempoet som vises over listen.
- **Tester:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Lagt til – Oppsettveiviser: trinn for trinn gjennom de viktigste innstillingene
- **Ved den første starten** stiller den ett spørsmål om gangen, i ni korte trinn: språk, Steam-konto, spilletid, utseende, telefon, KI, bilder og hva som skjer når vinduet lukkes. Gode forslag er allerede valgt eller merket «anbefales».
- **Ingenting er et må:** «Hopp over» lukker den når som helst, og alt kan endres senere i innstillingene. De som allerede bruker programmet, blir ikke forstyrret. Du finner den igjen når som helst i innstillingene under «Generelt».
- **Arabisk:** sirklene til valgene står nå til høyre, og teksten deres kuttes ikke lenger.
- **Tester:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Endret – Telefonfjernkontroll: alt på én oversiktlig side, med én QR-kode
- **Tre trinn ovenfra og ned:** slå på, velg hvor du vil bruke telefonen, koble den til. De sammenkoblede telefonene dine står rett under. Alt som sjelden trengs, er sortert under «Avansert».
- **«Bare hjemme» eller «Hjemme og på farten»:** Cloudflare er ikke lenger en verden til ved siden av Wi-Fi-en din, den kommer i tillegg. Hjemme går alt fortsatt over Wi-Fi.
- **Én QR-kode i stedet for to:** siden viser alltid den som passer til valget ditt. Med «Hjemme og på farten» skanner du den én gang, så bytter telefonen mellom Wi-Fi og postkasse av seg selv.

## [2.8.8] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Endret – Ranglistejeger: enkle nedtellinger, et annet mål og summen i dager
- **Nedtelling uten fliser:** tiden til det neste målet skrives nå som den samlede spilletiden, som én enkel linje: 3 dager · 21 t · 47 min · 49 s. Hele området er mer kompakt.
- **To mål på én gang:** ved siden av det neste målet løper en annen nedtelling mot et fjernt ett, 100 000 timer hvis du ikke endrer det (*Innstillinger → Ranglistejeger → Et annet mål ved siden av, i timer*, 0 = av). I et smalt vindu står de to under hverandre.
- **Summen i dager:** under den samlede spilletiden står det «= 730,4 dager totalt». Det er den samme tiden regnet om, ikke noe som skal legges til. Hvis du vil, deles den opp i dager, timer, minutter og sekunder, eller slås av (*Regn den totale spilletiden om til dager under den*).
- **Tester:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Lagt til – En nettleserutvidelse som på sidene til Steam viser hvor langt et spill er kommet her
- **En boks på siden til spillet:** i butikken, i fellesskapet og ved samlekortene ser du timer, mål, prestasjoner og om spillet kjører. Ett klikk starter eller stopper det. Står det på gratislisten din, sier boksen det.
- **Små merker på bilder:** i søket, i lister og på startsiden bærer hvert spill i biblioteket ditt timene sine. ▶ = kjører, ✓ = målet nådd.
- **Ikonet i nettleseren:** det viser hvor mange spill som kjører. Klikk på det for å se dem, for å stoppe enkelte og for å starte eller stoppe spilletid.
- **Slik får du den:** Innstillinger → Nettleserutvidelse → «Sett opp utvidelsen» viser de tre trinnene. Den virker i Chrome, Edge, Brave, Opera, Vivaldi og Firefox. Utvidelsen er ikke i butikkene til nettleserne ennå, så du laster den inn fra en mappe; etter en oppdatering av programmet fornyer den seg selv. Firefox glemmer den når den lukkes.
- **Privat:** den snakker bare med programmet på samme PC, med sin egen nøkkel. Den ser verken passord eller Steam-innloggingen din og kan ikke låse opp prestasjoner. Hvis du vil, får den bare se.
- **Tester:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Rettet – Installasjonsprogrammet gir ikke lenger opp på grunn av et program som allerede er avsluttet
- **Rester stopper ikke installasjonsprogrammet:** noen ganger beholder Windows et avsluttet program i listen sin til neste omstart. Installasjonsprogrammet prøvde å lukke det, klarte det ikke og stoppet uten å endre noe. Nå merker det at programmet er avsluttet, og går videre.
- **En feil ser ut som en:** den siste siden viser nå et kryss, sier «Mislyktes» i stedet for «Ferdig» og oppgir årsaken og hva du kan gjøre.
- **Kortere filnavn:** nedlastingene har ikke lenger «Python-Tkinter» i navnet. Bare de to oppdateringsfilene beholder det, fordi eldre versjoner leter etter det. Utgivelsessiden viser dem uten.
- **Nye installasjoner** havner i mappen «Steam Idle Automation». De som finnes, blir der de er.
- **Tester:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Rettet – Én oppføring på oppgavelinjen og i Start-menyen i Windows
- **Ingen flere rester i oppgavelinjeinnstillingene:** oppføringer som «SteamIdleAutomation.exe.sia-old7» fjernes. De kom fra oppdateringer av det gamle vinduet. Oppføringer fra andre programmer røres ikke.
- **Ikonet forblir slått på:** har du slått det på i oppgavelinjeinnstillingene og Windows glemmer det, slår programmet det på igjen. Slår du det av, forblir det av. Ny innstilling: «Hold ikonet slått på i oppgavelinjeinnstillingene».
- **Én snarvei, med navnet «Steam Idle Automation»:** ikke mer «Python/Tkinter» i Start-menyen, på skrivebordet og under «Installerte apper». Installerte eksemplarer gir seg selv nytt navn. Du avinstallerer gjennom «Installerte apper».
- **Tester:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Rettet – Selvdestruksjonsmodus på en Mac
- **Minnet på Mac-en er tilbake:** den røde advarselen og loggen viser nå ledig og totalt minne og prosessorbelastningen på en Mac også. Før sto det bare en strek, og grensen «Nødbrems» trådte aldri i kraft.
- **Etter et krasj:** appen merker nå også på en Mac om hele datamaskinen ble startet på nytt, eller om bare appen hadde krasjet.
- **Tester:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Lagt til – Steam Replay i året i tilbakeblikk
- **En sjette side, «Steam Replay»:** året i tilbakeblikk viser nå også det Steam selv har telt: timer, spill, prestasjoner, dager på rad, timer per måned og de mest spilte spillene, ved siden av det appen har registrert.
- **Ingenting er anslått:** Steam teller fra 1. januar til 14. desember på alle enhetene dine, appen bare det den har startet på denne PC-en. Siden sier det. Gir ikke Steam noen tall, forteller den hvorfor, og en knapp åpner Replay på Steams egen side.
- **En ærlig merknad:** lesingen er testet med ekte offentlige Replay-sider. En privat Replay trenger Steam-innloggingen eller Web API-nøkkelen din; det er til nå bare testet med en simulert Steam.
- **Tester:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Rettet – Feil overskrifter i innstillingene
- **De riktige navnene er tilbake:** «Sammenkoblede telefoner» het «Prishistorikk», og «Steam-innlogging med telefonen» het «Spillelister», hver med feil forklaring. To deler av appen hadde brukt samme interne navn for ulike tekster.
- **Kan ikke skje igjen:** en ny test finner interne navn som brukes to ganger.
- **Selvdestruksjonsmodus:** når du lukker den røde advarselen, kastes startnøkkelen dens med en gang. Til nå varte den til vinduet hadde tonet bort.
- **Tester:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Lagt til – Bytt samlekort du har til overs, med venner
- **«Kortbytter» i lageret:** appen sammenligner kortene du har til overs, med de offentlige lagrene til vennene dine og lister opp bytter én mot én, alltid samme spill og samme type. Du kan legge til andre med byttelenken deres.
- **Den bare ser:** appen sender, godtar eller bekrefter aldri et tilbud. Den viser den nøyaktige listen og åpner Steams bytteside i nettleseren din; du setter sammen tilbudet, sender det og bekrefter det selv. En melding til chatten er klar til å kopieres.
- **«Bytt kort» i innstillingene:** hva hver av dere kan få, hvor mange eksemplarer som blir, foliekort, ferdige merker, prisgrense, utelatte spill og pausen mellom to lagre. I et smalt vindu viser lageret nå en liste i stedet for avkuttede faner.
- **Tester:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Rettet – Sjeldent krasj mens vinduet åpnes eller lukkes
- **Minnet ryddes på rett sted, alltid:** siden 2.2.8 rydder bare tråden som tegner vinduet, opp i minnet mens vinduet er åpent. Under starten og lukkingen kunne en annen tråd fortsatt gjøre det og plukke fra hverandre et vindu som ikke var dens eget. Nå gjelder regelen fra det første vinduet til helt til slutt.
- **Derfor betyr det noe for oppdateringer:** mens den gamle versjonen lukkes, overleverer den til den nye. Et krasj i det øyeblikket kunne ha stoppet overleveringen.
- **Tester:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Lagt til – En følgeliste med prisalarm for Steam-markedet
- **«Følgeliste» i lageret:** sett gjenstander på den med et høyreklikk, fra lageret ditt eller hele markedet, eller med lenken til en markedsside. For hver velger du en laveste og en høyeste ønskepris, en økning eller et fall i prosent, tidsrommet og et eget intervall.
- **Den sier bare fra:** alarmen kjøper eller selger aldri noe og spør Steam uten innloggingen din. Den ringer én gang, er klar igjen når prisen har gått tilbake, og kommer til PC-en og telefonen. I stilletiden venter den til den er over.
- **«Prisalarm» i innstillingene:** hvor ofte den kontrollerer, hvilken pris som gjelder, hvor mange kontroller på rad som trengs, påminnelser, stilletid og pausen mellom to spørsmål. Under tung belastning går den saktere av seg selv.
- **Tester:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Prestasjonssett med mål
- **Fanen «Sett»:** høyreklikk på et spill → prestasjoner → «Sett». Hver oppdatering, DLC eller klasse Steam fører opp som et sett, får sin egen rad med en stolpe, det som gjenstår, og det som er utenfor rekkevidde.
- **Et mål per sett:** 50 %, et vanlig tall eller 0 for å la et sett være i fred. «Lås opp til målet» låser opp nøyaktig så mye, som standard de vanligste først.
- **Kjøringen holder seg til det:** når hvert sett er ved målet sitt, krysses spillet av, og plassen går til det neste. Et nytt mål åpner det igjen.
- **For hånd også:** prestasjoner fra en DLC som mangler, og arkiverte er merket 🧩 og utelates når du låser dem opp selv, slik kjøringen allerede gjorde.
- **Et ærlig resultat:** programmet ser etter på nytt etter lagringen og sier hvor mange Steam utelot, avslo eller tok tilbake.
- **Tester:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Lagt til – Spillagringer fra spill som ikke er fra Steam, tryggere registerlagringer
- **Spill som ikke er fra Steam:** fanen *Spillagringer* finner nå også lagringer fra spill du har lagt til i Steam selv, og fra spill i mapper du oppgir. Den slår dem opp i Ludusavi-databasen (omtrent 2 700 spill som ikke er på Steam, pluss dem som også finnes andre steder).
- **Egne spill:** for alt ingen liste kjenner, skriver du inn et navn og velger mappene eller filene. Sikkerhetskopiering og gjenoppretting virker som for alle andre spill. Hele disker og mapper som Dokumenter avvises.
- **Registerlagringer gjenopprettes trygt:** før en gjenoppretting sikkerhetskopieres nå også de nåværende registernøklene, og spørsmålet lister opp nøklene. Bare nøkler databasen tilordner dette spillet, skrives; alt annet i en sikkerhetskopi holdes utenfor. Er én del av en sikkerhetskopi ødelagt, endres ingenting i det hele tatt.
- **Ikke flere halve verdier:** Unity-spill lagrer noen tall i en uvanlig form som sikkerhetskopier før kuttet i to. De beholdes nå byte for byte. Nye valg: også nøkler for alle brukere, behold nyere verdier eller gjenopprett nøyaktig, størrelsesgrense. Registerlagringer fra spill som kjører gjennom Proton på Linux, dekkes ikke ennå.
- **Tester:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Rettet – Vinduet sto stille selv om bare bakgrunnen var opptatt
- **Gratispakker:** siden leste Steams lange liste over pakker om og om igjen i selve vinduet. Nå skjer dette i bakgrunnen, og bare når Steam har endret listen.
- **Lager og statistikk:** priser etter gebyrer regnes ut én gang per pris i stedet for én gang per linje. Statistikken telles ved siden av vinduet.
- **Ingen spill går tapt under en oppdatering:** hadde Windows eller et ryddeverktøy tømt den midlertidige mappen, kunne enkelte spill ikke overleveres til den nye versjonen. Mappen opprettes nå ganske enkelt igjen.
- **Loggen navngir synderen:** svarer ikke vinduet på mer enn 1,5 sekunder, noterer loggen også hvilken annen del av programmet som var opptatt.
- **Tester:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Rettet – «19 ikke lastet inn ennå», selv om alt var der
- **Telt riktig:** pakker fra sanntidsstrømmen og gratis DLC-er var i listen, men ikke i tallet *lastet inn*. Derfor ba siden om pakker ingen klikk kunne laste inn. Nå teller alt i listen, og noe mangler bare mens søket virkelig er uferdig.
- ***Last inn ALT* svarer:** mens pakker ble lagt til eller programmet ventet på Steam, viste et klikk på den ingenting i det hele tatt. Nå forteller en kort melding resultatet.
- **Tester:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nytt – Hvert spill tar med seg sine gratis DLC-er
- **Spillet først, DLC-ene rett bak:** hver gang et spill legges til, spør programmet Steam hvilke av DLC-ene som er gratis, og setter dem neste i køen. Da er hovedspillet allerede der, og «krever hovedspillet» skjer ikke lenger med dem.
- **Spill du allerede har:** de gjennomgås i bakgrunnen, og på nytt etter 14 dager. Det som finnes, står i listen med antall prestasjoner. Alt som koster penger, lukes ut.
- **Gratis, men bare gjennom Steam:** noen gratis DLC-er har ingen pakke på nettet, så bare selve Steam kan legge dem til. Listen beholder dem under *Hoppet over*, et høyreklikk åpner dem i Steam, og hvis du ber om det, gjør programmet det av seg selv.
- **Ditt valg:** ni valg i den nye boksen *Gratis DLC-er til spillene dine*: hvilke spill, hva som kommer først, hva som legges til uten *Start*, meldinger og hvor ofte det skal ses etter på nytt.
- **Tester:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Rettet – Står fast på 244 av 1001: resten hører til en DLC
- **Kjøringen går videre:** Steam låser ikke opp prestasjoner fra en DLC som ikke er på kontoen din, og programmet banket likevel på hos hver av dem. Nå spør det Steam først, utelater dem, krysser av spillet når alt annet er gjort, og gir plassen til det neste. Prestasjoner utvikleren har arkivert, utelates også.
- **«DLC-er som mangler»:** en knapp over listen med prestasjoner viser hver slik DLC med spillet, antall prestasjoner og prisen. En gratis en åpnes i Steam med ett klikk; programmet kjøper eller legger aldri til noe av seg selv.
- **Kommer tilbake av seg selv:** når DLC-en er på kontoen, 10 minutter etter at du åpnet den i Steam, eller etter 7 dager, er spillet åpent igjen. Alt dette kan stilles inn eller slås av.
- **Ingen pause etter et avslag:** avslår Steam en prestasjon, venter ikke programmet lenger før den neste.
- **Tester:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Lagt til – Prishistorikken for hele markedet
- **«Prishistorikk for hele markedet» (av som standard):** laster inn hva hver av omtrent 460 000 gjenstander har kostet siden den har eksistert: dine egne gjenstander først, sakte og uten innloggingen din. Det tar omtrent seks til sju uker med kjøretid og omtrent en halv gigabyte; programmet regner ut begge deler før det starter. Det fortsetter etter hver omstart, kan settes på pause og venter mens lageret ditt eller markedslisten lastes inn. Omfang, rekkefølge, tidsrom, tempo og størrelse er valg.
- **«Hvor ofte det oppdateres»:** dine egne gjenstander (daglig) og hele markedet (hver 7. dag, før 30) har nå hvert sitt intervall, fra daglig til årlig eller bare for hånd. Før hele markedet lastes inn hver dag, advarer programmet deg med tall: omtrent 14 GB nedlasting i måneden.
- **Lastet inn én gang, fortsatt gratis:** etter det legger hver oppdatering av markedslisten til den nye prisen. Markedsvisningen har en kolonne for 30 dager, og en graf åpnes uten å spørre Steam igjen.
- **Tester:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Endret – Alle innstillinger for hurtigbuffere på ett sted
- **Alt under Innstillinger → «Hurtigbuffer og Steam-katalog»:** valgene for lager, historikk, markedspriser, spillbunter, ProtonDB, gjennomspillingstid, prestasjonsandeler, familie, ranglister, ping og bilder var spredt over andre sider og vinduer. De har flyttet hit, sortert etter tema; alle verdiene dine er som før.
- **Raskt å finne:** knapper øverst hopper til hvert tema. «Søk etter en innstilling» finner også historikken til gjenstandene dine, og et treff fører rett til plassen sin.
- **Historikken er lettere å laste inn:** ved siden av valgene er det knapper for å åpne den, lese lageret nå og laste inn prishistorikk. De gamle stedene beholder en knapp som fører til innstillingene for hurtigbuffere.
- **Tester:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Rettet – Vinduet fryser mens lageret lastes inn
- **Ikke mer stillstand:** med et stort lager kunne vinduet stoppe i sekundvis, om og om igjen, mens priser eller prishistorikk ble lastet inn. Å fylle listen går nå omtrent 14 ganger raskere i målingen vår med 1137 linjer, og ingenting regnes ut mens en annen side er åpen.
- **Steam-markedet sier hvorfor det venter:** det tar pause mens lageret ditt spør Steam, men viste bare «Spør Steam hvilke spill som har et marked». Nå sier det at det venter, og at ingenting går tapt.
- **Rett videre etter en omstart:** det fortsetter på det lagrede stedet med en gang, uten å be om listen over spill igjen.
- **Tester:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Tydeligere innstillinger:** «Last inn alt på nytt av seg selv» heter nå «Oppdater automatisk», for Steam-markedet og for buntene. Oppdatering sletter ingenting der. «Gjenstander fra 1 spill» er også historie. Markedskortet sier også hvilket spill det leser: det begynner med selve Steam.
- **Tester:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Lagt til – En loggbok for lageret
- **Hver gjenstand har en historikk (av som standard):** når den er slått på, noterer hver lesing av lageret med dato og klokkeslett hva som er nytt, borte, flere, færre, dyrere eller billigere. Et spill der Steam ikke gir ut lageret, teller ikke som borte. Tiden før den slås på, kan ikke tas igjen.
- **«Historikk»:** en ny visning lister opp alle endringer; «Hva som var der en dag» viser hva du eide en hvilken som helst dag, og hva det var verdt da. Høyreklikk på en gjenstand og velg «Antall og pris over tid» for graf, liste og CSV-eksport.
- **Du velger hvor lenge:** 3, 7, 14 eller 30 dager, 3 eller 6 måneder, 1 år, alt eller ditt eget antall dager; for alle gjenstander eller for en enkelt. En kortere tid spør før eldre oppføringer slettes. Lageret kan leses av seg selv hver 24. time, så ingen dag går tapt.
- **Grafer** over priser og verdi tilbyr nå også 3, 7 og 14 dager og 6 måneder.

### Rettet – Et sjeldent krasj
- **Å lete etter en heng kunne gi et krasj:** siden v2.3.9 noterer loggen hvor vinduet satte seg fast. Å se etter der kunne holde en halvtegnet del av vinduet i live for lenge, og programmet kunne krasje. Nå leser den bare med.
- **Tester:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Rettet – Vinduet ventet på hurtigbufferen
- **Endringslogg uten pause:** den lå i hurtigbufferen hele tiden, men å åpne den måtte vente til en annen del av programmet var ferdig med å lagre en stor liste, noe som kunne ta flere sekunder kort tid etter en start. Den leses nå ved siden av vinduet.
- **Lesing står ikke lenger i kø bak lagring:** det gjelder hver liste i hurtigbufferen, for eksempel priser, pakker og biblioteket.
- **Loggen sier hvor det satte seg fast:** svarer ikke vinduet på mer enn 1,5 sekunder, noterer loggen hva det holdt på med.
- **Tester:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Lagt til – Lageret husker alt
- **Innhold og priser blir:** siden Lager åpnes med en gang med det den sist visste, til og med frakoblet eller uten innlogging. Gamle priser blir grå i stedet for å forsvinne. Ingenting selges noen gang etter en gammel pris; Steam spørres først igjen.
- **«Prishistorikk»:** høyreklikk på en gjenstand for grafen dens med solgte stykker, en kolonne for trenden over 30 dager og eksport som CSV. «Verdi over tid» viser hva lageret ditt var verdt dag for dag.
- **«Hele markedet» (av som standard):** legger omtrent 460 000 gjenstander med pris og tilbud i hurtigbufferen og gjør dem søkbare. Det spør sakte og uten innloggingen din, husker hvor det var, og kan settes på pause. Alle grenser er valg.
- **Tester:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Rettet – Funnet i loggen fra hverdagsbruk
- **En fil i bruk teller ikke lenger som skadet:** når et antivirusprogram eller et synkroniseringsprogram holdt på en innstillingsfil et øyeblikk, falt programmet tilbake til den eldre sikkerhetskopien. Nå venter det litt og leser filen igjen.
- **Spill Steam avslår:** uten lisens på kontoen din mislyktes de med en feil i hver kjøring. Avslår Steam ett to ganger selv om det er tilkoblet, utelates det nå en stund og spørres om igjen senere.
- **Lager og marked:** kjenner ikke Steam-fellesskapet innloggingen din, viser lagersiden nå knappen som tar deg til den. Programmet venter heller ikke lenger opptil 20 sekunder om og om igjen.
- **Arrangementshjelper:** etter det siste spillet i køen gir den Steam et øyeblikk til å legge til salgsgjenstanden før den stopper for dagen.
- **Tester:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Endret – Bare ett vindu
- **Det klassiske vinduet er borte:** det var tegnet med Tkinter, som hakket. Den som brukte det, får det nye vinduet (Qt) etter oppdateringen uten å gjøre noe; innstillinger og spill som kjører, blir. Du kan gå tilbake med de eldre versjonene i oppdateringsvinduet eller med avskjedsutgivelsen.
- **Nå også i det nye vinduet:** en knapp til den gratis IsThereAnyDeal-nøkkelen, «32/32 fullt» øverst, et hint når en API-nøkkel har feil lengde, en melding når lagring mislykkes, og flere linjer i loggen.
- **Sjeldent krasj rett etter starten:** minnet ryddes nå bare i tråden som tegner vinduet, aldri midt i tegningen. Det var den mest sannsynlige årsaken.
- **Tester:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Rettet – Pakkesøk
- **Gamle pakker forsvinner:** når pakkekatalogen var komplett for første gang, kunne pakkesøket fortsette å vise utdaterte pakker. De forsvinner nå med en gang.
- **Tester:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Rettet
- **Innstillinger i det nye vinduet:** valg under en sammenfoldet *Avansert*-blokk forsvant med den, for eksempel tabellen over hurtigbuffere. De er synlige igjen.

- **Tester:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Lagt til – Filtrer spilletidslisten
- **Faner over spilletidslisten:** *Alle*, *Åpne*, *Ferdig* og *Hoppet over*, hver med antall spill, akkurat som Prestasjoner og Gratispakker. I det klassiske og det nye vinduet.
- **Alltid i sanntid:** et spill som når målet sitt, flytter fra *Åpne* til *Ferdig* av seg selv. Den valgte rekkefølgen blir, og Spilletid og Prestasjoner husker hver sin fane.
- **Tester:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Lagt til – PC-belysning i fargene til vinduet
- **Tastatur, mus, vifter og minne er med:** de viser de samme bevegelige fargene som løpelyset i vinduet, i takt med det. En langsom komet glir fra lampe til lampe i stedet for å hoppe.
- **To veier, ingenting å installere:** gjennom OpenRGB hvis du allerede bruker det (slå på «SDK Server» der), ellers gjennom dynamisk belysning i Windows, som bare virker mens vinduet er fremst.
- **Den gamle belysningen kommer tilbake:** når du slår det av, når programmet lukkes, og etter et krasj ved neste start. Fargene skrives aldri inn i minnet til enhetene.
- **Av som standard, med mange valg:** effekt, farger, retning, hastighet, lysstyrke, ett lys gjennom alle enheter eller en hel runde på hver, bare mens spill kjører, og en hake for hver enhet. I begge vinduene.
- Eksperimentelt: ikke testet med ekte RGB-enheter ennå. Enten det virker hos deg eller ikke, si gjerne fra i en GitHub-sak.
- **Tester:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Forbedret – Det nye vinduet går jevnt
- **Design og sider:** et nytt design fryser ikke lenger vinduet. Det du ser, endres med en gang, resten følger etter. Sider og menyer åpnes uten en langsom animasjon, og store grupper med innstillinger bygges opp bit for bit.
- **Løpelys:** en langsom komet glir nå jevnt i stedet for å rykke seg frem.
- **Lister:** alle spill som kjører, er grønne. Et klikk på et tomt sted fjerner merkingen, og merkingen blir på spillet sitt når listen blir kortere eller lengre. Enter åpner det merkede spillet, spillmenyen sier når en lisens mangler, og kopiering av en AppID bekreftes.
- **Tester:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Forbedret – Vinduet først, alt annet etterpå
- **Vinduet henger ikke lenger etter starten:** den skjulte innstillingssiden ble før bygd opp ved hver start og blokkerte vinduet så lenge biblioteket ble lest. Det skjer nå når du åpner siden. I en test med et bibliotek på 8 sekunder falt den lengste hengen fra 8 sekunder til et halvt sekund (Linux).
- **Én etter den andre:** spill som kjører, og oversikten kommer først. Steam-innloggingen, Steam-katalogen og profilkontrollen følger én for én. Biblioteket venter heller ikke lenger opptil 20 sekunder på den usynlige nettleseren som fornyer innloggingen. Du kan velge *Alt på én gang* og stille inn pausene under «Generelt» (nytt vindu) eller «Ekstra» (klassisk vindu).
- **Rettet – en start rett før en oppdatering gikk tapt:** trykket du på Start og programmet startet på nytt for en oppdatering mens biblioteket fortsatt ble lest, visste ikke den nye versjonen om det. Nå starter den kjøringen. Etter en oppdatering leses biblioteket én gang i stedet for to.
- **Rettet – det lukkede vinduet avsluttes nå virkelig:** på én PC ble programmet til det klassiske vinduet liggende usynlig etter lukking og holdt på 2 GB i timevis. Det avsluttes nå rett etter lagringen, som det nye vinduet.
- **Tester:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Forbedret – En fjerdedel av minnet
- **Mye mindre RAM:** med hele Steam-katalogen (317 000 apper) trengte vinduet 1393 MB, nå 331 MB (målt på Linux).
- **Du velger:** under «Hurtigbuffer og Steam-katalog» finnes *Automatisk*, *Alt i RAM* og *Bare den aktive delen* (210 MB i samme test). *Automatisk* beholder alt fra og med 24 GB innebygd RAM; grensen og antallet apper som blir, kan stilles inn. Med *Bare den aktive delen* tar et butikksøk med filtre noen sekunder.
- **Lettere spillprosesser:** den lille prosessen til hvert spill laster ikke lenger inn innstillingene. Med 32 spill på én gang monner det.
- **Tester:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Rettet
- **Nytt vindu og servermodus:** å svare «Ja» for å avslutte en servermodus som kjørte, gjorde ingenting annet enn å påstå at den var avsluttet. Nå avsluttes den virkelig.

## [2.0.1] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Rettet – Qt
- **Det nye vinduet (Qt) henger langt sjeldnere:** bakgrunnsarbeid går nå til side mens vinduet tegner.
- **Tester:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Lagt til – Året i tilbakeblikk
- **Personalmappen til PC-en din:** knappen *Året i tilbakeblikk* på statistikksiden åpner en mappe med fem sider: Stemplingskort, Skift, Oppgaver, Utmerkelser, Attest. Hver side kan lagres som et bilde.
- **Bare det som er bevist:** den teller registrerte kjøringer og opplåsingstidene fra Steam, anslår ingenting og sier fra hvilken dag det finnes data. Ved den første starten leser den eldre kjøringer fra programmets egen logg. Med flere Steam-kontoer lar den være, fordi loggen ikke sier hvem kjøringen tilhørte.
- **Seks valg:** for eksempel antall spill på listen, skjulte spillnavn eller nøkterne setninger i stedet for glimtet i øyet.
- **Tester:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Rettet – Liste over hurtigbuffere
- Et klikk på *Navn på merkelapper* eller *Workshop-navn og -versjoner* i listen over hurtigbuffere viser igjen hva hurtigbufferen er til, i stedet for ingenting.
- **Tester:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Rettet – Vinduet blir på skjermen sin
- **Etter en oppdatering mens det er minimert:** et lite vindu kunne åpne seg på hovedskjermen etterpå. Det settes nå på plassen sin før det minimeres.
- **Flyttet eller skjult:** et maksimert vindu som ble flyttet til en annen skjerm med Win + Shift + piltast, åpnes der neste gang, og et vindu skjult ved siden av klokken beholder den siste plassen sin.
- **Tester:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Rettet – Spilletid telles én gang
- **Etter et stopp eller en pause:** en kjøring legges ikke lenger til timer Steam allerede har oppdatert. Før ble slike spill tatt for ferdige og utelatt ved neste start, til programmet ble startet på nytt.
- **Tester:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Endret – Et ryddig nytt vindu med zoom
- **Hver jobb har sitt eget menypunkt:** *Spilletid*, *Prestasjoner* og *Gratispakker* står nå side om side, sortert under *Idling*, *Spill* og *Resultater*. Menyen viser navnene og hvor mange spill som kjører.
- **En bryter er en bryter:** et klikk på *Prestasjoner* lar ikke lenger den gamle spilletidslisten bli stående mens programmet er opptatt. Søkefeltene står over kolonnene sine igjen.
- **Zoom:** gjør listene større eller mindre med knappene ved siden av søket, Ctrl + musehjul eller Ctrl + og Ctrl − (70–250 %). Hele vinduet kan også forstørres (80–200 %, etter en omstart).
- **Innstillinger som i Windows:** kompakte, i midten og sortert i fem områder i stedet for strukket over hele skjermen. Oppdateringer har sin egen side.
- **Tester:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nytt – Radnumre i hver spilliste
- **Numre helt til venstre:** listene *Spilletid* og *Prestasjoner* teller nå radene sine, slik Gratispakker allerede gjorde: enkle numre som viser hvilket sted i listen du ser på mens du ruller. De begynner på 1 igjen etter hver ny rekkefølge, fane eller hvert nytt søk.
- **Bare til hjelp:** numrene sorterer ingenting; rekkefølgen kommer fortsatt fra menyen. Et klikk på «#» endrer ingenting, og søkefeltet over det i Gratispakker, som ikke var til noen nytte, er borte.
- **Kan slås av:** nytt valg i innstillingene til begge vinduene, lagret som `row_numbers` i `config.json`.
- **Tester:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

- **Tester:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Rettet – Det nye vinduet er jevnt og viser listene sine
- **Filtre viser spillene sine igjen:** *Åpne*, *Ferdig* og de andre filtrene i Prestasjoner forble tomme når de ble klikket på. *Gratispakker*, lagringsbehandlingen og markedet hadde samme feil. Et bytte tar nå noen hundredels sekunder.
- **Rullingen er bygd på nytt:** én glidning som følger hjulet med en gang og aldri tar lengre tid når programmet er opptatt. Styreplater og frittløpende hjul glir også. Rader tegnes én gang og flyttes så bare.
- **Bildene er der før deg:** lagrede bilder av hele biblioteket leses inn i minnet etter starten. De som mangler, hentes i stillhet fra Steam.
- **Spilletid og Prestasjoner bytter med en gang,** og et langsomt svar fra Steam etter et mislykket spill holder ikke lenger opp vinduet.
- **Kan stilles inn:** følelsen av glidningen, tegnede rader, lesing på forhånd, henting på forhånd og minne til bilder (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` i `config.json`).
- **Tester:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Rettet – Små vinduer
- **Nytt vindu:** i et smalt vindu fortsetter radene med knapper på en ny linje, filterpanelet foldes sammen, og spillnavn forblir leselige i stedet for å krympe til tre bokstaver.
- **Klassisk vindu:** statuslinjen nederst og knappene til SteamDB-importen var skjøvet ut av bildet og er synlige igjen. Rader med knapper fortsetter på en ny linje, og filtrene i *Gratispakker* foldes til én linje i et lavt vindu (et klikk på tittelen åpner dem).
- **Kommandolinje og server:** endrede innstillinger for familie og mål oppdages også mens biblioteket lastes inn.
- **Tester:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Endret – Nytt vindu (Qt)
- **Jevnt og moderne:** programmet åpnes med et nytt vindu. Lister ruller jevnt og stopper på hele rader, og det ser likt ut på Windows, macOS og Linux. Hver side og hvert valg har flyttet over.
- **Design og løpelys:** ferdige design eller dine egne farger, og et farget lys som løper rundt vinduet, kortene eller tabellen. Alt kan stilles inn og slås av.
- **Ikke noe grafikkoverlegg:** vinduet tegner uten Direct3D og OpenGL, så MSI Afterburner og RivaTuner holder seg unna det.
- **Det klassiske vinduet blir foreløpig:** *Klassisk vindu* nederst til venstre starter programmet på nytt med det, *Nytt vindu (Qt)* i innstillingene der fører tilbake. Spill som kjører, kjører videre.
- **Godt å vite:** nedlastingen er større fordi Qt følger med. Der det nye vinduet ikke kan åpnes (for eksempel på macOS før 14), åpnes det klassiske av seg selv.
- **Rettet – etter en pause:** når programmet hadde tatt pause fordi du spilte, en annen enhet var i bruk eller en tidsplan sa det, ble spillene på pause avsluttet igjen rett etter omstarten og falt ut av kjøringen. Nå fortsetter de.
- **Tester:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Rettet – Omstart etter en oppdatering
- **Vinduet kan brukes med en gang:** butikkatalogen og prislisten leses i bakgrunnen. Før kunne programmet vise «svarer ikke» i omtrent ti sekunder etter starten.
- **Spill som kjører, vises ikke lenger som stoppet:** til den nye versjonen har overtatt dem, står det «overtas». *Start* er låst så lenge, så ingen spill kjører to ganger.
- **Rett skjerm:** et maksimert vindu åpnes på skjermen det var på, ikke på hovedskjermen.
- **Tester:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Lagt til – Kommandolinje og servermodus
- **Skriv i stedet for å klikke:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` og flere styrer programmet som kjører, med `--json` og avslutningskoder for skript.
- **Servermodus:** `steam-idle serve` kjører helt uten vindu, med de samme innstillingene, tidsplanene, pausene, telefonfjernkontrollen og KI-tilgangen. Den venter på Steam, tar pause når Steam er borte, og stopper ryddig.
- **Docker-avbilding:** `ghcr.io/rheinwolf/steam-idle-automation:server` med Steam og et nettleservindu til innlogging. Du logger inn selv. Innlogging og idling i containeren er ikke testet med en ekte konto ennå.
- **Kan stilles inn:** ny innstillingsgruppe *Kommandolinje og servermodus* (`cli_*`, `server_*` i `config.json`). Prestasjoner trenger `--yes` hver gang.
- **Tester:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Rettet – Musehjulet rullet to vinduer på én gang
- **Bare vinduet under musen ruller:** med fanen *Innstillinger* åpen rullet musehjulet i et annet vindu (spillagringer, prestasjoner, lister, hvilken som helst dialog) også innstillingssiden bak. Innstillingssiden lyttet til hver bevegelse av hjulet i hele programmet. Nå ruller den bare når musen er over selve siden; et tekstfelt eller en liste inne på siden som fortsatt kan rulles, beholder hjulet, og en nedtrekksliste eller et tallfelt flytter ikke lenger siden mens verdien endres.
- **Tester:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Rettet – Vinduet frøs ved «Se etter oppdateringer»
- **Fryser ikke lenger:** når Windows ikke lar programmet skrive i sin egen mappe (typisk en installasjon for alle brukere i Program Files), frøs *Se etter oppdateringer* – og den automatiske kontrollen hver 6. time – hele vinduet så snart en ny versjon ble funnet. Spillene som idlet, fortsatte i bakgrunnen til programmet ble lukket. Årsaken var skrivetesten til den innebygde oppdatereren: Windows svarer «ingen tilgang», og Pythons funksjon for midlertidige filer leser det som «dette navnet er opptatt» og prøver det neste navnet – opptil omtrent to milliarder ganger. Testen skriver nå én vanlig prøvefil og svarer med en gang.
- **Viktig for 1.3.8–1.4.3:** installer 1.4.4 én gang med `…-Windows-Setup.exe` fra utgivelsessiden; oppdateringsvinduet i den gamle versjonen ville fryse igjen.
- **Tester:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Lagt til – Programmet snakker 17 språk
- **15 nye språk:** fransk, spansk, italiensk, portugisisk (Brasil), nederlandsk, polsk, russisk, ukrainsk, tyrkisk, japansk, kinesisk (forenklet), kinesisk (tradisjonell), koreansk, arabisk og hindi kommer i tillegg til engelsk og tysk – alle programmets omtrent 1530 tekster, med de samme plassholderne (en test kontrollerer hver eneste).
- **Følger systemspråket:** *Innstillinger → Språk* begynner på *Auto / System* (anbefales). Programmet bruker da visningsspråket i Windows (på macOS/Linux systemets språkinnstilling) og faller tilbake til engelsk hvis språket ikke er et av de 17. Et hvilket som helst språk kan også velges for hånd; `config.json` lagrer det som `language` (tomt = automatisk). Et bytte gjelder etter en omstart, og programmet sier det.
- **Tall og Steam-tekster stemmer:** språk som skriver 1,5, får desimalkomma, og Steam-sider og prestasjonsnavn hentes på det valgte språket (hindi bruker engelsk, fordi Steam ikke har hindi).
- Arabisk vises fra venstre til høyre, fordi Tkinter ikke har noe oppsett fra høyre til venstre. Flutter-programmet snakker fortsatt engelsk og tysk.
- **Tester:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Ingen egne endringer – se den [felles endringsloggen](CHANGELOG.md).
- **Tester:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Lagt til – Hurtigbufre hele Steam-katalogen, hurtigbuffere i sin egen mappe
- **Hele Steam-katalogen (valgfritt, av som standard):** *Innstillinger → Hurtigbufre hele Steam-katalogen* laster inn applisten og prestasjonstallene for **hver app på Steam** (Web API-nøkkel + SteamID64) og kjører kontrollen av Steam-profilen («Steam lærer om dette spillet») for hvert spill med prestasjoner – dine egne spill først. Et nytt spill er da allerede kjent når det kommer. Lagret, sortert fra 0 til ∞, i `steam_catalog.json`.
- **Oppdater eller bygg på nytt:** *Oppdater katalogen* spør bare om nye og endrede apper (også automatisk én gang om dagen); *Bygg katalogen på nytt …* sletter `steam_catalog.json` og `profile_features_cache.json` etter et spørsmål og begynner fra null. Den første hele profilkontrollen tar omtrent to dager i bakgrunnen (én butikkside hvert 2,5. sekund), etter det legges bare nye spill til.
- **Gratispakker** bruker prestasjonstallene fra katalogen om igjen og spør ikke lenger Steam om dem.
- **Hurtigbuffermappe:** hver hurtigbuffer bor nå i sin egen mappe, atskilt fra innstillinger og fremdrift – som standard `<data folder>\cache`, og en hvilken som helst annen mappe kan velges i innstillingene. Hurtigbuffere som finnes, flytter dit én gang, ingenting overskrives eller lastes inn på nytt; appoppdateringer rører dem aldri. Begge programmene bruker samme mappe (nøkkelen `cache_dir` i `config.json`).
- **Tester:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Lagt til – Egne nedlastinger for Windows ARM64
- **Windows ARM64:** nye nedlastinger for bærbare med ARM (f.eks. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Vinduet kjører som ekte ARM64-kode i stedet for i x64-emuleringen til Windows.
- **Steam-delen forblir x64:** Valve leverer Steam-biblioteket (`steam_api64.dll`) bare for x64, og et ARM64-program kan ikke laste det. Derfor forblir den lille arbeideren per spill x64 og kjører i emuleringen til Windows, akkurat som selve Steam på bærbare med ARM. Den leveres inne i ARM64-nedlastingen som `steam_worker_x64.exe`.
- **Oppdateringer forblir ARM64:** ARM64-versjonen oppdaterer bare til ARM64-filer, x64-versjonen velger dem aldri.
- **Tester:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI bygger begge programmene på en ekte Windows ARM64-maskin

## [1.1.7] – 2026-12-20

### Endret – Hver JSON-fil er leselig og sortert
- **Sortert fra A til Å, 0 til uendelig:** hver datafil programmet skriver (innstillinger, lister over ferdige spill, kontroll av Steam-profilen, butikkbuffere, priser …) fører nå opp oppføringene sine i leserekkefølge: navn alfabetisk, AppID-er etter verdi (9 før 10 før 100). Et nylig kontrollert spill settes inn på plassen sin i stedet for å henges på til slutt.
- **Leselig overalt:** alle JSON-filer bruker nå det leselige oppsettet med én oppføring per linje, ingen er lenger én endeløs linje. Loggfilen blir som den er.
- **Rekkefølge som betyr noe, blir:** lister der rekkefølgen har betydning (samlingsregler, søkerekkefølge, tidslinjer), beholder den. AppID-lister (utelukkelseslisten, ekstra AppID-er, unntak fra pausen) lagres sortert.
- **Likt i begge appene:** Python og Flutter skriver nøyaktig samme fil. Filer som finnes, sorteres neste gang de lagres.
- **Tester:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` utvidet

## [1.1.6] – 2026-12-20

### Lagt til – Hver utgivelse har en pakke
- **Pakker for hver utgivelse:** arbeidsflyten *Record a deployment* kontrollerer nå også at versjonen har pakken sin på ghcr.io. Mangler den, bygges den én gang fra merket til den versjonen og publiseres. Bare 0.0.3 manglet; alle andre utgivelser hadde allerede en.
- **Distribusjoner for hver utgivelse:** alle 111 utgivelsene, fra 0.0.3 til 1.1.4, er nå registrert som GitHub-distribusjoner som lenker til utgivelsessiden sin.
- **Tester:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Endret – Windows-.exe-filer ser ikke lenger ut som skadevare for Microsoft Defender
- **Egen oppstartslaster:** maskinlæringen i Microsoft Defender kalte den flyttbare utgaven av v1.1.4 en «trojaner» – en falsk alarm. Årsaken er den ferdigbygde oppstartslasteren til PyInstaller (den lille utpakkeren i starten av .exe-filen), som tusenvis av skadevareprøver deler byte for byte. Hver utgivelse kompilerer nå sin egen oppstartslaster fra kildekoden, og en kontroll stopper utgivelsen hvis den ferdige sniker seg inn igjen.
- **Fildetaljer:** hver Windows-.exe oppgir nå utgiveren (Rheinwolf), produktet, versjonen og opphavsretten (høyreklikk → *Egenskaper* → *Detaljer*).
- **Vanlige spørsmål:** hva du gjør når Defender eller et annet antivirusprogram melder programmet.
- **Tester:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Lagt til – Komplett veikart, hver utgivelse blir en distribusjon
- **Veikartet er komplett igjen:** veikartet i README-filen (engelsk og alle 16 oversettelsene) fører igjen opp hver utgitte versjon, fra 0.0.2 til 1.1.4. En ny test sørger for at ingen versjon kan gis ut uten raden sin i veikartet.
- **Distribusjoner:** hver ferdige utgivelse registreres nå som en GitHub-distribusjon (miljøet *release*) som lenker til utgivelsessiden sin – først når alle filene er lastet opp. Eldre versjoner kan registreres med den nye arbeidsflyten *Record a deployment*.
- **Tester:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Lagt til – Kontroll av Steam-profilen: forklart i innstillingene + start på nytt
- **Innstillingene viser kontrollen:** under *Som Steam-profilen* sier en linje i sanntid hvor langt den er kommet (f.eks. *1514 av 2600 spill kontrollert – kjører, høyst omtrent 45 min igjen*; når den er ferdig: hvor mange som teller, hvor mange Steam utelater, hvor mange som ikke har noen butikkside), pluss en enkel forklaring på hvorfor tallet begynner som et anslag og blir nøyaktig spill for spill.
- **Start kontrollen på nytt …** (spør først) sletter `profile_features_cache.json` fullstendig, også sikkerhetskopien, og kontrollerer hvert spill igjen – til når tallet ser feil ut eller kontrollen stoppet med feil. En kontroll som fortsatt kjører, stopper og kan ikke skrive den gamle filen tilbake.
- **Rettet – for høyt tall for Steam-profilen:** snarveiene «mer enn 100 prestasjoner» og «Steam-samlekort» gjaldt som «teller på profilen» – feil for eldre spill («18+»: 5000 prestasjoner, «Deuterium Wars»: kort, begge utelatt av Steam). Butikksiden til hvert spill leses nå; gamle hurtigbuffere glemmer «teller»-svarene sine én gang og kontrollerer dem på nytt.
- **Tester:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Lagt til – Kjør videre ved siden av klokken + vinduet husker
- **Hva X gjør:** *Innstillinger → Ekstra → X-knappen på vinduet*: spør hver gang, kjør videre ved siden av klokken eller avslutt. Spørsmålet har *Husk valget mitt*.
- **Ikon ved siden av klokken (systemstatusfeltet):** venstreklikk = liten oversikt i fargene til appen (Spilletid, Prestasjoner, Gratispakker med status, fremdriftslinje, tall og gjenværende tid), dobbeltklikk = åpne vinduet, høyreklikk = meny med statusen, *Åpne vinduet*, start/stopp av Spilletid og Prestasjoner og *Avslutt*. Verktøytipset viser en oppsummering på én linje. Valgfritt: minimerknappen skjuler seg der også. Snakker direkte med Windows, ingen ekstra pakker.
- **Vinduet husker:** skjerm, plassering, størrelse og maksimert/fullskjerm (**F11**) kommer tilbake ved neste start. Er den skjermen borte, åpnes vinduet på hovedskjermen i stedet for utenfor bildet.
- **Automatisk start *minimert*** havner ved siden av klokken når ikonet er i bruk.
- **Tester:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Rettet – *Koble til Claude Desktop* med nyere versjoner av Claude Desktop
- **Riktig fil igjen:** nyere versjoner av Claude Desktop flyttet dataene sine til `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Knappen skrev fortsatt i den gamle mappen, der det bare ligger et «flyttet»-notat igjen, så Claude så aldri programmet. Nå finner den den nye mappen (direkte eller gjennom notatet) og skriver der; når Claude har flyttet, får de gamle mappene være i fred.
- **«Tilkoblet» sier sannheten:** en gammel oppføring i en mappe Claude ikke lenger leser, teller ikke lenger som tilkoblet.
- 🔒 Fortsatt bare filer med navnet `claude_desktop_config.json`, i en `Claude`-mappe eller i en `claude_<id>`-mappe rett inne i `Claude-Data`. Fra notatet tas bare mappenavnet, aldri en sti.
- **Tester:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Lagt til – KI-assistenter (MCP)
- **KI-assistenter (MCP):** programmet snakker **MCP** (Model Context Protocol), den åpne standarden som Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio og mange flere forstår. Ett grensesnitt for hver KI – ingen av dem trenger sitt eget.
- *Innstillinger → KI-assistenter (MCP) → Tillat KI-assistenter.* Klikk på **Koble til Claude Desktop** – eller **Andre KI-apper…**, velg appen din og kopier teksten den viser.
- **Alltid (bare lesing):** status for alle tre modusene med gjenværende tid · søk i de store listene (tusenvis av spill) etter navn, tilstand, fremdrift, timer eller åpne prestasjoner · statistikk for en liste · finn ett spill overalt · loggen (hemmeligheter filtrert) · hendelser (kjøring ferdig, mål nådd, pakker lagt til) · denne håndboken på 17 språk.
- **Bare med *Tillat styring*:** start/stopp Spilletid, Prestasjoner og Gratispakker · last inn biblioteket på nytt · spill samtidig · start/stopp ett spill. Prestasjoner trenger i tillegg et *ja* fra deg i chatten: KI-en må spørre først.
- 🔒 Lytter **bare på 127.0.0.1** – ingenting på nettverket ditt eller på internett kan nå den. Trenger sin **egen nøkkel** (ikke telefonkoden). 10 feil nøkler låser den i et minutt. Gir aldri ut Steam Web API-nøkkelen, informasjonskapsler fra innloggingen, telefonkoden eller hemmeligheten dens. Logglinjer filtreres.
- **Tester:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Lagt til – Antall prestasjoner som på Steam-profilen
- **To tellinger, hver kan slås på eller av:** *Hele biblioteket* legger sammen hver prestasjon i hvert spill du eier (som før). *Som Steam-profilen* utelater spillene der butikksiden sier «Steam lærer om dette spillet» – Steam teller dem ikke i profilens tall for prestasjoner og fullførte spill, og derfor viste profilen færre. Begge bryterne ligger i innstillingene ved siden av *Naturlig opplåsing*; *Hvorfor to tall?* forklarer det i detalj.
- **Slik finner appen det ut:** mer enn 100 prestasjoner eller Steam-samlekort teller alltid; ellers leses butikksiden én gang (én side hvert 2. sekund, så Steam aldri blokkerer) og huskes i `profile_features_cache.json` (felles for begge programmene).
- **Tester:** 9 nye tester (`test_profile_features.py`), 579 totalt.

## [1.0.8] – 2026-12-20

### Lagt til – Kombinert mål: betalte spill etter pris, alt annet etter spilletid
- **Ny målmodus *Kombinert*:** spill med en pris idler til målet sitt for pris per time (for eksempel 0,00 €/t), mens gratisspill, gratis lisenser, apper, verktøy og spill uten pris idler til det faste spilletidsmålet – begge deler i én kjøring.
- **Trygg start:** mens prisene fortsatt lastes inn, starter ingenting; med et spilletidsmål på 0 idles bare spill med en pris.
- **Endre målet under en kjøring:** å bytte mellom fast spilletid, endeløs, pris per time og kombinert (eller å endre timene eller €/t-målet) mens Spilletid kjører, spør nå først. Etter et ja bygges køen på nytt, og spill som kjører og får en annen gjenværende tid, starter på nytt med en gang med den nye tiden – tiden de allerede har kjørt, teller.
- **Tester:** 6 nye tester (`test_price_target.py`, `test_live_retarget.py`), 570 totalt.

## [1.0.7] – 2026-12-20

### Lagt til – Samlet «Ferdig om» for alle tre modusene
- **Ett sluttidspunkt for alt:** en ny stripe *Ferdig om (alle moduser)* øverst i Oversikt forteller deg hvor lang tid det tar til Gratispakker har løst inn alt, hver prestasjon er låst opp og hvert spill har nådd måltimene sine. Modusene kjører side om side, så det er ikke summen av de tre tidene, men øyeblikket den langsomste modusen er ferdig – *flaskehalsen*, nevnt rett ved siden av datoen.
- **Parallelt med vilje:** innløste spill kommer i den målte farten til Gratispakker, et spill med prestasjoner låses opp først og idles etterpå, Prestasjoner og Spilletid beholder sine egne grenser og deler Steams 32 plasser. Døgnrytmen din gjør kjøretiden om til en virkelig dato. Kjører ingenting, gir den en forhåndsvisning av trinnene i Gratispakker du har krysset av. Hold musen over den for utregningen trinn for trinn.
- **Tester:** 13 nye tester (`test_total_eta.py`, tilfeller delt med Flutter-programmet), 564 totalt.

## [1.0.6] – 2026-12-20

### Endret – innstillingssiden bruker bredden på store skjermer
- **Opptil tre kolonner:** i et bredt vindu (fra omtrent 2100 px, f.eks. en 32-tommers skjerm i fullskjerm) viser fanen Innstillinger gruppene sine i tre kolonner, fra omtrent 1300 px i to, under det i én som før. Hvilken gruppe som står i hvilken kolonne, er fast, så ingenting hopper rundt.
- **Rader brytes i stedet for å kuttes av:** rader med knapper og felt som ikke lenger får plass i en smalere kolonne, fortsetter på neste linje, og lange hinttekster brytes til kolonnebredden.
- **Tester:** 3 nye tester (`test_settings_layout.py`), 551 totalt.

## [1.0.5] – 2026-12-19

### Rettet – «økten er utløpt» selv om du var logget inn
- **Ikke flere falske «økten er utløpt»:** etter omtrent 30 innløsninger på noen minutter svarte Steam på de neste ved å sende dem til innloggingssiden sin – mens selve innloggingen var i orden (kontrollen sa *logget inn* hver gang). Appen tok det for en utløpt økt, fornyet den om og om igjen og ba til slutt om nye informasjonskapsler. Nå kontrollerer den innloggingen: logget inn, men likevel sendt til innloggingssiden = Steams grense for aktiveringer, så den vanlige ventetiden begynner, og økten får være i fred.

### Endret – Gratispakker løser bare inn pakker
- **Ikke mer automatisk samlebånd:** *Start* i Gratispakker løser nå bare inn pakker – med ventetid og, hvis den er slått på, den endeløse løkken som henter de neste pakkene etter ventetiden. Bryterne *Last inn biblioteket på nytt*, *Lås opp prestasjoner* og *Idle spilletid* er borte: Prestasjoner og Spilletid startes på sine egne faner, og Gratispakker tar ikke lenger over dem. Gamle innstillinger slås av automatisk.
- **Tester:** 7 nye tester (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 totalt.

## [1.0.4] – 2026-12-19

### Rettet – Hver utgivelse inneholder nøyaktig sin egen versjon
- **Utgivelsen bygger riktig innsending:** hver byggejobb i en utgivelse henter nå nøyaktig den innsendingen som startet den. Før tok en jobb det `main` pekte på da den startet, så en pull request som ble innlemmet under en bygging, kunne havne under det forrige versjonsnummeret, eller en versjon ble hoppet over (v1.0.0 fikk ingen nedlastinger på den måten).
- **Tester:** 3 nye tester (`test_release_workflow.py`), 541 totalt.

## [1.0.3] – 2026-12-19

### Rettet – pakker legges til i den rekkefølgen listen viser
- **Den synlige toppen tas først:** med *Butikkskanning: nyeste* og listen sortert etter prestasjoner tok innløseren de nyeste titlene (ofte uten et kjent antall prestasjoner, altså langt nede i listen), mens toppen av listen aldri flyttet seg. Nå tar den pakker nøyaktig i den rekkefølgen listen viser: tittelen øverst kontrolleres, legges til og forlater listen *Åpne*, så rykker den neste opp.
- **Tester:** 3 nye tester (`test_claim_follows_view.py`), 538 totalt.

## [1.0.2] – 2026-12-19

### Rettet – Krasjsikker lagring, begge programmene samtidig
- **Ikke flere tapte eller halvskrevne filer:** hver datafil (innstillinger, ferdige spill, historikk for gratispakker, hurtigbuffere, sertifikatet til telefonfjernkontrollen …) skrives til en midlertidig fil med et unikt navn, kontrolleres og byttes først da inn. Et krasj, et strømbrudd eller en full disk beholder den forrige versjonen.
- **Automatisk reparasjon:** den siste gode versjonen blir liggende som `<file>.bak`. En skadet fil gjenopprettes fra den ved start, den skadede beholdes som `<file>.corrupt`, og programmet sier fra.
- **Python og Flutter samtidig:** lagring skriver bare innstillingene du har endret, og beholder det det andre programmet har endret i mellomtiden (samme innstilling: den siste lagringen vinner); lister over ferdige spill slås sammen.
- **Mislykkede lagringer vises:** en full disk eller manglende skrivetilgang gir nå en tydelig melding i stedet for å mislykkes i stillhet.
- **Flere hemmeligheter skjult i loggen:** tokenet og tilkoblingskoden til telefonfjernkontrollen og IsThereAnyDeal-nøkkelen maskeres også.
- **Utgivelse bare med grønne tester:** en utgivelse bygges først når alle Python- og Flutter-tester er bestått.
- **Dokumentasjon:** innledningen, banneret og overskriftene i README-filen er rettet på alle 17 språk; wikisiden *Data og personvern* forklarer trygg lagring.
- **Tester:** 35 nye tester (trygg lagring, at innstillingene passer sammen med Flutter-programmet ved hjelp av felles testdata, tekster i grensesnittet, AppId-ene til installasjonsprogrammene), 535 totalt.

## [1.0.1] – 2026-12-19

### Endret – Design Alpha: liste over kopierte filer i stedet for snurringen
- **Installasjonsprogrammet Design Alpha – filliste i sanntid:** på siden for installeringen viser installasjonsprogrammet Design Alpha nå hver fil det nettopp har kopiert, i en liste som ruller med, med en teller (*123 filer kopiert*). Kometen som gikk i ring, er borte. Det vanlige installasjonsprogrammet er uendret.
- **Tester:** Testene av installasjonsprogrammet er oppdatert, 500 totalt.

## [1.0.0] – 2026-12-19

### Rettet – Tidlig tilgang ble ikke gjenkjent, feil ventetid
- **Tidlig tilgang gjenkjennes nå:** 0.9.8 skrev fortsatt «ingen gratis SubID» for Idle Medieval Tavern. Årsaken: hver butikkside på Steam har en stilregel som nevner kjøpsboksen, også når siden slett ikke har noen kjøpsboks, og kontrollen tok den for en. Bare en ekte kjøpsboks teller nå, så listen sier *Tidlig tilgang uten kjøpsmulighet – selges ikke lenger til nye spillere*. Når `/api/appdetails` ikke vet noe om en app (spill tatt ut av salg), leses også selve butikksiden i stedet for «ingen butikkside for kontoen din».
- **Lukkede spilltester:** Gridiron, NightSpawn og lignende sider tilbyr bare *Be om tilgang* – listen sier nå *lukket spilltest – bare gjennom «Be om tilgang» på butikksiden*.
- **Steam bestemmer grensen, ikke telleren vår:** den egne telleren (omtrent 30 per 90 minutter) gjetter bare på Steams grense; å legge til for hånd og den andre appen kan få den til å løpe foran (den viste 32/30 mens det fortsatt gikk an å legge til for hånd). Når den sier «full», prøves den neste pakken likevel: godtar Steam den, er det Steam som bestemmer fra da av, til det selv melder grensen; først da begynner ventetiden.
- **Tester:** 8 nye tester (`test_store_page_reason_real.py`), 500 totalt.

## [0.9.9] – 2026-12-19

### Endret – Smartere installasjonsprogram, valgfritt nytt utseende
- **Et program som kjører, lukkes først:** før installeringen kontrollerer Windows-installasjonsprogrammet om programmet kjører fra installasjonsmappen sin, og spør om det skal lukkes. Det lukker det forsiktig først (som å klikke på X, så idlingen stopper ryddig) og bestemt hvis det fortsatt kjører etter 6 sekunder. Flyttbare eksemplarer andre steder kjører videre.
- **Snarvei på skrivebordet ved oppdatering:** en oppdatering viser nå avkrysningsboksen *Behold snarveien på skrivebordet*, avkrysset når snarveien ligger på skrivebordet ditt. Fjern krysset, så fjernes snarveien. Det kombinerte installasjonsprogrammet gjør det samme for begge programmene.
- **Design Alpha:** et ekstra installasjonsprogram `…-Setup-Design-Alpha.exe` med et nytt mørkt utseende (bakgrunnsbilde, velkomstside, inntoning, animasjon under installeringen). Det installerer nøyaktig det samme programmet.
- **Tester:** 5 nye tester av installasjonsprogrammet (`test_combo_installer.py`), 492 totalt; prøvekjøringen på Windows kontrollerer nå også lukkingen og snarveien.

## [0.9.8] – 2026-12-19

### Endret – En tydelig grunn for hver tittel uten gratis lisens
- **Tydelige grunner i stedet for «ingen gratis SubID»:** når en butikkside ikke har noe å legge til, sier listen nå hvorfor: *koster penger (17,49€, -75%)* for spill som bare er på tilbud eller har gratishelg, *Tidlig tilgang uten kjøpsmulighet – selges ikke lenger til nye spillere*, *tatt ut av salg*, *ikke utgitt ennå (kommer snart)*, *free to play bare gjennom Steam-klienten* eller *ingen kjøpsmulighet på butikksiden – tatt ut av salg eller selges ikke i regionen din*. Betalte titler havner i gruppen *koster penger* og kontrolleres igjen etter en uke. Oppføringer som ble hoppet over før, beholder den gamle teksten til du bruker *Prøv dem igjen*.
- **Tester:** 10 nye tester (`test_no_free_sub_reason.py`), 487 totalt.

## [0.9.7] – 2026-12-19

### Rettet – Tellere under søket, vinduer på riktig skjerm
- **Tellere mens søket kjører:** *Lastet inn / I alt* viser Steams totaltall med en *~* til hver side er lastet inn (Steam anslår det bare), og *åpne* teller bare titler som allerede er lastet inn – det samme tallet som fanen *Åpne*, f.eks. *10 530 åpne · ~13 104 ikke lastet inn ennå*. Før telte titler som ikke var lastet inn ennå, som åpne (23 634 i stedet for 10 530). Fremdriftslinjen lyder *Lastet inn: 11 600 / ~24 704*.
- **Vinduer åpnes på riktig skjerm:** ekstra vinduer (dialogen for ny innlasting, historikk, opprydding i lisenser …) og meldingsbokser åpnes midt over programvinduet, på samme skjerm. Før plasserte Windows dem øverst til venstre på hovedskjermen – med programmet i fullskjerm på en annen skjerm så det ut som et krasj.
- **Tester:** 8 nye tester (`test_dialog_place_and_counts.py`), 477 totalt.

## [0.9.6] – 2026-12-19

### Endret – Prøv beskyttede prestasjoner igjen
- **Knappen er flyttet:** *Prøv beskyttede igjen* ligger ikke lenger mellom fanene i Prestasjoner som en ekstra fane. Den vises bare på fanen *Kontrollert – beskyttet*, atskilt og uten tall: *🔁 Prøv igjen ▾* åpner en meny med *Alle beskyttede titler (n)*. En enkelt tittel går tilbake til *Åpne* med et høyreklikk › *🔁 Prøv denne beskyttede tittelen igjen*.
- **Tester:** 4 nye tester (`test_retry_protected_menu.py`), 469 totalt.

## [0.9.5] – 2026-12-19

### Endret – Hurtigbufferen for Gratispakker er leselig
- **Leselige hurtigbufferfiler:** `free_cache.json` (søket i Gratispakker) og `appdetails_cache.json` (priser, hovedspill) lagres nå som en ryddig liste: med innrykk, én oppføring per linje, i stedet for én endeløs linje. Du kan åpne dem i et hvilket som helst tekstprogram og rulle nedover. Filer som finnes, blir leselige neste gang de lagres (et hvilket som helst søk eller *🔄 Last inn på nytt*). Programmet leser begge oppsettene.
- **Tester:** 3 nye tester (`test_readable_json.py`), 465 totalt.

## [0.9.4] – 2026-12-19

### Lagt til – Prøv beskyttede prestasjoner igjen, en ekte ny innlasting av Gratispakker, radmerking
- **Prøv beskyttede igjen:** fanene i Prestasjoner har en ny knapp *🔁 Prøv beskyttede igjen (n)*, som *Prøv dem igjen* i Gratispakker. Den sender hver tittel fra *Kontrollert – beskyttet* tilbake til *Åpne*, og den neste kjøringen av Prestasjoner kontrollerer den på nytt mot Steams nåværende liste. Prestasjoner Steam merker som beskyttet (bare på serveren), kan fortsatt ikke låses opp av noe verktøy – et nytt forsøk hjelper når et spill er oppdatert eller noe mislyktes før.
- **🔄 Last inn på nytt begynner virkelig fra null:** en kort dialog spør hva som skal tømmes: søkebufferen (liste, totaltall, prestasjonstall), hurtigbufferen for appdetaljer (priser, hovedspill), automatiske hopp (koster penger, hovedspill mangler, ingen gratispakke …) og, hvis du vil, dine egne manuelle hopp. Valget huskes. Titler som allerede er lagt til, blir alltid. Tellerne begynner på 0 og vokser igjen mens hele butikken gjennomsøkes. *⚡ Last inn ALT* beholder derimot alt og fortsetter bare der det forrige søket stoppet.
- **Radmerkingen forsvinner:** et klikk hvor som helst utenfor en liste (over den, på en knapp, i en annen liste) eller på en tom del av listen fjerner nå den merkede raden. Å velge noe fra en høyreklikkmeny beholder den.
- **Oppdateringsfeil vises igjen:** mislyktes nedlastingen av en oppdatering, viser vinduet nå feilmeldingen fra Steam Idle Automation i stedet for å krasje i stillhet.
- **Tester:** 12 nye tester (`test_retry_protected_reload.py`), 462 totalt.

## [0.9.3] – 2026-12-19

### Rettet – Gratispakker: gratis hovedspill, betalte spill, knappen for nytt forsøk
- **Gratis hovedspill først:** når en DLC krever et hovedspill som selv er gratis (free to play eller en gave med -100 %), legger programmet til hovedspillet først og så DLC-en, i stedet for å hoppe over DLC-en for godt. Noen free-to-play-spill (f.eks. *Simutrans*) kan bare legges til i Steam-klienten – da sier DLC-en det, og høyreklikk › *Legg til hovedspillet i Steam (klienten)* åpner Steams installasjonsvindu (bare lukk det, spillet blir i biblioteket ditt).
- **Hopp kommer tilbake av seg selv:** DLC-er som venter på et hovedspill, går tilbake til *Åpne* så snart du eier hovedspillet.
- **Betalte spill prøves ikke lenger:** Steams «gratis»-søk fører også opp spill med gratishelg eller prøveperiode (f.eks. *Battlefield 6* til 17,49 €). De hoppes nå over som *Koster penger* før programmet i det hele tatt ser etter en lisens.
- **Knappen for nytt forsøk er rettet:** *Prøv dem igjen ▾* åpner en meny: alle pakker som er hoppet over (bortsett fra dem du allerede eier, og dem du har hoppet over for hånd), eller én type hopp, hver med antallet sitt. Før tok den bare tilbake «avslåtte» pakker, så den så ut til å ikke gjøre noe. Hopp med «Koster penger» kontrolleres igjen etter en uke.
- **Tester:** 13 nye tester (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Rettet – DLC-er og modder uten hovedspillet sitt
- **Hovedspillet gjenkjennes ordentlig:** modder fra fellesskapet (f.eks. *Turok 2: Rok Match*) kontrolleres nå også – Steams butikkdata oppgir ikke noe hovedspill for dem, så programmet leser det fra butikksiden. Når Steams tjeneste for appdetaljer er opptatt (omtrent 200 forespørsler per 5 minutter), spørres butikksiden i stedet, så ingen DLC lenger slipper gjennom.
- **En naken HTTP 500 er ikke lenger en «mulig ventetid»:** Steam avslår en DLC uten hovedspillet sitt med en tom HTTP 500. Programmet kontrollerer nå butikken med en gang; mangler hovedspillet, hoppes pakken over for godt (*krever hovedspillet … – Steam avslo innløsningen*) og teller ikke med i gjetningen om ventetid. Sender Steam sin egen setning, vises den ord for ord.
- **Hoppet over forblir hoppet over:** pakker lagret som hoppet over dukker ikke lenger opp øverst på fanen *Åpne* med en gammel *Feil*-etikett etter *Prøv alle avviste igjen*. Å løse inn en enkelt pakke for hånd bruker de samme kontrollene.
- **Tester:** 13 nye tester (`test_dlc_base_game.py`), 437 totalt.

## [0.9.1] – 2026-12-19

### Lagt til – Start med PC-en og fortsett etter en omstart
- **Automatisk start:** *Innstillinger › Start med PC-en* legger til en påloggingsoppføring for denne utgaven (*Run* i Windows-registeret, autostartmappen på Linux, LaunchAgent på macOS; ingen administratorrettigheter). Valg: *fortsett så å idle* (på) venter til Steam kjører pluss en ekstra frist (60 s, kan stilles inn) og starter Spilletid og/eller Prestasjoner igjen hvis de kjørte før omstarten; *minimert* (på). Stopp-knappen fjerner notatet (`resume.json`, felles for begge utgavene); å lukke vinduet gjør det ikke, så et strømbrudd eller en omstart fra Windows Update avslutter ikke lenger en lang idlekjøring.
- **Tester:** 13 nye tester (`test_autostart.py`), 424 totalt.

## [0.9.0] – 2026-12-19

### Dokumentasjon – Komplett wiki
- **12 wikisider på 17 språk:** installasjon, kom i gang, spilletid, prestasjoner, Gratispakker, ekstra verktøy, telefonfjernkontroll, oversikt over innstillingene (hver innstilling med standarden sin), data og personvern, vanlige spørsmål og feilsøking, utviklerveiledning.
- **Alltid oppdatert:** hver endring av en funksjon eller innstilling oppdaterer wikien i samme pull request; en ny test (`tests/test_wiki.py`) kontrollerer at hver side finnes på alle språk, og at wikilenkene virker.
- **Ingenting endres i selve programmet.**

## [0.8.9] – 2026-12-19

### Rettet – Gratispakker fortsetter etter et internettbrudd
- **Ikke flere falske feil:** når internett faller ut, merkes ikke pakker lenger som mislykket («nettverksfeil på butikksiden»). Programmet merker at Steam slett ikke kan nås, viser «📡 Ikke noe internett 0:12:34» og venter.
- **Fortsetter av seg selv:** det kontrollerer hvert 10.–60. sekund og fortsetter med samme pakke så snart forbindelsen er tilbake; loggen sier når den forsvant, og når den kom tilbake. Et brudd teller ikke lenger som et avslag fra Steam, så det kan verken late som om det er ventetid eller automatisk hoppe over gode pakker.
- **Butikkskanning:** et brudd bruker ikke lenger opp forsøkene til skanningen – den tar pause og fortsetter der den stoppet.
- **Tester:** 10 nye tester (`test_offline_resume.py`), 406 totalt.

## [0.8.8] – 2026-12-19

### Dokumentasjon – Wikien er tatt tilbake foreløpig
- **Kom for tidlig:** wikien fra v0.8.7 er ute igjen for øyeblikket, så v0.8.9 kan komme først. Den kommer komplett tilbake i v0.9.0.
- **Ingenting endres i selve programmet.**

## [0.8.7] – 2026-12-19

### Dokumentasjon – Komplett wiki
- **12 wikisider på 17 språk:** installasjon, kom i gang, spilletid, prestasjoner, Gratispakker, ekstra verktøy, telefonfjernkontroll, oversikt over innstillingene (hver innstilling med standarden sin), data og personvern, vanlige spørsmål og feilsøking, utviklerveiledning.
- **Alltid oppdatert:** hver endring av en funksjon eller innstilling oppdaterer wikien i samme pull request; en ny test (`tests/test_wiki.py`) kontrollerer at hver side finnes på alle språk, og at wikilenkene virker.
- **Ingenting endres i selve programmet.**

## [0.8.6] – 2026-12-19

### Dokumentasjon – Fellesskapsstandarder og wiki
- **Fellesskapsfiler:** nye retningslinjer for oppførsel, bidragsveiledning, sikkerhetsregler (hvordan du melder en sårbarhet privat), tilgjengelighetserklæring og støtteside – alle på 17 språk.
- **GitHub-maler:** skjemaer for feilmeldinger og funksjonsønsker, en lenke for private sikkerhetsmeldinger og en sjekkliste for pull requests.
- **Wiki:** startside, installasjon og vanlige spørsmål på 17 språk; sidene ligger i `docs/wiki/` og kopieres automatisk inn i GitHub-wikien ved hver push.
- **Ingenting endres i selve programmet.**

## [0.8.5] – 2026-12-19

### Lagt til – Statistikkoversikt
- **Ny side Statistikk:** titler, spilt mot aldri startet, samlet spilletid, gjennomsnitt og median per spilte spill, et diagram over fordelingen av spilletiden og de mest spilte spillene dine. Prestasjoner: låst opp av totalt, perfekte spill, påbegynte spill og gjennomsnittlig fullføring.
- **Kontoverdi som på SteamDB:** verdien av biblioteket ditt til vanlig pris, nåværende pris og laveste pris noensinne (IsThereAnyDeal-nøkkel), verdien av spill du aldri har spilt, den samlede prisen din per time, hvor mange spill som allerede avrundes til 0,00 €/t, og to lister: de dyreste timene og spill som nesten er på 0,00 €/t. *Last inn priser* henter butikkpriser uten API-nøkkel; egne priser vinner alltid.
- **Tester:** 6 nye tester (`test_stats_dashboard.py`), 396 totalt.

## [0.8.4] – 2026-12-19

### Sikkerhet – Tryggere oppdateringer og telefonfjernkontroll
- **Kontrollerte oppdateringer:** den innebygde oppdatereren laster bare ned fra GitHub over HTTPS, kontrollerer SHA-256-kontrollsummen GitHub publiserer for hver utgivelsesfil, og avviser en fil som ikke stemmer – før installasjonsprogrammet starter med administratorrettigheter. Nedlastinger havner nå i en ny, privat midlertidig mappe, og et filnavn kan ikke lenger peke ut av den.
- **Telefonfjernkontroll:** feilsvar inneholder ikke lenger intern feiltekst (den kunne røpe mappenavn på PC-en), og listen over forsøk med feil kode er begrenset, så mange gjettende adresser ikke kan fylle minnet.
- **Kodeskanningen er gjennomgått:** alle 118 funnene i GitHubs kodeskanning (CodeQL) er gjennomgått. De er falske alarmer: de «ukontrollerte» stiene kommer fra dine egne innstillinger, miljøvariabler, tester og byggeskript, og programmer startes alltid uten et skall. Det ene som var verdt å styrke, er rettet: plasseringen av AppImage på Linux stoles det bare på hvis den virkelig peker på en `.AppImage`-fil.
- **Tester:** 6 nye tester for nedlastingen av oppdateringer (feil kontrollsum, fremmede verter, omdirigeringer, utrygge filnavn).

## [0.8.3] – 2026-12-19

### Lagt til – Idlemålet «pris per time»
- **Nytt mål per spill:** i stedet for ett fast spilletidsmål kan hvert spill kjøre til prisen per time når et mål (Innstillinger › Mål). Standardmål 0,00 €: spillet kjører til pris ÷ timer avrundes til 0,00 € (under 0,005 €), f.eks. 0,49 € → 98 t, 1,79 € → 358 t. En valgfri øvre grense hindrer at dyre spill trenger tusenvis av timer. Gratisspill og spill uten pris utelates.
- **Fire priskilder:** vanlig Steam-pris (standard), nåværende pris med tilbud, laveste Steam-pris noensinne (IsThereAnyDeal, trenger din egen gratis nøkkel; uten den brukes den vanlige prisen) eller bare dine egne priser. Butikkpriser kommer uten API-nøkkel og hurtigbufres et døgn i `prices_cache.json`.
- **Egne priser:** høyreklikk på et spill › *Sett min egen pris* eller importer en CSV (`AppID;price` eller `name;price`). En egen pris vinner alltid og lagres i `own_prices.json`, felles for begge appene. Oversikten viser målet til hvert spill (f.eks. 12,3 / 98).
- **Tester:** 8 nye tester (`test_price_target.py`), 384 totalt.

## [0.8.2] – 2026-12-19

### Sikkerhet – Sertifikater fra velprøvde biblioteker
- **Ikke lenger noen egen kryptografi:** nøkkelen og sertifikatet til telefonfjernkontrollen lages nå av pakken `cryptography` (OpenSSL) i stedet for av vår egen kurvematematikk.
- **Ingenting endres for deg:** de samme filene, sammenkoblede telefoner virker videre, fingeravtrykket endres bare når et nytt sertifikat likevel er på tide.
- **Kjøring fra kildekoden:** `start.bat` / `start.sh` installerer `cryptography` av seg selv hvis den mangler; uten den kjører fjernkontrollen ukryptert og sier det i loggen.
- **Tester:** sertifikattestene er skrevet på nytt (kontrollert med OpenSSL), 376 totalt.

## [0.8.1] – 2026-12-19

### Endret – Smartere tidsanslag (ETA)
- **Gratispakker i etapper:** anslaget deler nå den åpne listen i forventede innløsninger og raske hopp (lært av kjøringene dine) og begynner fra Steams virkelige grense på omtrent 30 lisenser per 90 minutter (≈ 20 per time) i stedet for appens egen tellerinnstilling. Så går det over til den målte farten din; nye dager teller mer enn gamle.
- **Døgnrytme:** programmet lærer i hvilke timer det faktisk kjører. Sluttiden er nå en virkelig kalenderdato i stedet for «hvis PC-en aldri sover».
- **Forklart når du peker:** hold musen over et ETA-kort for å se hver etappe: åpne pakker, forventede innløsninger og hopp, målt fart, ren kjøretid, rytmen din og et realistisk spenn (fra – til).
- **Spilletid og Prestasjoner:** mens Gratispakker kjører, viser kortet også hvor lang tid det tar når spillene som fortsatt er på vei inn, regnes med. Prestasjoner lærer oppstartstiden og sekundene per prestasjon fra ferdige spill (en bitte liten lineær modell – ett kunstig nevron).
- **Felles læringsfil:** begge programmene leser og skriver nå den samme `eta_stats.json` (versjon 2) og beholder dataene til hverandre.
- **Tester:** 5 nye tester, 376 totalt.

## [0.8.0] – 2026-12-19

### Lagt til – Valgfri opprydding i biblioteket, smartere opprydding i gratislisenser
- **Rydd i samlingene (valgfritt):** en ny knapp i innstillingene bygger ekstra Steam-samlinger etter regler du krysser av: hovedsjanger i butikken, spilletid (aldri / under 1 t / 1–10 t / over 10 t), installert på denne PC-en, gratis lisenser / apper og 100 % prestasjoner. Som standard skjer ingenting. Dine egne samlinger og sorteringer røres aldri: appen skriver og fjerner bare samlinger den selv har laget (merket med et prefiks i navnet). Steam må være lukket, hver skriving lager en sikkerhetskopi først, og *Gjenopprett sikkerhetskopi* legger den tilbake.
- **Oppryddingen i gratislisenser vet hva en pakke er:** ny kolonne *Type* (spill, demo, DLC, programvare, annet) og kolonnen *Prestasjoner*, lest fra Steam-butikken og hurtigbufret i 30 dager, pluss et typefilter, f.eks. bare *Demo*.
- **Spill med prestasjoner er beskyttet:** *Beskytt spill med prestasjoner* er på som standard. Slike lisenser er grået ut, kan ikke velges og utelates fra en fjerning, så gratisspill med prestasjoner blir mens demoer kan gå.
- **Tester:** 12 nye tester (`test_collections_tidy.py, test_license_cleanup.py`), 371 totalt.

## [0.7.9] – 2026-12-19

### Rettet – Timene til spill som kjører, ble vist for høyt
- **Timene til spill som kjører:** mens et spill idlet, la oversikten hele kjøretiden oppå tallet fra Steam. Men biblioteket oppdateres med noen minutters mellomrom, og tallet fra Steam inneholder allerede en del av kjøringen – så den ble telt to ganger. Et spill viste f.eks. 30,8 / 26 t mens det egentlig hadde 25,9 t, og det så ut som om stoppet ved målet ikke virket. Selve stoppet var alltid riktig (hvert spill kjører bare til målet + 6 min). Nå viser listen *timer ved start + kjørt tid* (tallet fra Steam vinner bare når det er høyere).
- **Tester:** 3 nye tester (`test_live_hours.py`), 348 totalt.

## [0.7.8] – 2026-12-19

### Lagt til – Behandling av spillagringer
- **Spillagringer:** en ny knapp i innstillingene fører opp hvert spill med lagringer i Steam Cloud på denne PC-en (filer, størrelse, siste endring). Sikkerhetskopier utvalgte spill eller alle som ZIP-filer i en mappe du velger, behold de nyeste N per spill og gjenopprett hvilken som helst sikkerhetskopi. For å flytte lagringer til en annen PC kopierer du mappen med sikkerhetskopier, velger den der og gjenoppretter. Begge appene bruker samme ZIP-format.
- **Trygg gjenoppretting:** før hver gjenoppretting sikkerhetskopieres de nåværende filene først (disse sikkerhetskopiene ryddes aldri bort), filer som ikke er i sikkerhetskopien, får være i fred, utrygge stier i en ZIP avvises, og appen advarer når Steam fortsatt kjører.
- **Rettet:** knappen *Åpne* ved siden av datamappen viste teksten til diskplassknappen siden v0.7.6.
- **Tester:** 12 nye tester (`test_savegames.py`), 345 totalt.

## [0.7.7] – 2026-12-19

### Sikkerhet – Kryptert telefonfjernkontroll
- **HTTPS med PC-ens eget sertifikat:** telefonfjernkontrollen kjører nå kryptert (TLS). Programmet lager sitt eget sertifikat ved den første starten; begge programmene deler det (`remote_tls_cert.pem` ved siden av `config.json`).
- **Låst til sertifikatet:** QR-koden inneholder fingeravtrykket til sertifikatet. Telefonappen godtar bare det sertifikatet, så ingen på samme Wi-Fi kan lytte eller utgi seg for å være PC-en din. *Innstillinger → Telefonfjernkontroll* viser fingeravtrykket.
- **Nytt sertifikat – du velger:** *aldri*, *hver gang programmet starter* (standard) eller *hver X dager/uker*. Sammenkoblede telefoner overtar det nye av seg selv, sikret med en hemmelighet fra QR-koden – ingen ny skanning trengs.
- **Nettleser:** nettfjernkontrollen viser en advarsel én gang per sertifikat (laget selv, ikke av en utsteder); det er som forventet. Krypteringen kan slås av.
- **Tester:** 11 nye tester, 344 totalt.

## [0.7.6] – 2026-12-19

### Lagt til – Diskplass og installasjoner
- **Diskplass og installasjoner:** en ny knapp i innstillingene åpner et vindu med hver Steam-bibliotekmappe (ledig plass og en fyllingslinje), hvert installerte spill etter størrelse med datoen det sist ble spilt, og knappene *Åpne mappen* og *Avinstaller i Steam* (Steam står for avinstalleringen).
- **Rester:** shaderbuffer og Workshop-filer fra spill som ikke lenger er installert, pluss forlatte nedlastinger og midlertidige mapper, med størrelsene sine. Utvalgte rester går bare i papirkurven (Papirkurv i Windows, Papirkurv i macOS, papirkurven på Linux) – aldri slettet for godt, og aldri en spillmappe.
- **Tester:** 7 nye tester (`test_storage.py`), 333 totalt.

## [0.7.5] – 2026-12-19

### Lagt til – Ønskeliste og tilbudsalarm
- **Ønskeliste:** en ny knapp *Ønskeliste …* på fanen Gratispakker viser ønskelisten din på Steam med dagens priser, rabatter og når hvert tilbud slutter – største rabatt først. Dobbeltklikk åpner butikksiden.
- **Tilbudsalarm:** angi en minste rabatt (standard 50 %) og/eller en prisgrense og hvor ofte den skal kontrollere (timer, 0 = av). Nye tilbud skrives i loggen én gang per pris; når et tilbud slutter, glemmes spillet, så det neste tilbudet meldes igjen (`wishlist_alerts.json`). Virker uten innloggingen til Gratispakker – ønskelisten må være offentlig, eller en Web API-nøkkel må være lagt inn.
- **Tester:** 8 nye tester (`test_wishlist.py`), 326 totalt.

## [0.7.4] – 2026-12-19

### Lagt til – Løs inn mange Steam-nøkler på én gang
- **Løs inn nøkler:** en ny knapp *Løs inn nøkler …* på fanen Gratispakker åpner et vindu. Lim inn hvilken som helst tekst (en e-post, en buntside, en liste) – appen finner hver Steam-nøkkel i den og løser dem inn på kontoen din én etter én, med noen sekunders mellomrom, med innloggingen til Gratispakker.
- Hver nøkkel viser resultatet sitt (løst inn, allerede eid, ugyldig, allerede brukt, hovedspill mangler, regionlåst …). Når Steams timegrense er nådd, stopper appen, og resten *venter*. Historikkfilen `keys_redeemed.json` lagrer nøkler bare forkortet (`ABCDE-*****-*****`).
- **Tester:** 8 nye tester (`test_key_redeem.py`), 318 totalt.

## [0.7.3] – 2026-12-19

### Lagt til – Steams egen steamclient64.dll
- **Steams eget bibliotek:** i tillegg til et spills `steam_api64.dll` kan appen nå snakke med Steam gjennom Steam-klientens egen `steamclient64.dll` (slik Steam Achievement Manager gjør). Den passer alltid til Steam-versjonen din og trenger ikke noe installert spill i det hele tatt.
- *Automatisk* (standard) bruker fortsatt et spills `steam_api64.dll` og bytter bare til Steams eget bibliotek når ingen finnes. *Alltid Steams eget* (Innstillinger) bruker det hver gang.
- **Tester:** 8 nye tester (`test_steamclient.py`), 310 totalt.

## [0.7.2] – 2026-12-19

### Lagt til – Pause mens du spiller selv
- **Pause mens du spiller selv:** hvert 10. sekund ser appen etter hvilke Steam-apper som kjører (Windows-registeret, registry.vdf på Linux). Når et spill kjører som denne appen ikke har startet, tar Spilletid, Prestasjoner og kortinnsamlingen pause – spillene deres stopper, og de som ble avbrutt, går tilbake først i køen med tiden de allerede har kjørt.
- Når spillet ditt har vært lukket i omtrent 20 sekunder, fortsetter alt av seg selv. Verktøy som alltid kjører (Wallpaper Engine, SteamVR, redistribuerbare pakker, kjøremiljøer på Linux), teller ikke; legg til flere AppID-er under *Regnes ikke som spilling*. På som standard, kan slås av i innstillingene.
- **Tester:** 8 nye tester (`test_play_detect.py`), 302 totalt.

## [0.7.1] – 2026-12-19

### Lagt til – Samle samlekort
- **Samle samlekort:** en ny knapp *Samlekort* i Spilletid leser merkesiden din på steamcommunity.com (med innloggingen fra fanen Gratispakker) og fører opp hvert spill som fortsatt har kort igjen, færrest kort først.
- *Start innsamlingen* idler opptil N av disse spillene samtidig (standard 4), ser på merkesiden igjen med noen minutters mellomrom (standard 20), stopper spill uten flere kort og starter de neste til ingen kort er igjen. Utelukkede spill utelates; kortinnsamlingen deler Steams grense på 32 spill med de andre modusene.
- **Tester:** 10 nye tester (`test_card_farming.py`), 294 totalt.

## [0.7.0] – 2026-12-19

### Lagt til – Rydd i gratislisenser
- **Rydd i gratislisenser:** en ny knapp *Rydd i gratislisenser …* på fanen Gratispakker fører opp de gratis lisensene på Steam-kontoen din som Steam lar deg fjerne – den samme listen som Steam › Konto › Lisenser – med søk og filteret *bare dem denne appen har løst inn*.
- Velg rader, bekreft, og de fjernes én etter én med en kort pause. Ingenting fjernes av seg selv. Fjernede pakker løses ikke inn igjen av kjøringen i Gratispakker eller av vakten; å få en tilbake går bare mens den fortsatt er gratis.
- **Tester:** 6 nye tester (`test_license_cleanup.py`), 289 totalt.

## [0.6.9] – 2026-12-19

### Lagt til – Vakt for tidsbegrensede gaver
- **Vakt:** en ny rad på fanen Gratispakker spør Steam-butikken med noen timers mellomrom (du velger hvor mange, 0 = av) hvilke betalte spill som har 100 % rabatt akkurat nå – gratis å beholde – og løser inn de nye av seg selv mens appen er åpen. Free-to-play-titler utelates.
- Den respekterer aktiveringsgrensen din, hopper over det du eier, allerede har løst inn eller hoppet over, og melder bare funnene når automatisk innløsning er av eller du ikke er logget inn. *Kontroller nå* kjører den med en gang; raden viser den neste og den siste kontrollen. Av som standard; begge appene deler filen free_watch.json.
- **Tester:** 7 nye tester (`test_free_watch.py`), 283 totalt.

## [0.6.8] – 2026-12-19

### Lagt til – Naturlig opplåsing av prestasjoner
- **Lås opp naturlig:** en ny bryter i innstillingene låser opp de vanligste prestasjonene først – sortert etter hvor mange spillere i hele verden som har dem – så profilen din fylles slik den ville gjort hos en virkelig spiller, i stedet for i spillets interne rekkefølge.
- **Tilfeldige pauser:** ved siden av *Avstand* er det nå et *til*-felt. Når det er større enn avstanden, får hver pause mellom to prestasjoner en tilfeldig lengde imellom (f.eks. 5–30 minutter). Forhåndsvisningen og bekreftelsen sier det. Begge er av som standard; den gamle oppførselen er uendret.
- **Tester:** 4 nye tester (`test_natural_unlock.py`), 276 totalt.

## [0.6.7] – 2026-12-19

### Lagt til – Prestasjonsvisning for hvert spill (lås opp eller lås enkelte prestasjoner)
- **Høyreklikk på et spill → Vis prestasjoner:** et vindu fører opp hver prestasjon i det spillet med tilstanden, beskrivelsen, datoen du låste den opp, og hvor mange spillere i hele verden som har den. Søk og filteret *Alle / Låst opp / Låst* følger med. Tekstene kommer på språket til Steam-klienten din.
- **Lås opp eller lås igjen nøyaktig det du velger** – med en bekreftelse, lagret på Steam med en gang. Å låse igjen (som i Steam Achievement Manager) fjerner også opplåsingsdatoen. Beskyttede 🔒 prestasjoner (bare spillets server kan endre dem) utelates. De automatiske kjøringene rører fortsatt aldri prestasjoner på egen hånd.
- **Slik virker det:** arbeideren har to nye moduser, `--list-achievements` og `--unlock` / `--lock` med prestasjonsnavn; Steam viser spillet som kjørende i noen sekunder mens den leser eller lagrer.
- **Tester:** 8 nye tester (`test_achievement_view.py`), 272 totalt.

## [0.6.6] – 2026-12-19

### Lagt til – Gratispakker: bare gaver, demoer virkelig av
- **Bare gaver (−100 %):** et nytt filter utelater spill som alltid er gratis (free to play), og beholder bare tidsbegrensede gaver – dem du beholder for alltid når de er løst inn. Appen spør Steam-butikken rett før innløsningen (svarene hurtigbufres en uke i `appdetails_cache.json`).
- **Demoer virkelig av:** med *Demoer* slått av gjenkjennes nå også demoer som slipper gjennom søket til Steam, på butikkdetaljene sine og utelates. Begge filtrene skjuler bare pakker og lagres aldri som hopp, så alt kommer tilbake når du slår dem av.
- **Tester:** 5 nye tester (`test_cost_filter.py`), 264 totalt.

## [0.6.4] – 2026-12-19

### Sikkerhet – Informasjonskapslene fra Steam-innloggingen i Windows Legitimasjonsbehandling
- **Ikke flere informasjonskapsler i klartekst:** på Windows bor de to Steam-informasjonskapslene til Gratispakker (`sessionid`, `steamLoginSecure`) nå i Windows Legitimasjonsbehandling (*Kontrollpanel › Legitimasjonsbehandling › Windows-legitimasjon*, oppføringen `SteamIdleAutomation/FreePackagesCookies`), kryptert med Windows-innloggingen din. `config.json` beholder bare tomme felt, så en kopiert eller synkronisert datamappe har ikke lenger med seg Steam-innloggingen din.
- **Flyttet automatisk:** informasjonskapsler en eldre versjon har etterlatt i `config.json`, flyttes dit ved neste start og fjernes fra filen. Begge programmene deler oppføringen, så det holder å logge inn én gang. Å slå av *Lagre informasjonskapsler* sletter den. macOS og Linux beholder den gamle oppførselen foreløpig.
- **Tester:** 7 nye tester (`test_credstore.py`), 259 totalt.

## [0.6.3] – 2026-12-19

### Lagt til – Beskyttede prestasjoner og refusjonsvern
- **Beskyttede prestasjoner hoppes over:** noen prestasjoner kan bare gis av spillets egen server (Steam Achievement Manager kaller dem *protected*). Appen leser dem fra Steams lokale hurtigbuffer (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), prøver ikke lenger å låse dem opp og regner et spill som ferdig når bare beskyttede er igjen. Listen viser dem som `🔒 n`.
- **Refusjonsvern:** Steam refunderer et spill innen 14 dager etter kjøpet med mindre enn 2 timer spilt. Spill appen ser for første gang, får nå være i fred til 14 dager er gått eller 2 timer er nådd, så idlingen aldri spiser opp refusjonsfristen din. Appen husker når den først så hvert spill (`first_seen.json`, felles for begge programmene); ved den aller første starten regnes hvert spill som gammelt, så ingenting holdes tilbake. Gratis lisenser teller ikke, og å starte et spill for hånd virker fortsatt. Innstilling: *Refusjonsvern* (på), dager og timer kan stilles inn.
- **Tester:** 8 nye tester (`test_refund_protected.py`), 252 totalt.

## [0.6.2] – 2026-12-19

### Lagt til – Gratispakker: kontroller før innløsning
- **Eide spill rett fra Steam-kontoen din:** én forespørsel til Steam (`/dynamicstore/userdata`) fører opp hver app og pakke du eier, pluss ønskelisten og ignoreringslisten din. Pakker du allerede har, prøves ikke engang lenger. Innstilling: *Eid ifølge Steam-kontoen* (på).
- **Kontroll på forhånd:** før en innløsning spør appen Steam-butikken om pakken er en DLC eller et lydspor der du ikke eier hovedspillet, eller ikke har noen butikkside for kontoen din (regionlås, fjernet). De hoppes over med en gang og lagres med grunnen, så de koster ingen av de ~30 aktiveringene per 90 minutter. Svarene hurtigbufres en uke (`appdetails_cache.json`). Innstilling: *Kontroll på forhånd* (på).
- **Nye filtre:** *Utelat ignorerte spill* (på) og *Bare ønskelisten* (av). De skjuler bare pakker og lagres ikke som hopp, så alt kommer tilbake når du slår dem av.
- **Tester:** 9 nye tester (`test_store_userdata.py`), 244 totalt.

## [0.6.1] – 2026-12-19

### Lagt til – Flyttbare utgaver for Linux og macOS
- **Linux AppImage:** hver utgivelse har nå `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` og `…-linux-arm64-Portable.AppImage` – én fil, `chmod +x`, dobbeltklikk. Ingenting installeres; `.tar.gz` og `.deb` er som før.
- **Flyttbar ZIP for macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` inneholder den samme ad hoc-signerte `SteamIdleAutomation.app` som `.dmg` pluss et kort *First Launch*-notat. Pakk ut, legg den hvor du vil, start den (første gang: høyreklikk → *Åpne*).
- **Datamappen ved siden av AppImage:** en AppImage kjører fra en midlertidig mappe som endrer seg ved hver start. Programmet bruker nå mappen der `.AppImage`-filen ligger, som sin egen mappe, så *Datamappe → Ved siden av programmet* og en `libsteam_api.so` lagt ved siden av den virker.
- **Kontrollert i hver pull request:** en ny kontroll bygger og prøver AppImage (x86_64 + ARM64) og ZIP-filen for macOS. 4 nye tester (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Rettet – Gratispakker: Steams virkelige grense og tydelige feilmeldinger
- **Ingen innloggingsløkke lenger:** HTTP 403 fra Steam betyr nå *denne pakken er sperret for kontoen din* (regionlås eller tatt ut), ikke *logget av*. Før fikk en enkelt slik pakke (f.eks. SubID 105502) appen til å fornye innloggingen tusenvis av ganger. En nødbrems stopper også samlebåndet etter 3 fornyelser av økten innen 10 minutter.
- **Steams virkelige grense:** omtrent 30 gratis lisenser per 90 minutter, ikke 50 per time. Appen teller sine egne aktiveringer (felles for begge programmene) og tar pause av seg selv før Steam sier nei. Innstillinger: *Steam-grensen: maks. aktiveringer* og *per (min)*, 0 = av, kan stilles inn fritt. Nye installasjoner begynner med 30 / 90; installasjoner som finnes, beholder 50 / 60 til du endrer det.
- **Alle 84 resultatkodene til Steam:** hvert svar sorteres først etter nummeret sitt (eid, grense, hovedspill mangler, ikke tilgjengelig, midlertidig, konto), og merknadskolonnen viser meldingen fra Steam på appens språk – ord for ord når Steam sender en feilside. Pakker som krever et hovedspill eller er regionlåst, hoppes over med en gang i stedet for å prøves igjen.
- **Mindre logg:** over 10 MB får loggfilen navnet `.1` (høyst 3 gamle filer beholdes).
- **Loggrenser etter eget valg (fanen Logg):** del loggen ved hvilken som helst størrelse eller aldri, behold så mange gamle deler du vil (0 = alle, den eldste ryker først). Et hint forklarer at uten deling slettes ingenting automatisk, og at bare «Tøm filen» frigjør plass. «Tøm filen» fjerner nå også de gamle delene; loggnivået er flyttet fra Innstillinger til fanen Logg.
- **Tester:** 21 nye tester (`test_claim_limits.py`), 231 totalt.

## [0.5.9] – 2026-12-18

### Lagt til – et søkefelt i hver kolonne
- **Søk per kolonne:** hver tabell har nå en rad med søkefelt rett ved kolonneoverskriftene – skriv i *Navn*, *AppID*, *Spilletid*, *Status* … og bare rader som passer, blir igjen. Flere felt virker sammen.
- **Et lite søkespråk:** vanlig tekst (store og små bokstaver og ordrekkefølgen spiller ingen rolle), `!demo` skjuler treff, `>20`, `<5`, `>=`, `<=`, `=` og `5..10` sammenligner det første tallet i cellen (timer, %, prestasjoner), `a | b` finner begge. *Esc* tømmer et felt; aktive felt er fremhevet.
- **Hvor:** bibliotektabellen (⏱ Spilletid / 🏆 Prestasjoner) og tabellen 🎁 Gratispakker. Spill som kjører, oppdateres videre mens et filter er satt; kolonnen *#* beholder plassen i hele listen.
- **Tester:** 10 nye tester (`test_column_filter.py`), 209 totalt.

## [0.5.8] – 2026-12-18

### Lagt til – Kombinert installasjonsprogram for Windows
- **Ett installasjonsprogram for begge programmene:** det nye `SteamIdleAutomation-v…-Combo-Setup.exe` installerer Python/Tkinter og Flutter/Dart i én omgang. Hvert program får fortsatt sitt eget navn, sin egen mappe, oppføring i Start-menyen, avinstallerer og oppdateringskontroll – det kombinerte installasjonsprogrammet kjører bare de to vanlige etter hverandre, i stillhet.
- **Også oppdatereren:** startet på nytt oppdaterer det programmene som allerede er installert, i mappen de har, og for de samme brukerne. Siden *Klar* viser hva som skjer, f.eks. *oppdater 0.5.7 → 0.5.8* eller *ny installasjon*.
- **Velg:** begge er krysset av; fjern krysset for det du ikke vil ha. Ikoner på skrivebordet og *Start etter installeringen* er valgfrie.
- **Hvert installasjonsprogram er også oppdatereren:** installasjonsprogrammene for Python/Tkinter og Flutter/Dart merker nå en installasjon som finnes, og spør bare om det som trengs – ingen sider for lisens, mappe, Start-meny eller oppgaver igjen. De beholder mappen, snarveiene og installasjonsmåten, lukker programmet som kjører, og viser *Oppdater 0.5.7 → 0.5.8* før de oppdaterer på stedet. Innstillinger og fremdrift blir.
- **Kontrollert i hver pull request:** en Windows-test bygger det kombinerte installasjonsprogrammet med stedfortredere, kjører det to ganger (installering, oppdatering) og kontrollerer at det finnes to atskilte programmer i to mapper.

## [0.5.7] – 2026-12-18

### Lagt til – Telefonfjernkontroll
- **Styr fra telefonen:** *Innstillinger → Telefonfjernkontroll*. Slå den på, skann QR-koden, og nettleseren på telefonen viser oversikten: fremdrift, gjenværende tid, spill som kjører, og start/stopp for ⏱ Spilletid, 🏆 Prestasjoner og 🎁 Gratispakker.
- **Som en app på startskjermen:** iPhone *Del → Legg til på Hjem-skjerm*, Android *Installer app*. Mørkt Steam-utseende, engelsk og tysk.
- **Lister og enkelte spill:** Spilletid, Prestasjoner og Gratispakker med søk og filtre; start eller stopp ett spill med et trykk; endre antall spill samtidig; les loggen.
- **Varsler:** kjøring startet, ferdig eller stoppet, et spill nådde målet sitt, pakker lagt til.
- **Trygg:** av som standard. Hver forespørsel trenger tilkoblingskoden på 8 tegn; 10 feil koder låser den adressen i et minutt; *Ny kode* kobler fra alle telefoner. Prestasjoner starter bare etter en bekreftelse på telefonen. På farten: Tailscale.
- **Én fjernkontroll for begge programmene:** Python/Tkinter og Flutter/Dart leverer samme side og samme API.
- **Klar for en egen app:** et dokumentert API med versjoner (`docs/REMOTE_API.md`) med en liste over muligheter, en hendelsesstrøm til pushvarsler og et QR-format en app kan lese.
- **Tester:** 13 nye tester (`test_remote_server.py`), 191 totalt.

## [0.5.6] – 2026-12-18

### Rettet – Én liste i startrekkefølge og statusfaner for Prestasjoner
- **Ingen skjulte spill ved starten:** med et spilletidsmål er det bare Steams virkelige timer som avgjør hva som er ferdig. Spill som sto i `done.json` fra en tidligere kjøring, ble vist som åpne, men ble hoppet over i stillhet ved starten (for eksempel 30 spill på 25,x av 26 t).
- **Én liste, arbeidet gjennom ovenfra og ned:** i ⏱ Spilletid deler spill som kjører, venter og er åpne, én liste i den valgte rekkefølgen. Et spill som kjører, hopper ikke lenger opp i en blokk øverst; det står der timene plasserer det, og klatrer i sanntid.
- **Faner i Prestasjoner:** *Alle / Åpne / Ferdig / Kontrollert – beskyttet / Hoppet over* over tabellen, som fanene i Gratispakker. De erstatter det egne vinduet *Vis listen*.
- **Gratispakker:** lenken *Hoppet over* åpner fanen *Hoppet over* i stedet for et eget vindu; *Prøv avviste igjen* står ved siden av fanene.
- **Tester:** 178 totalt.

## [0.5.5] – 2026-12-18

### Lagt til og rettet – Rekkefølge i Spilletid og et pålitelig stopp ved målet
- **Rekkefølge for ⏱ Spilletid:** en ny boks *Rekkefølge* over tabellen: *Minst tid igjen først* (standard – spillene nærmest målet starter først), *Mest tid igjen først*, *navn A → Å / Å → A* og *tilfeldig* (med *Stokk om*). Den sorterer tabellen og startkøen på samme måte og lagres som `playtime_order`.
- **Spill som venter, vises i den virkelige startrekkefølgen:** tabellen førte dem opp etter navn, så de neste spillene så tilfeldige ut. Spillet som starter neste gang, står nå alltid øverst.
- **Nye spill holder rekkefølgen:** spill den automatiske oppdateringen finner, settes inn i den valgte rekkefølgen i stedet for å legges til slutt.
- **Aldri forbi målet:** spill som venter, får den ferske spilletiden sin ved hver oppdatering, så et spill som har fått spilletid et annet sted, ikke startes igjen med den gamle, for lange gjenværende tiden. Spill som allerede har nådd målet, tas ut og startes aldri.
- **Tester:** 12 nye tester (`test_playtime_order.py`), 175 totalt.

## [0.5.4] – 2026-12-18

### Rettet – hele biblioteket finnes igjen (over 1500 titler i stedet for ~600)
- **Nytt format på Steams hurtigbuffer:** nyere Steam-klienter har ikke lenger den lokale applisten i én fil (`appcache/appinfo.vdf`), men i 256 små filer (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Appen kjente ikke dette formatet, fant ingen lokale titler og viste bare det Steam Web API gir tilbake (omtrent 600 eide og spilte spill). Gratis lisenser, free-to-play-spill som ikke er spilt, verktøy og programvare fra den lokale Steam-klienten er tilbake.
- Eldre Steam-klienter med den ene filen virker fortsatt.
- **Tester:** 2 nye tester, 163 totalt.

## [0.5.3] – 2026-12-18

### Lagt til – eget program med eget navn, egen endringslogg og egen oppdateringskontroll
- **Tydelig navn overalt:** vindustittelen, *Apper og funksjoner* i Windows, Start-menyen og snarveien på skrivebordet heter nå *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Gamle snarveier med navnet *(Python)* erstattes ved oppdatering.
- **Egen endringslogg:** denne filen. Flutter/Dart-programmet har sin egen (`CHANGELOG-Flutter.md`).
- **Oppdateringskontroll:** ved start ser appen etter en nyere utgivelse og viser bare endringene i dette programmet. *Oppdater nå* laster ned og starter dets eget installasjonsprogram; flyttbare eksemplarer åpner nedlastingssiden. Innstillinger: *Se etter en nyere versjon ved start* og *Se etter oppdateringer nå*.
- **Nye filnavn:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tester:** 7 nye tester (`test_updater.py`), 161 totalt.

## [0.5.2] – 2026-12-16

### Rettet – rene Windows-pakker, ekte prestasjonstall og riktig versjonsnummer
- **Python og Flutter overskriver ikke lenger hverandre:** begge Windows-installasjonsprogrammene brukte samme AppId, mappe og snarveinavn, så å installere det ene erstattet det andre, og snarveien kunne starte feil app. Python-utgaven har nå sin egen AppId, mappe og snarvei *Steam Idle Automation (Python)*; Flutter-utgaven installeres som *Steam Idle Automation (Flutter)* og fjerner gamle Python-rester fra mappen sin.
- **Tydelige filnavn:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` og `…-Python-Portable.exe`.
- **Prestasjonstall lastes inn for hele biblioteket:** Flutter-appen spurte Steam én gang per spill (omtrent 1800 forespørsler på én gang); Steam strupet de fleste, og de spillene ble stående som *åpen (?)*. Den spør nå om 100 spill per forespørsel som Python-appen, prøver strupede forespørsler igjen med økende ventetid, og spill uten prestasjoner (dedikerte servere, verktøy) gjenkjennes som det.
- **Riktig versjon overalt:** vindustittelen og sidelinjen viste en fast *v2.2* / *v2.3*; versjonen kommer nå fra én konstant.
- **Tester:** 2 nye Flutter-tester (`ach_counts_test.dart`), 43 totalt.

## [0.5.0] – 2026-12-15

### Lagt til – Python-appen: listerekkefølge, statusfaner og klikkbare fliser for Gratispakker
- **Listerekkefølge** med de samme 8 valgene som Flutter-appen: prestasjoner (flest/færrest først), navn A–Å / Å–A, AppID (nyeste/eldste først), status og tilfeldig. Den sorterer bare om det som allerede er lastet inn – ingen ny butikkskanning.
- **Statusfaner** over tabellen Gratispakker: *Alle*, *Åpne*, *Lagt til* og *Hoppet over*, hver med antallet sitt.
- **Klikkbare fliser:** *Treff* viser alle, *Lagt til* hopper til dem som er lagt til, *Tid igjen* til de åpne.
- **Egen rekkefølge for butikkskanningen** (relevans, nyeste, beste anmeldelser) lagret som `free_store_sort_by`. Gamle innstillinger flytter med automatisk, så begge appene leser nå `free_sort_by` på samme måte (listerekkefølge).
- **Lagring beholder innstillingene til den andre appen:** Python-appen kaster ikke lenger nøkler bare Flutter-appen kjenner når den lagrer `config.json`.
- **Tester:** 8 nye tester (`test_free_view.py`), 154 Python-tester totalt.

## [0.4.1] – 2026-12-14

### Rettet
- **Klikk gjennom lukkeknappen på et maksimert vindu i Windows 10/11 med HiDPI og flere skjermer (`src/steam_idle/app.py`):**
  - Slo på **Per-Monitor V2 DPI Awareness** i Windows (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` med reserveløsning) før `tk.Tk()` opprettes, og skalerte vindusmål og radhøyder i tabeller rent med `get_ui_scale()`. Det fjerner feiltreffet i Windows 10/11 med blandet DPI, der et klikk på **X** øverst til høyre på et maksimert vindu kunne gå gjennom og lukke et maksimert vindu bak (f.eks. en nettleser), og gjør samtidig grensesnittet skarpt på 4K/HiDPI-skjermer.
  - La til en sperre mot dobbelt kall (`_closing`) og en `root.destroy()` utsatt med 50 ms i `on_close()`, så Windows alltid fullfører hendelsene `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` på vinduet vårt før det tas bort.

## [0.4.0] – 2026-12-14

### Lagt til og forbedret
- **Gratispakker → Spilletid og Prestasjoner i sanntid (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Hver pakke tråden **🎁 Gratispakker** løser inn — enten fra det løpende samlebåndet, en tidlig prøve under ventetiden eller innløsning av en enkelt pakke med høyreklikk — sendes nå **med en gang i sanntid (0 ms)** rett inn i `self.games` og både i oversiktstabellene, talltavlene og tidene til **⏱ Spilletid** og **🏆 Prestasjoner** (også når Spilletid/Prestasjoner står stille, uten å vente på en manuell innlasting eller hurtigbufferen til Steams Web API).
  - Kjørende planleggere for **⏱ Spilletid** og **🏆 Prestasjoner** får det nylig innløste spillet rett inn i køene sine (i den valgte rekkefølgen for Prestasjoner); planleggere i **⏸ Beredskap** våkner automatisk etter en kort pause på 2,5 s, så den lokale Steam-klienten har registrert den nye lisensen før `SteamAPI_Init`.
  - `_merge_live_library()` bevarer spill som nettopp er sendt inn i sanntid, når svarene fra Steams Web API henger etter, så et nylig innløst spill aldri blinker bort, og importer med bare SubID planlegger automatisk en avstemming av biblioteket i bakgrunnen.

## [0.3.9] – 2026-12-14

### Lagt til og forbedret
- **Mørk tittellinje i Windows 10/11 som forblir mørk uten fokus (`src/steam_idle/app.py`):**
  - Brukte DWM-attributtene til Windows (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) på hovedvinduet og hver dialog (`tk.Toplevel`), så den skarpe hvite linjen øverst er borte når vinduet mister fokus.
- **Rent valg i nedtrekkslister uten blå markering som henger igjen (`src/steam_idle/app.py`):**
  - Ga `selectbackground` / `selectforeground` i `TCombobox` samme stil som det mørke feltet og fjerner automatisk tekstmarkeringen etter `<<ComboboxSelected>>` i hver nedtrekksliste (rekkefølgen i Prestasjoner, sorteringen i Gratispakker, Innstillinger, loggnivå osv.).
- **Start og løs inn enkeltvis med høyreklikk i alle 3 modusene (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Spilletid:** høyreklikk på et spill → **▶ Idle dette spillet nå** (starter en kjøring med bare det spillet eller flytter det helt først i en aktiv spilletidskø gjennom `enqueue_games(..., front=True)`).
  - **🏆 Prestasjoner:** høyreklikk på et spill → **🏆 Lås opp prestasjonene i dette spillet nå** (starter med en gang eller flyttes først i en aktiv prestasjonskø).
  - **🎁 Gratispakker:** høyreklikk på en pakke → **➕ Løs inn denne pakken nå** (finner SubID ved behov, løser inn direkte i bakgrunnen, oppdaterer tabellen i sanntid og `claimed_free.json` og vekker Spilletid/Prestasjoner som kjører).

## [0.3.8] – 2026-12-14

### Lagt til – Første stabile utgivelse for flere systemer (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 og ARM64)
- **Full støtte for macOS Apple Silicon (ARM64) og Linux (x86_64 + ARM64):**
  - **Finner Steamworks på hvert system (`src/steam_idle/steamworks.py`):** finner og kontrollerer automatisk Steamworks-biblioteker som passer til operativsystemet og prosessoren — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (går rent ned i `.app`- og Unity-`.bundle`-trær) og **Linux** ELF64 (`x86_64` og `aarch64`) `libsteam_api.so`.
  - **Steam-mapper, konfigurasjon og opprydding på hvert system (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Finner Steam automatisk på **macOS** (`~/Library/Application Support/Steam`) og **Linux** (vanlig `~/.steam/steam`, `~/.local/share/Steam`, pluss installasjoner med **Flatpak** og **Snap**).
    - Konfigurasjonsstier slik hvert system bruker dem (`~/Library/Application Support/Steam Idle Automation` på macOS, `$XDG_CONFIG_HOME/steam-idle-automation` på Linux, `app_dir()` som kjenner `.app`-pakker på macOS).
    - Gjenkjenner Steam-klienten på hvert system (`pgrep`) og **starter Steam på nytt** på en skånsom måte på macOS (`Steam.app`) og Linux (vanlig og Flatpak).
    - Mininettleseren finnes nå også på macOS og Linux (Chromium/Chrome/Edge/Brave/Vivaldi), og gamle profiler ryddes trygt bort der.
  - **Finpuss av Tkinter-grensesnittet på macOS og Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Ekte høyreklikk på macOS (`<Button-2>` og `Ctrl+Click`), jevn rulling med styreflaten på macOS og med musehjulet på Linux X11 (`<Button-4>`/`<Button-5>`) overalt, skrifter som passer til systemet, PNG-vindusikoner (`root.iconphoto`), nøytrale `dll_missing`-meldinger og en kjørbar `start.sh` til start fra kildekoden.
- **Automatisert pakking for flere plattformer og CI på 4 systemer (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - En ikongenerator med bare standardbiblioteket lager `assets/icon.ico`, `assets/icon.png` (256×256) og Apples `assets/icon.icns` (16–512 px).
  - Hver utgivelse bygger, prøver og publiserer nå **8 filer** på 4 maskiner hos GitHub Actions (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` og `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc-signert `.app`-pakke + lenke til `Applications` + notat til første start)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (flyttbar + `install.sh` / `uninstall.sh` / `.desktop`) og `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (flyttbar + `install.sh` / `uninstall.sh` / `.desktop`) og `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP med kildekode og GHCR-pakke:** `steam-idle-automation-0.3.8.zip` og `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Rettet
- **Prestasjonstabellen og startkøen stemmer nå helt overens (ingenting hopper når du klikker på Start) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Før ble spill som allerede sto i `achievements_done.json` og fortsatt hadde serverbeskyttede prestasjoner eller DLC-prestasjoner igjen (f.eks. `244 / 1001`), vist som **`○ open`** øverst i tabellen **🏆 Prestasjoner** før du klikket på Start — og så hoppet over ved Start, så hele listen hoppet til helt andre spill og tilbake igjen ved Stopp.
  - De titlene får nå sin egen tydelige tilstand **`✔ checked (protected)`** (`ROW_CHECKED`) rett under de virkelig åpne titlene, så de åpne radene før Start stemmer helt med `select_achievement_games()` (i nøyaktig den valgte rekkefølgen) og aldri hopper ved start eller stopp, og talltavlen **Ferdig** viser nøyaktig det som er igjen.
- **Høyreklikkmeny i oversiktstabellen (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Et høyreklikk på et spill med **`✔ checked (protected)`** / **`✔ done`** i **🏆 Prestasjoner** tilbyr **↻ Se etter prestasjoner på nytt** (fjerner det fra `achievements_done.json` og setter det i køen med en gang hvis Prestasjoner kjører), ved siden av **🌐 Åpne siden i Steam-butikken** og **📋 Kopier AppID**.

## [0.3.6] – 2026-12-14

### Lagt til
- **Rekkefølgen for opplåsing og oversikt kan stilles inn (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Ny nedtrekksliste **Rekkefølge** rett over tabellen **🏆 Prestasjoner** (og i takt med den under **Innstillinger → Ekstra**), lagret som `achievements_order` i `config.json`, med **7 sorteringer**:
    - **📈 Fremdrift (nærmest 100 %)** *(standard)*
    - **🏆 Flest prestasjoner først (høy → lav)** — fra flest troféer per spill ned til færrest
    - **🏆 Færrest prestasjoner først (lav → høy)**
    - **🎯 Flest åpne prestasjoner først**
    - **🔤 Navn (A → Å)** og **🔤 Navn (Å → A)**
    - **🎲 Tilfeldig** — uendret ved oppdateringer, med en egen knapp **🔀 Stokk om** som lager en ny tilfeldig rekkefølge ved klikk
  - **Køen sorteres om i sanntid og stemmer med tabellen:** å endre rekkefølgen (eller klikke på **🔀 Stokk om**) oppdaterer med en gang oversiktstabellen, forhåndsvisningen av køen og en prestasjonskø som **kjører akkurat nå** (`Scheduler.reorder_pending`), uten å avbryte aktive spill; nylig innløste eller funne spill settes inn i den valgte rekkefølgen, og rader som venter, vises i nøyaktig den rekkefølgen de kjøres.

## [0.3.5] – 2026-12-14

### Rettet
- **Mislykkede tilfeldige prøver går straks tilbake til plassen sin (ingen grønne rader som henger igjen) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Før meldte tilfeldige prøver i `run_deep_sanity_probe()` `CLAIM_CLAIMING` (som festet pakken øverst i listen **🎁 Gratispakker** i grønt) og satte den aldri tilbake når prøven mislyktes, så avviste prøver hopet seg opp øverst i listen over flere ventetider.
  - Mislykkede tilfeldige prøver (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) og mislykkede prøver i bakgrunnen under ventetiden melder nå straks `"waiting"`, så hver avviste prøve går rett tilbake til sin opprinnelige plass (`○ Waiting`) uten å feste seg øverst.
  - Fjernet et kappløp mellom arbeideren og grensesnittet i `_upsert_free_row(..., update_state=False)`, så en `CLAIM_CLAIMING`-tegning i kø aldri kan overskrive en tilstand arbeideren allerede har satt tilbake til `"waiting"`, og ryddet bort gjenglemte tilstander `CLAIM_CHECKING` / `CLAIM_CLAIMING` ved ny start etter ventetiden eller når samlebåndet stoppes.
- **Tydeligere statusfarger i tabellen Gratispakker (`src/steam_idle/app.py`):**
  - **Varm ravgul (`#f0b429`)** brukes nå til forespørsler som pågår (`⏳ Checking…` / `▶ Adding…`), mens **grønt (`#a4d007`)** er forbeholdt pakker som **virkelig er lagt til** (`✔ Added`) — så prøver som pågår, ikke lenger ser ut som pakker som er lagt til.

## [0.3.4] – 2026-12-14

### Forbedret
- **Tilfeldig prøve fra hele katalogen mot klynger av 3 eller flere sperrede gratispakker (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Før innløseren går inn i en ventetid på 50/t etter 3 avslag på rad fra Steam (`HTTP 500`), prøver den nå opptil **2 nye tilfeldige pakker** fra **hele** resten av katalogen (en helt ny tilfeldig pakke ved hvert forsøk, aldri en som er prøvd før).
  - Lykkes en tilfeldig pakke (`CLAIM_OK`), er det 100 % bevist at Steam **ikke** har ventetid: alle 3 feilene på rad teller med en gang mot grensen på 3× for automatisk hopp, og innløsningen fortsetter uten en falsk ventetid — også når 3, 10 eller flere regionlåste eller aldersbegrensede pakker ligger rett etter hverandre øverst i katalogen (og også hvis den første tilfeldige prøven er uheldig og treffer enda en sperret).
  - De automatiske prøvene under ventetiden trekker også tilfeldig fra hele den ventende katalogen, så ingen klynge fremst kan forsinke at slutten på ventetiden oppdages.
- **Ryddigere innstillingsoversikt i `debug_log.py`:** finpusset det regulære uttrykket som sladder `sessionid=` / `steamLoginSecure=`, så rensede plassholdere som `free_sessionid=<set len=24>` ikke skrives om to ganger, mens hver ekte innloggingsverdi fortsatt sladdes.

## [0.3.3] – 2026-12-14

### Lagt til
- **Høyreklikkmeny for å hoppe over gratispakker for hånd (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Et høyreklikk på en rad i **🎁 Gratispakker** velger den med en gang og åpner en mørk meny i Steam-stil med **⏭ Hopp over pakken** (eller **↻ Angre hoppet** hvis den allerede er hoppet over), **🌐 Åpne siden i Steam-butikken** og **📋 Kopier AppID / SubID**.
  - **Virker i sanntid også under en aktiv ventetid:** en trådsikker mellomtilstand sender manuelle hopp rett inn i et samlebånd for Gratispakker som kjører, eller i prøveløkken under ventetiden, så en pakke som har satt seg fast, hoppes over ved neste prøve uten stopp eller ny start.
  - **Egen kategori «👤 Hoppet over for hånd» (`SKIP_CAT_MANUAL`):** lagret i `claimed_free.json`, vist riktig som *Hoppet over – for hånd* i hovedtabellen (også etter en omstart) og ført opp under sin egen kategori med egen farge og eget filter i den klikkbare detaljdialogen **`X skipped ↗`** (med **↻ Prøv valgte igjen** på ett klikk).

## [0.3.2] – 2026-12-14

### Forbedret
- **Alltid synlige, større rullefelt med høy kontrast for enorme kataloger (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Minst 10 % håndtak (`MIN_THUMB_FRACTION = 0.10`):** også med 25 000–100 000 rader eller flere i **🎁 Gratispakker** holder håndtaket i rullefeltet en romslig størrelse (~35–45 px høyt) i stedet for å krympe til en mikroskopisk stripe på 1–2 px, og følger samtidig hele listen lineært fra rad 1 til den aller siste.
  - **Permanent, bredere (~19 px) og med høy kontrast:** stålblått håndtak (`#5a84ab` med 3 gripestriper, lysere `#7cc7f4` / `#66c0f4` ved peking og draing) på et mørkt spor `#12161d` — glir aldri i ett med panelet og skjuler seg aldri av seg selv.
  - **Kuttes aldri av, noe sted:** loddrette rullefelt plasseres først (`side="right"`) i `VirtualTable`, Innstillinger, dialogen for hopp og dialogene for køen, og rullefeltet i fanen Logg, `ScrolledText`, som skjulte seg selv, er erstattet med den samme permanente `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Lagt til
- **Hopp automatisk over gratispakker som ikke kan løses inn eller er regionlåst, etter 3 bekreftede avslag (`src/steam_idle/freepackages.py`):**
  - Mislykkes en enkelt gratispakke for seg selv med en Steam-feil (f.eks. `HTTP 500` på grunn av en regional begrensning, en aldersgrense eller en ødelagt lisens) **3 ganger** (stilles inn med `Auto-skip after failures`, `0 = off` under **Innstillinger → Gratispakker**), hoppes den automatisk over og lagres i `claimed_free.json`, så den ikke lenger sperrer køen.
  - **100 % trygt ved ventetid:** avslag telles **bare** når en senere innløsning i samme kjøring lykkes (`CLAIM_OK`), noe som beviser at Steam ikke har en ventetid på 50/t — gyldige pakker som avslås sammen under en virkelig ventetid, hoppes aldri feilaktig over. Nye forsøk etter én feil flettes trygt inn mellom pakker som virker, og prøvene under ventetiden går forbi pakker som har mislyktes før, så ingen ødelagt pakke kan forsinke at slutten på ventetiden oppdages.
- **Klikkbar detaljdialog «Hoppet over ↗» under «Lagt til» (`src/steam_idle/app.py`):**
  - Et klikk på **`X skipped ↗`** rett under kortet **Lagt til** i **🎁 Gratispakker** åpner en oversikt med søk og kategorifilter som fører opp **hver** pakke som er hoppet over, med AppID/SubID, kategori (**✖ Avvist (3×)**, **🔒 Krever hovedspill**, **– Ingen gratis SubID**, **● Allerede eid**), nøyaktig årsak og tidspunkt.
  - Med **dobbeltklikk / `Enter`** for å åpne butikksiden til pakken på Steam, pluss knappene **↻ Prøv valgte igjen** og **↻ Prøv alle avviste igjen** på ett klikk.

## [0.3.0] – 2026-12-14

### Lagt til
- **Løpende feilsøkingslogg som kan stilles inn (`src/steam_idle/debug_log.py`):**
  - **Tre loggnivåer** å velge mellom under **Innstillinger → Ekstra** og rett i verktøylinjen på fanen **📜 Logg** (virker med en gang og lagres i `config.json`):
    - **Av (`off`):** skriver ingenting til disken i det hele tatt (ingen loggfil opprettes).
    - **Bare det viktige (`important`, standard):** noterer start og slutt på økter, endringer i innstillinger og lagring, innlasting av biblioteket, start/stopp/beredskap/oppsummeringer, advarsler, feil og uventede unntak.
    - **Alt (`all`):** full diagnose av hvert delsystem (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` butikk-HTTP/nye forsøk/429/SubID/innløsning/prøver under ventetiden, `cleanup`, unntakskrokene `crash`/`tk`).
  - **Én løpende fil med tomme linjer mellom øktene:** alle logger føyes til `steam_idle.log` (aldri overskrevet ved omstart); hver ny start setter inn **3 tomme linjer** og et tydelig øktbanner (versjon, PID, OS, Python, nivå, datamappe).
  - **Automatisk sladding av hemmeligheter:** Steam Web API-nøkler, `sessionid`, `steamLoginSecure` og rå Steam-tokener fjernes alltid (`<REDACTED>`) før noe skrives til disken eller vises i grensesnittet.
  - **Bedre verktøylinje på fanen 📜 Logg:** bytt nivå i sanntid, en valgfri avkrysningsboks **Vis feilsøkingsdetaljer her** (for å følge `[DEBUG/...]`-linjer i vinduet), filsti og størrelse i sanntid, pluss knappene **📄 Åpne loggfilen**, **📂 Åpne mappen**, **🧹 Tøm vinduet** og **🗑 Tøm filen**.

## [0.2.9] – 2026-12-14

### Rettet
- **Innfanging av informasjonskapsler i mininettleseren på Windows 11 med Microsoft Edge (`src/steam_idle/steam_login.py`):**
  - På Windows 11 startet kompatibilitetslaget i Edge en underprosess (`--edge-skip-compat-layer-relaunch`) og avsluttet den første prosessen etter ~0,3 s, så `capture_steam_login()` meldte «avbrutt» mens innloggingsvinduet fortsatt var åpent, og fanget aldri informasjonskapslene etter innloggingen.
  - Sender nå med `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` og `--no-service-autorun`, følger med på om mininettleseren lever gjennom CDP (`/json/list` og WebSocket) i stedet for å stole på den første prosessen, lukker den isolerte nettleseren pent gjennom CDP `Browser.close` (ingen foreldreløse prosesser igjen, og informasjonskapslene skrives ryddig), fjerner en gammel lås på `steam_login_profile` før start og åpner den vanlige startsiden til Steam-butikken i stedet for `/account/licenses/` før den lukker seg selv.

## [0.2.8] – 2026-12-14

### Lagt til
- **Innebygd mininettleser til Steam-innlogging og automatisk fornyelse av økten hver 24. time (`src/steam_idle/steam_login.py`):**
  - **Knappen `🌐 Steam Login` på ett klikk** rett i **🎁 Gratispakker** og under **Innstillinger → Gratispakker** – ikke lenger noen manuell leting etter `sessionid` og `steamLoginSecure` i utviklerverktøyene til nettleseren (F12)!
  - Åpner et rent mininettleservindu uten rammer (med Microsoft Edge som følger med Windows, eller Chrome/Brave) rett på den offisielle siden til Valve, `store.steampowered.com/login/`, med en isolert profil (`Documents\Steam Idle Automation\steam_login_profile`). Virker med passord, Steam Guard og QR-koden i Steams mobilapp; fanger og kontrollerer begge informasjonskapslene automatisk gjennom CDP, bare på localhost, og lukker mininettleseren av seg selv.
  - **Automatisk fornyelse av informasjonskapslene hver 24. time, også om natten:** når du krysser av for *«Husk meg»* hos Steam én gang i mininettleseren, fornyer Gratispakker utløpte `steamLoginSecure`-tokener stille i bakgrunnen (`--headless=new`) og kjører døgnet rundt uten avbrudd. Med knappen **✖ Slett innloggingsprofilen** i innstillingene logger du av ryddig når som helst.

## [0.2.7] – 2026-12-14

### Lagt til
- **Merking av hele raden og dobbeltklikk til Steam-butikken i alle oversiktstabellene (`VirtualTable`):**
  - Et klikk på en rad i **🎁 Gratispakker**, **⏱ Spilletid** eller **🏆 Prestasjoner** merker hele raden fra venstre til høyre (`#2e5c8a`), og merkingen blir på nøyaktig det spillet også under rulling og sortering i sanntid.
  - Et dobbeltklikk på en rad (eller `Enter`) åpner butikksiden til spillet eller pakken direkte i nettleseren din (`store.steampowered.com/app/<appid>/` eller `/sub/<subid>/`).

### Rettet
- **Krasj i arbeideren med `UnicodeEncodeError: 'charmap'` i den pakkede `.exe`-filen (`entry.py` og `worker.py`):** tvang frem UTF-8 med `errors="replace"` på `stdout`/`stderr`, la til en UTF-8-reserveløsning i `say()` og sikret starten av `--worker`, så prestasjonsnavn med ikke-latinske tegn eller emojier aldri mer utløser et unntaksvindu fra PyInstaller.
- **Gratispakkekatalogen dekkes 100 % (`29,082 / 29,082` i stedet for `20,704 / 29,082`):** byttet blaingen gjennom hele katalogen ved skanninger etter relevans / flest prestasjoner til Valves faste rekkefølge `Released_DESC` (så de ~15–35 % dublettene mellom sidene fra Steams skiftende relevansindeks faller bort), og oppgraderer automatisk ufullstendige gamle oppføringer i hurtigbufferen mens alle hurtigbufrede prestasjonstall beholdes.
- **Utløpt Steam-økt om natten blokkerer ikke, og `sessionid` fornyes automatisk:** før `claim_free_license` stopper med `CLAIM_AUTH_ERROR`, kontrollerer den nå `verify_session()` én gang til for å fornye roterte `sessionid`-informasjonskapsler eller utelukke forbigående forstyrrelser; utløper informasjonskapslene virkelig om natten (Steams grense på ~24 t), viser Gratispakker en advarsel i statusen i stedet for å fryse grensesnittet med en dialog, mens Spilletid og Prestasjoner kjører videre.

## [0.2.6] – 2026-12-14

### Rettet
- **Skanneren i Gratispakker stopper ikke lenger etter noen tusen oppføringer (`src/steam_idle/freepackages.py`):**
  - **Fortsetter tålmodig av seg selv etter `HTTP 429`, med nedtelling i sanntid:** Valves butikksøk bremser raske forespørsler etter ~20–30 sider i 1–3 minutter (noe som før gikk over grensen på 30 s ventetid og avbrøt skanningen). Skanneren lagrer nå hurtigbufferen med en gang, senker sidetempoet etter behov (`0.4 s` som utgangspunkt, skånsomt langsommere etter 429), venter automatisk ut Valves grense (`15 s → 30 s → 60 s …`) med nedtelling i statusen og fortsetter sømløst til 100 % er nådd (eller til en manuell pause).
  - **Takler nettverksfeil, `IncompleteRead` og tomme sider midt i katalogen:** fanger nå `http.client.HTTPException` (f.eks. `IncompleteRead`), prøver svar med `5xx`, tidsavbrudd eller avkortet JSON automatisk igjen, prøver tomme sider midt i katalogen på nytt i stedet for feilaktig å merke skanningen som ferdig for tidlig, og fanger ethvert uventet unntak fra skanningen, så en skanning aldri slutter i stillhet.

## [0.2.5] – 2026-12-14

### Lagt til
- **Automatisk oppdatering ved start og under kjøring + Beredskap for nye spill:**
  - **Ferskt bibliotek ved start:** et klikk på **▶ Start** i **⏱ Spilletid** eller **🏆 Prestasjoner** henter nå alltid det nyeste Steam-biblioteket ditt først (med oppdatert prestasjonsfremdrift for Prestasjoner), så nye spill er med med en gang.
  - **Jevnlig automatisk oppdatering i sanntid (`auto_refresh_minutes`, standard `3 min`, `0 = off`):** mens Spilletid eller Prestasjoner er aktiv eller i Beredskap, oppdateres biblioteket automatisk i bakgrunnen (med trygg sammenslåing, så fremdrift aldri telles dobbelt eller blinker bakover), og nye spill settes med en gang i køen til planleggerne som kjører.
  - **Gratispakker vekker med en gang:** når **🎁 Gratispakker** løser inn nye spill, vekker en dempet oppdatering i bakgrunnen automatisk **🏆 Prestasjoner** og **⏱ Spilletid**, så nye spill låses opp og idles uten avbrudd.
  - **Beredskap / pausemodus (`watch_for_new_games`, på som standard):** når Spilletid eller Prestasjoner er ferdig med alle åpne spill (eller starter med 0 åpne spill), blir den stående i **⏸ Beredskap** (ravgult merke øverst + nedtelling til neste kontroll) og venter på nye spill til du selv klikker på **■ Stopp**. **Last inn på nytt** virker nå også under kjøringer og i Beredskap.

## [0.2.4] – 2026-12-14

### Lagt til
- **Virtuelle tabeller for hele katalogen (`src/steam_idle/virtual_table.py`) – ALLE pakker kan rulles i 60 bilder per sekund:**
  - **🎁 Gratispakker:** den gamle grensen på 450 viste rader (`active`/`pending`/`done`) er helt fjernet. Hver eneste innlastede og importerte pakke (10 000–66 000 oppføringer eller flere) er nå i den rullbare listen – i rekkefølgen aktive → alle åpne/ventende → alle lagt til/hoppet over → alle allerede eide – med en ny nummerkolonne **`#`** og en visning av det synlige området i sanntid (`Rows 1–18 of 66,122`).
  - **⏱ Spilletid og 🏆 Prestasjoner:** oversiktstabellen for biblioteket bygger nå også på `VirtualTable`, så biblioteker med over 10 000 titler ruller jevnt uten hakking.
  - **Raskt hurtigbufret oppslag av hva du eier:** oppslagene i Steams lokale `packageinfo.vdf` hurtigbufres (30 s levetid, tømmes når biblioteket lastes inn på nytt), så strømmen av over 66 000 pakker i sanntid aldri stopper tråden til grensesnittet.

## [0.2.3] – 2026-12-14

### Lagt til
- **Tilpasset ETA i alle 3 modusene (`src/steam_idle/eta.py` + varig `eta_stats.json`):**
  - **⏱ Spilletid:** viser gjenværende varighet og forventet dato/klokkeslett for slutten (`I dag HH:MM`, `I morgen HH:MM`, ukedag eller dato) både på forhånd og i sanntid under kjøringen, med hensyn til de felles 32 plassene og den målte ekstratiden til arbeideren (eller `∞` i endeløs modus).
  - **🏆 Prestasjoner:** bruker de kjente tallene for åpne prestasjoner per spill + den innstilte avstanden + den lærte ekstratiden til Steam-klienten per spill og viser anslått varighet, sluttidspunkt, spill per time og nøyaktighetstrinn (`grovt` → `lærer` → `nøyaktig`).
  - **🎁 Gratispakker:** eget talltavlekort **Ferdig om (alle åpne)** med et grovt anslag med en gang ved start, vern mot utslag i de første 90 sekundene av vinduet på 50/t, og et anslag som nærmer seg den virkelige rytmen over timer og dager (empirisk Bayes), lagret i `Documents\Steam Idle Automation\eta_stats.json` (så ETA-en etter mer enn 2 dagers kjøring gjenspeiler den nøyaktige langtidsrytmen din, også etter omstarter), pluss en **skanne-ETA** i sanntid under `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Lagt til
- **Felles Steam-pulje på 32 plasser (`SteamSlotPool`) og helt uavhengig start / stopp:**
  - **⏱ Spilletid**, **🏆 Prestasjoner** og **🎁 Gratispakker** kan nå startes og stoppes helt uavhengig av hverandre – å stoppe én stopper ikke lenger de andre, og Spilletid + Prestasjoner kan kjøre samtidig og deler Valves harde grense på 32 prosesser uten at samme AppID kolliderer.
  - **Advarsel om 32 plasser** i sanntid både i innstillingene og i merket øverst så snart den samlede bruken når `32 / 32` (f.eks. `31 Spilletid + 1 Prestasjoner`), om at et virkelig spill du starter i tillegg på Steam, ikke får registrert spilletid.
- **Ubegrensede timer per omgang (`hours_per_game = 0`) og endeløs modus:**
  - Setter du **Maks. timer per omgang** til `0`, faller grensen per omgang bort, så bare **spilletidsmålet** gjelder (hvert spill kjører rett til målet + 6 min).
  - Setter du både **Maks. timer per omgang** og **spilletidsmålet** til `0`, idles det endeløst (`∞`) til du stopper, med en tydelig advarsel i innstillingene om at spillene ikke byttes automatisk.
- **Last inn ALLE gratispakker i sanntid + varig hurtigbuffer på disken (`Documents\Steam Idle Automation\free_cache.json`):**
  - Strømmer **alle** gratispakker som passer (ingen grense på 250!), i sider på 100, med prestasjonstall hentet i sanntid, synkende sortering rett i tabellen etter hvert som titler med flere prestasjoner kommer, hurtigbufferen fylt med en gang ved omstart eller filterbytte, og med pause/fortsett (`⚡ Load ALL` / `🔄 Rescan`).
  - Innløsningen går nå uten stans (`free_batch_size = 0` som standard) rett fra katalogen som sorteres i sanntid, mens nye sider strømmer inn; en samlet fremdriftslinje over alle pakker som passer, erstatter `Batch x/50`.

### Endret
- **Den gamle avkrysningsboksen «Lås opp prestasjoner» er fjernet fra Innstillinger → Ekstra:** idling av spilletid og opplåsing av prestasjoner er nå 100 % atskilt i hver sin visning i Oversikt.

## [0.2.1] – 2026-12-13

### Lagt til
- **Automatisk prøve under ventetiden (`free_cooldown_probe_enabled`, hvert 60. s som standard):**
  - Kan stilles inn under **Innstillinger → 🎁 Gratispakker – automatikk og ventetid**: prøver den første avviste pakken hvert N. sekund (standard 60 s) under Valves løpende ventetid på 50 per time. Blir plasser ledige tidligere (f.eks. fordi pakker ble lagt til tidligere i nettleseren eller på SteamDB), fortsetter innløsningen med en gang i stedet for å vente hele 61 minutter.
- **Ny start fra begynnelsen etter ventetiden, uten tap (`probe_cooldown_ready` og `rejected_items`):**
  - Hver pakke som ble avvist under eller rett før ventetiden (enten med en uttrykkelig grense eller med flere HTTP 500 på rad), beholdes og prøves på nytt fra plass 0 i synkende prestasjonsrekkefølge når ventetiden er over – ingen spill blir noen gang liggende igjen.

### Endret
- **🎁 Gratispakker flyttet inn i Oversikt som tredje visning (`⏱ Spilletid` | `🏆 Prestasjoner` | `🎁 Gratispakker`):**
  - Ryddigere navigasjon øverst (`Oversikt`, `Innstillinger`, `Logg`) og en slank, kompakt del med oversikt og søk/filtre for Gratispakker som gir mest mulig plass til tabellen med 6 kolonner i sanntid.
- **Innstillingene for nettøkt og automatikk er flyttet til Innstillinger:**
  - `sessionid` / `steamLoginSecure`, `✔ Test økten`, lagring av informasjonskapsler, grenser for porsjon/ventetid/avstand, intervallet for automatiske prøver og trinnene ligger nå ryddig under **Innstillinger**, ett klikk unna gjennom **⚙ Økt og trinn**.

## [0.2.0] – 2026-12-13

### Lagt til
- **Detaljert oversikt i sanntid på fanen 🎁 Gratispakker:**
  - Full oversiktstabell med 6 kolonner og fargekoder (`Spill / pakke`, `App / SubID`, `🏆 Prestasjoner`, `Kilde`, `Status`, `Detalj / årsak`) som oppdateres på stedet i sanntid (`○ Venter` → `⏳ Kontrollerer…` → `▶ Legger til…` → `✔ Lagt til` / `● Eid` / `⏸ Ventetid` / `– Hoppet over` / `✖ Feil`), med en fremdriftslinje for porsjonen og et tydelig banner med nedtelling til slutten på ventetiden.
- **🏆 Sortering med flest prestasjoner først (`achievements_desc`, standard for forvalg med prestasjoner):**
  - Henter nøyaktige prestasjonstall for gratispakker du ikke eier, på ~2 s (`IPlayerService/GetTopAchievementsForGames/v1` i grupper på 100 med API-nøkkel, eller parallelt den offentlige `GetGlobalAchievementPercentagesForApp/v2` uten nøkkel) og ordner kandidatene strengt synkende, så spillene med flest prestasjoner løses inn først.
- **Knappen ✔ Test økten og automatisk kontroll ved oppstart (`verify_session`):** bekrefter informasjonskapslene `sessionid` + `steamLoginSecure` mot `store.steampowered.com/account/licenses/`, viser navnet på den innloggede kontoen og fornyer `g_sessionID` automatisk.

### Rettet
- **Økten håndteres med CookieJar (retter omdirigeringsløkken med 302 som gjorde at alle butikksider ble hoppet over):** `SteamWebSession` bruker nå en ekte `http.cookiejar.CookieJar`, så Steams omdirigeringer med `Set-Cookie` lykkes rent, og hver free-to-play-butikkside gir sin nøyaktige `AddFreeLicense(subid)` når du er logget inn.
- **Nøyaktig gjenkjenning av Steams ventetid på 50 per time:** gjenkjenner HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, meldinger om grensen på engelsk og tysk og 3 avslag på rad (f.eks. HTTP 500) som ventetid – og begraver aldri begrensede eller mislykkede oppføringer for godt i `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Lagt til
- **Fanen 🎁 Gratispakker og automatikk (kjører uten stans i bakgrunnen – tar aldri pause som en nettleserfane):**
  - **Detaljert søk etter gratispakker i Steam-butikken, med filtre:**
    - Forvalg med 1 klikk: **📦 ALLE pakker** (~66k+), **🎮 Alle uten demoer** (~29k+), **🏆 Uten demoer + prestasjoner** (~10k+) og **🎯 Spill + prestasjoner** (~7,6k+).
    - Detaljerte avkrysningsbokser for typer (`Spill`, `Demoer`, `DLC-er`, `Programvare / verktøy`, `Lydspor`, `Modder`), egenskapsfiltre (`Bare med Steam-prestasjoner`, `Bare med samlekort`, `Hopp over det jeg allerede eier`), valgfritt søk på stikkord, sortering (`Relevans`, `Nyeste først`, `Best vurdert`) og en tabell med forhåndsvisning i sanntid.
  - **Import fra SteamDB / med SubID:** lim inn SubID-er eller skriptet fra `https://steamdb.info/freepackages/` – henter ut SubID-ene rent og hopper over pakker du allerede eier, direkte gjennom `appcache/packageinfo.vdf` (<10 ms).
  - **`AddFreeLicense`-innløser som kjenner grensen:** respekterer Valves grense på 50 gratispakker per time med porsjonsstørrelse (standard 45), ventetid (standard 61 min) og avstand mellom forespørsler som kan stilles inn, håndtering av HTTP 429 og lagring i `claimed_free.json`.
  - **Automatikk fra ende til annen:** kobler sømløst **1. Legg til gratispakker → 2. Last inn biblioteket på nytt → 3. Lås opp prestasjoner → 4. Idle spilletid** sammen, med det valgfrie **Uten stans**, som venter ut timegrensen i bakgrunnen og henter neste porsjon automatisk.
  - **Nettøkten hos Steam håndteres med personvernet først:** `sessionid` og `steamLoginSecure` blir som standard bare i RAM (aldri i loggen, aldri skrevet til `config.json` med mindre brukeren uttrykkelig slår på *Lagre informasjonskapsler*).

## [0.1.8] – 2026-12-13

### Lagt til
- **Automatisk opprydding av Steam-rester (`cleanup_steam_leftovers`, på som standard):**
  - Når en arbeider er ferdig med et spill som **ikke er installert** (ingen `appmanifest_<appid>.acf` i noe Steam-bibliotek), rydder appen automatisk bort den tomme mappen `steamapps/shadercache/<appid>` (0 filer) og den foreldreløse registernøkkelen `HKCU\Software\Valve\Steam\Apps\<appid>` som Steam har laget – virkelig installerte spill og hurtigbuffere som ikke er tomme, røres aldri.
- **Vedlikeholdsknapper for Steam på ett klikk i innstillingene:**
  - **🧹 Rydd Steam-rester nå** rydder bort tomme shaderbuffermapper og foreldreløse registernøkler som har hopet seg opp, i alle Steam-biblioteker.
  - **🔄 Start Steam på nytt** starter Steam-klienten pent på nytt (`steam.exe -shutdown` → ny start uten å logge av), så Steams misvisende «installert» i minnet forsvinner med en gang.
- Et tydelig tips (i oversikten, i innstillingene og i loggen etter en kjøring) forklarer at spill som ikke er installert, men midlertidig vises som «installert» i Steam, bruker 0 byte på disken og nullstilles med en gang Steam startes på nytt.

### Endret
- Arbeidere setter ikke lenger `SteamOverlayGameId`, så Steams spilloverlegg ikke kobler seg unødig på den usynlige bakgrunnsarbeideren.

## [0.1.7] – 2026-12-13

### Lagt til
- **API-nøkkel og SteamID64 er valgfrie (virker rett ut av esken uten oppsett):**
  - Uten en Steam Web API-nøkkel finner appen automatisk den aktive Steam-kontoen i `config/loginusers.vdf` (med `userdata/` som reserve), laster hele biblioteket rett fra hurtigbufferen til den lokale Steam-klienten og leser lokalt lagrede prestasjonstall fra `appcache/stats/*.bin` med en rask leser (<1 s for hundrevis av spill).
  - Er en API-nøkkel lagt inn, forblir den aktiv i **hybridmodus** (Steam Web API + lokal hurtigbuffer) for full spilletid fra skyen på tvers av alle enheter og 100 % komplette prestasjonstall på forhånd.
- Visningen **Aktiv modus** i sanntid og sammenligningsdialogen **ℹ️ Fordeler og ulemper** under **Innstillinger → Steam-konto (valgfritt)**, pluss en detaljert sammenligningstabell i `README.md`.

### Endret
- Den første starten tvinger ikke lenger frem fanen Innstillinger når ingen API-nøkkel er lagt inn – biblioteket lastes med en gang fra den lokale Steam-klienten.

## [0.1.6] – 2026-12-13

### Lagt til
- Egen innstilling **Spill samtidig (1–32)** for Prestasjoner (`achievements_max_parallel`, standard: **1**), helt uavhengig av grensen for samtidige spill i Spilletid.
- Forhåndsvisningen av tempoet i sanntid, bekreftelsesdialogen og kortet **Kjører nå** (`0 / 1` i Prestasjoner mot `0 / 30` i Spilletid) viser nå den egne grensen for Prestasjoner.

## [0.1.5] – 2026-12-13

### Rettet
- Et klikk på **Start** i oversikten **🏆 Prestasjoner** starter nå prestasjonsmodusen direkte (i stedet for å bytte tilbake til Spilletid), og teksten på knappen tilpasser seg automatisk (**▶ Start (Spilletid)** / **▶ Start (Prestasjoner)**).
- La til en forhåndsvisning i klartekst under **Innstillinger → Prestasjonstempo**, så `Maks. per spill (0 = alle)` mot `Avstand (sek.)` er klart med ett blikk.
- Idling av spilletid med prestasjoner slått på spør ikke lenger om statistikk for spill uten åpne prestasjoner, og serverbeskyttede prestasjoner holder ikke lenger spill uferdige for alltid.

## [0.1.4] – 2026-12-13

### Lagt til
- Komplett **prestasjonsoversikt** ved siden av spilletidsoversikten, byttes rett på fanen Oversikt (**⏱ Spilletid** | **🏆 Prestasjoner**):
  - Viser hver tittel i biblioteket ditt – spill som kjører først, så spill med åpne prestasjoner (nærmest 100 % først), ferdige spill (100 %), spill uten prestasjoner, utelukkede og bortfiltrerte titler – med `låst opp / totalt`, fremdriftslinje per spill og status.
  - Samlet fremdriftslinje for prestasjoner over alle spill med prestasjoner som teller, med både ferdige spill og det samlede tallet `låst opp / totalt`.
  - Laster automatisk inn prestasjonstall for hele biblioteket i bakgrunnen gjennom Steams gruppe-API (`IPlayerService/GetTopAchievementsForGames/v1/`), pluss tabell og fremdrift i sanntid etter hvert som hver prestasjon låses opp.
- **Vis listen** tilpasser seg nå den aktive visningen (enten spilletidskøen eller spill med åpne prestasjoner og antallet som gjenstår).

### Endret
- **🏆 Bare prestasjoner** hopper automatisk over spill som allerede har 100 % av prestasjonene (og spill med 0 prestasjoner) uten å starte unødige arbeidere, tar spill nærmest 100 % først og bytter oversikten til **🏆 Prestasjoner**.

## [0.1.3] – 2026-12-13

### Lagt til
- Innstillinger for prestasjonstempo (både for **Bare prestasjoner** og for idling av spilletid):
  - **Maks. per spill** (`--achievements-max`, `0 = all`): begrens hvor mange prestasjoner som låses opp per spill i én kjøring. Spill med låste prestasjoner igjen merkes ikke som ferdige i `achievements_done.json`, så neste kjøring fortsetter rent.
  - **Avstand (sek.)** (`--achievements-delay`, `0 = instant`): vent et valgt antall sekunder mellom hver prestasjon som låses opp, med et kall til `StoreStats()` etter hver enkelt, så Steam registrerer ulike tidspunkter mens Stopp fortsatt reagerer med en gang.
- Felles **datamappe** som kan velges i innstillingene (standard: `Documents\Steam Idle Automation` – felles for installasjonsprogrammet, den flyttbare `.exe`-filen og kjøring fra kildekoden), med valg mellom **Dokumenter (felles)**, **Ved siden av programmet (flyttbar)**, **AppData** og **Egen mappe…** og knappene **Bla gjennom…** og **Åpne**. `config.json` / `done.json` / `achievements_done.json` som finnes, importeres automatisk ved den første starten uten at originalene slettes.

### Endret
- Fanen Innstillinger kan nå rulles, så Lagre og Nullstill er innen rekkevidde på mindre skjermer eller med høy DPI-skalering i Windows.

## [0.1.2] – 2026-12-13

### Rettet
- Prestasjoner virker nå med `steam_api64.dll` fra SDK 1.35–1.49 som ikke eksporterer `SteamAPI_SteamUserStats_v011` eller `SteamUserStats()`: koden henter nå `ISteamUserStats` gjennom `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` med nøyaktig den ABI-versjonen som er funnet i DLL-ens eksporter (så funksjonstabellene alltid stemmer).
- `load_stats()` venter nå til brukerens prestasjonstilstand virkelig er mottatt fra Steam (ikke bare antallet i skjemaet), prøver `StoreStats()` én gang til etter å ha behandlet tilbakekall ved behov, og hopper over eldgamle DLL-er fra før 1.24 uten flate prestasjonseksporter i det automatiske DLL-søket.

## [0.1.1] – 2026-12-13

### Rettet
- Utgivelsesflyten for Windows kjører nå prøvene av de kjørbare filene med `python packaging/build.py --smoke-test` (`subprocess.run`) i stedet for PowerShell, så den flyttbare `.exe`-filen og installasjonsprogrammet pålitelig lastes opp til GitHub Releases.

## [0.1.0] – 2026-12-13

### Lagt til
- Leser biblioteket til den lokale Steam-klienten (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` og `userdata/<id>/config/localconfig.vdf`): finner gratis lisenser, spill med lite eller ingen spilletid og eide apper/verktøy som Steams Web API utelater, sammen med den virkelige lokale spilletiden og prestasjonsmerkene deres.
- Kjørbare Windows-filer klare til bruk – Python trenger ikke å installeres:
  - **Flyttbar** (`SteamIdleAutomation-v0.1.0-portable.exe`): én frittstående `.exe` som lagrer innstillinger, fremdrift og logger rett ved siden av seg selv.
  - **Installasjonsprogram** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup-installasjon med oppføring i Start-menyen, valgfri snarvei på skrivebordet, avinstallerer og ryddig lagring av brukerdata i `%APPDATA%\Steam Idle Automation`.
- Finner automatisk `steam_api64.dll` i de installerte Steam-spillene dine (helst en moderne 64-biters DLL med prestasjonsstøtte; en DLL du selv har lagt ved siden av programmet, går fortsatt foran).
- App-ikon (`assets/icon.ico`), lokalt byggeskript (`packaging/build.py`) og automatiske Windows-bygg i GitHub Actions.

### Endret
- Pakkede programfiler kjører bakgrunnsarbeidere med `--worker` i stedet for `python -m steam_idle.worker`.
- Oppsummeringen av biblioteket i loggen teller nå alle apper og verktøy som er funnet lokalt, ikke bare de installerte.

## [0.0.9] – 2026-12-13

### Lagt til
- Flere kilder: gratis lisenser (`include_free_sub`), titler Valve ikke har gjennomgått ennå, hver app, hvert verktøy og all programvare installert i en Steam-bibliotekmappe, og dine egne AppID-er.
- Filtre i oversikten: Spill, Gratis, Apper og verktøy, Egne AppID-er, pluss et navnesøk. Bare titler som slipper gjennom filtrene, idles.
- Knappen 🔄 Last inn på nytt; biblioteket lastes inn automatisk når vinduet åpnes.

### Endret
- Oversikten viser alltid hele biblioteket: type, timer (spilt / mål), fremdrift i prosent og status (kjører, venter, åpen, ferdig, utelukket, filtrert bort) for hver tittel. Titler som kjører, står først.
- Den samlede fremdriftslinjen dekker nå hele biblioteket (utelukkede og bortfiltrerte titler teller ikke).

### Rettet
- En feilmelding under innlasting av biblioteket kunne få vinduet til å krasje i stedet for å bli vist.

## [0.0.8] – 2026-12-13

### Lagt til
- Knappen «🏆 Bare prestasjoner»: låser opp alle prestasjoner i hvert spill som har noen, uten å idle spilletid. Hvert spill er åpent bare i noen sekunder, opptil det valgte antallet samtidig. Utelukkelseslisten gjelder fortsatt; spill uten prestasjoner hoppes over.
- Egen fremdriftsfil `achievements_done.json`; listen over ferdige viser de opplåste prestasjonene per spill, og loggen viser summen for kjøringen.
- Arbeidervalget `--achievements-only`.

## [0.0.7] – 2026-12-13

### Endret
- «Hopp over spill over» er nå **spilletidsmålet**: hvert spill kjører bare til det er så vidt forbi målet (+6 minutter slingringsmonn), f.eks. 12,5 t spilt og mål 13 t → kjører 0,6 t. «Timer per spill» er nå den øvre grensen for én kjøring.
- Køen begynner med spillene nærmest målet. Listevisningen viser hvor lenge hvert spill kommer til å kjøre, og anslaget for gjenværende tid bruker kjøretiden til hvert enkelt spill.
- Et spill som ble avbrutt av den øvre grensen, merkes ikke som ferdig, så neste kjøring fortsetter det.

## [0.0.6] – 2026-12-13

### Lagt til
- Oversikt i sanntid: tabell over spill som kjører, med status, kjørt tid, gjenværende tid og fremdriftslinje; kort for kjører, venter, ferdig og samlet gjenværende tid; samlet fremdriftslinje; listene «Neste» og «Ferdig i denne kjøringen».
- Moderne mørkt design med faner (Oversikt, Innstillinger, Logg).

### Endret
- Innstillingene er gruppert og forklart; feltet for test-AppID er tydelig merket som bare til Test-knappen, og oversikten sier at Start laster inn hele biblioteket automatisk.

## [0.0.5] – 2026-12-13

### Lagt til
- Grafisk grensesnitt (`start.bat`): felt for API-nøkkel (skjult), SteamID64, timer per spill, spill samtidig, spilletidsgrense, utelukkelsesliste, prestasjoner og språk; knappene Test, Vis listen, Start, Stopp og Nullstill ferdiglisten; logg og statuslinje i sanntid.
- Innlasting av biblioteket gjennom `IPlayerService/GetOwnedGames` med spilte free-to-play-spill, med tydelige meldinger ved feil nøkkel eller privat profil.
- Kø med opptil 32 spill samtidig som hopper over ferdige, utelukkede og lenge spilte spill; fremdriften lagres i `done.json`, innstillingene i `config.json`.
- Anslått samlet varighet i listevisningen.
- Alle spill avsluttes rent ved Stopp og når vinduet lukkes.
- Loggfilene `steam_idle.log` (grensesnitt) og `test_worker.log` (testskript).

## [0.0.4] – 2026-12-13

### Lagt til
- Bakgrunnsarbeideren `steam_idle.worker`: melder seg hos Steam under AppID-en til et spill gjennom `steam_api64.dll` (ctypes), kjører en fastsatt tid og avslutter rent.
- Støtte for ulike SDK-versjoner (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 og den gamle tilgangen; valgfri `RequestCurrentStats`).
- Valgfri opplåsing av alle prestasjoner (`--achievements`, av som standard).
- Stopp gjennom stoppfil, overvåking av foreldreprosessen eller Ctrl+C.
- `test_worker.bat`: test med dobbeltklikk, med AppID 480 (Spacewar) i 2 minutter.
- Automatiske tester med falske Steam-biblioteker og en testflyt.

## [0.0.3] – 2026-12-13

### Rettet
- Utgivelsesflyten henter nå koden med vanlig git, fordi `actions/checkout` ikke støtter SHA-256-repositorier.

## [0.0.2] – 2026-12-13

### Lagt til
- Prosjektets skjelett: README, MIT-lisens, `.gitignore`, endringslogg.
- Automatisk arbeidsflyt for utgivelser og pakker (GitHub Actions).
- Installasjonsveiledning og veikart.
- Oversettelser av README og endringslogg til 16 språk (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Lagt til
- Første innsending: repositoriet med README-filen sin.
