# Ændringslog – Steam Idle Automation (pc-app)

> 🌍 [English](../../CHANGELOG-Python.md) · Dansk

En version, der mangler her, indeholder ingen ændringer i dette program.

## [4.1.4] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Tilføjet – Demoer bliver udenfor og har deres eget flueben
- **Apps, værktøjer og demoer hver for sig:** alle steder, hvor de før blev valgt sammen, har hver nu sit eget flueben. Demoer er slået fra som standard, og en lille note dukker op, når noget slår dem til.
- **Et rigtigt tjek:** Steams egne data siger, hvad der er en demo, ikke navnet. Så længe demoer er slået fra, får ingen spilletid, uanset hvordan den ville blive startet. Titler, Steam ikke placerer, venter også, og du ser, hvor mange der er.
- **Gratis pakker:** hver pakke tjekkes for demoer, før den tilføjes.
- **Test:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Rettet – Programmet fryser ikke længere
- **Ikke mere stilstand:** siden v4.0.0 kunne den levende knude og indlæsningen af spilbilleder vente på hinanden i det uendelige. Vinduet frøs, processoren kørte på næsten 100 %, og telefonappen troede, at pc’en var offline. Nu venter ingen af dem på den anden.
- **Slog du knuden fra på grund af det?** Du kan slå den til igen.
- **Test:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Tilføjet – Køb manglende kort: gør påbegyndte sæt færdige, og se, hvad det giver til dit Steam-niveau
- **Først det, der er påbegyndt:** listen viser nu kun, hvad der mangler til det næste emblem i hvert sæt, så 22 kort pr. sæt bliver til en håndfuld. Beregningen op til det valgte emblemniveau er ét tryk væk.
- **Sortér, som du vil:** færrest manglende kort, billigst, mest spillet eller efter navn, nu også på telefonen.
- **Hvad det giver:** siden siger, hvor mange emblemer og cirka hvor mange penge det næste Steam-niveau kræver, og hvor mange XP alle åbne sæt giver tilsammen. Komplette sæt og kort, der stadig kan falde gratis, tælles for sig.
- **Test:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Tilføjet – Levende knude på oversigten
- **Ét blik viser, hvad der kører:** hvert spil i gang er et lyspunkt, der vandrer langs ståltrådene, orange for timer og blåt for præstationer. Et grønt punkt er på vej, mens gratispakker bliver tilføjet. Så længe noget kører, gynger selve knuden i rummet; kører intet, står den stille som koldt stål og bruger ingen regnekraft.
- **Nyt som lys:** hver ny præstation sender en blå lysring gennem hele knuden, hver ny gratispakke en grøn.
- **Du vælger:** i indstillingerne under „Design“ kan knuden bevæge sig, stå stille eller være slået fra. I et lille vindue rykker den ind i feltet „Kører nu“, så listen ikke mister en eneste række.
- **Test:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Rettet – Køb manglende kort: pc’en læser priserne på alle sæt
- **Alle, ikke kun de første ti:** pc’en læser nu lidt efter lidt priserne på alle sæt, der passer, uanset om telefonen er åben. Den spørger langsomt nok til Steam, så en lang liste tager nogle timer. Efter en genstart fortsætter den, hvor den slap.
- **En gammel pris bliver stående med dato:** før forsvandt den efter seks timer og blev til „pris ukendt“ igen. Kurven fyldes stadig aldrig efter gamle priser; pc’en spørger først Steam igen.
- **Du kan se, hvor langt den er:** pc og telefon viser for eksempel „120 af 507“ og siger, hvorfor en pris stadig mangler.
- **Test:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Rettet – Vinduet forbliver inden for rækkevidde, når skærme slukkes og tændes
- **Tilbage på sin plads:** Når skærme slukkes eller tændes, kaster Windows rundt med vinduet. Cirka tre sekunder efter at der er faldet ro på, sætter programmet det tilbage, hvor det var, på den samme skærm.
- **Titellinjen bliver på skærmen:** Nogle sider gjorde vinduet højere end skærmen, og det voksede opad, indtil ingen kunne nå titellinjen længere. Det kan ingen side nu.
- **F11 holdt nede tæller én gang:** Før skiftede den op til 31 gange i sekundet mellem fuld skærm og vindue, og proceslinjen blinkede med.
- **Test:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Tilføjet – Tolv små ting fra det gamle vindue er tilbage
- **Den spørger, før det gør ondt:** »Ryd loginprofil« spørger nu først. Og hvis du sletter Steam-kataloget, siger spørgsmålet på forhånd, at det tager cirka en halv time at indlæse det igen.
- **Den siger til:** Hvis indstillingerne ikke kan gemmes, bliver en besked stående, til det lykkes, og programmet prøver igen hvert minut. Loggen siger nu, hvornår en kørsel går i standby, og hvorfor en start stadig venter på priser eller gennemspilningstider.
- **Gratispakker:** Slå »Brug søgningen i Steam-butikken« fra under »Typer«, og kun din indsatte SteamDB-liste arbejdes igennem. Under listen ser du, hvilke rækker der er på skærmen.
- **Forklaringer og en tast:** Der er igen tip på startknapperne, ved sikkerhedskopier, i Butikssøgning og over ikonet ved uret. Delete-tasten fjerner et spil fra en spilleliste, og loggen noterer igen flere ændringer.
- **Test:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Tilføjet – Du bestemmer, hvor mange tilfældige pakker der tjekkes efter et afslag
- **Tilfældige pakker, der tjekkes efter et afslag:** Efter et afslag afgør 1, 2, 3, 5 eller 10 tilfældige pakker sagen, eller så mange, som det kræver, indtil en virker. Det begynder med 2. Du finder det under Indstillinger › Gratispakker.
- **Én kontakt i stedet for tre:** »Indtil en virker« bliver også ved med at prøve i pausen, med længere og længere mellemrum fra 1 til 10 minutter og altid med en anden pakke. Det erstatter den gamle test i ventetiden, dens interval og den automatiske overspringning efter fejl.
- **Test:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Rettet – Én afvist pakke holder ikke længere alle de andre gratispakker tilbage
- **Køen bevæger sig igen:** Hvis Steam afviste en pakke, spurgte programmet en gang til om grunden, landede på en loginside og tog det for Steams aktiveringsgrænse. Nu gælder Steams første svar. Efter et afslag afgør to tilfældige pakker sagen: Hvis en går igennem, droppes kun den afviste pakke; hvis ikke, holder programmet pause. Hvert tjek trækker nogle andre.
- **Steams egne ord er tilbage:** Pakken viser, hvad Steam virkelig sagde. Hvis basisproduktet mangler, flyttes pakken med det samme til »Sprunget over«, uden en pause.
- **Test:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Rettet – Fuld skærm har en synlig vej ud, og en anden start åbner ikke et andet program
- **En dør med håndtag:** Efter F11 skiftede maksimeringsknappen kun mellem fuld skærm og maksimeret. Nu viser titellinjen »Forlad fuld skærm«. Esc, et dobbeltklik, maksimeringsknappen og træk i titellinjen fører også ud, tilbage til størrelsen fra før.
- **Én er nok:** Hvis programmet allerede kører, bringer endnu en start dets vindue frem i stedet for at åbne et andet program, der starter de samme spil én gang til. Hvis det er ved at lukke, venter det nye. Loggen siger nu, hvem der startede det, og hvordan vinduet ændrer sig.
- **Skrumper ikke mere:** Et vindue, der blev lukket, mens det var maksimeret, mistede cirka 16 pixels ved hver start. Nu beholder det sin størrelse.
- **Test:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Ændret – Hver liste fylder vinduet, uanset dets størrelse
- **Ingen død plads mere:** Hver stor liste går nu ned til den nederste kant, i Spilletid, Præstationer, Gratispakker og på alle andre sider, i enhver vinduesstørrelse. Hidtil bestemte den fyldigste side højden for de andre, og under dem lå jorden brak.
- **Zoomen bliver indenfor:** Større eller mindre ændrer kun rækker, tekst og billeder. Listens ramme flytter sig ikke. Rækker skæres stadig aldrig midt over.
- **Tre valgmuligheder færre:** Samme højde, hvilke lister der deler den, og et fast antal rækker er væk. Gamle værdier i dine indstillinger gør ikke længere noget.
- **Test:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Rettet – Tavse opdateringer beholder skrivebordsgenvejen, og en mislykket installation siger det
- **Dit skrivebord bliver, som det er:** Når Windows-installationsprogrammet kører uden vindue, for eksempel fra et script eller en pakkehåndtering, sletter en opdatering ikke længere skrivebordsgenvejen. En, du selv har slettet, kommer heller ikke tilbage. Opdateringer inde fra programmet har aldrig haft denne fejl.
- **En fejl kaldes en fejl:** Hvis installationen ikke lykkes, slutter Windows-installationsprogrammet uden vindue nu med en fejlkode i stedet for at melde succes. Installationsvinduet på Linux gør det samme.

- **Test:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Tilføjet – Skrifttypeterningen: en ny skrifttype med få minutters, timers, dages, ugers eller måneders mellemrum
- **En overraskelse efter tidsplan:** Med »Skift skrifttype tilfældigt« under »Skrifttyper« trækker vinduet en ny skrifttype hvert 20. minut, hver 3. dag eller én gang om måneden, som du vil. Det er slået fra, indtil du slår det til.
- **Dine regler:** Vælg, hvilke skrifttyper der er med (medfølgende, favoritter, dem på denne pc eller alle), hvilke slags, og om alt skifter, kun overskrifterne eller hver del for sig. Ingen skrifttype kommer to gange, før alle har været på tur.
- **Altid en vej tilbage:** »Giv mig min skrifttype tilbage« i noten, i bakkemenuen eller Ctrl+Shift+F bringer straks din egen skrifttype tilbage. De knapper er altid skrevet med den sædvanlige skrifttype, selv hvis terningen slog hieroglyffer.
- **Den er ikke i vejen:** Kun skrifttyper, der kan skrive dit sprog, er med, intet hentes fra internettet, og et skift venter, mens du skriver, ruller eller svarer på et spørgsmål. Idlingen mærker intet til det.
- **Prøv skrifttyper med din egen tekst:** Under »Skrifttyper« kan din prøvetekst vises i hver række på listen (»Også på listen«), med færdige prøver til bogstaver og tegn, der ligner hinanden, som 0 og O. Markér de bedste med en stjerne.
- **Deres egne sider:** Indstillingerne slutter nu med »Skrifttyper« og derunder »Sprog«. Sprog hentes og fjernes direkte dér, uden endnu et vindue, og dialekter får deres egen liste.

- **Test:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Tilføjet – Sprog og skrifttyper bor kun i deres mapper
- **Læg den ind, så er den der:** Læg en sprogfil i `languages` eller en skrifttype i `fonts`, så kan du vælge den efter næste start. Slet den, og den er væk. Intet andet skal ændres.
- **At noget mangler, er intet drama:** Det, der er i stykker eller ikke er der, springes over uden et ord, kun loggen noterer det. Hvis det valgte sprog mangler, taler programmet engelsk, ellers et hvilket som helst sprog, det finder; hvis skrifttypen mangler, tager det standardskrifttypen. Det starter selv, når begge mapper er tomme.
- **Hver fil taler for sig selv:** En sprogfil siger selv sit navn, sin skriveretning og sit talformat. Den centrale liste er væk, så én fil kan ikke spænde ben for de andre.
- **Dine egne filer bliver:** Installationsprogram, opdateringer og hentning lader dem være i fred. Hvis du har ændret en af programmets sprogfiler, gemmes din version i datamappen, før en opdatering erstatter den.
- **Direkte til mappen:** »Administrer sprog« har den nye knap »Åbn mappe«. Sprogene står nu i alfabetisk rækkefølge med engelsk først.

- **Test:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Tilføjet – Browserudvidelse: markedsværdier på Steams sider
- **Hvad ting er værd:** I markedssøgningen og i dit lager viser et lille skilt på hver genstand, hvad du ville få for den efter gebyrer, og hvor mange du har. Værdierne kommer fra det, programmet allerede ved, så en fuld side koster ikke Steam et eneste spørgsmål. »≈« markerer en omtrentlig værdi fra listen over hele markedet.
- **Genstanden, hvis side er åben:** pris, hvad du får efter gebyrer, hvor mange du ejer, ændringen over 30 dage og et år, det seneste års spænd og salgene i de seneste 24 timer.
- **Dit lager:** Lagersiden viser, hvor mange genstande du har, og hvad de indbringer efter gebyrer.
- **Emblemer:** På et emblems side henter et klik, hvad de manglende kort til det næste og til det højeste niveau koster. Den næste knap åbner Steams egen købsside med de kort.
- **Kigger kun:** Udvidelsen køber, sælger eller bekræfter aldrig noget, det gør du på Steam. Hver del kan slås fra, og du vælger, hvilket beløb skiltene viser, og fra hvilket beløb de vises.

- **Test:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Rettet – Sprog bliver, mods på frakoblede drev går ikke tabt, programmer starter pålideligt
- **En sprogfil i stykker træder til side:** Programmet tager så den næste gode i stedet for at vise huller. Én download, der mislykkes, holder ikke længere de andre op, en fejl meldes én gang og ikke igen og igen, og når det sprog, der er på skærmen, fjernes, går vinduet ikke længere ned.
- **»Programmer til dine spil« går ikke i stå:** Ét program, der ikke vil starte, stopper ikke længere de andre, og et, der er ved at lukke, starter igen til næste spil. En tømt historik forbliver tom. På Linux starter genveje og enkle scripts også.
- **Et frakoblet drev er ikke en forsvinden:** »Workshop-mods« melder ikke længere dine mods som væk, blot fordi et drev mangler. Én mod, der ikke er plads til, eller som ikke kan læses, afslutter ikke længere kopieringen af resten.
- **»Skrifttyper« glemmer intet:** Skrifttyper med en apostrof i navnet virker, en skrifttype på et frakoblet drev forbliver valgt, og en fuld disk koster dig ikke længere listen over indlæste skrifttyper.
- **En fil i brug er kun i brug:** Hvis »Skammens bunke«, »Spildagbog«, »Steam-downloads« eller spilhistorikken et øjeblik ikke kan læse deres fil, lægger de ikke længere en ældre sikkerhedskopi i stedet. På Windows venter vinduet sjældnere, mens noget gemmes.

- **Test:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Tilføjet – Vælg din skrifttype: 60 følger med, over 1.800 flere efter behov
- **Hver del sin egen skrifttype:** Under »Udseende« → »Skrifttyper« vælger du, hvad tekst, overskrifter, lister og kode skrives med. Vinduet skifter med det samme, og ét klik bringer den sædvanlige skrifttype tilbage.
- **En liste, der klarer tusinder:** Hvert navn er skrevet med sin egen skrifttype, selv før du henter den. Søg og filtrér efter type, oprindelse og skriftsystem, og prøv din egen sætning i enhver størrelse.
- **Hent kun det, du kan lide:** 60 familier følger med programmet. Over 1.800 gratis fra Google Fonts kan hentes én ad gangen med »Hent«, altid kontrolleret og med deres licens.
- **Din egen samling:** Med »Egne mapper« viser du programmet dine skrifttypemapper. De læses kun, intet i dem ændres eller kopieres.
- **Ingen tomme kasser:** Det, en skrifttype ikke kan skrive, såsom arabisk, hindi eller japansk, skrives med en anden, der passer. Til 19 skriftsystemer følger små Noto-skrifttyper med, hvis dit system ingen har.

- **Test:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Rettet – Noter overskrives aldrig, og ingen launcher mister sine spil
- **Ingen overskriver din note:** Før »Spilnoter« gemmer, kigger den på, hvad der er i filen nu. Hvis en anden pc eller din telefon har ændret noten i mellemtiden, siger programmet det, og din tekst bliver i vinduet.
- **Lukket betyder gemt:** Et notevindue lukker først, når noten virkelig er gemt. En fil, der er i brug et øjeblik, eller en anden Steam-konto koster dig ikke længere teksten, og den havner aldrig hos den forkerte konto.
- **Påmindelser tæller rigtigt:** Slumretilstand og et ændret ur ødelægger ikke længere spilletiden, og en note, du har skrevet om, vises igen.
- **Én fil i stykker stopper ingen:** Hvis en launcher har en fil, der ikke kan læses, viser »Spil fra andre butikker« stadig alt fra dens andre filer og beholder resten fra sidste gang. Hidtil kunne alle spil fra den launcher mangle.
- **Kun nyheder er nyheder:** En launcher, der læses for første gang, en anden måde at sammenligne på eller en anden pc med den samme mappe giver ikke længere beskeder om spil, du har haft i årevis.
- **Skjult forbliver skjult:** Et skjult spil dukker ikke længere op i »Spil fra andre butikker«, når det kun kommer fra familiebiblioteket, eller dit bibliotek stadig indlæses. Timer vises med en decimal, så en halv time er ikke længere »0 t«.

- **Test:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Rettet – Steam Cloud kopieres virkelig, og spillertallene ved, hvad der er normalt
- **Kopierne kommer virkelig af sig selv:** Den, der åbnede »Gemte spil i Steam Cloud« med få dages mellemrum, udskød hele tiden den automatiske kopiering. Og efter en fejl, et stop eller programmets afslutning fortsætter den nu efter nogle timer eller ved næste start, ikke først flere dage senere.
- **Én side i stykker stopper ingen:** Hvis Steam ikke kan vise filerne for ét spil, kopieres alle de andre alligevel. Og hvis Steam bygger sin side om, påstår programmet ikke længere at have en fuldstændig kopi.
- **To konti, to mapper:** Hvis to konti på én pc ejer det samme spil, får hver sin egen mappe. Hidtil kunne den ene skubbe den andens gemte spil ud af de ældre versioner.
- **Mærkelige navne, dybe mapper:** Filer med specialtegn eller mellemrum i adressen kommer frem, og det gør meget lange stier på Windows også.
- **Ingen endeløs venten:** Et netværksdrev, der aldrig svarer, holder ikke længere pc'en tændt. Og et spil, du åbner, mens Steam stadig spørges, viser nu sine filer i stedet for en tom liste.
- **»Spillertal« lærer, selv når den sjældent kigger:** Med et kig hver femte dag eller sjældnere blev det normale tal aldrig kendt. Spil uden svar holder ikke længere alle de andre op, og et spil, der vågner fra nul, står øverst.
- **Slået fra betyder slået fra:** Hvis du slår »Spillertal« fra under et kig, slutter det straks. Store biblioteker stopper ikke længere vinduet, mens der gemmes, og intet går tabt, når du afslutter.

- **Test:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Rettet – Startparametre forbliver hele, adgangskoder forbliver skjulte, og ingen DLC udelades
- **Adgangskoder bliver på pc'en:** »Startparametre« skjuler dem nu også for telefonen, når de står i enkelte anførselstegn, efter et semikolon eller inde i en webadresse.
- **Tilføjelse tilføjer kun det, der mangler:** En skabelon med `-novid -nojoy` sætter ikke længere `-novid` dér to gange. Variabler som `PROTON_LOG=1` bliver allerforrest, ellers ville spillet ikke være startet.
- **Intet slettes ved en fejl:** Hvis du redigerer flere spil med forskellige startparametre og trykker OK på den tomme linje, bliver de alle, som de er. Når noget fjernes, røres spil, der aldrig har haft det, ikke længere.
- **Klar med det samme:** Startparametrene åbner også, før dit bibliotek er indlæst. Det, du ændrer i selve Steam, bemærkes, selv mens en anden ændring stadig venter.
- **»DLC'er til dine spil« på en server:** Uden vindue sagde siden altid, at der ikke var forbindelse til Steam. Nu viser den også dine DLC'er dér.
- **Hver DLC tæller:** Spil med mere end 500 DLC'er blev skåret af, Train Simulator har næsten 900. Og med tusinder af udsalg står vinduet ikke længere stille i sekunder.
- **Ingen falsk alarm:** Hvis du skifter butikkens land, meldes hver DLC ikke længere som et nyt tilbud. En valgmulighed, du ændrer under et kig, glemmes ikke længere.

- **Test:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Rettet – Idlingen kommer altid tilbage efter en download, og »Stop alt« når hvert spørgsmål til Steam
- **At vige pladsen slutter altid:** Hvis en Steam-mappe holdt op med at svare, for eksempel et netværksdrev, der blev slukket, kunne idlingen forblive på pause for altid. Nu gælder altid den længste tid, du har indstillet.
- **»Steam-downloads« misser mindre:** En lille opdatering, der begyndte og sluttede mellem to kig, vises nu på listen. Spil, du ignorerer, tæller stadig, når programmet tjekker, om Steam er optaget, og et ur, der stilles tilbage, forvirrer ikke længere hastigheden.
- **Valgmuligheder virker med det samme:** Når overvågningen slås fra, slutter det også med at vige pladsen, og pc'en holdes ikke længere vågen. Hvor længe listen gemmes, gælder straks, og »Kig efter nu« viser sit resultat, selv mens overvågningen er slået fra.
- **»Stop alt« når alt:** Det stopper nu også spørgsmålene til »Ikke længere til salg«. At ændre en anden valgmulighed starter ikke længere dem til dit Steam-niveau igen. Mens du skifter konto eller er offline, lades butikken i fred.
- **»Ikke længere til salg« spørger mindre:** Hvis butikken udelader et spil i sit svar, spørges der tidligst igen efter en time i stedet for hvert 30. sekund. En butik, der kun kender få af dine spil, tages ikke længere for en ændret.
- **Noterne bliver:** Hvis et spil mangler i dit bibliotek i kort tid, gemmes den dag, det forsvandt fra butikken, i 90 dage.

- **Test:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Rettet – »Trofæskab« fyldes uden præstationstilstanden, og »Skammens bunke« kender dit rigtige tempo
- **»Trofæskab« forbliver ikke længere tomt:** Det kendte kun spil, hvis præstationer præstationstilstanden havde talt før. Nu spørger det om hvert spil, og spil, du har spillet for nylig, spørges der om igen ved hvert kig.
- **Den første tæller også:** Den første præstation i et spil, og alt i et spil, du lige er begyndt på, vises nu under de seneste og i beskederne. Før gjaldt det kun spil, der allerede havde en.
- **Færre falske alarmer:** Et enkelt spil, Steam intet siger om, får ikke længere din profil til at se privat ud. Et tomt bibliotek tømmer ikke længere skabet, og et spil med halvtreds præstationer på 0,0 % skjuler ikke længere sine andre.
- **»Stop alt« holder:** At ændre en valgmulighed starter ikke længere spørgsmålene til Steam igen. Det, der blev læst før stoppet, meldes stadig.
- **»Skammens bunke« holder konti adskilt:** Hvis du skifter SteamID, mens listen læses, havner timerne fra den ene konto ikke længere i den andens noter.
- **Et mere sandt tempo:** Det, du har spillet på et Steam Deck eller en anden pc, tæller nu med i »Skammens bunke«. Nyligt medtagne spil får deres gennemspilningstid med det samme, og en tid, du skriver ind, mens listen læses, går ikke længere tabt.

- **Test:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Rettet – »Skaf plads« og »Spildagbog« siger det samme, og intet ryger uden et spørgsmål
- **De samme rigtige timer overalt:** »Skaf plads«, »Spildagbog« og »Hvad skal jeg spille i dag?« trækker nu idlingen fra på samme måde. Et spil, der var idlet, siden biblioteket blev indlæst, havde før for få rigtige timer eller så ud, som om det lige var blevet spillet.
- **Først spillet, senere idlet:** Steam husker kun den seneste dato. »Skaf plads« spørger nu dagbogen, hvornår du virkelig spillede, så sådan et spil foreslås ikke længere som urørt.
- **Altid et spørgsmål først:** Begge lister over installerede spil spørger nu, før de sender noget til Steam, også hvis der er en sikkerhedskopi. En ufuldstændig sikkerhedskopi af gemte spil tæller ikke længere som en. Steam spørger stadig selv bagefter.
- **»Stop alt« holder:** En åben side på telefonen starter ikke længere straks læsningen igen. En liste, der er ældre end ti minutter, læses igen, når du kigger på den, og et bibliotek, som Steam kender under to navne, tæller én gang.
- **Dagbogen** finder din konto, også hvis den først bliver kendt senere, fjerner straks omgange, der er for gamle, og fylder sig selv, så snart biblioteket er indlæst.
- **Telefoner:** En telefon, der ikke må se en side, kan heller ikke længere trykke på dens knapper. Det gælder »Skaf plads«, »Spildagbog«, gemte spil, skærmbilleder, Steam-niveau, Steam-tjek, priser og ønskeliste.

- **Test:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Rettet – Sikrere skærmbilledkopier og et mere skånsomt Steam-tjek
- **Intet erstattes nogensinde:** En kopi skrives ved siden af sit sted, sammenlignes med originalen og får først derefter sit navn. Hvis et andet program i samme øjeblik lægger en fil med det navn dér, bliver begge.
- **Ét dårligt billede stopper intet:** Et skærmbillede, der ikke kan læses, eller et spil, hvis mappe afviser filer, holder ikke længere de andre spils billeder op. Et fuldt drev nævnes nu som årsagen.
- **Mappen:** »Kopiér manglende igen« sikrer sig først, at mappen kan nås, før den glemmer noget. En mappe inde i Steams egen genkendes også, når den går under et andet navn, for eksempel gennem et link.
- **Steam-tjekket spørger skånsomt:** Der er en pause mellem to forespørgsler. Hvis Steam siger, at det er for meget, lades den adresse i fred i 15 minutter, selv hvis du starter et tjek manuelt.
- **Det andet kig** spørger kun om det, der var i tvivl, ikke alt igen. Et spørgsmål, der blev stoppet halvvejs, tæller ikke længere som »Steam har ændret noget«.
- **»Stop alt«** holder Steam-tjekket stoppet, selv hvis du ændrer en af dets valgmuligheder lige bagefter.

- **Test:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Rettet – Gemte spil, der er i sikkerhed
- **Kontrolleret, før den tæller:** Hver færdig sikkerhedskopi læses igen, før den gemmes. En tom eller beskadiget går ikke længere for at være en sikkerhedskopi, og filer, der ikke kunne læses, nævnes.
- **Gendannelse er alt eller intet:** Sikkerhedskopien kontrolleres først, og dine gemte spil erstattes først, når hver fil er klar. En fuld disk efterlader dig ikke længere med et halvt gemt spil.
- **Oprydning:** Den sikkerhedskopi, der lige er lavet, bliver altid, ufuldstændige skubber ikke længere fuldstændige ud, og to Steam-konti på én pc skubber ikke længere hinandens ud.
- **Slukning og flytning:** Pc'en går først på slumre eller slukker, når det spil, du lige har spillet, er sikkerhedskopieret, og mens sikkerhedskopimappen er på vej til et andet sted, venter nye sikkerhedskopier.
- **»Stop alt«** afslutter nu også en sikkerhedskopiering, du selv har startet, efter det spil, den er nået til. Et stoppet kig på dit Steam-niveau begynder ikke længere igen et halvt minut senere.
- **Ønskepriser:** Spil, der foræres væk, meldes, et ønske, der er sat før den første pris, beholder sin værdi, og efter et skift af land hører du igen om tilbud. Lange ønskelister får den laveste pris for hvert spil.
- **Steam-niveau:** Hvis en anden konto er logget på Steams websted, blandes dens kort ikke længere med dit niveau.

- **Test:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Rettet – Stoppet forbliver stoppet
- **Kortvagt:** Spil, du har stoppet manuelt eller med »Stop alt«, hviler nu virkelig, til der kommer flere kort. Før kunne vagten straks starte dem igen.
- **»Stop alt« og afslutning** afslutter nu også tjekket for tabte 100 % og læsningen af betalte priser. Et kig, der blev afbrudt, indhentes senere i stedet for at tælle som færdigt, og beskeden om en refunderingsfrist går ikke længere tabt.
- **Skift af Steam-konto:** Betalte priser og åbne kort fra den ene konto vises ikke længere i den anden, og din status hos venner sættes tilbage, før Steam lukker.
- **Refunderingsbeskyttelse:** Hvis kortvagten fortsætter efter et kontoskift, lader den stadig spil være, som du kan give tilbage.
- **En ærlig besked:** Hvis kortvagten udelod spil, siger den ikke længere, at alle kort er samlet.

- **Test:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Rettet – Et salg afbrydes ikke længere
- **Salg af lageret:** Mens dine ting sættes til salg, forbliver pc'en tændt, opdateringer venter, og afslutning spørger først. Før du skifter Steam-konto, afsluttes salget ordentligt.
- **Resttid for et salg:** Den står stille, mens du holder pause i salget eller først skal bekræfte annoncer. Før løb den videre ned.
- **Skjulte spil holdes ude af beskeder:** Nyheder og tabte 100 % nævner dem ikke længere, og tallene på knapperne passer med listerne.
- **Venners præstationer:** Venner, der skjuler deres timer, læses igen fuldt ud, så nye præstationer vises. Et tomt svar fra Steam tæller ikke længere som »ingen præstationer«.
- **Nyheder:** Et gammelt opslag kan sættes tilbage til ulæst, også med tusinder af opslag.

- **Test:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Rettet – Ændringsloggen viser igen de rigtige tekster
- **Efter skift fra en gammel 5.x:** Ændringslogvinduet viste teksterne fra ældre versioner, der engang havde samme nummer. Programmet opdager nu selv sådanne rester og indlæser de rigtige tekster. Automatiske opdateringer forbliver heller ikke længere slået fra på grund af en efterladt note.
- **Hintet »vises på engelsk«** vises nu kun ved versioner, hvor noget virkelig er på engelsk.
- **Ny knap »Slet og genopbyg«** under listen over versioner: Den sletter kun ændringsloggens gemte tekster og indlæser dem igen. Indstillinger og spilletider røres ikke, og uden internet bliver de gamle tekster.
- **Test:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Tilføjet – Browserudvidelse: pris og laveste pris på butikssider
- **Pris og laveste pris:** På butikssiden for et spil, du endnu ikke ejer, viser boksen dagens pris, den laveste pris nogensinde med dens dag, og hvor langt de er fra hinanden. Ved den laveste pris bliver den grøn. Det kræver din egen gratis IsThereAnyDeal-nøgle i programmets prisindstillinger.
- **Uden nøgle:** Boksen viser den laveste pris, programmet selv har set, og siden hvornår det har holdt øje. Den påstår ikke, at det var den laveste nogensinde.
- **Kan indstilles:** Slå det fra i programmet eller i udvidelsen, vis det også for spil, du ejer, og vælg, hvor tæt på den laveste pris boksen bliver grøn.
- **Valutaer:** Priser i zloty, franc, canadiske dollars og mange flere genkendes nu som sådan i stedet for at blive taget for euro eller amerikanske dollars.
- **Test:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Rettet – Spilletidsplaner går ikke længere i stå
- **Blokke med »Som spillelisten siger«:** Hvis spillelisten sigtede mod en pris pr. time eller mod at gennemføre et spil, ventede blokken for evigt, og intet startede. Nu kører den, og indstillingerne viser de passende valgmuligheder.
- **Et nyt mål gælder for hvert spil:** Når du satte timerne op, skiftede plan eller slog med terningen igen, forblev spil, der allerede var igennem, »Færdig«. Nu fortsætter de op til det nye mål.
- **Ældre telefonapps og kommandolinjen:** At ændre timerne ændrer kun timerne. Før kunne det gøre en blok til en anden slags.
- **Uden vindue (server):** En plan fra telefonen med en pris som mål indlæser nu sine priser med det samme.
- **Indhentningsberegner:** Steam-links med et »=« i accepteres.

- **Test:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Sikkerhed – Sikkerhedsfund kontrolleret og huller lukket
- **Mapper (Linux):** En relativ sti i `XDG_CONFIG_HOME` eller `XDG_DATA_HOME` ignoreres nu, som standarden siger. Før kunne indstillinger og nøglen havne i den mappe, programmet tilfældigvis blev startet fra.
- **Stier udefra:** Mapper fra systemvariabler, Steam-mappen og Steam-biblioteket passerer nu ét fælles tjek, der kun accepterer fulde stier. Dine data bliver, hvor de er.
- **Loginbrowser (Linux, macOS):** Før du logger på, lukkes kun en efterladt loginbrowser fra dette program. Før kunne et andet program med en lignende sti i sin kommando også blive ramt.
- **AppImage:** Kommandolinjen starter kun sig selv igen fra en rigtig `.AppImage`-fil.
- **Steam Deck-plugin:** To meldte huller i et byggeværktøj er lukket. Selve pluginet er uændret.

- **Test:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Tilføjet – Lister i samme størrelse i hver tilstand og kun hele rækker
- **Én størrelse:** Listerne i Spilletid, Præstationer og Gratispakker har nu nøjagtig samme højde, så intet hopper, når du skifter. Hvis du vil, gælder det for alle sider med en stor liste.
- **Zoom, der klikker på plads:** Hvert trin viser nøjagtig én række mere eller én række færre, og rækkerne fylder listen. Ingen række skæres længere over nederst, uanset vinduets størrelse.
- **Række for række:** Rulning stopper altid på en hel række, nu også når du har trukket i rullepanelet. Slutningen af en liste er også en hel række.
- **Indstilles ét sted:** *Indstillinger → Udseende → Listernes størrelse og hele rækker*. Dér vælger du også et fast antal rækker for alle tilstande, rækkerne pr. zoomtrin og rækkerne pr. hak på musehjulet.
- **Test:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Ændret – Placeringsjæger: placeringer og timer i én liste og talkortene øverst
- **Én liste i stedet for to:** De næste placeringer og målene i timer står i én liste, sorteret efter timer. Hver række viser placeringen og timerne ved siden af hinanden. Ved et mål som 20.000 t ser du også, hvilken placering det fører til (≈ = anslået).
- **Lettere at læse på tværs:** Hver anden række er tonet, og rækken under musen træder frem. *Indstillinger → Placeringsjæger → Farv listen over placeringer og mål* tilbyder rækker, kolonner, begge eller ingen.
- **Overblikket først:** Kortene med titler, samlet spilletid, kontoværdi og præstationer står nu over placeringsjægeren. Det kan slås fra (*Vis talkortene over placeringsjægeren*).
- **Bedre skøn:** En hurtig eller langsom stigning forvrænger ikke længere placeringerne tæt på top 100, og hver række bruger det tempo, der vises over listen.
- **Test:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Tilføjet – Opsætningsassistent: trin for trin gennem de vigtigste indstillinger
- **Ved den første start** stiller den ét spørgsmål ad gangen i ni korte trin: sprog, Steam-konto, spilletid, udseende, telefon, AI, billeder, og hvad der sker, når vinduet lukkes. Gode forslag er allerede valgt eller mærket »anbefales«.
- **Intet er et krav:** »Spring over« lukker den når som helst, og alt kan ændres senere i indstillingerne. De, der allerede bruger programmet, forstyrres ikke. Du finder den igen når som helst i indstillingerne under »Generelt«.
- **Arabisk:** Cirklerne til valgene står nu til højre, og deres tekst skæres ikke længere af.
- **Test:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Ændret – Telefonfjernbetjening: alt på én overskuelig side med én QR-kode
- **Tre trin fra top til bund:** Slå til, vælg, hvor du vil bruge telefonen, og par den. Dine parrede telefoner står lige nedenunder. Alt det sjældne er samlet under »Avanceret«.
- **»Kun derhjemme« eller »Derhjemme og på farten«:** Cloudflare er ikke længere en anden verden ved siden af dit wi-fi, det kommer oveni. Derhjemme kører alt fortsat over wi-fi.
- **Én QR-kode i stedet for to:** Siden viser altid den, der passer til dit valg. Med »Derhjemme og på farten« scanner du den én gang, så skifter telefonen selv mellem wi-fi og postkasse.

## [2.8.8] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Ændret – Placeringsjæger: enkle nedtællinger, et andet mål og summen i dage
- **Nedtælling uden fliser:** Tiden til det næste mål skrives nu ligesom den samlede spilletid, som én enkel linje: 3 dage · 21 t · 47 min · 49 s. Hele området er mere kompakt.
- **To mål på én gang:** Ved siden af det næste mål løber en anden nedtælling til et fjernt, 100.000 timer, medmindre du ændrer det (*Indstillinger → Placeringsjæger → Andet mål ved siden af, i timer*, 0 = fra). I et smalt vindue står de to under hinanden.
- **Summen i dage:** Under den samlede spilletid læser du »= 730,4 dage i alt«. Det er den samme tid omregnet, intet skal lægges til. Hvis du vil, deles den op i dage, timer, minutter og sekunder eller slås fra (*Omregn den samlede spilletid til dage nedenunder*).
- **Test:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Tilføjet – En browserudvidelse, der på Steams sider viser, hvor langt et spil er her
- **En boks på spillets side:** I butikken, i fællesskabet og ved byttekortene ser du timer, mål, præstationer, og om spillet kører. Ét klik starter eller stopper det. Hvis det er på din gratisliste, siger boksen det.
- **Små skilte på billeder:** I søgningen, på lister og på startsiden bærer hvert spil fra dit bibliotek sine timer. ▶ = kører, ✓ = målet nået.
- **Ikonet i browseren:** Det viser, hvor mange spil der kører. Klik på det for at se dem, stoppe enkelte og starte eller stoppe spilletiden.
- **Sådan får du den:** Indstillinger → Browserudvidelse → »Konfigurer udvidelsen« viser de tre trin. Den virker i Chrome, Edge, Brave, Opera, Vivaldi og Firefox. Udvidelsen er endnu ikke i browsernes butikker, så du indlæser den fra en mappe; efter en opdatering af programmet fornyer den sig selv. Firefox glemmer den, når den lukker.
- **Privat:** Den taler kun med programmet på den samme pc, med sin egen nøgle. Den ser hverken adgangskoder eller dit Steam-login og kan ikke låse præstationer op. Hvis du vil, må den kun kigge.
- **Test:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Rettet – Installationsprogrammet giver ikke længere op på grund af et program, der allerede er afsluttet
- **Rester stopper ikke installationen:** Nogle gange beholder Windows et afsluttet program på sin liste til næste genstart. Installationsprogrammet prøvede at lukke det, kunne ikke og stoppede uden at ændre noget. Nu opdager det, at programmet er afsluttet, og går videre.
- **En fejl ligner en fejl:** Den sidste side viser nu et kryds, siger »Mislykkedes« i stedet for »Færdig«, nævner årsagen og hvad du kan gøre.
- **Kortere filnavne:** Downloadfilerne har ikke længere »Python-Tkinter« i navnet. Kun de to opdateringsfiler beholder det, fordi ældre versioner leder efter det. Udgivelsessiden viser dem uden.
- **Nye installationer** lægges i mappen »Steam Idle Automation«. Eksisterende bliver, hvor de er.
- **Test:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Rettet – Én post på proceslinjen og i startmenuen i Windows
- **Ingen rester mere i indstillingerne for proceslinjen:** Poster som »SteamIdleAutomation.exe.sia-old7« fjernes. De kom fra opdateringer af det gamle vindue. Poster fra andre programmer røres ikke.
- **Ikonet forbliver slået til:** Hvis du har slået det til i indstillingerne for proceslinjen, og Windows glemmer det, slår programmet det til igen. Hvis du slår det fra, forbliver det slået fra. Ny indstilling: »Hold ikonet slået til i indstillingerne for proceslinjen«.
- **Én genvej med navnet »Steam Idle Automation«:** ikke mere »Python/Tkinter« i startmenuen, på skrivebordet og under »Installerede apps«. Installerede kopier omdøber sig selv. Du afinstallerer gennem »Installerede apps«.
- **Test:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Rettet – Selvdestruktionstilstand på en Mac
- **Mac'ens hukommelse er tilbage:** Den røde advarsel og loggen viser nu også ledig og samlet hukommelse og processorbelastningen på en Mac. Før var der kun en streg, og grænsen »Nødbremse« trådte aldrig i kraft.
- **Efter et nedbrud:** Appen opdager nu også på en Mac, om hele computeren blev genstartet, eller kun appen var gået ned.
- **Test:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Tilføjet – Steam Replay i årets tilbageblik
- **En sjette side, »Steam Replay«:** Årets tilbageblik viser nu også, hvad Steam selv har talt: timer, spil, præstationer, dage i træk, timer pr. måned og de mest spillede spil, ved siden af det, appen har registreret.
- **Intet er anslået:** Steam tæller fra 1. januar til 14. december på alle dine enheder, appen kun det, den startede på denne pc. Siden siger det. Hvis Steam ingen tal giver, fortæller den dig hvorfor, og en knap åbner Replay på Steams egen side.
- **Ærlig bemærkning:** Læsningen er afprøvet med rigtige offentlige Replays. Et privat Replay kræver dit Steam-login eller din Web API-nøgle; det er hidtil kun afprøvet med et simuleret Steam.
- **Test:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Rettet – Forkerte overskrifter i indstillingerne
- **De rigtige navne er tilbage:** »Parrede telefoner« hed »Prishistorik«, og »Steam-login med telefonen« hed »Spillelister«, hver med den forkerte forklaring. To dele af appen havde brugt det samme interne navn til forskellige tekster.
- **Kan ikke ske igen:** En ny test finder interne navne, der bruges to gange.
- **Selvdestruktionstilstand:** Når du lukker den røde advarsel, smides dens startnøgle straks væk. Hidtil holdt den, til vinduet var tonet ud.
- **Test:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Tilføjet – Byt overskydende byttekort med venner
- **»Kortbytte« i lageret:** Appen sammenligner dine overskydende kort med dine venners offentlige lagre og viser bytter én mod én, altid samme spil og samme slags. Du kan tilføje andre personer med deres byttelink.
- **Den kigger kun:** Appen sender, accepterer eller bekræfter aldrig et tilbud. Den viser den nøjagtige liste og åbner Steams bytteside i din browser; du sætter selv tilbuddet sammen, sender det og bekræfter det. En besked til chatten er klar til at kopiere.
- **»Byt kort« i indstillingerne:** hvad hver af jer må få, hvor mange eksemplarer der bliver, foliekort, færdige emblemer, prisgrænse, oversprungne spil og pausen mellem to lagre. I et smalt vindue viser lageret nu en liste i stedet for afskårne faner.
- **Test:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Rettet – Sjældent nedbrud, mens vinduet åbner eller lukker
- **Der ryddes altid op i hukommelsen det rigtige sted:** Siden 2.2.8 er det kun den tråd, der tegner vinduet, som rydder op i hukommelsen, mens vinduet er åbent. Under starten og lukningen kunne en anden tråd stadig gøre det og skille et vindue ad, der ikke er dens eget. Nu gælder reglen fra det første vindue til allersidst.
- **Hvorfor det betyder noget for opdateringer:** Mens den gamle version lukker, overdrager den til den nye. Et nedbrud i det øjeblik kunne have stoppet overdragelsen.
- **Test:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Tilføjet – En huskeliste med prisalarm til Steam-markedet
- **»Huskeliste« i lageret:** Læg genstande på den med et højreklik, fra dit lager eller hele markedet, eller med linket til en markedsside. For hver enkelt vælger du en laveste og en højeste ønskepris, en stigning eller et fald i procent, tidsrummet og dens eget interval.
- **Den giver kun besked:** Alarmen køber eller sælger aldrig noget og spørger Steam uden dit login. Den ringer én gang, er klar igen, når prisen er gået tilbage, og kommer til pc'en og telefonen. I stilletiden venter den, til den er forbi.
- **»Prisalarm« i indstillingerne:** hvor ofte den tjekker, hvilken pris der tæller, hvor mange tjek i træk der skal til, påmindelser, stilletid og pausen mellem to spørgsmål. Under stor belastning sætter den selv farten ned.
- **Test:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Præstationssæt med mål
- **Fanen »Sæt«:** højreklik på et spil → præstationer → »Sæt«. Hver opdatering, DLC eller klasse, som Steam fører som et sæt, får sin egen række med en bjælke, hvad der stadig mangler, og hvad der er uden for rækkevidde.
- **Et mål pr. sæt:** 50 %, et almindeligt tal eller 0 for at lade et sæt være. »Lås op til målet« låser nøjagtig så meget op, som standard de mest almindelige først.
- **Kørslen holder sig til det:** Når hvert sæt er ved sit mål, hakkes spillet af, og dets plads går til det næste. Et nyt mål åbner det igen.
- **Også manuelt:** Præstationer fra en manglende DLC og arkiverede er mærket 🧩 og udelades, når du selv låser dem op, som kørslen allerede gjorde.
- **Et ærligt resultat:** Programmet kigger igen efter at have gemt og siger, hvor mange Steam udelod, afviste eller tog tilbage.
- **Test:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Tilføjet – Gemte spil fra spil, der ikke er fra Steam, og sikrere gemte spil i registreringsdatabasen
- **Spil, der ikke er fra Steam:** Fanen *Gemte spil* finder nu også gemte spil fra spil, du selv har føjet til Steam, og fra spil i mapper, du angiver. Den slår dem op i Ludusavi-databasen (cirka 2.700 spil, der ikke er på Steam, plus dem, der også findes andre steder).
- **Egne spil:** Til alt, hvad ingen liste kender, indtaster du et navn og vælger mapperne eller filerne. Sikkerhedskopiering og gendannelse virker som for ethvert andet spil. Hele drev og mapper som Dokumenter afvises.
- **Gemte spil i registreringsdatabasen gendannes sikkert:** Før en gendannelse sikkerhedskopieres de nuværende registreringsnøgler nu også, og spørgsmålet viser nøglerne. Kun nøgler, som databasen tildeler dette spil, skrives; alt andet i en sikkerhedskopi bliver udenfor. Hvis én del af en sikkerhedskopi er i stykker, ændres slet intet.
- **Ingen halve værdier mere:** Unity-spil gemmer nogle tal i en usædvanlig form, som sikkerhedskopier før skar midt over. De gemmes nu byte for byte. Nye valgmuligheder: også nøgler for alle brugere, behold nyere værdier eller gendan nøjagtigt, størrelsesgrænse. Gemte spil i registreringsdatabasen fra spil, der kører gennem Proton på Linux, er endnu ikke dækket.
- **Test:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Rettet – Vinduet stod stille, selvom kun baggrunden havde travlt
- **Gratispakker:** Siden læste Steams lange pakkeliste igen og igen i selve vinduet. Nu sker det i baggrunden og kun, når Steam har ændret listen.
- **Lager og statistik:** Priser efter gebyrer beregnes én gang pr. pris i stedet for én gang pr. linje. Statistikken tælles ved siden af vinduet.
- **Intet spil tabt under en opdatering:** Hvis Windows eller et oprydningsværktøj havde tømt den midlertidige mappe, kunne enkelte spil ikke overdrages til den nye version. Mappen oprettes nu blot igen.
- **Loggen nævner synderen:** Hvis vinduet ikke svarer i mere end 1,5 sekunder, noterer loggen også, hvilken anden del af programmet der havde travlt.
- **Test:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Rettet – »19 ikke indlæst endnu«, selvom alt var der
- **Talt rigtigt:** Pakker fra livestrømmen og gratis DLC'er var på listen, men ikke i tallet *Hentet*. Så siden bad om pakker, som intet klik kunne hente. Nu tæller alt på listen, og noget mangler kun, mens søgningen virkelig ikke er færdig.
- ***Indlæs ALLE* svarer:** Mens pakker blev tilføjet, eller programmet ventede på Steam, viste et klik på den slet intet. Nu fortæller en kort besked resultatet.
- **Test:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nyt – Hvert spil tager sine gratis DLC'er med
- **Spillet først, DLC'er lige bagefter:** Hver gang et spil tilføjes, spørger programmet Steam, hvilke af dets DLC'er der er gratis, og sætter dem som de næste i køen. Så er basisspillet der allerede, og »kræver basisspillet« sker ikke længere for dem.
- **Spil, du allerede har:** De gennemgås i baggrunden og igen efter 14 dage. Det, der findes, står på listen med sit antal præstationer. Alt, der koster penge, droppes.
- **Gratis, men kun via Steam:** Nogle gratis DLC'er har ingen pakke på nettet, så kun Steam selv kan tilføje dem. Listen har dem under *Sprunget over*, et højreklik åbner dem i Steam, og efter ønske gør programmet det selv.
- **Dit valg:** ni valgmuligheder i den nye boks *Gratis DLC'er til dine spil*: hvilke spil, hvad der kommer forrest, hvad der tilføjes uden *Start*, beskeder, og hvor ofte der kigges igen.
- **Test:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Rettet – Sad fast på 244 af 1001: Resten hører til en DLC
- **Kørslen går videre:** Steam låser ikke præstationer op fra en DLC, der ikke er på din konto, og programmet bankede alligevel på hos hver af dem. Nu spørger det Steam først, udelader dem, hakker spillet af, når alt andet er gjort, og giver dets plads til det næste. Præstationer, som udvikleren har arkiveret, udelades også.
- **»Manglende DLC'er«:** En knap over præstationslisten viser hver sådan DLC med dens spil, antallet af præstationer og prisen. En gratis åbner i Steam med ét klik; programmet køber eller tilføjer aldrig noget af sig selv.
- **Kommer tilbage af sig selv:** Når DLC'en er på kontoen, 10 minutter efter at du åbnede den i Steam, eller efter 7 dage, er spillet åbent igen. Alt dette kan indstilles eller slås fra.
- **Ingen pause efter en afvisning:** Hvis Steam afviser en præstation, venter programmet ikke længere før den næste.
- **Test:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Tilføjet – Hele markedets prishistorik
- **»Prishistorik for hele markedet« (slået fra som standard):** Indlæser, hvad hver af cirka 460.000 genstande har kostet, siden den kom til: dine egne genstande først, langsomt og uden dit login. Det tager omkring seks til syv ugers køretid og cirka en halv gigabyte; programmet beregner begge dele, før det starter. Det fortsætter efter hver genstart, kan sættes på pause og venter, mens dit lager eller markedslisten indlæses. Omfang, rækkefølge, tidsrum, tempo og størrelse er valgmuligheder.
- **»Hvor ofte der opdateres«:** Dine egne genstande (dagligt) og hele markedet (hver 7. dag, før 30) har nu hver sit interval, fra dagligt til årligt eller kun manuelt. Før hele markedet indlæses hver dag, advarer programmet dig med tal: cirka 14 GB download om måneden.
- **Indlæst én gang, fortsat gratis:** Derefter tilføjer hver opdatering af markedslisten den nye pris. Markedsvisningen har en 30-dages kolonne, og et diagram åbner uden at spørge Steam igen.
- **Test:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Ændret – Alle cacheindstillinger på ét sted
- **Alt under Indstillinger → »Cache og Steam-katalog«:** Valgmulighederne for lager, historik, markedspriser, spilbundter, ProtonDB, gennemspilningstid, præstationsprocenter, familie, ranglister, ping og billeder var spredt over andre sider og vinduer. De er flyttet hertil, sorteret efter emne; alle dine værdier er, som de var.
- **Hurtigt at finde:** Knapper øverst hopper til hvert emne. »Søg efter en indstilling« finder også dine genstandes historik, og et resultat fører direkte til sit sted.
- **Historikken er lettere at indlæse:** Ved siden af dens valgmuligheder er der knapper til at åbne den, læse lageret nu og indlæse prishistorik. De gamle steder beholder en knap, der fører til cacheindstillingerne.
- **Test:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Rettet – Fastfrysninger, mens lageret indlæses
- **Ingen stilstand mere:** Med et stort lager kunne vinduet stoppe i sekunder, igen og igen, mens priser eller prishistorik blev indlæst. At fylde listen går nu cirka 14 gange hurtigere i vores måling med 1.137 linjer, og intet beregnes, mens en anden side er åben.
- **Steam-markedet siger, hvorfor det venter:** Det holder pause, mens dit lager spørger Steam, men viste kun »Spørger Steam, hvilke spil der har et marked …«. Nu siger det, at det venter, og at intet går tabt.
- **Straks videre efter en genstart:** Det fortsætter med det samme på det gemte sted uden at spørge om listen over spil igen.
- **Test:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Tydeligere indstillinger:** »Indlæs alt igen af sig selv« hedder nu »Opdater automatisk«, for Steam-markedet og for bundterne. Opdateringen sletter intet dér. »Genstande fra 1 spil« er også historie. Markedskortet siger desuden, hvilket spil det læser: Det begynder med selve Steam.
- **Test:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Tilføjet – En logbog til lageret
- **Hver genstand har en historik (slået fra som standard):** Når den er slået til, noterer hver læsning af lageret med dato og klokkeslæt, hvad der er nyt, væk, flere, færre, dyrere eller billigere. Et spil, hvis lager Steam ikke udleverer, tæller ikke som væk. Tiden, før den slås til, kan ikke indhentes.
- **»Historik«:** En ny visning viser alle ændringer; »Hvad der var der på en dag« viser, hvad du ejede på en hvilken som helst dag, og hvad det var værd dengang. Højreklik på en genstand, og vælg »Antal og pris over tid« for at få dens diagram, liste og CSV-eksport.
- **Du vælger hvor længe:** 3, 7, 14 eller 30 dage, 3 eller 6 måneder, 1 år, alt eller dit eget antal dage; for alle genstande eller for en enkelt. En kortere tid spørger, før ældre poster slettes. Lageret kan læses af sig selv hver 24. time, så ingen dag misses.
- **Diagrammer** over priser og værdi tilbyder nu også 3, 7 og 14 dage og 6 måneder.

### Rettet – Et sjældent nedbrud
- **At lede efter et hæng kunne udløse et nedbrud:** Siden v2.3.9 noterer loggen, hvor vinduet sad fast. At kigge dér kunne holde en halvt tegnet del af vinduet i live for længe, og programmet kunne gå ned. Nu læser det kun med.
- **Test:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Rettet – Vinduet ventede på cachen
- **Ændringslog uden pause:** Den var i cachen hele tiden, men at åbne den måtte vente, til en anden del af programmet var færdig med at gemme en stor liste, hvilket kunne tage sekunder kort efter en start. Den læses nu ved siden af vinduet.
- **Læsning står ikke længere i kø bag lagring:** Det gælder for hver liste i cachen, såsom priser, pakker og biblioteket.
- **Loggen siger, hvor det sad fast:** Hvis vinduet ikke svarer i mere end 1,5 sekunder, noterer loggen, hvad det var i gang med.
- **Test:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Tilføjet – Lageret husker alt
- **Indhold og priser bliver:** Siden Lager åbner straks med det, den sidst vidste, selv offline eller uden login. Gamle priser bliver grå i stedet for at forsvinde. Intet sælges nogensinde til en gammel pris; Steam spørges først igen.
- **»Prishistorik«:** Højreklik på en genstand for at se dens diagram med solgte stykker, en kolonne med 30-dages tendens og eksport som CSV. »Værdi over tid« viser, hvad dit lager var værd dag for dag.
- **»Hele markedet« (slået fra som standard):** Lægger cirka 460.000 genstande med pris og tilbud i cachen og gør dem søgbare. Det spørger langsomt og uden dit login, husker sit sted og kan sættes på pause. Alle grænser er valgmuligheder.
- **Test:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Rettet – Fundet i loggen fra hverdagsbrug
- **En fil i brug tæller ikke længere som beskadiget:** Når en virusscanner eller et synkroniseringsprogram holdt en indstillingsfil et øjeblik, faldt programmet tilbage til den ældre sikkerhedskopi. Nu venter det kort og læser filen igen.
- **Spil, som Steam afviser:** Uden en licens på din konto mislykkedes de som en fejl i hver kørsel. Hvis Steam afviser et to gange, selvom det er online, udelades det nu et stykke tid, og der spørges igen senere.
- **Lager og marked:** Hvis Steam-fællesskabet ikke kender dit login, viser lagersiden nu den knap, der fører dig til det. Programmet venter heller ikke længere op til 20 sekunder igen og igen.
- **Begivenhedshjælper:** Efter det sidste spil i køen giver den Steam et øjeblik til at tilføje udsalgsgenstanden, før den stopper for i dag.
- **Test:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Ændret – Kun ét vindue
- **Det klassiske vindue er væk:** Det blev tegnet med Tkinter, som hakkede. Den, der brugte det, får det nye vindue (Qt) efter opdateringen uden at gøre noget; indstillinger og kørende spil bliver. Du kan gå tilbage med de ældre versioner i opdateringsvinduet eller med afskedsudgivelsen.
- **Nu også i det nye vindue:** en knap til den gratis IsThereAnyDeal-nøgle, »32/32 fuldt« øverst, et hint, når en API-nøgle har den forkerte længde, en besked, når det mislykkes at gemme, og flere linjer i loggen.
- **Sjældent nedbrud lige efter starten:** Der ryddes nu kun op i hukommelsen i den tråd, der tegner vinduet, aldrig midt i tegningen. Det var den mest sandsynlige årsag.
- **Test:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Rettet – Pakkesøgning
- **Gamle pakker forsvinder:** Når pakkekataloget var fuldstændigt for første gang, kunne pakkesøgningen blive ved med at vise forældede pakker. De forsvinder nu med det samme.
- **Test:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Rettet
- **Indstillinger i det nye vindue:** Valgmuligheder under en sammenfoldet blok *Avanceret* forsvandt sammen med den, for eksempel cachetabellen. De er synlige igen.

- **Test:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Tilføjet – Filtrér spilletidslisten
- **Faner over spilletidslisten:** *Alle*, *Åbne*, *Færdig* og *Sprunget over*, hver med sit antal spil, ligesom Præstationer og Gratispakker. I det klassiske og det nye vindue.
- **Altid live:** Et spil, der når sit mål, flytter af sig selv fra *Åbne* til *Færdig*. Den valgte rækkefølge bliver, og Spilletid og Præstationer husker hver deres egen fane.
- **Test:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Tilføjet – Pc-belysning i vinduets farver
- **Tastatur, mus, blæsere og hukommelse er med:** De viser de samme bevægelige farver som vinduets løbelys, i takt med det. En langsom komet glider fra lampe til lampe i stedet for at hoppe.
- **To veje, intet at installere:** gennem OpenRGB, hvis du allerede bruger det (slå »SDK Server« til dér), ellers gennem Windows Dynamisk belysning, som kun virker, mens vinduet er forrest.
- **Den gamle belysning kommer tilbage:** når du slår den fra, når programmet lukker, og efter et nedbrud ved næste start. Farverne skrives aldrig i enhedernes hukommelse.
- **Slået fra som standard, med mange valgmuligheder:** effekt, farver, retning, hastighed, lysstyrke, ét lys gennem alle enheder eller en hel runde på hver, kun mens spil kører, og et hak for hver enhed. I begge vinduer.
- Eksperimentelt: endnu ikke testet med rigtige RGB-enheder. Uanset om det virker for dig eller ej, så fortæl os det i et GitHub-issue.
- **Test:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Forbedret – Det nye vindue kører jævnt
- **Designs og sider:** Et nyt design får ikke længere vinduet til at fryse. Det, du ser, skifter straks, resten følger efter. Sider og menuer åbner uden en langsom animation, og store grupper af indstillinger bygges op lidt efter lidt.
- **Løbelys:** En langsom komet glider nu jævnt i stedet for at bevæge sig i ryk.
- **Lister:** Alle kørende spil er grønne. Et klik på et tomt sted fjerner markeringen, og markeringen bliver på sit spil, når listen bliver kortere eller længere. Enter åbner det markerede spil, spilmenuen siger, når en licens mangler, og kopiering af et AppID bekræftes.
- **Test:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Forbedret – Vinduet først, alt andet bagefter
- **Vinduet hænger ikke længere efter starten:** Den skjulte indstillingsside blev før stillet op ved hver start og blokerede vinduet, så længe biblioteket blev læst. Det sker nu, når du åbner siden. I en test med et bibliotek på 8 sekunder faldt det længste hæng fra 8 sekunder til et halvt sekund (Linux).
- **Det ene efter det andet:** Kørende spil og oversigten kommer først. Steam-login, Steam-kataloget og profiltjekket følger ét for ét. Biblioteket venter heller ikke længere op til 20 sekunder på den usynlige browser, der fornyer login. Du kan vælge *Alt på én gang* og indstille pauserne under »Generelt« (nyt vindue) eller »Ekstra« (klassisk vindue).
- **Rettet – en start lige før en opdatering gik tabt:** Hvis du trykkede Start, og programmet genstartede til en opdatering, mens biblioteket stadig blev læst, vidste den nye version intet om det. Nu starter den kørslen. Efter en opdatering læses biblioteket én gang i stedet for to.
- **Rettet – det lukkede vindue slutter nu virkelig:** På én pc blev det klassiske vindues program usynligt tilbage efter lukning og holdt 2 GB reserveret i timevis. Det slutter nu lige efter at have gemt, ligesom det nye vindue.
- **Test:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Forbedret – En fjerdedel af hukommelsen
- **Meget mindre RAM:** Med hele Steam-kataloget (317.000 apps) brugte vinduet 1.393 MB, nu 331 MB (målt på Linux).
- **Du vælger:** Under »Cache og Steam-katalog« er der *Automatisk*, *Alt i RAM* og *Kun den aktive del* (210 MB i samme test). *Automatisk* beholder alt fra 24 GB indbygget RAM og op; grænsen og antallet af apps, der bliver, kan indstilles. Med *Kun den aktive del* tager en butikssøgning med filtre nogle få sekunder.
- **Lettere spilprocesser:** Den lille proces for hvert spil indlæser ikke længere indstillingerne. Med 32 spil på én gang løber det op.
- **Test:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Rettet
- **Nyt vindue og servertilstand:** At svare »Ja« til at afslutte en kørende servertilstand gjorde ikke andet end at påstå, at den var afsluttet. Nu slutter den virkelig.

## [2.0.1] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Rettet – Qt
- **Det nye vindue (Qt) hænger langt sjældnere:** Baggrundsarbejde træder nu til side, mens vinduet tegner.
- **Test:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Tilføjet – Årets tilbageblik
- **Din pc's personalemappe:** Knappen *Årets tilbageblik* på statistiksiden åbner en mappe med fem sider: stempelkort, vagter, opgaver, hædersbevisninger, udtalelse. Hver side kan gemmes som billede.
- **Kun det, der er bevist:** Det tæller registrerede kørsler og oplåsningstiderne fra Steam, anslår intet og siger, fra hvilken dag der er data. Ved den første start læser det ældre kørsler fra programmets egen log. Med flere Steam-konti udelader det dem, fordi loggen ikke siger, hvis kørsel det var.
- **Seks valgmuligheder:** for eksempel antallet af spil på listen, skjulte spilnavne eller almindelige sætninger i stedet for glimtet i øjet.
- **Test:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Rettet – Cacheliste
- Et klik på *Tagnavne* eller *Workshop-navne og -versioner* i cachelisten viser igen, hvad cachen er til, i stedet for ingenting.
- **Test:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Rettet – Vinduet bliver på sin skærm
- **Efter en opdatering, mens det var minimeret:** Et lille vindue kunne bagefter åbne på hovedskærmen. Det sættes nu på plads, før det minimeres.
- **Flyttet eller skjult:** Et maksimeret vindue, der blev flyttet til en anden skærm med Win + Shift + piletast, åbner dér næste gang, og et vindue skjult ved siden af uret beholder sin seneste plads.
- **Test:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Rettet – Spilletid tælles én gang
- **Efter et stop eller en pause:** En kørsel lægges ikke længere til timer, som Steam allerede har opdateret. Før blev sådanne spil taget for færdige og udeladt ved næste start, til programmet blev genstartet.
- **Test:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Ændret – Et ryddeligt nyt vindue med zoom
- **Hver opgave har sit eget menupunkt:** *Spilletid*, *Præstationer* og *Gratispakker* står nu side om side, sorteret under *Idling*, *Spil* og *Resultater*. Menuen viser sine navne, og hvor mange spil der kører.
- **Et skift er et skift:** Et klik på *Præstationer* lader ikke længere den gamle spilletidsliste stå, mens programmet har travlt. Søgefelterne står igen over deres kolonner.
- **Zoom:** Gør listerne større eller mindre med knapperne ved siden af søgningen, Ctrl + musehjul eller Ctrl + og Ctrl − (70–250 %). Hele vinduet kan også forstørres (80–200 %, efter en genstart).
- **Indstillinger som i Windows:** kompakte, i midten og sorteret i fem områder i stedet for strakt ud over hele skærmen. Opdateringer har deres egen side.
- **Test:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nyt – Rækkenumre i hver spilliste
- **Numre yderst til venstre:** Listerne *Spilletid* og *Præstationer* tæller nu deres rækker, som Gratispakker allerede gjorde: almindelige tal, der viser, hvilket sted på listen du kigger på, mens du ruller. De begynder igen ved 1 efter hver ny rækkefølge, fane eller søgning.
- **Kun en vejviser:** Numrene sorterer intet; rækkefølgen kommer stadig fra menuen. Et klik på »#« ændrer intet, og søgefeltet over det i Gratispakker, som ikke var til nogen nytte, er væk.
- **Kan slås fra:** ny valgmulighed i begge vinduers indstillinger, gemt som `row_numbers` i `config.json`.
- **Test:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

- **Test:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Rettet – Det nye vindue er jævnt og viser sine lister
- **Filtre viser deres spil igen:** *Åbne*, *Færdig* og de andre filtre i Præstationer forblev tomme, når der blev klikket på dem. *Gratispakker*, lagerpladsstyringen og markedet havde den samme fejl. Et skift tager nu nogle få hundrededele af et sekund.
- **Rulningen er bygget om:** én glidende bevægelse, der straks følger hjulet og aldrig tager længere tid, når programmet har travlt. Touchpads og friløbende hjul glider også. Rækker tegnes én gang og flyttes derefter kun.
- **Billederne er der før dig:** Gemte billeder fra hele biblioteket læses ind i hukommelsen efter starten. Manglende hentes stille fra Steam.
- **Spilletid og Præstationer skifter med det samme,** og et sent svar fra Steam efter et mislykket spil holder ikke længere vinduet op.
- **Kan indstilles:** hvordan det føles at glide, tegnede rækker, læsning på forhånd, hentning på forhånd og hukommelse til billeder (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` i `config.json`).
- **Test:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Rettet – Små vinduer
- **Nyt vindue:** I et smalt vindue fortsætter knaprækkerne på en anden linje, filterpanelet foldes væk, og spilnavne forbliver læselige i stedet for at skrumpe til tre bogstaver.
- **Klassisk vindue:** Statuslinjen nederst og knapperne til SteamDB-importen blev skubbet ud af billedet og er synlige igen. Knaprækker fortsætter på en anden linje, og filtrene i *Gratispakker* foldes til én linje i et lavt vindue (et klik på titlen åbner dem).
- **Kommandolinje og server:** Ændrede familie- og målindstillinger bemærkes også, mens biblioteket indlæses.
- **Test:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Ændret – Nyt vindue (Qt)
- **Jævnt og moderne:** Programmet åbner med et nyt vindue. Lister ruller jævnt og stopper på hele rækker, og det ser ens ud på Windows, macOS og Linux. Hver side og hver valgmulighed er flyttet med.
- **Designs og løbelys:** færdige designs eller dine egne farver og et farvet lys, der løber rundt om vinduet, kortene eller tabellen. Det hele kan indstilles og slås fra.
- **Intet grafikoverlay:** Vinduet tegner uden Direct3D og OpenGL, så MSI Afterburner og RivaTuner holder sig ude af det.
- **Det klassiske vindue bliver indtil videre:** *Klassisk vindue* nederst til venstre genstarter programmet med det, *Nyt vindue (Qt)* i dets indstillinger fører tilbage. Kørende spil kører videre.
- **Godt at vide:** Downloadfilen er større, fordi Qt følger med. Hvor det nye vindue ikke kan åbne (for eksempel på macOS før 14), åbner det klassiske af sig selv.
- **Rettet – efter en pause:** Når programmet havde holdt pause, fordi du spillede, en anden enhed var i brug, eller en tidsplan sagde det, sluttede spillene på pause igen lige efter genstarten og røg ud af kørslen. Nu fortsætter de.
- **Test:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Rettet – Genstart efter en opdatering
- **Vinduet kan bruges med det samme:** Butikskataloget og prislisten læses i baggrunden. Før kunne programmet vise »svarer ikke« i cirka ti sekunder efter starten.
- **Kørende spil vises ikke længere som stoppet:** Indtil den nye version har overtaget dem, står der »overtages«. *Start* er låst så længe, så intet spil kører to gange.
- **Den rigtige skærm:** Et maksimeret vindue åbner på den skærm, det var på, ikke på hovedskærmen.
- **Test:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Tilføjet – Kommandolinje og servertilstand
- **Skriv i stedet for at klikke:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` og flere styrer det kørende program, med `--json` og afslutningskoder til scripts.
- **Servertilstand:** `steam-idle serve` kører helt uden vindue, med de samme indstillinger, tidsplaner, pauser, telefonfjernbetjening og AI-adgang. Den venter på Steam, holder pause, når Steam er væk, og stopper pænt.
- **Docker-image:** `ghcr.io/rheinwolf/steam-idle-automation:server` med Steam og et browservindue til at logge på. Du logger selv på. Login og idling i containeren er endnu ikke afprøvet med en rigtig konto.
- **Kan indstilles:** ny indstillingsgruppe *Kommandolinje og servertilstand* (`cli_*`, `server_*` i `config.json`). Præstationer kræver `--yes` hver gang.
- **Test:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Rettet – Musehjulet rullede to vinduer på én gang
- **Kun vinduet under musen ruller:** Når fanen *Indstillinger* var åben, og musehjulet blev drejet i et andet vindue (gemte spil, præstationer, lister, enhver dialog), rullede indstillingssiden bagved også. Indstillingssiden lyttede til hver hjulbevægelse i hele programmet. Nu ruller den kun, når musen er over selve siden; et tekstfelt eller en liste inde på siden, der stadig kan rulle, beholder hjulet, og en rulleliste eller et talfelt flytter ikke længere siden, mens værdien ændres.
- **Test:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Rettet – Vinduet frøs ved »Søg efter opdateringer«
- **Fryser ikke mere:** Når Windows ikke lader programmet skrive i sin egen mappe (typisk en installation for alle brugere i Program Files), frøs *Søg efter opdateringer* – og det automatiske tjek hver 6. time – hele vinduet, så snart en ny version blev fundet. De idlende spil fortsatte i baggrunden, til programmet blev lukket. Årsagen var skrivetesten i den indbyggede opdatering: Windows svarer »adgang nægtet«, og Pythons funktion til midlertidige filer læser det som »dette navn er optaget« og prøver det næste navn – op til omkring to milliarder gange. Testen skriver nu én almindelig prøvefil og svarer med det samme.
- **Vigtigt for 1.3.8–1.4.3:** Installer 1.4.4 én gang med `…-Windows-Setup.exe` fra udgivelsessiden; den gamle versions opdateringsvindue ville fryse igen.
- **Test:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Tilføjet – Programmet taler 17 sprog
- **15 nye sprog:** Fransk, spansk, italiensk, portugisisk (Brasilien), nederlandsk, polsk, russisk, ukrainsk, tyrkisk, japansk, kinesisk (forenklet), kinesisk (traditionelt), koreansk, arabisk og hindi slutter sig til engelsk og tysk – alle programmets cirka 1.530 tekster, med de samme pladsholdere (en test kontrollerer hver eneste).
- **Følger systemets sprog:** *Indstillinger → Sprog* starter på *Automatisk / System* (anbefales). Programmet bruger så Windows' visningssprog (på macOS/Linux systemets sprogindstilling) og falder tilbage til engelsk, hvis det sprog ikke er et af de 17. Ethvert sprog kan også vælges manuelt; `config.json` gemmer det som `language` (tom = automatisk). En ændring gælder efter en genstart, og programmet siger det.
- **Tal og Steam-tekster passer til:** Sprog, der skriver 1,5, får decimalkomma, og Steam-sider og præstationsnavne hentes på det valgte sprog (hindi bruger engelsk, fordi Steam ikke har hindi).
- Arabisk vises fra venstre mod højre, fordi Tkinter ikke har noget højre-mod-venstre-layout. Flutter-programmet taler stadig engelsk og tysk.
- **Test:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Ingen særskilte ændringer – se den [fælles ændringslog](CHANGELOG.md).
- **Test:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Tilføjet – Gem hele Steam-kataloget i cachen, cacher i deres egen mappe
- **Hele Steam-kataloget (valgfrit, slået fra som standard):** *Indstillinger → Gem hele Steam-kataloget i cachen* indlæser applisten og præstationstallene for **hver app på Steam** (Web API-nøgle + SteamID64) og kører Steam-profiltjekket (»Steam lærer om dette spil«) for hvert spil med præstationer – dine egne spil først. Et nyt spil er så allerede kendt, når det kommer. Gemt, sorteret fra 0 til ∞, i `steam_catalog.json`.
- **Opdater eller genopbyg:** *Opdater katalog* spørger kun om nye og ændrede apps (også automatisk én gang om dagen); *Genopbyg katalog …* sletter `steam_catalog.json` og `profile_features_cache.json` efter et spørgsmål og starter fra nul. Det første fulde profiltjek tager cirka to dage i baggrunden (én butiksside hvert 2,5. sekund), derefter tilføjes kun nye spil.
- **Gratispakker** genbruger katalogets præstationstal og spørger ikke længere Steam om dem.
- **Cachemappe:** Hver cache ligger nu i sin egen mappe, adskilt fra indstillinger og fremskridt – standard `<data folder>\cache`, enhver anden mappe kan vælges i indstillingerne. Eksisterende cacher flytter dertil én gang, intet overskrives eller indlæses igen; appopdateringer rører dem aldrig. Begge programmer bruger den samme mappe (nøglen `cache_dir` i `config.json`).
- **Test:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Tilføjet – Indbyggede Windows ARM64-downloads
- **Windows ARM64:** nye downloads til bærbare med ARM (f.eks. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Vinduet kører som ægte ARM64-kode i stedet for i Windows' x64-emulering.
- **Steam-delen forbliver x64:** Valve leverer kun Steam-biblioteket (`steam_api64.dll`) til x64, og et ARM64-program kan ikke indlæse det. Derfor forbliver den lille worker pr. spil x64 og kører i Windows' emulering, præcis som selve Steam på bærbare med ARM. Den følger med i ARM64-downloadfilen som `steam_worker_x64.exe`.
- **Opdateringer forbliver ARM64:** ARM64-versionen opdaterer kun til ARM64-filer, x64-versionen vælger dem aldrig.
- **Test:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI bygger begge programmer på en rigtig Windows ARM64-maskine

## [1.1.7] – 2026-12-20

### Ændret – Hver JSON-fil er læselig og sorteret
- **Sorteret A til Å, 0 til uendelig:** Hver datafil, programmet skriver (indstillinger, lister over færdige spil, Steam-profiltjek, butikscacher, priser …), har nu sine poster i læserækkefølge: navne alfabetisk, AppID'er efter værdi (9 før 10 før 100). Et nyligt tjekket spil sættes ind på sin plads i stedet for at blive føjet til i slutningen.
- **Læselig overalt:** Alle JSON-filer bruger nu det læselige layout med én post pr. linje, ingen er længere én endeløs linje. Logfilen er, som den er.
- **Rækkefølge med en betydning bliver:** Lister, hvis rækkefølge betyder noget (samlingsregler, søgerækkefølge, tidslinjer), beholder den. AppID-lister (udelukkelsesliste, ekstra AppID'er, pauseundtagelser) gemmes sorteret.
- **Ens i begge apps:** Python og Flutter skriver nøjagtig den samme fil. Eksisterende filer sorteres, næste gang de gemmes.
- **Test:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` udvidet

## [1.1.6] – 2026-12-20

### Tilføjet – Hver udgivelse har en pakke
- **Pakker til hver udgivelse:** Workflowet *Record a deployment* kontrollerer nu også, at versionen har sin pakke på ghcr.io. Hvis den mangler, bygger det den én gang fra den versions tag og offentliggør den. Kun 0.0.3 manglede; hver anden udgivelse havde allerede en.
- **Deployments til hver udgivelse:** Alle 111 udgivelser, fra 0.0.3 til 1.1.4, er nu registreret som GitHub-deployments, der linker til deres udgivelsesside.
- **Test:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Ændret – Windows' .exe-filer ligner ikke længere malware for Microsoft Defender
- **Egen bootloader:** Microsoft Defenders maskinlæring kaldte Portable-udgaven af v1.1.4 en »Trojan« – en falsk alarm. Årsagen er den færdige PyInstaller-bootloader (den lille udpakker i starten af .exe-filen), som tusinder af malwareprøver deler byte for byte. Hver udgivelse kompilerer nu sin egen bootloader fra kildekoden, og et tjek stopper udgivelsen, hvis den almindelige sniger sig ind igen.
- **Filoplysninger:** Hver .exe-fil til Windows nævner nu sin udgiver (Rheinwolf), produkt, version og ophavsret (højreklik → *Egenskaber* → *Detaljer*).
- **FAQ:** hvad du gør, når Defender eller en anden virusscanner anmelder programmet.
- **Test:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Tilføjet – Fuldstændig køreplan, hver udgivelse bliver en deployment
- **Køreplanen er fuldstændig igen:** Køreplanen i README (engelsk og alle 16 oversættelser) viser igen hver udgivet version, fra 0.0.2 til 1.1.4. En ny test sikrer, at ingen version kan udgives uden sin række i køreplanen.
- **Deployments:** Hver færdig udgivelse registreres nu som en GitHub-deployment (miljøet *release*), der linker til sin udgivelsesside – først når alle filer er uploadet. Ældre versioner kan registreres med det nye workflow *Record a deployment*.
- **Test:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Tilføjet – Steam-profiltjek: forklaret i indstillingerne + start forfra
- **Indstillingerne viser tjekket:** Under *Som Steam-profilen* siger en live linje, hvor langt det er (f.eks. *1.514 af 2.600 spil tjekket – kører, højst cirka 45 min tilbage*; når det er færdigt: hvor mange der tæller, hvor mange Steam udelader, hvor mange der ikke har en butiksside), plus en enkel forklaring på, hvorfor tallet begynder som et skøn og bliver nøjagtigt spil for spil.
- **Start kontrol forfra …** (spørger først) sletter `profile_features_cache.json` helt, inklusive dens sikkerhedskopi, og tjekker hvert spil igen – til når tallet ser forkert ud, eller tjekket stoppede med fejl. Et tjek, der stadig kører, stopper og kan ikke skrive den gamle fil tilbage.
- **Rettet – Steam-profiltallet var for højt:** Genvejene »mere end 100 præstationer« og »Steam-byttekort« talte som »tæller på profilen« – forkert for ældre spil (»18+«: 5.000 præstationer, »Deuterium Wars«: kort, begge udeladt af Steam). Hvert spils butiksside læses nu; gamle cacher glemmer deres »tæller«-svar én gang og tjekker dem igen.
- **Test:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Tilføjet – Kør videre ved siden af uret + vindueshukommelse
- **Hvad X'et gør:** *Indstillinger → Ekstra → Vinduets X-knap*: spørg hver gang, kør videre ved siden af uret, eller afslut. Spørgsmålet har *Husk mit valg*.
- **Ikonet ved siden af uret (meddelelsesområdet):** venstreklik = lille oversigt i appens farver (Spilletid, Præstationer, Gratispakker med status, fremskridtsbjælke, tal og resttid), dobbeltklik = åbn vindue, højreklik = menu med status, *Åbn vindue*, start/stop af Spilletid og Præstationer og *Afslut*. Værktøjstippet viser et resumé på én linje. Valgfrit: Minimeringsknappen skjuler også dér. Taler direkte med Windows, ingen ekstra pakker.
- **Vindueshukommelse:** Skærm, position, størrelse og maksimeret/fuld skærm (**F11**) kommer tilbage ved næste start. Hvis den skærm er væk, åbner vinduet på hovedskærmen i stedet for uden for skærmen.
- **Autostart *minimeret*** går ned ved siden af uret, når ikonet er i brug.
- **Test:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Rettet – *Forbind Claude Desktop* med nyere versioner af Claude Desktop
- **Den rigtige fil igen:** Nyere versioner af Claude Desktop har flyttet deres data til `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Knappen skrev stadig i den gamle mappe, hvor der kun er en »flyttet«-note tilbage, så Claude aldrig så programmet. Den finder nu den nye mappe (direkte eller gennem noten) og skriver dér; når Claude er flyttet, lades de gamle mapper i fred.
- **»Forbundet« siger sandheden:** En gammel post i en mappe, Claude ikke længere læser, tæller ikke længere som forbundet.
- 🔒 Stadig kun filer med navnet `claude_desktop_config.json`, i en mappe `Claude` eller i en mappe `claude_<id>` direkte inde i `Claude-Data`. Fra noten tages kun mappenavnet, aldrig en sti.
- **Test:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Tilføjet – AI-assistenter (MCP)
- **AI-assistenter (MCP):** Programmet taler **MCP** (Model Context Protocol), den åbne standard, som Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio og mange flere forstår. Én grænseflade til enhver AI – ingen af dem har brug for sin egen.
- *Indstillinger → AI-assistenter (MCP) → Tillad AI-assistenter.* Klik på **Forbind Claude Desktop** – eller **Andre AI-apps…**, vælg din app, og kopiér den tekst, den viser.
- **Altid (kun læsning):** status for alle tre tilstande med resttid · søg i de store lister (tusinder af spil) efter navn, tilstand, fremskridt, timer eller åbne præstationer · statistik for en liste · find ét spil overalt · loggen (hemmeligheder filtreret) · hændelser (kørsel færdig, mål nået, pakker tilføjet) · denne manual på 17 sprog.
- **Kun med *Tillad styring*:** start/stop Spilletid, Præstationer og Gratispakker · genindlæs biblioteket · spil på én gang · start/stop ét spil. Præstationer kræver desuden et *ja* fra dig i chatten: AI'en skal spørge først.
- 🔒 Lytter **kun på 127.0.0.1** – intet på dit netværk eller internettet kan nå den. Kræver sin **egen nøgle** (ikke telefonkoden). 10 forkerte nøgler låser den i et minut. Udleverer aldrig Steam Web API-nøglen, logincookies, telefonkoden eller dens hemmelighed. Loglinjer filtreres.
- **Test:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Tilføjet – Præstationstal som Steam-profilen
- **To optællinger, hver kan slås til eller fra:** *Hele biblioteket* lægger hver præstation i hvert spil, du ejer, sammen (som før). *Som Steam-profilen* udelader de spil, hvis butiksside siger »Steam lærer om dette spil« – Steam tæller dem ikke med i profilens tal for præstationer og gennemførte spil, og derfor viste profilen færre. Begge kontakter er i Indstillinger ved siden af *Lås naturligt op*; *Hvorfor to tal?* forklarer det i detaljer.
- **Sådan finder appen ud af det:** Mere end 100 præstationer eller Steam-byttekort tæller altid; ellers læses butikssiden én gang (én side hvert 2. sekund, så Steam aldrig blokerer) og huskes i `profile_features_cache.json` (fælles for begge programmer).
- **Test:** 9 nye test (`test_profile_features.py`), 579 i alt.

## [1.0.8] – 2026-12-20

### Tilføjet – Kombineret mål: betalte spil efter pris, alt andet efter spilletid
- **Ny måltilstand *Kombineret*:** Spil med en pris idler, til deres mål for pris pr. time er nået (for eksempel 0,00 €/t), mens gratis spil, gratis licenser, apps, værktøjer og spil uden pris idler til den faste målspilletid – begge i én kørsel.
- **Sikker start:** Mens priserne stadig indlæses, starter intet; med en målspilletid på 0 idles kun spil med en pris.
- **Skift mål under en kørsel:** At skifte mellem fast spilletid, endeløs, pris pr. time og kombineret (eller ændre timer eller målet i €/t), mens Spilletid kører, spørger nu først. Efter et ja bygges køen om, og kørende spil, hvis resttid ændrer sig, genstarter med det samme med den nye resttid – den tid, de allerede har kørt, tæller.
- **Test:** 6 nye test (`test_price_target.py`, `test_live_retarget.py`), 570 i alt.

## [1.0.7] – 2026-12-20

### Tilføjet – Samlet resttid for alle tre tilstande
- **Ét sluttidspunkt for det hele:** En ny stribe *Samlet resttid (alle tilstande)* øverst i Oversigt siger, hvor længe det varer, til Gratispakker har hentet alt, hver præstation er låst op, og hvert spil har nået sine måltimer. Tilstandene kører side om side, så det er ikke summen af de tre resttider, men det øjeblik, hvor den langsomste tilstand er færdig – *flaskehalsen*, nævnt lige ved siden af datoen.
- **Parallelt med vilje:** Hentede spil ankommer med den målte hastighed for Gratispakker, et spil med præstationer låses først op og idles bagefter, Præstationer og Spilletid beholder deres egne grænser og deler Steams 32 pladser. Din døgnrytme gør køretiden til en rigtig dato. Når intet kører, vises de trin i Gratispakker, du har sat hak ved, på forhånd. Hold musen over den for at se beregningen trin for trin.
- **Test:** 13 nye test (`test_total_eta.py`, tilfælde fælles med Flutter-programmet), 564 i alt.

## [1.0.6] – 2026-12-20

### Ændret – indstillingssiden bruger bredden på store skærme
- **Op til tre kolonner:** I et bredt vindue (fra cirka 2100 px, f.eks. en 32"-skærm i fuld skærm) viser fanen Indstillinger sine grupper i tre kolonner, fra cirka 1300 px i to, derunder i én som før. Hvilken gruppe der er i hvilken kolonne, ligger fast, så intet hopper rundt.
- **Rækker ombrydes i stedet for at blive skåret af:** Rækker af knapper og felter, der ikke længere passer i en smallere kolonne, fortsætter på næste linje, og lange hjælpetekster ombrydes til kolonnens bredde.
- **Test:** 3 nye test (`test_settings_layout.py`), 551 i alt.

## [1.0.5] – 2026-12-19

### Rettet – »session udløbet«, selvom du var logget på
- **Ingen falsk »session udløbet« mere:** Efter cirka 30 hentninger på få minutter besvarede Steam de næste ved at sende dem til sin loginside – mens selve login var i orden (tjekket sagde *logget på* hver gang). Appen tog det for en udløbet session, fornyede den igen og igen og bad til sidst om nye cookies. Nu kontrollerer den login: logget på, men alligevel sendt til loginsiden = Steams aktiveringsgrænse, så den normale ventetid starter, og sessionen lades i fred.

### Ændret – Gratispakker henter kun pakker
- **Ingen automatisk kæde mere:** *Start* i Gratispakker henter nu kun pakker – med ventetid og, hvis den er slået til, den endeløse løkke, der henter de næste pakker efter ventetiden. Kontakterne *Genindlæs bibliotek*, *Lås præstationer op* og *Idle spilletid* er væk: Præstationer og Spilletid startes på deres egne faner, og Gratispakker overtager dem ikke længere. Gamle indstillinger slås automatisk fra.
- **Test:** 7 nye test (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 i alt.

## [1.0.4] – 2026-12-19

### Rettet – Hver udgivelse indeholder præcis sin egen version
- **Udgivelsen bygger det rigtige commit:** Hvert byggejob i en udgivelse henter nu præcis det commit, der startede den. Før tog et job det, `main` pegede på, da det startede, så en pull request, der blev merget under en bygning, kunne havne under det forrige versionsnummer, eller en version blev sprunget over (v1.0.0 fik ingen downloads på den måde).
- **Test:** 3 nye test (`test_release_workflow.py`), 541 i alt.

## [1.0.3] – 2026-12-19

### Rettet – pakker tilføjes i den rækkefølge, listen viser
- **Den synlige top tages først:** Med *Butiksscanning: nyeste* og listen sorteret efter præstationer tog programmet de nyeste titler (ofte uden et kendt antal præstationer, altså langt nede på listen), mens toppen af listen aldrig rykkede sig. Det tager nu pakkerne præcis i den rækkefølge, listen viser: Titlen øverst tjekkes, tilføjes og forlader listen *Åbne*, så rykker den næste op.
- **Test:** 3 nye test (`test_claim_follows_view.py`), 538 i alt.

## [1.0.2] – 2026-12-19

### Rettet – Lagring, der tåler nedbrud, begge programmer på én gang
- **Ingen tabte eller halvt skrevne filer mere:** Hver datafil (indstillinger, færdige spil, historikken over gratispakker, cacher, telefonfjernbetjeningens certifikat …) skrives til en midlertidig fil med et unikt navn, kontrolleres og skiftes først derefter ind. Et nedbrud, et strømsvigt eller en fuld disk bevarer den forrige version.
- **Automatisk reparation:** Den seneste gode version bliver som `<file>.bak`. En beskadiget fil gendannes fra den ved start, den beskadigede gemmes som `<file>.corrupt`, og programmet siger det til dig.
- **Python og Flutter på samme tid:** Når der gemmes, skrives kun de indstillinger, du har ændret, og det, det andet program har ændret i mellemtiden, beholdes (samme indstilling: den seneste lagring vinder); lister over færdige spil flettes.
- **Mislykkede lagringer vises:** En fuld disk eller manglende skriveadgang giver nu en tydelig besked i stedet for at mislykkes i stilhed.
- **Flere hemmeligheder skjult i loggen:** Telefonfjernbetjeningens token og parringskode og IsThereAnyDeal-nøglen maskeres også.
- **Udgivelse kun med grønne test:** En udgivelse bygges først, når alle Python- og Flutter-test er bestået.
- **Dokumentation:** README's indledning, banner og overskrifter er rettet på alle 17 sprog; wikisiden *Data og privatliv* forklarer sikker lagring.
- **Test:** 35 nye test (sikker lagring, indstillingernes kompatibilitet med Flutter-programmet ved hjælp af fælles testdata, grænsefladetekster, installationsprogrammets AppId'er), 535 i alt.

## [1.0.1] – 2026-12-19

### Ændret – Design Alpha: liste over kopierede filer i stedet for snurren
- **Installationsprogrammet Design Alpha – live filliste:** På installationssiden viser Design Alpha nu hver fil, det lige har kopieret, i en liste, der ruller med, med en tæller (*123 filer kopieret*). Den kredsende komet er væk. Det normale installationsprogram er uændret.
- **Test:** Installationstest opdateret, 500 i alt.

## [1.0.0] – 2026-12-19

### Rettet – Early Access blev ikke genkendt, en forkert ventetid
- **Early Access genkendes nu:** 0.9.8 skrev stadig »intet gratis SubID« for Idle Medieval Tavern. Årsagen: Hver Steam-butiksside har en stilregel, der nævner købsboksen, selv når siden slet ikke har nogen købsboks, og tjekket tog den for en. Kun en rigtig købsboks tæller nu, så listen siger *Early Access uden købsmulighed – sælges ikke længere til nye spillere*. Når `/api/appdetails` intet ved om en app (afnoterede spil), læses selve butikssiden også i stedet for »ingen butiksside for din konto«.
- **Lukkede playtests:** Gridiron, NightSpawn og lignende sider tilbyder kun *Anmod om adgang* – listen siger nu *lukket playtest – kun via »Anmod om adgang« på butikssiden*.
- **Steam bestemmer over grænsen, ikke vores tæller:** Den egen tæller (cirka 30 pr. 90 minutter) gætter kun på Steams grænse; manuelle tilføjelser og den anden app kan få den til at løbe i forvejen (den viste 32/30, mens det stadig virkede at tilføje manuelt). Når den siger »fuldt«, prøves den næste pakke alligevel: Hvis Steam accepterer den, bestemmer Steam fra da af, til det selv melder grænsen; først da starter ventetiden.
- **Test:** 8 nye test (`test_store_page_reason_real.py`), 500 i alt.

## [0.9.9] – 2026-12-19

### Ændret – Klogere installationsprogram, valgfrit nyt udseende
- **Et kørende program lukkes først:** Før installationen kontrollerer Windows-installationsprogrammet, om programmet kører fra sin installationsmappe, og spørger, om det skal lukkes. Det lukker det først blidt (som et klik på X'et, så idlingen stopper pænt) og bestemt, hvis det stadig kører efter 6 sekunder. Portable kopier andre steder kører videre.
- **Skrivebordsgenvej ved opdatering:** En opdatering viser nu afkrydsningsfeltet *Behold genvejen på skrivebordet*, med hak, når genvejen er på dit skrivebord. Fjern hakket, og genvejen fjernes. Kombi-installationsprogrammet gør det samme for begge programmer.
- **Design Alpha:** et ekstra installationsprogram `…-Setup-Design-Alpha.exe` med et nyt mørkt udseende (baggrundsbillede, velkomstside, indtoning, animation under installationen). Det installerer nøjagtig det samme program.
- **Test:** 5 nye installationstest (`test_combo_installer.py`), 492 i alt; Windows-prøvekørslen kontrollerer nu også lukningen og genvejen.

## [0.9.8] – 2026-12-19

### Ændret – En tydelig årsag for hver titel uden en gratis licens
- **Tydelige årsager i stedet for »intet gratis SubID«:** Når en butiksside intet har at tilføje, siger listen nu hvorfor: *koster penge (17,49€, -75%)* for spil, der kun er nedsat eller i en gratis weekend, *Early Access uden købsmulighed – sælges ikke længere til nye spillere*, *taget ud af salg*, *ikke udkommet endnu (kommer snart)*, *kun free-to-play gennem Steam-klienten* eller *ingen købsmulighed på butikssiden – afnoteret eller sælges ikke i din region*. Betalte titler havner i gruppen *koster penge* og tjekkes igen efter en uge. Poster, der blev sprunget over før, beholder deres gamle tekst, til du bruger *Prøv oversprungne igen*.
- **Test:** 10 nye test (`test_no_free_sub_reason.py`), 487 i alt.

## [0.9.7] – 2026-12-19

### Rettet – Tællere under søgningen, vinduer på den rigtige skærm
- **Tællere, mens søgningen kører:** *Indlæst / i alt* viser Steams samlede tal med et *~*, til hver side er indlæst (Steam anslår det kun), og *åbne* tæller kun titler, der allerede er indlæst – det samme tal som fanen *Åbne*, f.eks. *10.530 åbne · ~13.104 ikke indlæst endnu*. Før talte titler, der endnu ikke var indlæst, som åbne (23.634 i stedet for 10.530). Fremskridtslinjen lyder *Indlæst: 11.600 / ~24.704*.
- **Vinduer åbner på den rigtige skærm:** Ekstra vinduer (genindlæsningsdialog, historik, licensoprydning …) og meddelelsesbokse åbner centreret over programvinduet, på samme skærm. Før satte Windows dem øverst til venstre på hovedskærmen – med programmet i fuld skærm på en anden skærm lignede det et nedbrud.
- **Test:** 8 nye test (`test_dialog_place_and_counts.py`), 477 i alt.

## [0.9.6] – 2026-12-19

### Ændret – Prøv beskyttede præstationer igen
- **Knappen til at prøve igen er flyttet:** *Prøv beskyttede igen* sidder ikke længere mellem fanerne i Præstationer som en ekstra fane. Den vises kun på fanen *Tjekket – beskyttet*, adskilt og uden tal: *🔁 Prøv igen ▾* åbner en menu med *Alle beskyttede titler (n)*. En enkelt titel går tilbage til *Åbne* med et højreklik › *🔁 Prøv denne beskyttede titel igen*.
- **Test:** 4 nye test (`test_retry_protected_menu.py`), 469 i alt.

## [0.9.5] – 2026-12-19

### Ændret – Cachen til Gratispakker er læselig
- **Læselige cachefiler:** `free_cache.json` (søgningen i Gratispakker) og `appdetails_cache.json` (priser, basisspil) gemmes nu som en pæn liste: indrykket, én post pr. linje, i stedet for én endeløs linje. Du kan åbne dem i enhver teksteditor og rulle ned. Eksisterende filer bliver læselige, næste gang de gemmes (en hvilken som helst søgning eller *🔄 Genindlæs*). Programmet læser begge layouts.
- **Test:** 3 nye test (`test_readable_json.py`), 465 i alt.

## [0.9.4] – 2026-12-19

### Tilføjet – Prøv beskyttede præstationer igen, en rigtig genindlæsning i Gratispakker, rækkemarkering
- **Prøv beskyttede igen:** Fanerne i Præstationer har en ny knap *🔁 Prøv beskyttede igen (n)*, ligesom *Prøv oversprungne igen* i Gratispakker. Den sender hver titel fra *Tjekket – beskyttet* tilbage til *Åbne*, og den næste præstationskørsel tjekker den igen mod Steams aktuelle liste. Præstationer, som Steam mærker som beskyttede (kun på serveren), kan stadig ikke låses op af noget værktøj – et nyt forsøg hjælper, når et spil er opdateret, eller noget mislykkedes før.
- **🔄 Genindlæs starter virkelig fra nul:** En kort dialog spørger, hvad der skal slettes: søgecachen (liste, samlet tal, præstationstal), App-detaljer-cachen (priser, basisspil), automatiske spring (koster penge, basisspil mangler, ingen gratispakke …) og, hvis du vil, dine egne manuelle spring. Valget huskes. Titler, der allerede er tilføjet, bliver altid. Tællerne begynder ved 0 og vokser igen, mens hele butikken gennemsøges. *⚡ Indlæs ALLE* beholder derimod alt og fortsætter kun, hvor den seneste søgning stoppede.
- **Rækkemarkeringen forsvinder:** Et klik et vilkårligt sted uden for en liste (over den, på en knap, i en anden liste) eller på en tom del af listen fjerner nu den markerede række. Når du vælger et punkt i en højrekliksmenu, bliver den.
- **Opdateringsfejl vises igen:** Hvis download af en opdatering mislykkedes, viser vinduet nu fejlmeddelelsen fra Steam Idle Automation i stedet for at gå ned i stilhed.
- **Test:** 12 nye test (`test_retry_protected_reload.py`), 462 i alt.

## [0.9.3] – 2026-12-19

### Rettet – Gratispakker: gratis basisspil, betalte spil, knappen til at prøve igen
- **Gratis basisspil først:** Når en DLC kræver et basisspil, der selv er gratis (free-to-play eller foræret væk med -100 %), tilføjer programmet først basisspillet og derefter DLC'en i stedet for at springe DLC'en over for altid. Nogle free-to-play-spil (f.eks. *Simutrans*) kan kun tilføjes i Steam-klienten – så siger DLC'en det, og højreklik › *Tilføj basisspillet i Steam (klient)* åbner Steams installationsvindue (bare luk det, spillet bliver i dit bibliotek).
- **Spring kommer tilbage af sig selv:** DLC'er, der venter på et basisspil, går tilbage til *Åbne*, så snart du ejer basisspillet.
- **Betalte spil forsøges ikke længere:** Steams »gratis«-søgning viser også spil i en gratis weekend eller prøveperiode (f.eks. *Battlefield 6* til 17,49 €). De springes nu over som *Koster penge*, før programmet overhovedet leder efter en licens.
- **Knappen til at prøve igen er rettet:** *Prøv oversprungne igen ▾* åbner en menu: alle oversprungne pakker (undtagen dem, du allerede ejer, og dem, du selv har sprunget over) eller én slags spring, hver med sit antal. Før tog den kun »afviste« pakker tilbage, så den så ikke ud til at gøre noget. Spring med »koster penge« tjekkes igen efter en uge.
- **Test:** 13 nye test (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Rettet – DLC'er og mods uden deres basisspil
- **Basisspillet findes ordentligt:** Fællesskabsmods (f.eks. *Turok 2: Rok Match*) tjekkes nu også – Steams butiksdata nævner intet basisspil for dem, så programmet læser det på butikssiden. Når Steams tjeneste med app-detaljer er optaget (cirka 200 forespørgsler pr. 5 minutter), spørges butikssiden i stedet, så en DLC ikke længere smutter igennem.
- **Et bart HTTP 500 er ikke længere en »mulig ventetid«:** Steam afviser en DLC uden dens basisspil med et tomt HTTP 500. Programmet tjekker nu butikken med det samme; hvis basisspillet mangler, springes pakken over for altid (*kræver basisspillet … – Steam afviste hentningen*) og tæller ikke med i gættet på ventetiden. Hvis Steam sender sin egen sætning, vises den ordret.
- **Sprunget over forbliver sprunget over:** Pakker, der er gemt som sprunget over, dukker ikke længere op øverst i fanen *Åbne* med et gammelt mærke *Fejl* efter *Prøv alle afviste igen*. At hente en enkelt pakke manuelt bruger de samme tjek.
- **Test:** 13 nye test (`test_dlc_base_game.py`), 437 i alt.

## [0.9.1] – 2026-12-19

### Tilføjet – Start sammen med pc'en, og fortsæt efter en genstart
- **Autostart:** *Indstillinger › Start sammen med pc'en* tilføjer en loginpost for denne udgave (Windows' registreringsdatabase *Run*, Linux' autostartmappe, macOS LaunchAgent; ingen administratorrettigheder). Valgmuligheder: *fortsæt derefter idlingen* (til) venter, til Steam kører, plus en henstand (60 s, kan indstilles) og genstarter Spilletid og/eller Præstationer, hvis de kørte før genstarten; *minimeret* (til). Stop-knappen sletter noten (`resume.json`, fælles for begge udgaver); at lukke vinduet gør ikke, så et strømsvigt eller en genstart fra Windows Update afslutter ikke længere en lang idlekørsel.
- **Test:** 13 nye test (`test_autostart.py`), 424 i alt.

## [0.9.0] – 2026-12-19

### Dokumentation – Fuldstændig wiki
- **12 wikisider på 17 sprog:** installation, kom godt i gang, spilletid, præstationer, Gratispakker, ekstra værktøjer, telefonfjernbetjening, indstillingsoversigt (hver indstilling med sin standard), data og privatliv, FAQ og fejlfinding, udviklervejledning.
- **Altid aktuel:** Hver ændring af en funktion eller indstilling opdaterer wikien i samme pull request; en ny test (`tests/test_wiki.py`) kontrollerer, at hver side findes på alle sprog, og at wikilinks virker.
- **Intet ændrer sig i selve programmet.**

## [0.8.9] – 2026-12-19

### Rettet – Gratispakker fortsætter efter en internetafbrydelse
- **Ingen falske fejl mere:** Når internettet falder ud, markeres pakker ikke længere som mislykkede (»netværksfejl på butikssiden«). Programmet opdager, at Steam slet ikke kan nås, viser »📡 Intet internet 0:12:34« og venter.
- **Genoptager af sig selv:** Det tjekker hvert 10.–60. sekund og fortsætter med den samme pakke, så snart forbindelsen er tilbage; loggen siger, hvornår den forsvandt, og hvornår den kom tilbage. En afbrydelse tæller ikke længere som en afvisning fra Steam, så den hverken kan foregive en ventetid eller automatisk springe gode pakker over.
- **Butiksscanning:** En afbrydelse bruger ikke længere scanningens forsøg op – scanningen holder pause og genoptages, hvor den stoppede.
- **Test:** 10 nye test (`test_offline_resume.py`), 406 i alt.

## [0.8.8] – 2026-12-19

### Dokumentation – Wikien taget tilbage indtil videre
- **Kom for tidligt:** Wikien fra v0.8.7 er ude igen for øjeblikket, så v0.8.9 kan komme først. Den vender fuldstændig tilbage i v0.9.0.
- **Intet ændrer sig i selve programmet.**

## [0.8.7] – 2026-12-19

### Dokumentation – Fuldstændig wiki
- **12 wikisider på 17 sprog:** installation, kom godt i gang, spilletid, præstationer, Gratispakker, ekstra værktøjer, telefonfjernbetjening, indstillingsoversigt (hver indstilling med sin standard), data og privatliv, FAQ og fejlfinding, udviklervejledning.
- **Altid aktuel:** Hver ændring af en funktion eller indstilling opdaterer wikien i samme pull request; en ny test (`tests/test_wiki.py`) kontrollerer, at hver side findes på alle sprog, og at wikilinks virker.
- **Intet ændrer sig i selve programmet.**

## [0.8.6] – 2026-12-19

### Dokumentation – Fællesskabsstandarder og wiki
- **Fællesskabsfiler:** nyt adfærdskodeks, vejledning til bidrag, sikkerhedspolitik (hvordan du melder en sårbarhed privat), tilgængelighedserklæring og supportside – alt på 17 sprog.
- **GitHub-skabeloner:** formularer til fejlmeldinger og ønsker om funktioner, et link til private sikkerhedsmeldinger og en tjekliste til pull requests.
- **Wiki:** startside, installation og FAQ på 17 sprog; siderne ligger i `docs/wiki/` og kopieres automatisk til GitHub-wikien ved hvert push.
- **Intet ændrer sig i selve programmet.**

## [0.8.5] – 2026-12-19

### Tilføjet – Statistikoversigt
- **Ny side Statistik:** titler, spillet kontra aldrig startet, samlet spilletid, gennemsnit og median pr. spillet spil, et diagram over fordelingen af spilletid og dine mest spillede spil. Præstationer: låst op ud af det samlede antal, perfekte spil, påbegyndte spil og gennemsnitlig gennemførelse.
- **Kontoværdi som SteamDB:** dit biblioteks værdi til normalpris, aktuel pris og laveste pris nogensinde (IsThereAnyDeal-nøgle), værdien af spil, du aldrig har spillet, din samlede pris pr. time, hvor mange spil der allerede afrundes til 0,00 €/t, og to lister: dyreste timer og spil næsten på 0,00 €/t. *Indlæs priser* henter butikspriser uden en API-nøgle; egne priser vinder altid.
- **Test:** 6 nye test (`test_stats_dashboard.py`), 396 i alt.

## [0.8.4] – 2026-12-19

### Sikkerhed – Sikrere opdateringer og telefonfjernbetjening
- **Kontrollerede opdateringer:** Den indbyggede opdatering downloader kun fra GitHub over HTTPS, kontrollerer den SHA-256-kontrolsum, som GitHub offentliggør for hver udgivelsesfil, og afviser en fil, der ikke passer – før installationsprogrammet starter med administratorrettigheder. Downloads lægges nu i en frisk privat midlertidig mappe, og et filnavn kan ikke længere pege uden for den.
- **Telefonfjernbetjening:** Fejlsvar indeholder ikke længere intern fejltekst (den kunne røbe mappenavne på pc'en), og listen over forsøg med forkerte koder er begrænset, så mange gættende adresser ikke kan fylde hukommelsen.
- **Kodescanning kontrolleret:** Alle 118 fund fra GitHubs kodescanning (CodeQL) blev gennemgået. De er falske alarmer: De »ukontrollerede« stier kommer fra dine egne indstillinger, miljøvariabler, test og byggescripts, og programmer startes altid uden en shell. Det eneste, det var værd at styrke, blev rettet: Linux-AppImage-placeringen er kun betroet, hvis den virkelig peger på en `.AppImage`-fil.
- **Test:** 6 nye test af opdateringsdownloaden (forkert kontrolsum, fremmede værter, omdirigeringer, usikre filnavne).

## [0.8.3] – 2026-12-19

### Tilføjet – Idlemålet »pris pr. time«
- **Nyt mål pr. spil:** I stedet for én fast målspilletid kan hvert spil køre, til dets pris pr. time når et mål (Indstillinger › Mål). Standardmålet er 0,00 €: Spillet kører, til pris ÷ timer afrundes til 0,00 € (under 0,005 €), f.eks. 0,49 € → 98 t, 1,79 € → 358 t. En valgfri øvre grænse forhindrer, at dyre spil kræver tusinder af timer. Gratis spil og spil uden pris udelades.
- **Fire priskilder:** normal Steam-pris (standard), aktuel pris med udsalg, laveste Steam-pris nogensinde (IsThereAnyDeal, kræver din egen gratis nøgle; uden en bruges den normale pris) eller kun dine egne priser. Butikspriser kommer uden en API-nøgle og gemmes i cachen i en dag i `prices_cache.json`.
- **Egne priser:** Højreklik på et spil › *Angiv min egen pris…*, eller importér en CSV (`AppID;price` eller `name;price`). En egen pris vinder altid og gemmes i `own_prices.json`, fælles for begge apps. Oversigten viser hvert spils eget mål (f.eks. 12,3 / 98).
- **Test:** 8 nye test (`test_price_target.py`), 384 i alt.

## [0.8.2] – 2026-12-19

### Sikkerhed – Certifikater fra gennemprøvede biblioteker
- **Ingen egen kryptografi mere:** Telefonfjernbetjeningens nøgle og certifikat laves nu af pakken `cryptography` (OpenSSL) i stedet for vores egen kurvematematik.
- **Intet ændrer sig for dig:** de samme filer, parrede telefoner virker stadig, fingeraftrykket ændrer sig kun, når der alligevel er brug for et nyt certifikat.
- **Kørsel fra kildekoden:** `start.bat` / `start.sh` installerer selv `cryptography`, hvis det mangler; uden det kører fjernbetjeningen ukrypteret og siger det i loggen.
- **Test:** certifikattest skrevet om (kontrolleret med OpenSSL), 376 i alt.

## [0.8.1] – 2026-12-19

### Ændret – Klogere tidsskøn (resttid)
- **Gratispakker i etaper:** Skønnet deler nu den åbne liste op i forventede hentninger og hurtige spring (lært af dine kørsler) og begynder med Steams rigtige grænse på cirka 30 licenser pr. 90 minutter (≈ 20 i timen) i stedet for appens egen tællerindstilling. Derefter skifter det til din målte hastighed; de seneste dage tæller mere end gamle.
- **Døgnrytme:** Programmet lærer, i hvilke timer det faktisk kører. Sluttidspunktet er nu en rigtig kalenderdato i stedet for »hvis pc'en aldrig sover«.
- **Forklaret, når du holder musen over:** Peg på et resttidskort for at se hver etape: åbne pakker, forventede hentninger og spring, målt hastighed, ren køretid, din rytme og et realistisk interval (fra – til).
- **Spilletid og Præstationer:** Mens Gratispakker kører, viser kortet også, hvor lang tid det tager inklusive de spil, der stadig er på vej. Præstationer lærer opstartstiden og sekunderne pr. præstation af færdige spil (en lillebitte lineær model – én kunstig neuron).
- **Fælles læringsfil:** Begge programmer læser og skriver nu den samme `eta_stats.json` (version 2) og bevarer hinandens data.
- **Test:** 5 nye test, 376 i alt.

## [0.8.0] – 2026-12-19

### Tilføjet – Valgfri oprydning i biblioteket, klogere oprydning i gratis licenser
- **Ryd op i samlinger (valgfrit):** En ny knap i Indstillinger bygger ekstra Steam-samlinger ud fra regler, du sætter hak ved: hovedgenre i butikken, spilletid (aldrig / under 1 t / 1–10 t / over 10 t), installeret på denne pc, gratis licenser / apps og 100 % præstationer. Intet sker som standard. Dine egne samlinger og din sortering røres aldrig: Appen skriver og fjerner kun samlinger, den selv har oprettet (markeret med et præfiks i navnet). Steam skal være lukket, hver skrivning laver først en sikkerhedskopi, og *Gendan sikkerhedskopi …* lægger den tilbage.
- **Oprydningen i gratis licenser ved, hvad en pakke er:** ny kolonne *Type* (spil, demo, DLC, software, andet) og kolonne *Præstationer*, læst fra Steam-butikken og gemt i cachen i 30 dage, plus et typefilter, f.eks. kun *Demo*.
- **Spil med præstationer er beskyttet:** *Beskyt spil med præstationer* er slået til som standard. Sådanne licenser er grå, kan ikke vælges og holdes ude af en fjernelse, så gratis spil med præstationer bliver, mens demoer kan ryge.
- **Test:** 12 nye test (`test_collections_tidy.py, test_license_cleanup.py`), 371 i alt.

## [0.7.9] – 2026-12-19

### Rettet – Timer for kørende spil blev vist for højt
- **Timer for kørende spil:** Mens et spil idlede, lagde oversigten hele køretiden oven i Steams tal. Men biblioteket opdateres med få minutters mellemrum, og Steams tal indeholder allerede en del af kørslen – så kørslen blev talt to gange. Et spil viste f.eks. 30,8 / 26 t, selvom det virkelig havde 25,9 t, og det så ud, som om målstoppet ikke virkede. Selve stoppet var altid rigtigt (hvert spil kører kun til målet + 6 min). Nu viser listen *timer ved start + kørt tid* (Steams tal vinder kun, når det er højere).
- **Test:** 3 nye test (`test_live_hours.py`), 348 i alt.

## [0.7.8] – 2026-12-19

### Tilføjet – Håndtering af gemte spil
- **Gemte spil:** En ny knap i Indstillinger viser hvert spil med gemte spil fra Steam Cloud på denne pc (filer, størrelse, seneste ændring). Sikkerhedskopiér valgte spil eller dem alle som ZIP-filer i en sikkerhedskopimappe efter dit valg, behold de nyeste N pr. spil, og gendan enhver sikkerhedskopi. For at flytte gemte spil til en anden pc kopierer du sikkerhedskopimappen, vælger den dér og gendanner. Begge apps bruger det samme ZIP-format.
- **Sikker gendannelse:** Før hver gendannelse sikkerhedskopieres de aktuelle filer først (disse sikkerhedskopier ryddes aldrig væk), filer, der ikke er i sikkerhedskopien, lades i fred, usikre stier i en ZIP afvises, og appen advarer, når Steam stadig kører.
- **Rettet:** Knappen *Åbn* ved siden af datamappen har siden v0.7.6 vist teksten fra knappen til diskplads.
- **Test:** 12 nye test (`test_savegames.py`), 345 i alt.

## [0.7.7] – 2026-12-19

### Sikkerhed – Krypteret telefonfjernbetjening
- **HTTPS med pc'ens eget certifikat:** Telefonfjernbetjeningen kører nu krypteret (TLS). Programmet laver sit eget certifikat ved første start; begge programmer deler det (`remote_tls_cert.pem` ved siden af `config.json`).
- **Fastlåst certifikat (pinning):** QR-koden indeholder certifikatets fingeraftryk. Telefonappen accepterer kun det certifikat, så ingen på samme wi-fi kan lytte med eller udgive sig for at være din pc. *Indstillinger → Telefonfjernbetjening* viser fingeraftrykket.
- **Nyt certifikat – du bestemmer:** *aldrig*, *ved hver programstart* (standard) eller *hver X. dag/uge*. Parrede telefoner overtager selv det nye, sikret af en hemmelighed fra QR-koden – ingen ny scanning nødvendig.
- **Browser:** Webfjernbetjeningen viser en advarsel én gang pr. certifikat (lavet af programmet selv, ikke af en myndighed); det er forventet. Krypteringen kan slås fra.
- **Test:** 11 nye test, 344 i alt.

## [0.7.6] – 2026-12-19

### Tilføjet – Diskplads og installationer
- **Diskplads og installationer:** En ny knap i Indstillinger åbner et vindue med hver Steam-biblioteksmappe (ledig plads og en fyldningslinje), hvert installeret spil efter størrelse med datoen for seneste spil, en knap *Åbn mappe* og en knap *Afinstaller i Steam* (Steam står for afinstallationen).
- **Rester:** shadercache og workshopfiler fra spil, der ikke længere er installeret, plus forladte downloads og midlertidige mapper, med deres størrelser. Valgte rester ryger kun i papirkurven (Papirkurv i Windows, Papirkurv i macOS, papirkurven i Linux) – de slettes aldrig for altid, og det er aldrig en spilmappe.
- **Test:** 7 nye test (`test_storage.py`), 333 i alt.

## [0.7.5] – 2026-12-19

### Tilføjet – Ønskeliste og tilbudsalarm
- **Ønskeliste:** En ny knap *Ønskeliste …* på fanen Gratispakker viser din Steam-ønskeliste med dagens priser, rabatter og hvornår hvert udsalg slutter – største rabat først. Et dobbeltklik åbner butikssiden.
- **Tilbudsalarm:** Angiv en mindsterabat (standard 50 %) og/eller en prisgrænse, og hvor ofte der skal tjekkes (timer, 0 = fra). Nye tilbud skrives i loggen én gang pr. pris; når et udsalg slutter, glemmes spillet, så det næste udsalg meldes igen (`wishlist_alerts.json`). Virker uden login til Gratispakker – ønskelisten skal være offentlig, eller der skal være angivet en Web API-nøgle.
- **Test:** 8 nye test (`test_wishlist.py`), 326 i alt.

## [0.7.4] – 2026-12-19

### Tilføjet – Indløs mange Steam-nøgler på én gang
- **Indløs nøgler:** En ny knap *Indløs nøgler …* på fanen Gratispakker åbner et vindue. Indsæt en hvilken som helst tekst (en mail, en bundtside, en liste) – appen finder hver Steam-nøgle i den og indløser dem på din konto én efter én med få sekunders mellemrum, med login fra Gratispakker.
- Hver nøgle viser sit resultat (indløst, ejes allerede, ugyldig, allerede brugt, basisspil mangler, regionslåst …). Når Steams timegrænse er nået, stopper appen, og resten forbliver *venter*. Historikfilen `keys_redeemed.json` gemmer kun nøglerne forkortet (`ABCDE-*****-*****`).
- **Test:** 8 nye test (`test_key_redeem.py`), 318 i alt.

## [0.7.3] – 2026-12-19

### Tilføjet – Steams egen steamclient64.dll
- **Steams eget bibliotek:** Ud over et spils `steam_api64.dll` kan appen nu tale med Steam gennem Steam-klientens egen `steamclient64.dll` (som Steam Achievement Manager gør). Den passer altid til din Steam-version og kræver slet ikke noget installeret spil.
- *Automatisk* (standard) bruger fortsat et spils `steam_api64.dll` og skifter kun til Steams eget bibliotek, når der ikke findes nogen. *Altid Steams egen* (Indstillinger) bruger den hver gang.
- **Test:** 8 nye test (`test_steamclient.py`), 310 i alt.

## [0.7.2] – 2026-12-19

### Tilføjet – Pause, mens du selv spiller
- **Pause, mens du selv spiller:** Hvert 10. sekund ser appen efter, hvilke Steam-apps der kører (Windows' registreringsdatabase, registry.vdf i Linux). Når der kører et spil, som denne app ikke har startet, holder Spilletid, Præstationer og kortfarming pause – deres spil stopper, og de afbrudte går tilbage forrest i køen med den tid, de allerede har kørt.
- Når dit spil har været lukket i cirka 20 sekunder, fortsætter alt af sig selv. Værktøjer, der altid kører (Wallpaper Engine, SteamVR, redistributables, Linux-runtimes), tæller ikke med; tilføj flere AppID'er under *Tæller ikke som spil*. Slået til som standard, kan slås fra i Indstillinger.
- **Test:** 8 nye test (`test_play_detect.py`), 302 i alt.

## [0.7.1] – 2026-12-19

### Tilføjet – Farm byttekort
- **Farm byttekort:** En ny knap *Byttekort* i visningen Spilletid læser din emblemside på steamcommunity.com (med login fra fanen Gratispakker) og viser hvert spil, der stadig har kort tilbage, færrest kort først.
- *Start farming* idler op til N af disse spil på én gang (standard 4), ser på emblemsiden igen med få minutters mellemrum (standard 20), stopper spil, hvis kort er brugt op, og starter de næste, til der ikke er flere kort tilbage. Udelukkede spil springes over; farmingen deler Steams grænse på 32 spil med de andre tilstande.
- **Test:** 10 nye test (`test_card_farming.py`), 294 i alt.

## [0.7.0] – 2026-12-19

### Tilføjet – Ryd op i gratis licenser
- **Ryd op i gratis licenser:** En ny knap *Ryd op i gratis licenser …* på fanen Gratispakker viser de gratis licenser på din Steam-konto, som Steam lader dig fjerne – den samme liste som Steam › Konto › Licenser – med søgning og et filter *kun dem, denne app har hentet*.
- Vælg rækker, bekræft, og de fjernes én efter én med en kort pause. Intet fjernes af sig selv. Fjernede pakker hentes ikke igen af Gratispakker eller Vagten; at få en tilbage virker kun, så længe den stadig er gratis.
- **Test:** 6 nye test (`test_license_cleanup.py`), 289 i alt.

## [0.6.9] – 2026-12-19

### Tilføjet – Vagt for tidsbegrænsede gaver
- **Vagt:** En ny række på fanen Gratispakker spørger Steam-butikken med nogle timers mellemrum (du vælger hvor mange, 0 = fra), hvilke betalte spil der lige nu er 100 % nedsat – gratis at beholde – og henter selv de nye, mens appen er åben. Free-to-play-titler udelades.
- Den overholder din aktiveringsgrænse, springer det over, du ejer, allerede har hentet eller har sprunget over, og melder kun fundene, når automatisk hentning er slået fra, eller du ikke er logget på. *Tjek nu* kører den med det samme; rækken viser det næste og det seneste tjek. Slået fra som standard; begge apps deler filen free_watch.json.
- **Test:** 7 nye test (`test_free_watch.py`), 283 i alt.

## [0.6.8] – 2026-12-19

### Tilføjet – Naturlig oplåsning af præstationer
- **Lås naturligt op:** En ny kontakt i indstillingerne låser de mest almindelige præstationer op først – sorteret efter, hvor mange spillere på verdensplan der har dem – så din profil fyldes, som den ville hos en rigtig spiller, i stedet for i spillets interne rækkefølge.
- **Tilfældige pauser:** Ved siden af *Forsinkelse* er der nu et felt *til*. Når det er større end forsinkelsen, er hver pause mellem to præstationer en tilfældig længde derimellem (f.eks. 5–30 minutter). Forhåndsvisningen og bekræftelsen siger det. Begge dele er slået fra som standard; den gamle adfærd er den samme.
- **Test:** 4 nye test (`test_natural_unlock.py`), 276 i alt.

## [0.6.7] – 2026-12-19

### Tilføjet – Præstationsvisning for hvert spil (lås enkelte præstationer op eller igen)
- **Højreklik på et spil → Vis præstationer:** Et vindue viser hver præstation i spillet med dens tilstand, beskrivelse, datoen, hvor du låste den op, og hvor mange spillere på verdensplan der har den. Søgning og filteret *Alle / Låst op / Låst* er med. Teksterne kommer på din Steam-klients sprog.
- **Lås præcis det op eller igen, som du vælger** – med en bekræftelse, gemt på Steam med det samme. At låse igen (som i Steam Achievement Manager) fjerner også oplåsningsdatoen. Beskyttede 🔒 præstationer (kun spillets server må ændre dem) udelades. De automatiske kørsler rører stadig aldrig præstationer af sig selv.
- **Sådan virker det:** Workeren har to nye tilstande, `--list-achievements` og `--unlock` / `--lock` med præstationsnavne; Steam viser spillet som kørende i nogle sekunder, mens den læser eller gemmer.
- **Test:** 8 nye test (`test_achievement_view.py`), 272 i alt.

## [0.6.6] – 2026-12-19

### Tilføjet – Gratispakker: kun gaver, demoer virkelig slået fra
- **Kun gaver (−100 %):** Et nyt filter udelader spil, der altid er gratis (free-to-play), og beholder kun tidsbegrænsede gaver – dem, du beholder for altid, når de er hentet. Appen spørger Steam-butikken lige før hentningen (svarene gemmes i cachen i en uge i `appdetails_cache.json`).
- **Demoer virkelig slået fra:** Når *Demoer* er slået fra, genkendes demoer, der smutter gennem Steams søgning, nu på deres butiksdata og udelades også. Begge filtre skjuler kun pakker og gemmes aldrig som spring, så alt kommer tilbage, når du slår dem fra.
- **Test:** 5 nye test (`test_cost_filter.py`), 264 i alt.

## [0.6.4] – 2026-12-19

### Sikkerhed – Steams logincookies i Windows Legitimationsadministration
- **Ingen cookies i klartekst mere:** På Windows ligger de to Steam-cookies til Gratispakker (`sessionid`, `steamLoginSecure`) nu i Windows Legitimationsadministration (*Kontrolpanel › Legitimationsadministration › Windows-legitimationsoplysninger*, posten `SteamIdleAutomation/FreePackagesCookies`), krypteret med dit Windows-login. `config.json` har kun tomme felter, så en kopieret eller synkroniseret datamappe ikke længere indeholder dit Steam-login.
- **Flyttet automatisk:** Cookies, som en ældre version efterlod i `config.json`, flyttes dertil ved næste start og fjernes fra filen. Begge programmer deler posten, så det er nok at logge på én gang. At slå *Gem cookies* fra sletter den. macOS og Linux beholder den gamle adfærd indtil videre.
- **Test:** 7 nye test (`test_credstore.py`), 259 i alt.

## [0.6.3] – 2026-12-19

### Tilføjet – Beskyttede præstationer og refunderingsbeskyttelse
- **Beskyttede præstationer springes over:** Nogle præstationer kan kun gives af spillets egen server (Steam Achievement Manager kalder dem *protected*). Appen læser dem fra Steams lokale cache (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), forsøger ikke længere at låse dem op og regner et spil som færdigt, når der kun er beskyttede tilbage. Listen viser dem som `🔒 n`.
- **Refunderingsbeskyttelse:** Steam refunderer et spil inden for 14 dage efter købet, hvis det er spillet i under 2 timer. Spil, som appen ser for første gang, lades nu i fred, til 14 dage er gået, eller 2 timer er nået, så idling aldrig æder din refunderingsfrist. Appen husker, hvornår den så hvert spil første gang (`first_seen.json`, fælles for begge programmer); ved den allerførste start regnes hvert spil som gammelt, så intet holdes tilbage. Gratis licenser tæller ikke, og at starte et spil manuelt virker stadig. Indstilling: *Refunderingsbeskyttelse* (til), dage og timer kan ændres.
- **Test:** 8 nye test (`test_refund_protected.py`), 252 i alt.

## [0.6.2] – 2026-12-19

### Tilføjet – Gratispakker: tjek før hentning
- **Ejede spil direkte fra din Steam-konto:** Én forespørgsel til Steam (`/dynamicstore/userdata`) viser hver app og pakke, du ejer, plus din ønskeliste og ignoreringsliste. Pakker, du allerede har, forsøges slet ikke mere. Indstilling: *Ejet ifølge Steam-kontoen* (til).
- **Forhåndstjek:** Før en hentning spørger appen Steam-butikken, om pakken er en DLC eller et soundtrack, hvis basisspil du ikke ejer, eller ikke har nogen butiksside for din konto (regionslås, fjernet). Dem springer den over med det samme og gemmer med årsagen, så de ikke koster nogen af de ~30 aktiveringer pr. 90 minutter. Svarene gemmes i cachen i en uge (`appdetails_cache.json`). Indstilling: *Forhåndstjek* (til).
- **Nye filtre:** *Udelad ignorerede spil* (til) og *Kun ønskeliste* (fra). De skjuler kun pakker og gemmes ikke som spring, så alt kommer tilbage, når du slår dem fra.
- **Test:** 9 nye test (`test_store_userdata.py`), 244 i alt.

## [0.6.1] – 2026-12-19

### Tilføjet – Portable versioner til Linux og macOS
- **Linux AppImage:** Hver udgivelse har nu `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` og `…-linux-arm64-Portable.AppImage` – én fil, `chmod +x`, dobbeltklik. Intet installeres; `.tar.gz` og `.deb` er som før.
- **macOS Portable ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` indeholder den samme ad hoc-signerede `SteamIdleAutomation.app` som `.dmg`-filen plus en kort note *First Launch*. Pak den ud, læg den, hvor du vil, og start den (første gang: højreklik → *Åbn*).
- **Datamappe ved siden af AppImage-filen:** En AppImage kører fra en midlertidig mappe, der skifter ved hver start. Programmet bruger nu mappen med `.AppImage`-filen som sin egen mappe, så *Datamappe → Ved siden af programmet* og en `libsteam_api.so`, der er lagt ved siden af, virker.
- **Kontrolleret i hver pull request:** Et nyt tjek bygger og prøvestarter AppImage-filen (x86_64 + ARM64) og macOS-ZIP'en. 4 nye test (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Rettet – Gratispakker: Steams rigtige grænse og tydelige fejlmeddelelser
- **Ingen login-løkke mere:** HTTP 403 fra Steam betyder nu *denne pakke er spærret for din konto* (regionslås eller udgået), ikke *logget af*. Før fik en enkelt sådan pakke (f.eks. SubID 105502) appen til at forny login tusindvis af gange. En nødbremse stopper også forløbet efter 3 sessionsfornyelser inden for 10 minutter.
- **Steams rigtige grænse:** cirka 30 gratis licenser pr. 90 minutter, ikke 50 i timen. Appen tæller sine egne aktiveringer (fælles for begge programmer) og holder selv pause, før Steam siger nej. Indstillinger: *Steam-grænse: maks. aktiveringer* og *pr. (min)*, 0 = fra, kan frit ændres. Nye installationer starter med 30 / 90; eksisterende installationer beholder 50 / 60, til du ændrer det.
- **Alle 84 Steam-resultatkoder:** Hvert svar sorteres først efter sit nummer (ejet, grænse, basisspil mangler, ikke tilgængelig, midlertidig, konto), og notekolonnen viser Steams besked på appens sprog – ordret, når Steam sender en fejlside. Pakker, der kræver et basisspil eller er regionslåste, springes over med det samme i stedet for at blive forsøgt igen.
- **Mindre log:** Over 10 MB omdøbes logfilen til `.1` (højst 3 gamle filer beholdes).
- **Loggrænser efter eget valg (fanen Log):** Del loggen ved en vilkårlig størrelse eller aldrig, behold et vilkårligt antal gamle dele (0 = alle, den ældste ryger først). Et tip forklarer, at uden deling slettes intet automatisk, og at kun »Ryd fil« frigør plads. »Ryd fil« fjerner nu også de gamle dele; logniveauet er flyttet fra Indstillinger til fanen Log.
- **Test:** 21 nye test (`test_claim_limits.py`), 231 i alt.

## [0.5.9] – 2026-12-18

### Tilføjet – et søgefelt i hver kolonne
- **Søg pr. kolonne:** Hver tabel har nu en række søgefelter lige ved kolonneoverskrifterne – skriv i *Navn*, *AppID*, *Spilletid*, *Status* …, og kun rækker, der passer, bliver. Flere felter arbejder sammen.
- **Et lille søgesprog:** Almindelig tekst (store og små bogstaver og ordrækkefølgen er ligegyldige), `!demo` skjuler træffere, `>20`, `<5`, `>=`, `<=`, `=` og `5..10` sammenligner det første tal i cellen (timer, %, præstationer), `a | b` finder begge dele. *Esc* tømmer et felt; aktive felter fremhæves.
- **Hvor:** bibliotekstabellen (⏱ Spilletid / 🏆 Præstationer) og tabellen 🎁 Gratispakker. Kørende spil opdateres fortsat, mens et filter er sat; kolonnen *#* beholder pladsen i hele listen.
- **Test:** 10 nye test (`test_column_filter.py`), 209 i alt.

## [0.5.8] – 2026-12-18

### Tilføjet – Kombi-installationsprogram til Windows
- **Ét installationsprogram til begge programmer:** Det nye `SteamIdleAutomation-v…-Combo-Setup.exe` installerer Python/Tkinter og Flutter/Dart i én omgang. Hvert program får stadig sit eget navn, sin egen mappe, post i startmenuen, afinstallation og opdateringstjek – Kombi-installationsprogrammet kører blot de to normale installationsprogrammer efter hinanden, i stilhed.
- **Også til opdatering:** Startes det igen, opdaterer det de programmer, der allerede er installeret, i deres eksisterende mappe og for de samme brugere. Siden *Klar* viser, hvad der sker, f.eks. *opdatering 0.5.7 → 0.5.8* eller *ny installation*.
- **Vælg:** Begge har hak; fjern hakket ved det, du ikke vil have. Skrivebordsikoner og *Start efter installationen* er valgfrie.
- **Hvert installationsprogram opdaterer også:** Installationsprogrammerne til Python/Tkinter og Flutter/Dart opdager nu en eksisterende installation og spørger kun om det nødvendige – ingen sider om licens, mappe, startmenu eller opgaver igen. De beholder mappen, genvejene og installationstypen, lukker det kørende program og viser *Opdatering 0.5.7 → 0.5.8*, før de opdaterer på stedet. Indstillinger og fremskridt bliver.
- **Kontrolleret i hver pull request:** En Windows-test bygger Kombi-installationsprogrammet med erstatningsprogrammer, kører det to gange (installation, opdatering) og kontrollerer, at der er to adskilte programmer i to mapper.

## [0.5.7] – 2026-12-18

### Tilføjet – Telefonfjernbetjening
- **Styring fra telefonen:** *Indstillinger → Telefonfjernbetjening*. Slå den til, scan QR-koden, og telefonens browser viser oversigten: fremskridt, resttid, kørende spil og start/stop for ⏱ Spilletid, 🏆 Præstationer og 🎁 Gratispakker.
- **Som en app på startskærmen:** iPhone *Del → Føj til hjemmeskærm*, Android *Installer app*. Mørkt Steam-udseende, engelsk og tysk.
- **Lister og enkelte spil:** Spilletid, Præstationer og Gratispakker med søgning og filtre; start eller stop ét spil med et tryk; skift antallet af samtidige spil; læs loggen.
- **Notifikationer:** kørsel startet, færdig eller stoppet, spil nåede sit mål, pakker tilføjet.
- **Sikker:** slået fra som standard. Hver forespørgsel kræver parringskoden på 8 tegn; 10 forkerte koder låser den adresse i et minut; *Ny kode* afbryder alle telefoner. Præstationer starter kun efter en bekræftelse på telefonen. På farten: Tailscale.
- **Én fjernbetjening til begge programmer:** Python/Tkinter og Flutter/Dart leverer den samme side og den samme API.
- **Klar til en rigtig app:** en dokumenteret API med versioner (`docs/REMOTE_API.md`) med en liste over funktioner, en hændelsesstrøm til push-notifikationer og et QR-format, som en app kan læse.
- **Test:** 13 nye test (`test_remote_server.py`), 191 i alt.

## [0.5.6] – 2026-12-18

### Rettet – Én liste i startrækkefølge og statusfaner til Præstationer
- **Ingen skjulte spil ved starten:** Med en målspilletid afgør kun Steams rigtige timer, hvad der er færdigt. Spil, der stod i `done.json` fra en tidligere kørsel, blev vist som åbne, men sprunget over i stilhed ved starten (for eksempel 30 spil på 25,x af 26 t).
- **Én liste, arbejdet igennem ovenfra og ned:** I ⏱ Spilletid deler kørende, ventende og åbne spil én liste i den valgte rækkefølge. Et kørende spil hopper ikke længere op i en blok øverst; det står, hvor dets timer placerer det, og kravler opad live.
- **Faner i Præstationer:** *Alle / Åbne / Færdige / Tjekket – beskyttet / Sprunget over* over tabellen, ligesom fanerne i Gratispakker. De erstatter det separate vindue *Vis liste*.
- **Gratispakker:** Linket *Sprunget over* åbner fanen *Sprunget over* i stedet for et separat vindue; *Prøv afviste igen* sidder ved siden af fanerne.
- **Test:** 178 i alt.

## [0.5.5] – 2026-12-18

### Tilføjet og rettet – Rækkefølge i Spilletid og et pålideligt stop ved målet
- **Rækkefølge for ⏱ Spilletid:** et nyt felt *Rækkefølge* over tabellen: *mindst tid tilbage først* (standard – de spil, der er tættest på målet, starter først), *mest tid tilbage først*, *navn A → Z / Z → A* og *tilfældigt* (med *Bland igen*). Det sorterer tabellen og startkøen på samme måde og gemmes som `playtime_order`.
- **Ventende spil vises i den rigtige startrækkefølge:** Tabellen viste dem efter navn, så de næste spil så tilfældige ud. Det næste spil, der starter, er nu altid øverst.
- **Nye spil beholder rækkefølgen:** Spil, som den automatiske opdatering finder, lægges ind i den valgte rækkefølge i stedet for til sidst.
- **Aldrig forbi målet:** Ventende spil får deres friske spilletid ved hver opdatering, så et spil, der fik spilletid et andet sted, ikke startes igen med sin gamle, for lange resttid. Spil, der allerede har nået målet, tages ud og startes aldrig.
- **Test:** 12 nye test (`test_playtime_order.py`), 175 i alt.

## [0.5.4] – 2026-12-18

### Rettet – hele biblioteket findes igen (over 1.500 titler i stedet for ~600)
- **Nyt Steam-cacheformat:** Nyere Steam-klienter gemmer ikke længere den lokale appliste i én fil (`appcache/appinfo.vdf`), men i 256 små filer (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Appen kendte ikke det format, fandt ingen lokale titler og viste kun det, Steam Web API'en svarer med (cirka 600 ejede og spillede spil). Gratis licenser, uspillede free-to-play-spil, værktøjer og software fra den lokale Steam-klient er tilbage.
- Ældre Steam-klienter med den ene fil virker fortsat.
- **Test:** 2 nye test, 163 i alt.

## [0.5.3] – 2026-12-18

### Tilføjet – eget program med eget navn, egen ændringslog og eget opdateringstjek
- **Tydeligt navn overalt:** Vinduestitlen, Windows *Apps og funktioner*, startmenuen og skrivebordsgenvejen siger nu *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Gamle genveje med navnet *(Python)* erstattes ved opdateringen.
- **Egen ændringslog:** denne fil. Flutter/Dart-programmet har sin egen (`CHANGELOG-Flutter.md`).
- **Opdateringstjek:** Ved start ser appen efter en nyere udgivelse og viser kun dette programs ændringer. *Opdater nu* downloader og starter dets eget installationsprogram; portable kopier åbner downloadsiden. Indstillinger: *Se efter en nyere version ved start* og *Se efter opdateringer nu*.
- **Nye filnavne:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Test:** 7 nye test (`test_updater.py`), 161 i alt.

## [0.5.2] – 2026-12-16

### Rettet – rene Windows-pakker, rigtige præstationstal og det rigtige versionsnummer
- **Python og Flutter overskriver ikke længere hinanden:** Begge Windows-installationsprogrammer brugte det samme AppId, den samme mappe og det samme genvejsnavn, så den ene installation erstattede den anden, og genvejen kunne starte den forkerte app. Python-udgaven har nu sit eget AppId, sin egen mappe og genvejen *Steam Idle Automation (Python)*; Flutter-udgaven installeres som *Steam Idle Automation (Flutter)* og fjerner gamle Python-rester fra sin mappe.
- **Tydelige filnavne:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` og `…-Python-Portable.exe`.
- **Præstationstal indlæses for hele biblioteket:** Flutter-appen spurgte Steam én gang pr. spil (cirka 1.800 forespørgsler på én gang); Steam bremsede de fleste af dem, og de spil blev stående som *åben (?)*. Den spørger nu om 100 spil pr. forespørgsel ligesom Python-appen, prøver bremsede forespørgsler igen med stigende ventetid, og spil uden præstationer (dedikerede servere, værktøjer) genkendes som sådan.
- **Rigtig version overalt:** Vinduestitlen og sidebjælken viste et fast *v2.2* / *v2.3*; versionen kommer nu fra én konstant.
- **Test:** 2 nye Flutter-test (`ach_counts_test.dart`), 43 i alt.

## [0.5.0] – 2026-12-15

### Tilføjet – Python-appen: listerækkefølge, statusfaner og klikbare felter til Gratispakker
- **Listerækkefølge** med de samme 8 valg som i Flutter-appen: præstationer (flest/færrest først), navn A–Z / Z–A, AppID (nyeste/ældste først), status og tilfældigt. Den omsorterer kun det, der allerede er indlæst – ingen ny butiksscanning.
- **Statusfaner** over tabellen Gratispakker: *Alle*, *Åbne*, *Tilføjet* og *Sprunget over*, hver med sit antal.
- **Klikbare felter:** *Træffere* viser alle, *Tilføjet* hopper til de tilføjede, *Tid tilbage* til de åbne.
- **Separat rækkefølge for butiksscanningen** (relevans, nyeste, bedste anmeldelser) gemt som `free_store_sort_by`. Gamle indstillinger flyttes automatisk med, så begge apps nu læser `free_sort_by` på samme måde (listerækkefølge).
- **Lagring bevarer den anden apps indstillinger:** Python-appen smider ikke længere nøgler væk, som kun Flutter-appen kender, når den gemmer `config.json`.
- **Test:** 8 nye test (`test_free_view.py`), 154 Python-test i alt.

## [0.4.1] – 2026-12-14

### Rettet
- **Lukkeknappen i maksimerede vinduer klikkede igennem på Windows 10/11 med HiDPI og flere skærme (`src/steam_idle/app.py`):**
  - Slog Windows' egen **Per-Monitor V2 DPI Awareness** til (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` med reserveløsning) før oprettelsen af `tk.Tk()` og skalerede vinduets mål og tabellernes rækkehøjde rent via `get_ui_scale()`. Det fjerner den forskydning mellem forskellige DPI-værdier i Windows 10/11, hvor et klik på **X** øverst til højre i et maksimeret vindue kunne gå igennem og lukke et maksimeret vindue bagved (f.eks. en browser), og gør samtidig grænsefladen skarp på 4K-/HiDPI-skærme.
  - Tilføjede en spærre mod gentaget kald (`_closing`) og et 50 ms forsinket `root.destroy()` i `on_close()`, så Windows altid afslutter hændelsesforløbet `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` på vores vindue, før det forsvinder.

## [0.4.0] – 2026-12-14

### Tilføjet og forbedret
- **Gratispakker → Spilletid og Præstationer live i realtid (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Hver pakke, som tråden **🎁 Gratispakker** har hentet — uanset om det er fra det løbende forløb, et tidligt forsøg på at afslutte ventetiden eller en enkelt hentning med højreklik — sendes nu **straks i realtid (0 ms)** direkte ind i `self.games` og i oversigtstabellerne, nøgletallene og resttiderne for både **⏱ Spilletid** og **🏆 Præstationer** (også når Spilletid/Præstationer ikke kører, uden at vente på en manuel genindlæsning eller Steams Web API-cache).
  - Kørende planlæggere for **⏱ Spilletid** og **🏆 Præstationer** får det nyhentede spil direkte ind i deres aktive køer (efter den aktive rækkefølge i Præstationer); hvilende planlæggere i **⏸ Standby** vågner automatisk efter en kort forsinkelse på 2,5 s, så den lokale Steam-klient har registreret den nye licens før `SteamAPI_Init`.
  - `_merge_live_library()` bevarer spil, der netop er sendt ind i realtid, selv om svarene fra Steam Web API'en halter bagefter, så et nyhentet spil aldrig blinker væk, og importer med kun et SubID planlægger automatisk en afstemning af biblioteket i baggrunden.

## [0.3.9] – 2026-12-14

### Tilføjet og forbedret
- **Mørk titellinje i Windows 10/11, der forbliver mørk uden fokus (`src/steam_idle/app.py`):**
  - Brugte Windows' egne DWM-attributter (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) på hovedvinduet og hver dialog (`tk.Toplevel`), så den skarpt hvide toplinje forsvinder, når vinduet mister fokus.
- **Rene valg i rullemenuer uden fastsiddende blå markering (`src/steam_idle/app.py`):**
  - Tilpassede `selectbackground` / `selectforeground` i `TCombobox` til det mørke felttema og fjerner automatisk tekstmarkeringen efter `<<ComboboxSelected>>` i hver rullemenu (rækkefølge i Præstationer, sortering i Gratispakker, Indstillinger, fejlsøgningsniveau osv.).
- **Start og hentning af enkelte poster med højreklik i alle 3 tilstande (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Spilletid:** Højreklik på et spil → **▶ Idle dette spil nu** (starter en kørsel med kun det spil eller flytter det helt forrest i en aktiv spilletidskø via `enqueue_games(..., front=True)`).
  - **🏆 Præstationer:** Højreklik på et spil → **🏆 Lås præstationer op i dette spil nu** (starter straks eller flytter det forrest i en aktiv præstationskø).
  - **🎁 Gratispakker:** Højreklik på en pakke → **➕ Hent denne pakke nu** (finder SubID'et, hvis det er nødvendigt, henter direkte i baggrunden, opdaterer den aktive tabel og `claimed_free.json` og vækker kørende Spilletid/Præstationer).

## [0.3.8] – 2026-12-14

### Tilføjet – Første stabile udgivelse til flere platforme (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 og ARM64)
- **Fuld understøttelse af macOS Apple Silicon (ARM64) og Linux (x86_64 + ARM64):**
  - **Steamworks findes på alle platforme (`src/steam_idle/steamworks.py`):** Finder og kontrollerer automatisk de Steamworks-biblioteker, der passer til styresystem og processorarkitektur — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (går rent ned i `.app`- og Unity-`.bundle`-træer) og **Linux** ELF64 (`x86_64` og `aarch64`) `libsteam_api.so`.
  - **Steam-mapper, konfiguration og oprydning på alle platforme (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Finder automatisk Steam på **macOS** (`~/Library/Application Support/Steam`) og **Linux** (den almindelige `~/.steam/steam`, `~/.local/share/Steam` samt installationer via **Flatpak** og **Snap**).
    - Styresystemets egne stier til konfigurationen (`~/Library/Application Support/Steam Idle Automation` på macOS, `$XDG_CONFIG_HOME/steam-idle-automation` på Linux, `app_dir()` kender macOS-pakken `.app`).
    - Genkendelse af Steam-klienten på alle platforme (`pgrep`) og et pænt **Genstart Steam** på macOS (`Steam.app`) og Linux (almindelig og Flatpak).
    - Udvidet søgning efter Chromium/Chrome/Edge/Brave/Vivaldi til minibrowseren på macOS og Linux og sikker oprydning af forældede profiler på POSIX-systemer.
  - **Finpudsning af Tkinter-grænsefladen på macOS og Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Ægte højreklik på macOS (`<Button-2>` og `Ctrl+Click`), jævn rulning med pegefeltet på macOS og med musehjulet på Linux X11 (`<Button-4>`/`<Button-5>`) overalt, skrifttyper, der passer til styresystemet, vinduesikoner som PNG (`root.iconphoto`), platformsneutrale `dll_missing`-beskeder og en kørbar `start.sh` til start fra kildekoden.
- **Automatisk pakning til flere platforme og CI på 4 styresystemer (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Ikongenerator kun med standardbiblioteket, der laver `assets/icon.ico`, `assets/icon.png` (256×256) og Apples `assets/icon.icns` (16–512 px).
  - Hver udgivelse bygger, prøvestarter og udgiver nu **8 filer** på 4 rigtige GitHub Actions-maskiner (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` og `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc-signeret `.app`-pakke + genvej til `Applications` + note om første start)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portabel + `install.sh` / `uninstall.sh` / `.desktop`) og `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portabel + `install.sh` / `uninstall.sh` / `.desktop`) og `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **Kildekode-ZIP og GHCR-pakke:** `steam-idle-automation-0.3.8.zip` og `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Rettet
- **Præstationstabellen og startkøen passer nu 1:1 (intet hop ved klik på Start) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Før blev spil, der allerede var gemt i `achievements_done.json`, men stadig havde serverbeskyttede præstationer eller DLC-præstationer tilbage (f.eks. `244 / 1001`), stadig vist som **`○ åben`** øverst i tabellen **🏆 Præstationer**, før du klikkede på Start — og så sprunget over ved klikket på Start, så hele listen hoppede til et helt andet sæt spil og hoppede tilbage igen ved Stop.
  - De allerede behandlede titler får nu deres egen tydelige tilstand **`✔ tjekket (beskyttet)`** (`ROW_CHECKED`) lige under de virkelig åbne titler, så de åbne rækker før Start passer 1:1 med `select_achievement_games()` (i præcis den valgte rækkefølge) og aldrig hopper ved start eller stop, og nøgletallet **Færdig** passer med det præcise resterende antal.
- **Højrekliksmenu i oversigtstabellen (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Et højreklik på et hvilket som helst spil med **`✔ tjekket (beskyttet)`** / **`✔ færdig`** i **🏆 Præstationer** tilbyder **↻ Tjek igen for præstationer** (fjerner det fra `achievements_done.json` og sætter det live i køen, hvis Præstationer kører) samt **🌐 Åbn siden i Steam-butikken** og **📋 Kopiér AppID**.

## [0.3.6] – 2026-12-14

### Tilføjet
- **Indstillelig rækkefølge for oplåsning og oversigt af præstationer (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Ny rullemenu **Rækkefølge** lige over tabellen **🏆 Præstationer** (og synkroniseret i **Indstillinger → Ekstra**), gemt som `achievements_order` i `config.json`, med **7 sorteringer**:
    - **📈 Fremskridt (tættest på 100 %)** *(standard)*
    - **🏆 Flest præstationer først (høj → lav)** — fra det højeste samlede antal trofæer pr. spil ned til det laveste
    - **🏆 Færrest præstationer først (lav → høj)**
    - **🎯 Flest åbne præstationer først**
    - **🔤 Navn (A → Å)** og **🔤 Navn (Å → A)**
    - **🎲 Tilfældigt** — stabil gennem opdateringer, med en egen knap **🔀 Bland igen**, der laver en frisk tilfældig rækkefølge ved et klik
  - **Køen omsorteres live og passer præcis med tabellen:** At ændre rækkefølgen (eller klikke på **🔀 Bland igen**) opdaterer straks oversigtstabellen, forhåndsvisningen af køen og enhver **kørende** præstationskø (`Scheduler.reorder_pending`) uden at afbryde aktive spil; nyhentede og nyfundne spil lægges automatisk ind i den valgte rækkefølge, og ventende rækker vises i præcis den rækkefølge, de kører i.

## [0.3.5] – 2026-12-14

### Rettet
- **Mislykkede tilfældige prøver og ventetidsprøver går straks tilbage til deres oprindelige plads (ingen fastsiddende grønne rækker) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Før sendte tilfældige prøver i `run_deep_sanity_probe()` tilstanden `CLAIM_CLAIMING` (som satte pakken fast øverst på listen **🎁 Gratispakker** i grønt) og nulstillede den aldrig, når prøven mislykkedes, så afviste tilfældige prøver hobede sig permanent op øverst på listen gennem flere ventetider.
  - Mislykkede tilfældige prøver (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) og mislykkede ventetidsprøver i baggrunden fra dybt nede i kataloget sender nu straks `"waiting"`, så hver afvist prøve springer lige tilbage til sin præcise oprindelige plads (`○ Venter`) uden at sidde fast øverst.
  - Fjernede et kapløb mellem worker og grænseflade i `_upsert_free_row(..., update_state=False)`, så en `CLAIM_CLAIMING`-visning i kø aldrig kan overskrive en tilstand, som workeren allerede har sat tilbage til `"waiting"`, og rydder hængende `CLAIM_CHECKING`- / `CLAIM_CLAIMING`-tilstande ved genstart efter ventetiden eller stop af forløbet.
- **Tydeligere statusfarver i tabellen Gratispakker (`src/steam_idle/app.py`):**
  - **Varm ravgul (`#f0b429`)** bruges nu til igangværende forespørgsler (`⏳ Tjekker…` / `▶ Tilføjer…`), mens **grøn (`#a4d007`)** udelukkende er til pakker, der **virkelig er tilføjet** (`✔ Tilføjet`) — så igangværende prøver ikke ligner tilføjede pakker.

## [0.3.4] – 2026-12-14

### Forbedret
- **Tilfældig prøve i hele kataloget mod klynger af 3 eller flere spærrede gratispakker (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Før ventetiden for 50/t starter efter 3 afvisninger i træk fra Steam (`HTTP 500`), prøver hentningen nu op til **2 friske tilfældige pakker** fra **hele** det resterende katalog (en helt ny tilfældig pakke ved hvert forsøg, aldrig en, der allerede er prøvet).
  - Hvis en tilfældig pakke lykkes (`CLAIM_OK`), er det 100 % bevist, at Steam **ikke** er i ventetid: Alle 3 fejl i træk tæller straks op mod deres grænse på 3× for automatisk spring, og hentningen fortsætter uden en falsk ventetid — også når 3, 10 eller flere regionslåste eller aldersbegrænsede pakker ligger lige efter hinanden helt øverst i kataloget (og selv hvis tilfældig prøve nr. 1 uheldigvis rammer endnu en spærret post!).
  - De automatiske ventetidsprøver vælger også tilfældigt i hele det ventende katalog, så ingen klynge forrest nogensinde kan blokere en tidlig opdagelse af, at ventetiden er slut.
- **Renere indstillingsoversigt i `debug_log.py`:** Finpudsede det regulære udtryk, der maskerer `sessionid=` / `steamLoginSecure=`, så rensede pladsholdere som `free_sessionid=<set len=24>` ikke omskrives to gange, mens enhver rigtig loginværdi stadig maskeres.

## [0.3.3] – 2026-12-14

### Tilføjet
- **Højrekliksmenu til at springe gratispakker over manuelt (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Et højreklik på en række i **🎁 Gratispakker** markerer den straks og åbner en mørk menu i Steam-stil med **⏭ Spring pakken over** (eller **↻ Fortryd spring**, hvis den allerede er sprunget over), **🌐 Åbn siden i Steam-butikken** og **📋 Kopiér AppID / SubID**.
  - **Virker live, også under en aktiv ventetid:** Et trådsikkert live-lag overfører manuelle spring direkte til ethvert kørende forløb eller enhver ventetidsprøve i Gratispakker, så en fastlåst pakke springes over allerede ved næste prøve, uden stop eller genstart.
  - **Egen kategori »👤 Sprunget over manuelt« (`SKIP_CAT_MANUAL`):** Gemt i `claimed_free.json`, vist præcist som *Sprunget over – Sprunget over manuelt* i hovedtabellen (også efter en genstart) og opført under sin egen farvede kategori og sit eget filter i den klikbare detaljedialog **`X sprunget over ↗`** (med **↻ Prøv valgte igen** med ét klik).

## [0.3.2] – 2026-12-14

### Forbedret
- **Altid synlige, større og kontrastrige rullepaneler til kæmpe kataloger (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Håndtaget er mindst 10 % langt (`MIN_THUMB_FRACTION = 0.10`):** Selv med 25.000–100.000+ rækker i **🎁 Gratispakker** har rullepanelets håndtag en rigelig størrelse (~35–45 px højt) i stedet for at skrumpe til en mikroskopisk stribe på 1–2 px, mens det dækker hele listen lineært fra række nr. 1 til den allersidste række.
  - **Permanent, bredere (~19 px) og kontrastrigt udseende:** stålblåt håndtag (`#5a84ab` med 3 gribelinjer, der lyser op til `#7cc7f4` / `#66c0f4`, når musen er over det eller trækker) på et mørkt spor `#12161d` — flyder aldrig sammen med panelet og skjuler sig aldrig.
  - **Et layout, der aldrig skæres af:** Lodrette rullepaneler placeres først (`side="right"`) i `VirtualTable`, Indstillinger, dialogen over oversprungne og kødialogerne, og fanen Logs eget selvskjulende `ScrolledText`-rullepanel er erstattet af det samme permanente `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Tilføjet
- **Spring gratispakker, der ikke kan hentes eller er regionslåste, automatisk over efter 3 bekræftede afvisninger (`src/steam_idle/freepackages.py`):**
  - Hvis en enkelt gratispakke mislykkes for sig selv med en Steam-fejl (f.eks. `HTTP 500` på grund af en regional begrænsning, en aldersgrænse eller en defekt licens) **3 gange** (kan ændres med `Spring automatisk over efter fejl`, `0 = fra` i **Indstillinger → Gratispakker**), springes den automatisk over og gemmes i `claimed_free.json`, så den ikke længere blokerer forrest i køen.
  - **100 % sikker under ventetid:** Afvisninger tæller **kun** op, når en senere hentning i samme kørsel lykkes (`CLAIM_OK`), hvilket beviser, at Steam ikke er i en ventetid for 50/t — gode pakker, der afvises sammen under en rigtig ventetid, springes aldrig fejlagtigt over. Nye forsøg efter en enkelt fejl blandes sikkert med pakker, der virker, og ventetidsprøverne roterer forbi poster, der er mislykkedes før, så ingen defekt pakke kan blokere en tidlig opdagelse af, at ventetiden er slut.
- **Klikbar detaljedialog »Sprunget over ↗« under »Tilføjet« (`src/steam_idle/app.py`):**
  - Et klik på **`X sprunget over ↗`** lige under feltet **Tilføjet** i **🎁 Gratispakker** åbner en oversigt med søgning og kategorifilter, der viser **hver** oversprungen pakke med AppID/SubID, kategori (**✖ Afvist (3×)**, **🔒 Kræver basisspil**, **– Intet gratis SubID**, **● Ejes allerede**), præcis årsag og tidspunkt.
  - Med **dobbeltklik / `Enter`** åbnes pakkens side i Steam-butikken, og der er knapperne **↻ Prøv valgte igen** og **↻ Prøv alle afviste igen** med ét klik.

## [0.3.0] – 2026-12-14

### Tilføjet
- **Indstillelig, fortløbende fejlsøgningslog (`src/steam_idle/debug_log.py`):**
  - **Tre logniveauer** kan vælges i **Indstillinger → Ekstra** og direkte i værktøjslinjen på fanen **📜 Log** (virker med det samme og gemmes i `config.json`):
    - **Fra (`off`):** Skriver slet intet til disken (der oprettes ingen logfil).
    - **Kun vigtigt (`important`, standard):** Registrerer sessionens start og slutning, ændringer i indstillinger og lagring, indlæsning af biblioteket, start/stop/Standby/opsummeringer, advarsler, fejl og uventede undtagelser.
    - **Alt (`all`):** Fuldt diagnosespor gennem hvert delsystem (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` butiks-HTTP/nye forsøg/429/SubID/hentning/ventetidsprøver, `cleanup`, undtagelseskrogene `crash`/`tk`).
  - **Én fortløbende fil med blanke linjer mellem sessionerne:** Alle logs føjes løbende til `steam_idle.log` (overskrives aldrig ved genstart); hver ny start indsætter **3 blanke linjer** og et tydeligt sessionshoved (version, PID, styresystem, Python, niveau, datamappe).
  - **Automatisk maskering af hemmeligheder:** Steam Web API-nøgler, `sessionid`, `steamLoginSecure` og rå Steam-tokens renses altid væk (`<REDACTED>`), før noget skrives til disken eller vises i grænsefladen.
  - **Opgraderet værktøjslinje på fanen 📜 Log:** skift af niveau live, valgfrit afkrydsningsfelt **Vis fejlsøgningsdetaljer her** (til at følge `[DEBUG/...]`-spor i vinduet), logfilens aktuelle sti og størrelse samt knapperne **📄 Åbn logfil**, **📂 Åbn mappe**, **🧹 Ryd vindue** og **🗑 Ryd fil** med ét klik.

## [0.2.9] – 2026-12-14

### Rettet
- **Overtagelse af logincookies fra minibrowseren med Microsoft Edge på Windows 11 (`src/steam_idle/steam_login.py`):**
  - På Windows 11 startede Edges kompatibilitetslag en underproces (`--edge-skip-compat-layer-relaunch`) og afsluttede den oprindelige startproces efter ~0,3 s, så `capture_steam_login()` meldte »annulleret«, mens loginvinduet stadig var åbent, og aldrig overtog cookies efter login.
  - Sender nu `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` og `--no-service-autorun` med, følger via CDP (`/json/list` og WebSocket), om minibrowseren lever, i stedet for at stole på startprocessens PID, lukker den isolerede instans pænt via CDP `Browser.close` (ingen forældreløse processer, og cookies skrives rent ud), fjerner enhver forældet lås på `steam_login_profile` før starten og åbner Steam-butikkens almindelige forside i stedet for `/account/licenses/`, før den lukker af sig selv.

## [0.2.8] – 2026-12-14

### Tilføjet
- **Indbygget Steam-login i en minibrowser og automatisk fornyelse af sessionen hver 24. time (`src/steam_idle/steam_login.py`):**
  - **Knappen `🌐 Steam-login` med ét klik** direkte i **🎁 Gratispakker** og under **Indstillinger → Gratispakker** – slut med at grave `sessionid` og `steamLoginSecure` frem i browserens udviklerværktøjer (F12)!
  - Åbner et rent minibrowservindue uden knapper (med det Microsoft Edge, der er forudinstalleret i Windows, eller Chrome/Brave) direkte på Valves officielle side `store.steampowered.com/login/` med en isoleret profil (`Documents\Steam Idle Automation\steam_login_profile`). Virker med adgangskode, Steam Guard og QR-koden i Steams mobilapp; overtager og kontrollerer begge cookies automatisk via CDP, der kun er lokal, og lukker selv minibrowseren.
  - **Automatisk fornyelse af 24-timers-cookies om natten:** Når du én gang sætter hak ved Steams *"Remember me"* i minibrowseren, fornyer forløbet i Gratispakker automatisk og lydløst udløbne 24-timers `steamLoginSecure`-tokens i baggrunden (`--headless=new`) og kører videre døgnet rundt uden afbrydelse. Med knappen **✖ Ryd loginprofil** i Indstillinger kan du når som helst logge rent af.

## [0.2.7] – 2026-12-14

### Tilføjet
- **Hele rækken markeres, og dobbeltklik åbner Steam-butikken, i alle oversigtstabeller (`VirtualTable`):**
  - Et klik på en række i **🎁 Gratispakker**, **⏱ Spilletid** eller **🏆 Præstationer** fremhæver hele rækken fra venstre til højre (`#2e5c8a`) og holder markeringen fast på præcis det spil, også under rulning eller live omsortering.
  - Et dobbeltklik på en række (eller `Enter`) åbner spillets eller pakkens side i Steam-butikken direkte i din browser (`store.steampowered.com/app/<appid>/` eller `/sub/<subid>/`).

### Rettet
- **Workeren gik ned med `UnicodeEncodeError: 'charmap'` i den pakkede `.exe` (`entry.py` og `worker.py`):** Tvinger UTF-8 med `errors="replace"` på `stdout`/`stderr`, har fået en UTF-8-reserve i `say()` og sikrer starten med `--worker`, så præstationsnavne med ikke-latinske tegn eller emoji aldrig igen udløser et fejlvindue fra PyInstaller.
- **Fuld dækning af kataloget i Gratispakker, 100 % (`29,082 / 29,082` i stedet for `20,704 / 29,082`):** Skiftede bladringen i hele kataloget ved scanninger efter relevans / flest præstationer til Valves faste rækkefølge `Released_DESC` (fjerner de ~15–35 % dubletter på tværs af sider, som Steams skiftende relevansindeks gav) og opgraderer automatisk ufuldstændige gamle cacheposter, mens alle gemte præstationstal beholdes.
- **En Steam-session, der udløber om natten, blokerer ikke længere, og `sessionid` fornyes automatisk:** Før den stopper ved `CLAIM_AUTH_ERROR`, kontrollerer `claim_free_license` nu `verify_session()` én gang til for at forny udskiftede `sessionid`-cookies eller udelukke forbigående fejl; hvis cookies virkelig udløber i løbet af natten (Steams grænse på ~24 t), viser Gratispakker en advarsel i status og mærke i stedet for at fryse grænsefladen med et dialogvindue, mens Spilletid og Præstationer kører videre.

## [0.2.6] – 2026-12-14

### Rettet
- **Scanningen i Gratispakker stopper ikke længere efter nogle tusinde poster (`src/steam_idle/freepackages.py`):**
  - **Tålmodig automatisk genoptagelse efter `HTTP 429` med live nedtælling:** Valves butikssøgning bremser hurtige forespørgsler efter ~20–30 sider i 1–3 minutter (hvilket før overskred grænsen på 30 s og afbrød scanningen). Scanningen gemmer nu straks cachen, tilpasser tempoet mellem siderne (`0,4 s` som udgangspunkt, forsigtigt langsommere efter 429), venter automatisk Valves grænse ud (`15 s → 30 s → 60 s …`) med en live nedtælling i status og fortsætter gnidningsløst, til den er 100 % færdig (eller sættes på pause manuelt).
  - **Klarer forbigående netværksfejl, `IncompleteRead` og tomme sider midt i kataloget:** Fanger nu `http.client.HTTPException` (f.eks. `IncompleteRead`), prøver automatisk igen ved `5xx`, timeout og afkortede JSON-svar, prøver tomme sider midt i kataloget igen i stedet for fejlagtigt at erklære scanningen færdig for tidligt og fanger enhver uventet scanningsfejl i grænsefladens worker, så scanninger aldrig slutter i stilhed.

## [0.2.5] – 2026-12-14

### Tilføjet
- **Automatisk genindlæsning ved start og under kørslen + Standby / overvågning af nye spil:**
  - **Frisk bibliotek ved start:** Et klik på **▶ Start** i **⏱ Spilletid** eller **🏆 Præstationer** henter nu altid først dit nyeste Steam-bibliotek (med aktuelt præstationsfremskridt til Præstationer), så nytilføjede spil kommer med det samme.
  - **Løbende automatisk genindlæsning (`auto_refresh_minutes`, standard `3 min`, `0 = fra`):** Mens Spilletid eller Præstationer kører eller er i Standby, genindlæses biblioteket automatisk i baggrunden (med sikker fletning af ændringer, så fremskridt aldrig tælles dobbelt eller blinker baglæns), og nyfundne spil sættes straks i kø i de kørende planlæggere.
  - **Gratispakker vækker med det samme:** Når **🎁 Gratispakker** henter nye spil, vækker en samlet genindlæsning i baggrunden automatisk **🏆 Præstationer** og **⏱ Spilletid**, så nye spil låses op og idles gnidningsløst.
  - **Standby / pausetilstand (`watch_for_new_games`, til som standard):** Når Spilletid eller Præstationer er færdig med alle åbne spil (eller starter med 0 åbne spil), forbliver den klar i **⏸ Standby** (ravgult mærke i toppen + live nedtælling til næste tjek) og venter på nye spil, til du selv klikker på **■ Stop**. **Genindlæs** virker nu også live under kørsler og Standby.

## [0.2.4] – 2026-12-14

### Tilføjet
- **Virtualiserede tabeller over hele kataloget (`src/steam_idle/virtual_table.py`) – ALLE pakker kan rulles med 60 FPS:**
  - **🎁 Gratispakker:** Den gamle grænse på 450 viste rækker (grænserne `active`/`pending`/`done`) er helt fjernet. Hver eneste indlæst og importeret pakke (10.000–66.000+ poster) er nu på listen, der kan rulles – i rækkefølgen aktive → alle åbne/ventende → alle tilføjede/oversprungne → alle allerede ejede – med en ny rangkolonne **`#`** og en live visning af det synlige område (`Rækker 1–18 af 66.122`).
  - **⏱ Spilletid og 🏆 Præstationer:** Bibliotekets oversigtstabel bruger nu også `VirtualTable`, så biblioteker med over 10.000 titler kører jævnt uden forsinkelse.
  - **Hurtigt ejerskabsopslag fra cachen:** Opslag i den lokale Steam-fil `packageinfo.vdf` gemmes i cachen (30 s levetid, ugyldig ved genindlæsning af biblioteket), så live-indlæsning af over 66.000 pakker aldrig får grænsefladen til at hænge.

## [0.2.3] – 2026-12-14

### Tilføjet
- **Resttid, der lærer, i alle 3 tilstande (`src/steam_idle/eta.py` + den blivende `eta_stats.json`):**
  - **⏱ Spilletid:** Viser den resterende varighed og den forventede dato og tid for afslutningen (`I dag HH:MM`, `I morgen HH:MM`, ugedag eller dato) både på forhånd og live under kørslen, med hensyn til den fælles pulje på 32 pladser og workerens målte ekstratid (eller `∞` i endeløs tilstand).
  - **🏆 Præstationer:** Bruger det kendte antal åbne præstationer pr. spil + den indstillede forsinkelse + den lærte ekstratid for Steam-klienten pr. spil og viser anslået varighed, sluttidspunkt, spil pr. time og nøjagtighedstrin (`groft` → `lærer` → `præcis`).
  - **🎁 Gratispakker:** Eget nøgletal **ETA (alle åbne)** med et groft skøn straks ved starten, beskyttelse mod udsving i det første vindue på 90 sekunder ved 50/t og en empirisk Bayes-tilnærmelse til rytmen over timer og kørsler på flere dage, gemt i `Documents\Steam Idle Automation\eta_stats.json` (så resttiden efter 2+ dages kørsel afspejler din præcise langtidsrytme på tværs af genstarter), plus en live **resttid for scanningen** under `⚡ Indlæs ALLE`.

## [0.2.2] – 2026-12-13

### Tilføjet
- **Fælles Steam-pulje på 32 pladser (`SteamSlotPool`) og helt uafhængig Start / Stop:**
  - **⏱ Spilletid**, **🏆 Præstationer** og **🎁 Gratispakker** kan nu startes og stoppes helt uafhængigt – at stoppe én stopper ikke længere de andre, og Spilletid + Præstationer kan køre samtidig og dele Valves faste grænse på 32 processer uden AppID-sammenstød.
  - Live **advarsel om 32 pladser** både i Indstillinger og i mærket øverst, når den samlede fordeling når `32 / 32` (f.eks. `31 Spilletid + 1 Præstationer`): Et ekstra rigtigt spil startet i Steam vil ikke tælle spilletid.
- **Ubegrænsede timer pr. gennemgang (`hours_per_game = 0`) og endeløs tilstand:**
  - At sætte **Maks. timer pr. gennemgang** til `0` slår grænsen pr. gennemgang fra, så kun **Målspilletid** gælder (hvert spil kører lige til målet + 6 min).
  - At sætte både **Maks. timer pr. gennemgang** og **Målspilletid** til `0` giver endeløs idling (`∞`) indtil Stop, med en tydelig advarsel i Indstillinger om, at spil ikke skifter automatisk.
- **Indlæs ALLE gratispakker i realtid + blivende cache på disken (`Documents\Steam Idle Automation\free_cache.json`):**
  - Indlæser **alle** passende gratispakker (ingen grænse på 250!) i sider à 100 poster med præstationstal hentet live, live omsortering faldende direkte i tabellen, efterhånden som titler med flere præstationer kommer, øjeblikkelig visning fra cachen ved genstart eller filterskift og mulighed for pause og genoptagelse (`⚡ Indlæs ALLE` / `🔄 Scan igen`).
  - Hentningen kører nu uafbrudt (`free_batch_size = 0` som standard) direkte fra det live sorterede katalog, mens nye sider strømmer ind, og `Batch x/50` er erstattet af en samlet fremskridtslinje over alle passende pakker.

### Ændret
- **Fjernede det gamle afkrydsningsfelt "Lås præstationer op" fra Indstillinger → Ekstra:** Idling af spilletid og oplåsning af præstationer er nu 100 % rent adskilt i deres egne visninger i Oversigt.

## [0.2.1] – 2026-12-13

### Tilføjet
- **Automatisk ventetidsprøve (`free_cooldown_probe_enabled`, hvert 60. s som standard):**
  - Kan indstilles under **Indstillinger → 🎁 Gratispakker – automatisk forløb og ventetid**: prøver den første afviste pakke hvert N. sekund (standard 60 s) under Valves løbende ventetid for 50 i timen. Hvis der bliver plads tidligere (f.eks. efter at du har tilføjet pakker tidligere i en browser eller via SteamDB), fortsætter hentningen straks i stedet for at vente hele 61 minutter.
- **Genstart forfra uden tab efter ventetiden (`probe_cooldown_ready` og `rejected_items`):**
  - Hver pakke, der afvises under eller lige før ventetiden (enten ved en udtrykkelig grænse eller HTTP 500-afvisninger i træk), bevares og prøves igen fra indeks 0 i faldende præstationsrækkefølge, når ventetiden er slut – intet spil bliver nogensinde efterladt.

### Ændret
- **🎁 Gratispakker er flyttet ind i Oversigt som den 3. visning (`⏱ Spilletid` | `🏆 Præstationer` | `🎁 Gratispakker`):**
  - Renere navigation øverst (`Oversigt`, `Indstillinger`, `Log`) og en slank, kompakt del med oversigt, søgning og filtre i Gratispakker, så der er mest mulig plads til den aktive tabel med 6 kolonner.
- **Indstillinger for websession og automatisk forløb er flyttet til Indstillinger:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, lagring af cookies, grænser for portion, ventetid og forsinkelse, intervallet for automatiske prøver og forløbets trin bor nu samlet under **Indstillinger** og nås med ét klik via **⚙ Session og forløb**.

## [0.2.0] – 2026-12-13

### Tilføjet
- **Detaljeret live-oversigt på fanen 🎁 Gratispakker:**
  - Fuld, farvekodet oversigtstabel med 6 kolonner (`Spil / pakke`, `App / SubID`, `🏆 Præstationer`, `Kilde`, `Status`, `Detalje / årsag`), der opdateres live på stedet (`○ Venter` → `⏳ Tjekker…` → `▶ Tilføjer…` → `✔ Tilføjet` / `● Ejet` / `⏸ Ventetid` / `– Sprunget over` / `✖ Fejl`), med en fremskridtslinje for portionen og et tydeligt banner med nedtælling til ventetidens slutning.
- **🏆 Sortering efter flest præstationer først (`achievements_desc`, standard for præstationsforvalg):**
  - Henter det præcise samlede antal præstationer for gratispakker, du ikke ejer, på ~2 s (`IPlayerService/GetTopAchievementsForGames/v1` i portioner à 100 med API-nøgle eller parallelt den offentlige `GetGlobalAchievementPercentagesForApp/v2` uden nøgle) og sorterer kandidaterne strengt faldende, så spil med flest præstationer hentes først.
- **Knappen ✔ Test session og automatisk kontrol ved start (`verify_session`):** Kontrollerer dine cookies `sessionid` + `steamLoginSecure` mod `store.steampowered.com/account/licenses/`, viser navnet på den konto, du er logget på med, og fornyer `g_sessionID` automatisk.

### Rettet
- **Session med CookieJar (retter den 302-omdirigeringsløkke, der fik alle butikssider til at blive sprunget over):** `SteamWebSession` bruger nu et rigtigt `http.cookiejar.CookieJar`, så Steams `Set-Cookie`-omdirigeringer lykkes rent, og hver free-to-play-butiksside giver sit præcise `AddFreeLicense(subid)`, når du er logget på.
- **Nøjagtig genkendelse af Steams ventetid for 50 i timen:** Genkender HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, engelske og tyske beskeder om grænsen og 3 afvisninger i træk (f.eks. HTTP 500) som ventetid – og begraver aldrig bremsede eller fejlramte poster permanent i `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Tilføjet
- **Fanen 🎁 Gratispakker og automatisk forløb (kører uafbrudt i baggrunden – holder aldrig pause som en browserfane):**
  - **Detaljeret søgning og filtre efter gratispakker i Steam-butikken:**
    - Forvalg med 1 klik: **📦 ALLE pakker** (~66k+), **🎮 Alle uden demoer** (~29k+), **🏆 Uden demoer + præstationer** (~10k+) og **🎯 Spil + præstationer** (~7,6k+).
    - Detaljerede afkrydsningsfelter for typer (`Spil`, `Demoer`, `DLC'er`, `Software / værktøjer`, `Soundtracks`, `Mods`), egenskabsfiltre (`Kun med Steam-præstationer`, `Kun med byttekort`, `Spring allerede ejede over`), valgfri søgning efter stikord, sortering (`Relevans`, `Nyeste først`, `Bedst bedømte`) og en tabel med live forhåndsvisning.
  - **Import fra SteamDB / SubID'er:** Indsæt SubID'er eller scriptet fra `https://steamdb.info/freepackages/` – finder SubID'erne rent og springer pakker, du allerede ejer, over direkte via `appcache/packageinfo.vdf` (<10 ms).
  - **Hentning med `AddFreeLicense`, der kender grænsen:** Overholder Valves grænse på 50 gratispakker i timen med indstillelig portionsstørrelse (standard 45), ventetid (standard 61 min), forsinkelse mellem forespørgsler, håndtering af HTTP 429 og lagring i `claimed_free.json`.
  - **Automatisk forløb fra ende til anden:** Kæder gnidningsløst **1. Tilføj gratispakker → 2. Genindlæs biblioteket → 3. Lås præstationer op → 4. Idle spilletid** sammen, med en valgfri **endeløs løkke**, der venter timegrænsen ud i baggrunden og automatisk henter den næste portion.
  - **Steams websession med privatlivet først:** `sessionid` og `steamLoginSecure` bliver som standard kun i RAM (aldrig i loggen, aldrig skrevet til `config.json`, medmindre brugeren udtrykkeligt slår *Gem cookies* til).

## [0.1.8] – 2026-12-13

### Tilføjet
- **Automatisk oprydning i Steam-rester (`cleanup_steam_leftovers`, til som standard):**
  - Når en worker er færdig med et **afinstalleret** spil (ingen `appmanifest_<appid>.acf` i noget Steam-bibliotek), rydder appen automatisk den tomme mappe `steamapps/shadercache/<appid>` (0 filer) og den forældreløse registreringsnøgle `HKCU\Software\Valve\Steam\Apps\<appid>` væk, som Steam har oprettet – virkelig installerede spil og cacher med indhold røres aldrig.
- **Knapper til vedligeholdelse af Steam med ét klik under Indstillinger:**
  - **🧹 Ryd op i Steam-rester nu** fjerner alle tidligere ophobede tomme shadercachemapper og forældreløse registreringsnøgler i alle Steam-biblioteker.
  - **🔄 Genstart Steam** genstarter Steam-klienten pænt (`steam.exe -shutdown` → ny start uden at logge af), så Steams særhed med at vise spil som »installeret« i hukommelsen forsvinder med det samme.
- Et tydeligt tip i grænsefladen (i Oversigt, i Indstillinger og i loggen efter en kørsel) forklarer, at afinstallerede spil, der midlertidigt vises som »installeret« i Steam, bruger 0 byte på disken og nulstilles med det samme, når Steam genstartes.

### Ændret
- Workere sætter ikke længere `SteamOverlayGameId`, så Steams overlay i spil ikke unødigt kobler sig på den vinduesløse worker i baggrunden.

## [0.1.7] – 2026-12-13

### Tilføjet
- **Valgfri API-nøgle og SteamID64 (virker lige ud af æsken uden opsætning):**
  - Når der ikke er angivet en Steam Web API-nøgle, finder appen automatisk den aktive Steam-konto i `config/loginusers.vdf` (med `userdata/` som reserve), indlæser hele biblioteket direkte fra den lokale Steam-klients cache og læser lokalt gemte præstationstal fra `appcache/stats/*.bin` med en hurtig parser, der springer det unødvendige over (<1 s for hundredvis af spil).
  - Når en API-nøgle er sat op, forbliver den aktiv i **hybridtilstand** (Steam Web API + lokal cache) og giver den fulde spilletid fra skyen på tværs af alle enheder og 100 % fuldstændige præstationstal fra starten.
- Live visning af **Aktiv tilstand** og sammenligningen **ℹ️ Fordele og ulemper** under **Indstillinger → Steam-konto (valgfrit)** samt en detaljeret sammenligningstabel i `README.md`.

### Ændret
- Den første start tvinger ikke længere fanen Indstillinger frem, når der ikke er sat en API-nøgle op – biblioteket indlæses straks fra den lokale Steam-klient.

## [0.1.6] – 2026-12-13

### Tilføjet
- Separat indstilling **Spil på én gang (1–32)** for præstationstilstanden (`achievements_max_parallel`, standard: **1**), helt uafhængig af grænsen for samtidige spil ved idling af spilletid.
- Forhåndsvisningen af tempoet, bekræftelsen og feltet **Kører nu** (`0 / 1` i visningen Præstationer, `0 / 30` i visningen Spilletid) viser nu præstationernes egen grænse for samtidige spil.

## [0.1.5] – 2026-12-13

### Rettet
- Et klik på **Start** i oversigten **🏆 Præstationer** starter nu præstationstilstanden direkte (i stedet for at skifte tilbage til Spilletid), og knappens tekst tilpasser sig automatisk (**▶ Start (Spilletid)** / **▶ Start (Præstationer)**).
- Tilføjede en live forhåndsvisning i almindelig tekst under **Indstillinger → Præstationstempo**, så `Maks. pr. spil (0 = alle)` og `Forsinkelse (sek.)` er tydelige med det samme.
- Idling af spilletid med præstationer slået til springer nu statistikforespørgsler over for spil uden åbne præstationer, og serverbeskyttede præstationer holder ikke længere spil ufærdige for evigt.

## [0.1.4] – 2026-12-13

### Tilføjet
- Fuld **præstationsoversigt** ved siden af spilletidsoversigten, skift direkte på fanen Oversigt (**⏱ Spilletid** | **🏆 Præstationer**):
  - Viser hver titel i dit bibliotek – kørende spil først, så spil med åbne præstationer (tættest på 100 % først), færdige spil (100 %), spil uden præstationer, udelukkede og bortfiltrerede titler – med `låst op / i alt`, fremskridtslinje pr. spil og status.
  - Samlet fremskridtslinje for præstationer på tværs af alle medregnede spil med præstationer, der viser både færdige spil og det samlede `låst op / i alt`.
  - Automatisk indlæsning i baggrunden af præstationstal for hele biblioteket via Steams samlede API (`IPlayerService/GetTopAchievementsForGames/v1/`) samt live opdatering af tabel og fremskridt, hver gang en præstation låses op.
- **Vis liste** tilpasser sig nu den aktive visning (viser enten spilletidskøen eller spil med åbne præstationer og det resterende antal).

### Ændret
- **🏆 Kun præstationer** springer automatisk spil over, der allerede har 100 % præstationer (og spil med 0 præstationer), uden at starte unødige workere, prioriterer spil tættest på 100 % og skifter oversigten til **🏆 Præstationer**.

## [0.1.3] – 2026-12-13

### Tilføjet
- Indstillinger for præstationstempoet (både for **Kun præstationer** og idling af spilletid):
  - **Maks. pr. spil** (`--achievements-max`, `0 = alle`): begræns, hvor mange præstationer der låses op pr. spil i én kørsel. Spil med resterende låste præstationer markeres ikke som færdige i `achievements_done.json`, så den næste kørsel fortsætter rent.
  - **Forsinkelse (sek.)** (`--achievements-delay`, `0 = straks`): vent et valgt antal sekunder mellem hver oplåst præstation, med et kald af `StoreStats()` efter hver enkelt oplåsning, så Steam registrerer forskellige tidspunkter, mens Stop stadig reagerer med det samme.
- Valgfri fælles **Datamappe** i Indstillinger (standard: `Documents\Steam Idle Automation` – fælles for installationsprogrammet, den portable `.exe` og kørsler fra kildekoden), skift mellem **Dokumenter (fælles)**, **Ved siden af programmet (Portable)**, **AppData** og **Egen mappe…** med knapperne **Gennemse…** og **Åbn**. Eksisterende filer `config.json` / `done.json` / `achievements_done.json` importeres automatisk ved første start, uden at originalerne slettes.

### Ændret
- Fanen Indstillinger kan nu rulles, så Gem og Nulstil stadig kan nås på mindre skærme eller med høj DPI-skalering i Windows.

## [0.1.2] – 2026-12-13

### Rettet
- Præstationer virker nu med kopier af `steam_api64.dll` fra SDK 1.35–1.49, der ikke eksporterer `SteamAPI_SteamUserStats_v011` eller `SteamUserStats()`: Omslaget henter nu `ISteamUserStats` via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` med præcis den ABI-version, der er fundet i DLL'ens eksporter (forhindrer forkerte vtables).
- `load_stats()` venter nu, til brugerens præstationstilstand virkelig er modtaget fra Steam (ikke kun antallet i skemaet), prøver `StoreStats()` én gang til efter behandling af callbacks, hvis det er nødvendigt, og springer ældgamle DLL'er fra før 1.24 uden flade præstationseksporter over ved den automatiske DLL-søgning.

## [0.1.1] – 2026-12-13

### Rettet
- Udgivelsesforløbet til Windows kører nu prøvestarterne af programfilen via `python packaging/build.py --smoke-test` (`subprocess.run`) i stedet for PowerShell, så den portable `.exe` og Setup-`.exe` pålideligt uploades til GitHub Releases.

## [0.1.0] – 2026-12-13

### Tilføjet
- Læser den lokale Steam-klients bibliotek (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` og `userdata/<id>/config/localconfig.vdf`): finder gratis licenser, spil med lidt eller ingen spilletid og ejede apps/værktøjer, som Steams Web API udelader, sammen med deres rigtige lokale spilletid og præstationsmærker.
- Færdige programfiler til Windows – ingen Python-installation nødvendig:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): en enkelt selvstændig `.exe`, der gemmer indstillinger, fremskridt og logs lige ved siden af sig selv.
  - **Installationsprogram** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup-installation med post i startmenuen, valgfri skrivebordsgenvej, afinstallation og ren lagring af brugerdata i `%APPDATA%\Steam Idle Automation`.
- Finder automatisk `steam_api64.dll` i dine installerede Steam-spil (helst en moderne 64-bit DLL med understøttelse af præstationer; en DLL, du selv har lagt ved siden af programmet, har stadig forrang).
- Appikon (`assets/icon.ico`), lokalt byggescript (`packaging/build.py`) og automatiske Windows-bygninger af udgivelser i GitHub Actions.

### Ændret
- Pakkede programfiler kører workere i baggrunden via `--worker` i stedet for `python -m steam_idle.worker`.
- Biblioteksoversigten i loggen tæller nu alle lokalt fundne apps og værktøjer, ikke kun de installerede.

## [0.0.9] – 2026-12-13

### Tilføjet
- Flere kilder: gratis licenser (`include_free_sub`), titler, Valve endnu ikke har gennemgået, hver app, hvert værktøj og al software, der er installeret i en Steam-biblioteksmappe, og dine egne AppID'er.
- Filtre i oversigten: Spil, Gratis, Apps og værktøjer, Egne AppID'er samt en navnesøgning. Kun titler, der passerer filtrene, idles.
- Knappen 🔄 Genindlæs; biblioteket indlæses automatisk, når vinduet åbner.

### Ændret
- Oversigten viser altid hele biblioteket: type, timer (spillet / mål), fremskridt i procent og status (kører, venter, åben, færdig, udelukket, filtreret fra) for hver titel. Kørende titler står først.
- Den samlede fremskridtslinje dækker nu hele biblioteket (udelukkede og bortfiltrerede titler tæller ikke med).

### Rettet
- En fejlmeddelelse ved indlæsning af biblioteket kunne få vinduet til at gå ned i stedet for at blive vist.

## [0.0.8] – 2026-12-13

### Tilføjet
- Knappen »🏆 Kun præstationer«: låser alle præstationer op i hvert spil, der har nogen, uden at idle spilletid. Hvert spil er kun åbent i få sekunder, op til det valgte antal på samme tid. Udelukkelseslisten gælder stadig; spil uden præstationer springes over.
- Separat fremskridtsfil `achievements_done.json`; listen over færdige viser de oplåste præstationer pr. spil, og loggen viser kørslens samlede antal.
- Workervalget `--achievements-only`.

## [0.0.7] – 2026-12-13

### Ændret
- »Spring spil over med mere end« er nu **målspilletiden**: Hvert spil kører kun, til det er lige over målet (+6 minutters buffer), f.eks. 12,5 t spillet og mål 13 t → kører 0,6 t. »Timer pr. spil« er nu den øvre grænse for én kørsel.
- Køen begynder med de spil, der er tættest på målet. Listevisningen viser, hvor længe hvert spil vil køre, og skønnet over resttiden bruger hvert spils egen køretid.
- Et spil, der afbrydes af den øvre grænse, markeres ikke som færdigt, så den næste kørsel fortsætter det.

## [0.0.6] – 2026-12-13

### Tilføjet
- Live-oversigt: tabel over kørende spil med status, kørt tid, resttid og en fremskridtslinje; felter for kørende, ventende, færdige og samlet resttid; samlet fremskridtslinje; listerne »Næste« og »Færdige i denne kørsel«.
- Moderne mørkt design med faner (Oversigt, Indstillinger, Log).

### Ændret
- Indstillingerne er grupperet og forklaret; feltet til test-AppID er tydeligt mærket som kun til knappen Test, og oversigten siger, at Start automatisk indlæser hele biblioteket.

## [0.0.5] – 2026-12-13

### Tilføjet
- Grafisk brugerflade (`start.bat`): felter til API-nøgle (skjult), SteamID64, timer pr. spil, spil på samme tid, spilletidsgrænse, udelukkelsesliste, præstationer og sprog; knapperne Test, Vis liste, Start, Stop og Nulstil listen over færdige; live log og statuslinje.
- Indlæsning af biblioteket via `IPlayerService/GetOwnedGames` inklusive spillede free-to-play-spil, med tydelige beskeder ved en forkert nøgle eller en privat profil.
- Kø med op til 32 samtidige spil, der springer færdige, udelukkede og længe spillede spil over; fremskridt gemt i `done.json`, indstillinger i `config.json`.
- Anslået samlet varighed i listevisningen.
- Ren nedlukning af alle spil ved Stop, og når vinduet lukkes.
- Logfilerne `steam_idle.log` (brugerflade) og `test_worker.log` (testscript).

## [0.0.4] – 2026-12-13

### Tilføjet
- Worker i baggrunden `steam_idle.worker`: melder sig hos Steam under et spils AppID via `steam_api64.dll` (ctypes), kører i en fastsat tid og lukker rent ned.
- Understøttelse af forskellige SDK-versioner (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 og den gamle adgangsfunktion; valgfrit `RequestCurrentStats`).
- Valgfri oplåsning af alle præstationer (`--achievements`, fra som standard).
- Stop via en stopfil, overvågning af den overordnede proces eller Ctrl+C.
- `test_worker.bat`: dobbeltkliktest med AppID 480 (Spacewar) i 2 minutter.
- Automatiske test med kunstige Steam-biblioteker og et testforløb.

## [0.0.3] – 2026-12-13

### Rettet
- Udgivelsesforløbet henter nu koden med almindelig git, fordi `actions/checkout` ikke understøtter SHA-256-repositories.

## [0.0.2] – 2026-12-13

### Tilføjet
- Projektets skelet: README, MIT-licens, `.gitignore`, ændringslog.
- Automatisk udgivelses- og pakkeforløb (GitHub Actions).
- Installationsvejledning og køreplan.
- Oversættelser af README og ændringslog til 16 sprog (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Tilføjet
- Første commit: repositoryet med sin README.
