# Ändringslogg – Steam Idle Automation (datorapp)

> 🌍 [English](../../CHANGELOG-Python.md) · Svenska

En version som saknas här innehåller inga ändringar i det här programmet.

## [4.1.4] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Tillagt – Demon stannar utanför och har en egen kryssruta
- **Appar, verktyg och demon var för sig:** överallt där de förr valdes tillsammans har var och en nu sin egen ruta. Demon är avstängda från början, och en liten notis visas när något slår på dem.
- **En riktig kontroll:** Steams egna data säger vad som är en demo, inte namnet. Så länge demon är avstängda får ingen speltid, hur den än skulle startas. Titlar som Steam inte klassar väntar också, och du ser hur många de är.
- **Gratispaket:** varje paket kontrolleras om det är en demo innan det läggs till.
- **Tester:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Rättat – Programmet hänger sig inte längre
- **Inga fler stopp:** sedan v4.0.0 kunde den levande knuten och inläsningen av spelbilder vänta på varandra i all evighet. Fönstret frös, processorn gick på nästan 100 % och mobilappen trodde att datorn var offline. Nu väntar ingen på den andra.
- **Stängde du av knuten på grund av detta?** Du kan slå på den igen.
- **Tester:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Tillagt – Köp kort som saknas: gör klart påbörjade set och se vad det ger för din Steam-nivå
- **Först det som är påbörjat:** listan visar nu bara vad nästa märke i varje set saknar, så 22 kort per set blir en handfull. Uträkningen upp till vald märkesnivå är ett tryck bort.
- **Sortera som du vill:** minst antal saknade kort, billigast, mest spelat eller efter namn, nu även i telefonen.
- **Vad det ger:** sidan säger hur många märken, och ungefär hur mycket pengar, nästa Steam-nivå kräver och hur många XP alla öppna set ger tillsammans. Kompletta set och kort som fortfarande kan falla gratis räknas för sig.
- **Tester:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Tillagt – Levande knut på översikten
- **En blick visar vad som körs:** varje spel som körs är en ljuspunkt som vandrar längs ståltrådarna, orange för timmar och blå för prestationer. En grön punkt är på väg medan gratispaket läggs till. Så länge något körs gungar själva knuten i rummet; körs inget står den still som kallt stål och kostar ingen datorkraft.
- **Nyheter som ljus:** varje ny prestation skickar en blå ljusring genom hela knuten, varje nytt gratispaket en grön.
- **Du väljer:** i inställningarna under ”Design” kan knuten röra sig, stå still eller vara avstängd. I ett litet fönster flyttar den in i rutan ”Körs nu”, så listan förlorar ingen rad.
- **Tester:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Rättat – Köp kort som saknas: datorn läser priserna för alla set
- **Alla, inte bara de tio första:** datorn läser nu steg för steg priserna för alla set som passar, oavsett om telefonen är öppen. Den frågar tillräckligt långsamt för Steam, så en lång lista tar några timmar. Efter en omstart fortsätter den där den slutade.
- **Ett gammalt pris syns kvar, med datum:** tidigare försvann det efter sex timmar och blev ”priset okänt” igen. Korgen fylls fortfarande aldrig efter gamla priser; datorn frågar Steam igen först.
- **Du ser hur långt den har kommit:** dator och telefon visar till exempel ”120 av 507” och säger varför ett pris fortfarande saknas.
- **Tester:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Rättat – Fönstret förblir inom räckhåll när skärmar stängs av och slås på
- **Tillbaka på sin plats:** när skärmar stängs av eller slås på kastar Windows runt fönstret. Ungefär tre sekunder efter att allt har lugnat sig ställer programmet tillbaka det där det var, på samma skärm.
- **Titelraden stannar på skärmen:** vissa sidor gjorde fönstret högre än skärmen, och det växte uppåt tills ingen kunde nå titelraden längre. Nu kan ingen sida göra det.
- **F11 som hålls nere räknas en gång:** tidigare växlade den upp till 31 gånger i sekunden mellan helskärm och fönster, och aktivitetsfältet flimrade med.
- **Tester:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Tillagt – Tolv små saker från det gamla fönstret är tillbaka
- **Det frågar innan det gör ont:** ”Rensa inloggningsprofilen” frågar nu först. Och raderar du Steam-katalogen säger frågan i förväg att det tar omkring en halvtimme att hämta den igen.
- **Det säger ifrån:** om inställningarna inte kan sparas står ett meddelande kvar tills det fungerar, och programmet försöker igen varje minut. Loggen säger nu när en körning går till vänteläge och varför en start fortfarande väntar på priser eller genomspelningstider.
- **Free Packages:** stäng av ”Använd sökningen i Steams butik” under ”Typer”, så gås bara din inklistrade SteamDB-lista igenom. Under listan ser du vilka rader som syns på skärmen.
- **Förklaringar och en tangent:** det finns åter tips på startknapparna, för säkerhetskopior, i butikssökningen och ovanför ikonen bredvid klockan. Delete-tangenten tar bort ett spel ur en spellista, och loggen antecknar åter fler ändringar.
- **Tester:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Tillagt – Du bestämmer hur många slumpvisa paket som prövas efter ett nekande
- **Slumpvisa paket att pröva efter ett nekande:** efter ett nekande avgör 1, 2, 3, 5 eller 10 slumpvisa paket, eller så många som behövs tills ett fungerar. Det börjar på 2. Du hittar det under Inställningar › Free Packages.
- **En knapp i stället för tre:** ”Tills ett fungerar” fortsätter också att försöka under pausen, med allt längre mellanrum från 1 till 10 minuter och alltid ett annat paket. Den ersätter det gamla testet under väntetiden, dess intervall och den automatiska överhoppningen efter misslyckanden.
- **Tester:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Rättat – Ett nekat paket håller inte längre upp alla andra gratispaket
- **Kön rör sig igen:** om Steam nekade ett paket frågade programmet en gång till efter skälet, hamnade på en inloggningssida och trodde att det var Steams aktiveringsgräns. Nu gäller Steams första svar. Efter ett nekande avgör två slumpvisa paket: går ett igenom faller bara det nekade paketet bort; annars pausar programmet. Varje prövning drar andra paket.
- **Steams egna ord är tillbaka:** paketet visar vad Steam verkligen sade. Saknas grundprodukten flyttas paketet direkt till ”Överhoppade”, utan paus.
- **Tester:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Rättat – Helskärm har en synlig väg ut, och en andra start öppnar inget andra program
- **En dörr med handtag:** efter F11 växlade maximeraknappen bara mellan helskärm och maximerat. Nu visar titelraden ”Lämna helskärm”. Esc, ett dubbelklick, maximeraknappen och att dra i titelraden leder också ut, tillbaka till storleken från förut.
- **Ett räcker:** körs programmet redan hämtar ytterligare en start fram dess fönster i stället för att öppna ett andra program som startar samma spel en gång till. Håller det just på att stängas väntar det nya. Loggen säger nu vem som startade det och hur fönstret ändras.
- **Ingen krympning längre:** ett fönster som stängdes maximerat tappade omkring 16 pixlar vid varje start. Det behåller nu sin storlek.
- **Tester:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Ändrat – Varje lista fyller fönstret, oavsett storlek
- **Inget dött utrymme längre:** varje stor lista når nu ända ner till nederkanten, i Speltid, Prestationer, Free Packages och på alla andra sidor, i varje fönsterstorlek. Hittills bestämde den fullaste sidan höjden för de andra, och under dem låg marken i träda.
- **Zoomen stannar inuti:** större eller mindre ändrar bara rader, text och bilder. Listans ram rör sig inte. Rader skärs fortfarande aldrig mitt itu.
- **Tre alternativ mindre:** samma höjd, vilka listor som delar den och ett fast antal rader är borta. Gamla värden i dina inställningar gör inte längre något.
- **Tester:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Rättat – Tysta uppdateringar behåller skrivbordsgenvägen, en misslyckad Setup säger till
- **Ditt skrivbord förblir som det är:** när Windows-Setup körs utan fönster, till exempel från ett skript eller en pakethanterare, raderar en uppdatering inte längre skrivbordsgenvägen. En som du själv har raderat kommer inte heller tillbaka. Uppdateringar inifrån programmet hade aldrig det här felet.
- **Ett misslyckande kallas ett misslyckande:** fungerar installationen inte avslutas Windows-Setup utan fönster nu med en felkod i stället för att rapportera att det gick bra. Setup-fönstret på Linux gör likadant.

- **Tester:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Tillagt – Typsnittstärningen: ett annat typsnitt efter några minuter, timmar, dagar, veckor eller månader
- **En överraskning enligt schema:** med ”Byt typsnitt slumpvis” under ”Typsnitt” drar fönstret ett nytt typsnitt var 20:e minut, var 3:e dag eller en gång i månaden, som du vill. Det är avstängt tills du slår på det.
- **Dina regler:** välj vilka typsnitt som är med (medföljande, favoriter, de på den här datorn eller alla), vilka sorter, och om allt ändras, bara rubrikerna eller varje del för sig. Inget typsnitt kommer två gånger innan alla har haft sin tur.
- **Alltid en väg tillbaka:** ”Ta tillbaka mitt typsnitt” i meddelandet, i menyn bredvid klockan eller Ctrl+Skift+F tar genast tillbaka ditt eget typsnitt. De knapparna är alltid skrivna i det vanliga typsnittet, även om tärningen valde hieroglyfer.
- **Det är inte i vägen:** bara typsnitt som kan skriva ditt språk är med, inget hämtas från internet, och ett byte väntar medan du skriver, rullar eller svarar på en fråga. Idlandet märker inget av det.
- **Prova typsnitt med din egen text:** under ”Typsnitt” kan din provtext visas på varje rad i listan (”I listan också”), med färdiga exempel för bokstäver och förväxlingsbara tecken som 0 och O. Märk de bästa med en stjärna.
- **Egna sidor:** inställningarna slutar nu med ”Typsnitt” och under det ”Språk”. Språk hämtas och tas bort direkt där, utan ett annat fönster, och dialekter får en egen lista.

- **Tester:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Tillagt – Språk och typsnitt finns bara i sina mappar
- **Lägg dit det så finns det:** lägg en språkfil i `languages` eller ett typsnitt i `fonts`, så kan du välja det efter nästa start. Radera det så är det borta. Inget annat behöver ändras.
- **Saknat är inget drama:** det som är trasigt eller inte finns hoppas över utan ett ord, bara loggen antecknar det. Saknas det valda språket talar programmet engelska, annars det språk det hittar; saknas typsnittet tar det standardtypsnittet. Det startar till och med när båda mapparna är tomma.
- **Varje fil talar för sig själv:** en språkfil anger sitt eget namn, sin skrivriktning och sitt talformat. Den centrala listan är borta, så en fil kan inte sätta krokben för de andra.
- **Dina egna filer stannar:** Setup, uppdateringar och hämtning lämnar dem i fred. Har du ändrat en av programmets språkfiler sparas din version i datamappen innan en uppdatering ersätter den.
- **Raka vägen till mappen:** ”Hantera språk” har den nya knappen ”Öppna mappen”. Språken står nu i alfabetisk ordning, med engelska först.

- **Tester:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Tillagt – Webbläsartillägg: marknadsvärden på Steams sidor
- **Vad saker är värda:** i marknadssökningen och i ditt förråd visar en liten skylt på varje föremål vad du skulle få för det efter avgifter, och hur många du har. Värdena kommer från det programmet redan vet, så en full sida kostar inte Steam någon fråga. ”≈” märker ett ungefärligt värde från listan över hela marknaden.
- **Föremålet vars sida är öppen:** pris, vad du får efter avgifter, hur många du äger, förändringen över 30 dagar och ett år, spannet det senaste året och försäljningarna det senaste dygnet.
- **Ditt förråd:** förrådssidan visar hur många föremål du har och vad de ger efter avgifter.
- **Märken:** på sidan för ett märke hämtar ett klick vad de saknade korten för nästa nivå och för den högsta nivån kostar. Nästa knapp öppnar Steams egen köpsida med de korten.
- **Bara titta:** tillägget köper, säljer eller bekräftar aldrig något, det gör du på Steam. Varje del går att stänga av, och du väljer vilket belopp skyltarna visar och från vilket belopp de dyker upp.

- **Tester:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Rättat – Språk stannar, urkopplade moddar går inte förlorade, program startar tillförlitligt
- **En trasig språkfil kliver åt sidan:** programmet tar då nästa som fungerar i stället för att visa luckor. En hämtning som misslyckas håller inte längre upp de andra, ett fel rapporteras en gång och inte om och om igen, och att ta bort språket som visas kraschar inte längre fönstret.
- **”Program för dina spel” fastnar inte:** ett program som inte vill starta stoppar inte längre de andra, och ett som just stängs startar igen för nästa spel. En tömd historik förblir tom. På Linux startar även genvägar och enkla skript.
- **En urkopplad enhet är inget försvinnande:** ”Workshop-moddar” rapporterar inte längre dina moddar som borta bara för att en enhet saknas. En modd som inte får plats eller inte går att läsa avslutar inte längre kopieringen av resten.
- **”Typsnitt” glömmer inget:** typsnitt med apostrof i namnet fungerar, ett typsnitt på en urkopplad enhet förblir valt, och en full disk kostar dig inte längre listan över hämtade typsnitt.
- **En fil som används är bara upptagen:** kan ”Skamhögen”, ”Speldagbok”, ”Steam-hämtningar” eller spelhistoriken inte läsa sin fil för ett ögonblick lägger de inte längre en äldre säkerhetskopia på dess plats. I Windows väntar fönstret mer sällan medan något sparas.

- **Tester:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Tillagt – Välj ditt typsnitt: 60 följer med, över 1 800 till vid behov
- **Varje del sitt eget typsnitt:** under ”Utseende” → ”Typsnitt” väljer du vad text, rubriker, listor och kod skrivs i. Fönstret ändras direkt, och ett klick tar tillbaka det vanliga typsnittet.
- **En lista som klarar tusentals:** varje namn är skrivet i sitt eget typsnitt, även innan du hämtar det. Sök och filtrera efter typ, ursprung och skrift, och prova din egen mening i valfri storlek.
- **Hämta bara det du gillar:** 60 familjer följer med programmet. Över 1 800 kostnadsfria från Google Fonts går att hämta en i taget med ”Hämta”, alltid kontrollerade och med sin licens.
- **Din egen samling:** med ”Egna mappar” visar du programmet dina typsnittsmappar. De läses bara, inget i dem ändras eller kopieras.
- **Inga tomma rutor:** det ett typsnitt inte kan skriva, som arabiska, hindi eller japanska, skrivs av ett annat som passar. För 19 skriftsystem följer små Noto-typsnitt med ifall ditt system saknar sådana.

- **Tester:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Rättat – Anteckningar skrivs aldrig över, och ingen startare tappar sina spel
- **Ingen skriver över din anteckning:** innan ”Spelanteckningar” sparar tittar det på vad som nu står i filen. Har en annan dator eller din telefon ändrat anteckningen under tiden säger programmet det och din text stannar i fönstret.
- **Stängt betyder sparat:** fönstret för en anteckning stängs först när anteckningen verkligen är sparad. En fil som är upptagen ett ögonblick eller ett annat Steam-konto kostar dig inte längre texten, och den hamnar aldrig hos fel konto.
- **Påminnelser räknar rätt:** strömsparläge och en ändrad klocka förstör inte längre speltiden, och en anteckning du har skrivit om visas igen.
- **En trasig fil stoppar ingen:** har en startare en fil som inte går att läsa visar ”Spel från andra butiker” ändå allt från dess andra filer och behåller resten från förra gången. Hittills kunde alla spel från den startaren saknas.
- **Bara nyheter är nyheter:** en startare som läses för första gången, ett annat sätt att jämföra eller en andra dator med samma mapp ger inte längre meddelanden om spel du har haft i åratal.
- **Dolt förblir dolt:** ett dolt spel dyker inte längre upp i ”Spel från andra butiker” när det bara kommer från familjebiblioteket eller ditt bibliotek ännu läses in. Timmar visas med en decimal, så en halvtimme är inte längre ”0 h”.

- **Tester:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Rättat – Steam Cloud kopieras på riktigt, och spelarantalen vet vad som är vanligt
- **Kopiorna kommer verkligen av sig själva:** den som öppnade ”Sparfiler i Steam Cloud” med några dagars mellanrum sköt hela tiden upp den automatiska kopieringen. Och efter ett fel, ett stopp eller programmets slut fortsätter den nu efter några timmar eller vid nästa start, inte först flera dagar senare.
- **En trasig sida stoppar ingen:** kan Steam inte visa filerna för ett spel kopieras alla andra ändå. Och bygger Steam om sin sida påstår programmet inte längre att det har en fullständig kopia.
- **Två konton, två mappar:** äger två konton på en dator samma spel får var och en sin egen mapp. Hittills kunde det ena tränga ut det andras sparfiler ur de äldre versionerna.
- **Konstiga namn, djupa mappar:** filer med å, ä, ö eller mellanslag i adressen kommer fram, och det gör även mycket långa sökvägar i Windows.
- **Ingen ändlös väntan:** en nätverksenhet som aldrig svarar håller inte längre datorn på. Och ett spel du öppnar medan Steam ännu tillfrågas visar nu sina filer i stället för en tom lista.
- **”Spelarantal” lär sig även när det sällan tittar:** med en titt var femte dag eller mer sällan blev det vanliga antalet aldrig känt. Spel utan svar håller inte längre upp alla andra, och ett spel som vaknar från noll står överst.
- **Av betyder av:** stänger du av ”Spelarantal” under en titt slutar den direkt. Stora bibliotek stoppar inte längre fönstret vid sparande, och inget går förlorat när du avslutar.

- **Tester:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Rättat – Startalternativ förblir hela, lösenord förblir dolda, och inget DLC utelämnas
- **Lösenord stannar på datorn:** ”Startalternativ” döljer dem nu för telefonen även när de står inom enkla citattecken, efter ett semikolon eller inuti en webbadress.
- **Lägg till lägger bara till det som saknas:** en mall med `-novid -nojoy` lägger inte längre dit `-novid` två gånger. Variabler som `PROTON_LOG=1` stannar allra längst fram, annars hade spelet inte startat.
- **Inget raderas av misstag:** redigerar du flera spel med olika startalternativ och trycker på OK på den tomma raden förblir alla som de är. Att ta bort något rör inte längre spel som aldrig haft det.
- **Redo direkt:** startalternativen öppnas även innan ditt bibliotek är inläst. Det du ändrar i själva Steam märks även medan en annan ändring ännu väntar.
- **”DLC till dina spel” på en server:** utan fönster sade sidan alltid att det inte fanns någon anslutning till Steam. Nu visar den dina DLC även där.
- **Varje DLC räknas:** spel med fler än 500 DLC klipptes av, Train Simulator har nästan 900. Och med tusentals reor står fönstret inte längre still i sekunder.
- **Inget falsklarm:** byter du butiksland rapporteras inte varje DLC som en ny rea längre. Ett alternativ du ändrar under en titt glöms inte längre.

- **Tester:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Rättat – Idlandet kommer alltid tillbaka efter en hämtning, och ”Stoppa allt” når varje fråga till Steam
- **Att lämna plats tar alltid slut:** slutade en Steam-mapp svara, som en nätverksenhet som stängts av, kunde idlandet förbli pausat för gott. Nu gäller alltid den längsta tiden du ställt in.
- **”Steam-hämtningar” missar mindre:** en liten uppdatering som började och slutade mellan två tittar syns nu i listan. Spel du ignorerar räknas ändå när programmet kontrollerar om Steam är upptaget, och en klocka som ställs tillbaka förvirrar inte längre hastigheten.
- **Alternativ verkar direkt:** att stänga av bevakningen avslutar också att plats lämnas och håller inte längre datorn vaken. Hur länge listan sparas gäller genast, och ”Titta nu” visar sitt resultat även medan bevakningen är av.
- **”Stoppa allt” når allt:** det stoppar nu också frågorna för ”Inte längre till salu”. Att ändra ett annat alternativ startar inte längre frågorna för din Steam-nivå igen. Medan du växlar konto eller är offline lämnas butiken i fred.
- **”Inte längre till salu” frågar mindre:** utelämnar butiken ett spel i sitt svar tillfrågas den igen tidigast efter en timme i stället för var 30:e sekund. En butik som bara känner till några av dina spel tas inte längre för en ändrad.
- **Anteckningar stannar:** saknas ett spel i ditt bibliotek en kort tid sparas dagen då det försvann ur butiken i 90 dagar.

- **Tester:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Rättat – ”Troféskåp” fylls utan prestationsläget, och ”Skamhögen” vet din verkliga takt
- **”Troféskåp” är inte längre tomt:** det kände bara till spel vars prestationer prestationsläget hade räknat innan. Nu frågar det om varje spel, och spel du nyligen har spelat frågas om igen vid varje titt.
- **Den första räknas också:** den första prestationen i ett spel, och allt i ett spel du just har börjat, syns nu bland de senaste och i meddelandena. Förut gjorde bara spel som redan hade en det.
- **Färre falsklarm:** ett enskilt spel som Steam inte säger något om får inte längre din profil att se privat ut. Ett tomt bibliotek tömmer inte längre skåpet, och ett spel med femtio prestationer på 0,0 % döljer inte längre sina andra.
- **”Stoppa allt” står fast:** att ändra ett alternativ startar inte längre frågorna till Steam igen. Det som lästes före stoppet rapporteras ändå.
- **”Skamhögen” håller isär konton:** byter du SteamID medan listan läses hamnar det ena kontots timmar inte längre i det andras anteckningar.
- **En sannare takt:** det du har spelat på en Steam Deck eller en annan dator räknas nu för ”Skamhögen”. Nyligen inräknade spel får sin genomspelningstid direkt, och en tid du skriver in medan listan läses går inte längre förlorad.

- **Tester:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Rättat – ”Frigör utrymme” och ”Speldagbok” säger samma sak, och inget försvinner utan en fråga
- **Samma verkliga timmar överallt:** ”Frigör utrymme”, ”Speldagbok” och ”Vad ska jag spela i dag?” drar nu av idlandet på samma sätt. Ett spel som idlats sedan biblioteket lästes in hade förut för få verkliga timmar eller såg ut som om det just hade spelats.
- **Spelat först, idlat sedan:** Steam sparar bara det sista datumet. ”Frigör utrymme” frågar nu dagboken när du verkligen spelade, så ett sådant spel föreslås inte längre som orört.
- **Alltid en fråga först:** båda listorna över installerade spel frågar nu innan de skickar något till Steam, även om det finns en säkerhetskopia. En ofullständig säkerhetskopia av sparfiler räknas inte längre som en. Steam frågar ändå själv efteråt.
- **”Stoppa allt” står fast:** en öppen sida i telefonen startar inte längre läsningen igen direkt. En lista äldre än tio minuter läses igen när du tittar på den, och ett bibliotek som Steam känner under två namn räknas en gång.
- **Dagboken** hittar ditt konto även om det blir känt först senare, tar bort för gamla pass direkt och fyller sig själv så snart biblioteket är inläst.
- **Telefoner:** en telefon som inte får se en sida kan inte heller längre trycka på dess knappar. Det gäller ”Frigör utrymme”, ”Speldagbok”, sparfiler, skärmbilder, Steam-nivå, Steam-kontroll, priser och önskelista.

- **Tester:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Rättat – Säkrare kopior av skärmbilder och en varsammare Steam-kontroll
- **Inget ersätts någonsin:** en kopia skrivs bredvid sin plats, jämförs med originalet och får först därefter sitt namn. Lägger ett annat program dit en fil med det namnet i samma ögonblick stannar båda.
- **En trasig bild stoppar inget:** en skärmbild som inte går att läsa, eller ett spel vars mapp vägrar filer, håller inte längre upp de andra spelens bilder. En full enhet nämns nu som orsak.
- **Mappen:** ”Kopiera saknade igen” ser först till att mappen går att nå innan den glömmer något. En mapp inuti Steams egen känns också igen när den går under ett annat namn, till exempel genom en länk.
- **Steam-kontrollen frågar varsamt:** det är en paus mellan två förfrågningar. Säger Steam att det är för mycket lämnas den adressen i fred i 15 minuter, även om du startar en kontroll för hand.
- **Den andra titten** frågar bara om det som var osäkert, inte allt igen. En fråga som stoppades halvvägs räknas inte längre som ”Steam har ändrat något”.
- **”Stoppa allt”** håller Steam-kontrollen stoppad även om du ändrar ett av dess alternativ direkt efteråt.

- **Tester:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Rättat – Sparfiler som förblir säkra
- **Kontrollerad innan den räknas:** varje färdig säkerhetskopia läses igen innan den behålls. En tom eller skadad passerar inte längre som säkerhetskopia, och filer som inte gick att läsa nämns.
- **Återställning är allt eller inget:** säkerhetskopian kontrolleras först, och dina sparfiler ersätts först när varje fil är redo. En full disk lämnar dig inte längre med en halv sparfil.
- **Städning:** den säkerhetskopia som just gjorts stannar alltid, ofullständiga kopior tränger inte längre ut fullständiga, och två Steam-konton på en dator tränger inte längre ut varandras.
- **Avstängning och flytt:** datorn sover eller stängs av först när spelet du just spelade är säkerhetskopierat, och medan säkerhetskopiornas mapp är på väg till en annan plats väntar nya kopior.
- **”Stoppa allt”** avslutar nu också en säkerhetskopiering du startat för hand, efter spelet den håller på med. En stoppad titt på din Steam-nivå startar inte längre igen en halv minut senare.
- **Önskepriser:** spel som delas ut rapporteras, en önskan som angetts före det första priset behåller sitt värde, och efter ett landsbyte hör du om erbjudanden igen. Långa önskelistor får det lägsta priset för varje spel.
- **Steam-nivå:** är ett annat konto inloggat på Steams webbplats blandas dess kort inte längre med din nivå.

- **Tester:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Rättat – Stoppat förblir stoppat
- **Kortvakt:** spel du stoppat för hand eller med ”Stoppa allt” vilar nu verkligen tills fler kort kommer. Förut kunde vakten starta dem igen direkt.
- **”Stoppa allt” och avslut** avslutar nu också kontrollen av förlorade 100 % och läsningen av betalda priser. En titt som klipptes av tas igen senare i stället för att räknas som klar, och meddelandet om en återbetalningsfrist går inte längre förlorat.
- **Byte av Steam-konto:** betalda priser och öppna kort från ett konto dyker inte längre upp i det andra, och din status hos vänner återställs innan Steam stängs.
- **Återbetalningsskydd:** fortsätter kortvakten efter ett kontobyte lämnar den fortfarande spel i fred som du kan lämna tillbaka.
- **Ett ärligt meddelande:** har kortvakten utelämnat spel säger den inte längre att alla kort är samlade.

- **Tester:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Rättat – En försäljning klipps inte längre av
- **Sälja förrådet:** medan dina saker läggs ut förblir datorn på, uppdateringar väntar och avslut frågar först. Innan du byter Steam-konto avslutas försäljningen ordentligt.
- **Tid kvar för en försäljning:** den står still medan du pausar försäljningen eller måste bekräfta annonser först. Förut fortsatte den räkna ned.
- **Dolda spel hålls utanför meddelanden:** nyheter och förlorade 100 % nämner dem inte längre, och talen på knapparna stämmer med listorna.
- **Vänners prestationer:** vänner som döljer sina timmar läses helt igen, så nya prestationer syns. Ett tomt svar från Steam räknas inte längre som ”inga prestationer”.
- **Nyheter:** ett gammalt inlägg går att markera som oläst igen, även med tusentals inlägg.

- **Tester:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Rättat – Ändringsloggen visar rätt texter igen
- **Efter bytet från en gammal 5.x:** ändringsloggens fönster visade texterna från äldre versioner som en gång hade samma nummer. Programmet märker nu sådana rester av sig självt och hämtar rätt texter. Automatiska uppdateringar förblir inte heller längre avstängda på grund av en kvarlämnad anteckning.
- **Anmärkningen ”visas på engelska”** dyker nu bara upp för versioner där något verkligen är på engelska.
- **Ny knapp ”Radera och bygg om”** under versionslistan: den raderar bara ändringsloggens sparade texter och hämtar dem igen. Inställningar och speltider rörs inte, och utan internet stannar de gamla texterna.
- **Tester:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Tillagt – Webbläsartillägg: pris och lägsta pris på butikssidor
- **Pris och lägsta pris:** på butikssidan för ett spel du inte äger än visar rutan dagens pris, det lägsta priset någonsin med dess dag, och hur långt ifrån varandra de är. Vid det lägsta priset blir den grön. Det här kräver din egen kostnadsfria IsThereAnyDeal-nyckel i programmets prisinställningar.
- **Utan nyckel:** rutan visar det lägsta pris programmet självt har sett, och sedan när det har bevakat. Den påstår inte att det var det lägsta någonsin.
- **Går att ställa in:** stäng av det i programmet eller i tillägget, visa det även för spel du äger, och välj hur nära det lägsta priset rutan blir grön.
- **Valutor:** priser i zloty, franc, kanadensiska dollar och många fler känns nu igen som sådana i stället för att tas för euro eller amerikanska dollar.
- **Tester:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Rättat – Speltidsplaner fastnar inte längre
- **Block med ”Som spellistan säger”:** siktade spellistan på ett pris per timme eller på att klara ett spel väntade blocket för alltid och inget startade. Nu körs det, och inställningarna visar de alternativ som hör till.
- **Ett nytt mål räknas för varje spel:** efter att timmarna höjts, planen bytts eller tärningen kastats igen förblev spel som redan var klara ”klara”. Nu fortsätter de till det nya målet.
- **Äldre telefonappar och kommandoraden:** att ändra timmarna ändrar bara timmarna. Förut kunde det göra ett block till en annan sort.
- **Utan fönster (server):** en plan från telefonen med ett pris som mål läser nu in sina priser direkt.
- **Ikappräknare:** Steam-länkar med ett ”=” i sig godtas.

- **Tester:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Säkerhet – Säkerhetsfynd kontrollerade och luckor stängda
- **Mappar (Linux):** en relativ sökväg i `XDG_CONFIG_HOME` eller `XDG_DATA_HOME` ignoreras nu, som standarden säger. Förut kunde inställningar och nyckeln hamna i den mapp programmet råkade startas från.
- **Sökvägar utifrån:** mappar från systemvariabler, Steam-mappen och Steam-biblioteket passerar nu en gemensam kontroll som bara godtar fullständiga sökvägar. Dina data stannar där de är.
- **Inloggningswebbläsaren (Linux, macOS):** före inloggningen stängs bara en kvarbliven inloggningswebbläsare från det här programmet. Förut kunde även ett annat program med en liknande sökväg i sitt kommando träffas.
- **AppImage:** kommandoraden startar om sig själv bara från en riktig `.AppImage`-fil.
- **Insticksprogrammet för Steam Deck:** två rapporterade luckor i ett byggverktyg är stängda. Själva insticksprogrammet är oförändrat.

- **Tester:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Tillagt – Listor av samma storlek i varje läge, och bara hela rader
- **En storlek:** listorna i Speltid, Prestationer och Free Packages har nu exakt samma höjd, så inget hoppar när du växlar. Om du vill gäller det för alla sidor med en stor lista.
- **Zoom som hakar i:** varje steg visar exakt en rad mer eller en rad mindre, och raderna fyller listan. Ingen rad skärs längre itu längst ned, oavsett fönstrets storlek.
- **Rad för rad:** rullningen stannar alltid på en hel rad, nu även efter att rullningslisten dragits. Slutet på en lista är också en hel rad.
- **Ställs in på ett ställe:** *Inställningar → Utseende → Listornas storlek och hela rader*. Där väljer du också ett fast antal rader för alla lägen, raderna per zoomsteg och raderna per hjulsteg.
- **Tester:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Ändrat – Rankningsjägare: platser och timmar i en lista, och sifferkorten överst
- **En lista i stället för två:** de nästa platserna och målen i timmar står i en lista, sorterade efter timmar. Varje rad visar platsen och timmarna bredvid varandra. För ett mål som 20 000 h ser du också vilken plats det leder till (≈ = uppskattat).
- **Lättare att läsa på tvären:** varannan rad är skuggad, och raden under musen framträder. *Inställningar → Rankningsjägare → Skugga listan över platser och etappmål* erbjuder rader, kolumner, båda eller inget.
- **Överblicken först:** korten med titlar, total speltid, kontovärde och prestationer står nu ovanför rankningsjägaren. Det går att stänga av (*Visa sifferkorten ovanför rankningsjägaren*).
- **Bättre uppskattning:** en snabb eller långsam klättring förvränger inte längre platserna nära topp 100, och varje rad använder takten som visas ovanför listan.
- **Tester:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Tillagt – Installationsguide: steg för steg genom de viktigaste inställningarna
- **Vid första starten** ställer den en fråga i taget, i nio korta steg: språk, Steam-konto, speltid, utseende, telefon, AI, bilder och vad som händer när fönstret stängs. Bra förslag är redan valda eller märkta ”rekommenderas”.
- **Inget är ett måste:** ”Hoppa över” stänger den när som helst, och allt går att ändra senare i inställningarna. Den som redan använder programmet störs inte. Du hittar den igen när som helst i inställningarna under ”Allmänt”.
- **Arabiska:** valens cirklar står nu till höger, och deras text klipps inte längre av.
- **Tester:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Ändrat – Telefonfjärrkontroll: allt på en tydlig sida, med en QR-kod
- **Tre steg uppifrån och ned:** slå på, välj var du vill använda telefonen, koppla den. Dina kopplade telefoner står precis under. Allt ovanligt är insorterat under ”Avancerat”.
- **”Bara hemma” eller ”Hemma och på språng”:** Cloudflare är inte längre en andra värld bredvid ditt wifi, det kommer ovanpå. Hemma fortsätter allt via wifi.
- **En QR-kod i stället för två:** sidan visar alltid den som passar ditt val. Med ”Hemma och på språng” skannar du den en gång, sedan växlar telefonen själv mellan wifi och brevlåda.

## [2.8.8] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Ändrat – Rankningsjägare: enkla nedräkningar, ett andra mål och summan i dagar
- **Nedräkning utan brickor:** tiden till nästa mål skrivs nu som den totala speltiden, på en enkel rad: 3 dagar · 21 h · 47 min · 49 s. Hela området är mer kompakt.
- **Två mål samtidigt:** bredvid nästa mål löper en andra nedräkning till ett avlägset, 100 000 timmar om du inte ändrar det (*Inställningar → Rankningsjägare → Ett andra mål bredvid, i timmar*, 0 = av). I ett smalt fönster står de två under varandra.
- **Summan i dagar:** under den totala speltiden läser du ”= 730,4 dagar totalt”. Det är samma tid omräknad, inget att lägga till. Om du vill delas den upp i dagar, timmar, minuter och sekunder, eller stängs av (*Räkna om den totala speltiden till dagar under den*).
- **Tester:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Tillagt – Ett webbläsartillägg som på Steams sidor visar hur långt ett spel har kommit här
- **En ruta på spelets sida:** i butiken, i communityn och vid samlarkorten ser du timmar, mål, prestationer och om spelet körs. Ett klick startar eller stoppar det. Finns det på din gratislista säger rutan det.
- **Små skyltar på bilder:** i sökningen, i listor och på startsidan bär varje spel i ditt bibliotek sina timmar. ▶ = körs, ✓ = målet nått.
- **Ikonen i webbläsaren:** den visar hur många spel som körs. Klicka på den för att se dem, stoppa enskilda och starta eller stoppa speltid.
- **Så får du det:** Inställningar → Webbläsartillägg → ”Installera tillägget” visar de tre stegen. Det fungerar i Chrome, Edge, Brave, Opera, Vivaldi och Firefox. Tillägget finns inte i webbläsarnas butiker än, så du läser in det från en mapp; efter en uppdatering av programmet förnyar det sig självt. Firefox glömmer det när den stängs.
- **Privat:** det talar bara med programmet på samma dator, med sin egen nyckel. Det ser varken lösenord eller din Steam-inloggning och kan inte låsa upp prestationer. Om du vill får det bara titta.
- **Tester:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Rättat – Setup ger inte längre upp på grund av ett program som redan har avslutats
- **Rester stoppar inte Setup:** ibland har Windows kvar ett avslutat program i sin lista till nästa omstart. Setup försökte stänga det, kunde inte och stannade utan att ändra något. Nu märker den att programmet har avslutats och fortsätter.
- **Ett misslyckande ser ut som ett:** den sista sidan visar nu ett kryss, säger ”Misslyckades” i stället för ”Klart” och anger orsaken och vad du kan göra.
- **Kortare filnamn:** hämtningarna har inte längre ”Python-Tkinter” i namnen. Bara de två uppdateringsfilerna behåller det, eftersom äldre versioner letar efter det. Releasesidan visar dem utan det.
- **Nya installationer** hamnar i mappen ”Steam Idle Automation”. Befintliga stannar där de är.
- **Tester:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Rättat – En post i aktivitetsfältet och Startmenyn i Windows
- **Inga rester längre i aktivitetsfältets inställningar:** poster som ”SteamIdleAutomation.exe.sia-old7” tas bort. De kom från uppdateringar av det gamla fönstret. Andra programs poster rörs inte.
- **Ikonen förblir påslagen:** har du slagit på den i aktivitetsfältets inställningar och Windows glömmer det slår programmet på den igen. Stänger du av den förblir den av. Ny inställning: ”Håll ikonen påslagen i aktivitetsfältets inställningar”.
- **En genväg, med namnet ”Steam Idle Automation”:** inget ”Python/Tkinter” längre i Startmenyn, på skrivbordet och under ”Installerade appar”. Installerade kopior byter namn själva. Du avinstallerar via ”Installerade appar”.
- **Tester:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Rättat – Självförstöringsläget på en Mac
- **Macens minne är tillbaka:** den röda varningen och loggen visar nu ledigt och totalt minne och processorns belastning även på en Mac. Förut stod där bara ett streck, och gränsen ”Nödbroms” verkade aldrig.
- **Efter en krasch:** appen märker nu även på en Mac om hela datorn startades om eller bara appen hade kraschat.
- **Tester:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Tillagt – Steam Replay i årsöversikten
- **En sjätte sida, ”Steam Replay”:** Årsöversikten visar nu också vad Steam självt har räknat: timmar, spel, prestationer, dagar i rad, timmar per månad och de mest spelade spelen, bredvid det som appen har antecknat.
- **Inget uppskattat:** Steam räknar från 1 januari till 14 december på alla dina enheter, appen bara det den startat på den här datorn. Sidan säger det. Ger Steam inga tal säger den varför, och en knapp öppnar Replay på Steams egen sida.
- **Ärlig anmärkning:** Läsningen testades med riktiga offentliga Replays. En privat Replay kräver din Steam-inloggning eller din Web API-nyckel; det har hittills bara testats med ett simulerat Steam.
- **Tester:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Rättat – Fel rubriker i inställningarna
- **De rätta namnen är tillbaka:** ”Kopplade telefoner” hette ”Prishistorik”, och ”Steam-inloggning med telefonen” hette ”Spellistor”, båda med fel förklaring. Två delar av appen hade använt samma interna namn för olika texter.
- **Kan inte hända igen:** ett nytt test hittar interna namn som används två gånger.
- **Självförstöringsläget:** när du stänger den röda varningen kastas dess startnyckel genast. Hittills fanns den kvar tills fönstret hade tonat bort.
- **Tester:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Tillagt – Byt överflödiga samlarkort med vänner
- **”Kortbyten” i förrådet:** Appen jämför dina överflödiga kort med dina vänners offentliga förråd och listar byten ett mot ett, alltid samma spel och samma sort. Du kan lägga till andra personer med deras byteslänk.
- **Den tittar bara:** Appen skickar, godtar eller bekräftar aldrig ett erbjudande. Den visar den exakta listan och öppnar Steams bytessida i din webbläsare; du sätter ihop erbjudandet, skickar och bekräftar det själv. Ett meddelande till chatten finns redo att kopiera.
- **”Byt kort” i inställningarna:** Vad var och en av er får, hur många exemplar som stannar, foliekort, färdiga märken, prisgräns, överhoppade spel och pausen mellan två förråd. I ett smalt fönster visar förrådet nu en lista i stället för avklippta flikar.
- **Tester:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Rättat – Sällsynt krasch medan fönstret öppnas eller stängs
- **Minnet städas på rätt ställe, alltid:** Sedan 2.2.8 städar bara tråden som ritar fönstret minnet medan fönstret är öppet. Under starten och stängningen kunde en annan tråd ännu göra det och plocka isär ett fönster som inte är dess eget. Nu gäller regeln från det första fönstret till allra sista stund.
- **Varför det spelar roll för uppdateringar:** Medan den gamla versionen stängs lämnar den över till den nya. En krasch i det ögonblicket kunde ha stoppat överlämningen.
- **Tester:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Tillagt – En bevakningslista med prisalarm för Steam-marknaden
- **”Bevakningslista” i förrådet:** Lägg föremål på den med ett högerklick, från ditt förråd eller hela marknaden, eller med länken till en marknadssida. För vart och ett väljer du ett lägsta och ett högsta önskepris, en uppgång eller nedgång i procent, tidsspannet och ett eget intervall.
- **Det säger bara till:** Alarmet köper eller säljer aldrig något och frågar Steam utan din inloggning. Det ringer en gång, är redo igen när priset har gått tillbaka, och kommer till datorn och telefonen. Under de tysta timmarna väntar det tills de är över.
- **”Prisalarm” i inställningarna:** Hur ofta det kontrollerar, vilket pris som räknas, hur många kontroller i rad som krävs, påminnelser, tysta timmar och pausen mellan två frågor. Vid hög belastning saktar det ner av sig självt.
- **Tester:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Prestationsset med mål
- **Fliken ”Set”:** Högerklicka på ett spel → prestationer → ”Set”. Varje uppdatering, DLC eller klass som Steam listar som ett set får sin egen rad med en stapel, vad som återstår och vad som inte går att nå.
- **Ett mål per set:** 50 %, ett vanligt tal eller 0 för att lämna ett set i fred. ”Lås upp till målet” låser upp exakt så mycket, som standard de vanligaste först.
- **Körningen håller sig till det:** När varje set är vid sitt mål bockas spelet av och platsen går till nästa. Ett nytt mål öppnar det igen.
- **För hand också:** Prestationer från ett DLC som saknas och arkiverade är märkta 🧩 och utelämnas när du låser upp dem själv, som körningen redan gjorde.
- **Ett ärligt resultat:** Programmet tittar igen efter sparandet och säger hur många Steam utelämnade, avvisade eller tog tillbaka.
- **Tester:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Tillagt – Sparfiler för spel som inte är från Steam, säkrare registersparningar
- **Spel utanför Steam:** Fliken *Sparfiler* hittar nu också sparfiler för spel som du själv lagt till i Steam och för spel i mappar du anger. Den slår upp dem i Ludusavi-databasen (omkring 2 700 spel som inte finns på Steam, plus de som även finns på andra ställen).
- **Egna spel:** För allt som ingen lista känner till anger du ett namn och väljer mapparna eller filerna. Säkerhetskopiering och återställning fungerar som för varje annat spel. Hela enheter och mappar som Dokument avvisas.
- **Registersparningar återställs säkert:** Före en återställning säkerhetskopieras nu också de aktuella registernycklarna, och frågan listar nycklarna. Bara nycklar som databasen tilldelar det här spelet skrivs; allt annat i en säkerhetskopia hålls utanför. Är en del av en säkerhetskopia trasig ändras inget alls.
- **Inga halva värden längre:** Unity-spel lagrar vissa tal i en ovanlig form som säkerhetskopior förut klippte mitt itu. De sparas nu byte för byte. Nya alternativ: även nycklar för alla användare, behåll nyare värden eller återställ exakt, storleksgräns. Registersparningar för spel som körs genom Proton på Linux omfattas inte än.
- **Tester:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Rättat – Fönstret stod still fast bara bakgrunden var upptagen
- **Free Packages:** Sidan läste Steams långa paketlista om och om igen i själva fönstret. Nu sker det i bakgrunden, och bara när Steam har ändrat listan.
- **Förråd och statistik:** Priser efter avgifter räknas ut en gång per pris i stället för en gång per rad. Statistiken räknas vid sidan av fönstret.
- **Inget spel förlorat under en uppdatering:** Hade Windows eller ett städverktyg tömt den tillfälliga mappen kunde enskilda spel inte lämnas över till den nya versionen. Mappen skapas nu helt enkelt på nytt.
- **Loggen nämner den skyldige:** Svarar fönstret inte på mer än 1,5 sekunder antecknar loggen också vilken annan del av programmet som var upptagen.
- **Tester:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Rättat – ”19 inte hämtade än”, fast allt fanns där
- **Räknat rätt:** Paket från liveflödet och gratis-DLC fanns i listan, men inte i talet för *hämtade*. Så sidan bad om paket som inget klick kunde hämta. Nu räknas allt i listan, och något saknas bara medan sökningen verkligen är ofärdig.
- ***Hämta ALLA* svarar:** Medan paket lades till eller programmet väntade på Steam visade ett klick på den ingenting alls. Nu berättar ett kort meddelande resultatet.
- **Tester:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nytt – Varje spel tar med sig sina gratis-DLC
- **Spelet först, DLC precis efter:** Varje gång ett spel läggs till frågar programmet Steam vilka av dess DLC som är gratis och ställer dem näst på tur. Så grundspelet finns redan, och ”behöver grundspelet” händer dem inte längre.
- **Spel du redan har:** De gås igenom i bakgrunden, och igen efter 14 dagar. Det som hittas står i listan med sitt antal prestationer. Allt som kostar pengar sorteras bort.
- **Gratis, men bara via Steam:** Vissa gratis-DLC har inget paket på webben, så bara Steam självt kan lägga till dem. Listan har dem under *Överhoppade*, ett högerklick öppnar dem i Steam, och på begäran gör programmet det av sig självt.
- **Ditt val:** Nio alternativ i den nya rutan *Gratis-DLC till dina spel*: vilka spel, vad som ställs längst fram, vad som läggs till utan *Starta*, meddelanden och hur ofta det tittas igen.
- **Tester:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Rättat – Fast på 244 av 1001: resten hör till ett DLC
- **Körningen går vidare:** Steam låser inte upp prestationer från ett DLC som inte finns på ditt konto, och programmet knackade ändå på vid var och en. Nu frågar det Steam först, utelämnar dem, bockar av spelet när allt annat är klart och ger platsen till nästa. Prestationer som utvecklaren har arkiverat utelämnas också.
- **”DLC som saknas”:** En knapp ovanför prestationslistan visar varje sådant DLC med sitt spel, antalet prestationer och priset. Ett gratis öppnas i Steam med ett klick; programmet köper eller lägger aldrig till något av sig självt.
- **Kommer tillbaka av sig självt:** När DLC:t finns på kontot, 10 minuter efter att du öppnat det i Steam, eller efter 7 dagar, är spelet öppet igen. Allt det här går att ställa in eller stänga av.
- **Ingen paus efter ett avslag:** Avvisar Steam en prestation väntar programmet inte längre före nästa.
- **Tester:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Tillagt – Hela marknadens prishistorik
- **”Hela marknadens prishistorik” (av som standard):** Hämtar vad vart och ett av omkring 460 000 föremål har kostat sedan det funnits: dina egna först, långsamt och utan din inloggning. Det tar ungefär sex till sju veckors körtid och omkring en halv gigabyte; programmet räknar ut båda innan det startar. Det fortsätter efter varje omstart, går att pausa och väntar medan ditt förråd eller marknadslistan läses in. Omfattning, ordning, tidsspann, takt och storlek är alternativ.
- **”Hur ofta det uppdateras”:** Dina egna föremål (dagligen) och hela marknaden (var 7:e dag, förut 30) har nu var sitt intervall, från dagligen till årligen eller bara för hand. Innan hela marknaden hämtas varje dag varnar programmet dig med tal: omkring 14 GB hämtning i månaden.
- **Hämtat en gång, fortsatt gratis:** Därefter lägger varje uppdatering av marknadslistan till det nya priset. Marknadsvyn har en kolumn för 30 dagar, och ett diagram öppnas utan att Steam tillfrågas igen.
- **Tester:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Ändrat – Alla cacheinställningar på ett ställe
- **Allt under Inställningar → ”Cache och Steam-katalog”:** Alternativen för förråd, historik, marknadspriser, spelpaket, ProtonDB, genomspelningstid, prestationsandelar, familj, topplistor, pingar och bilder låg utspridda över andra sidor och fönster. De har flyttat hit, sorterade efter ämne; alla dina värden är som de var.
- **Snabbt att hitta:** Knappar överst hoppar till varje ämne. ”Sök en inställning” hittar också dina föremåls historik, och en träff leder direkt till sitt ställe.
- **Historiken är lättare att hämta:** Bredvid dess alternativ finns knappar för att öppna den, läsa förrådet nu och hämta prishistorik. De gamla ställena behåller en knapp som leder till cacheinställningarna.
- **Tester:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Rättat – Hängningar medan förrådet läses in
- **Inget stillastående längre:** Med ett stort förråd kunde fönstret stanna i sekunder, om och om igen, medan priser eller prishistorik hämtades. Att fylla listan går nu omkring 14 gånger snabbare i vår mätning med 1 137 rader, och inget räknas medan en annan sida är öppen.
- **Steam-marknaden säger varför den väntar:** Den pausar medan ditt förråd frågar Steam, men visade bara ”Frågar Steam vilka spel som har en marknad”. Nu säger den att den väntar och att inget går förlorat.
- **Direkt vidare efter en omstart:** Den fortsätter genast på det sparade stället, utan att fråga efter spellistan igen.
- **Tester:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Tydligare inställningar:** ”Hämta allt igen av sig självt” heter nu ”Uppdatera automatiskt”, för Steam-marknaden och för buntarna. Uppdateringen raderar inget där. ”Föremål från 1 spel” är också historia. Marknadskortet säger dessutom vilket spel det läser: det börjar med själva Steam.
- **Tester:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Tillagt – En loggbok för förrådet
- **Varje föremål har en historik (av som standard):** När den är påslagen antecknar varje läsning av förrådet med datum och tid vad som är nytt, borta, fler, färre, dyrare eller billigare. Ett spel vars förråd Steam inte lämnar ut räknas inte som borta. Tiden innan den slås på går inte att ta igen.
- **”Historik”:** En ny vy listar alla ändringar; ”Vad som fanns en viss dag” visar vad du ägde en viss dag och vad det då var värt. Högerklicka på ett föremål och välj ”Antal och pris över tid” för dess diagram, lista och CSV-export.
- **Du väljer hur länge:** 3, 7, 14 eller 30 dagar, 3 eller 6 månader, 1 år, allt, eller ett eget antal dagar; för alla föremål eller för ett enda. En kortare tid frågar innan äldre poster raderas. Förrådet kan läsas av sig självt var 24:e timme, så ingen dag missas.
- **Diagram** över priser och värde erbjuder nu också 3, 7 och 14 dagar och 6 månader.

### Rättat – En sällsynt krasch
- **Sökandet efter en hängning kunde orsaka en krasch:** Sedan v2.3.9 antecknar loggen var fönstret fastnade. Att titta där kunde hålla en halvritad del av fönstret vid liv för länge, och programmet kunde krascha. Nu läser det bara med.
- **Tester:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Rättat – Fönstret väntade på cachen
- **Ändringsloggen utan paus:** Den fanns i cachen hela tiden, men för att öppnas måste den vänta tills en annan del av programmet hade sparat klart en stor lista, vilket kunde ta sekunder strax efter en start. Den läses nu vid sidan av fönstret.
- **Läsning köar inte längre bakom sparande:** Det gäller varje lista i cachen, som priser, paket och biblioteket.
- **Loggen säger var det fastnade:** Svarar fönstret inte på mer än 1,5 sekunder antecknar loggen vad det höll på med.
- **Tester:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Tillagt – Förrådet minns allt
- **Innehåll och priser stannar:** Förrådssidan öppnas direkt med det den senast visste, även offline eller utan inloggning. Gamla priser blir grå i stället för att försvinna. Inget säljs någonsin till ett gammalt pris; Steam tillfrågas igen först.
- **”Prishistorik”:** Högerklicka på ett föremål för dess diagram med sålda exemplar, en trendkolumn för 30 dagar och export som CSV. ”Värde över tid” visar vad ditt förråd var värt dag för dag.
- **”Hela marknaden” (av som standard):** Lägger omkring 460 000 föremål med pris och erbjudanden i cachen och gör dem sökbara. Den frågar långsamt och utan din inloggning, minns sitt ställe och går att pausa. Alla gränser är alternativ.
- **Tester:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Rättat – Hittat i vardagens logg
- **En fil som används räknas inte längre som skadad:** När ett virusskydd eller ett synkprogram höll en inställningsfil ett ögonblick tog programmet den äldre säkerhetskopian. Nu väntar det kort och läser filen igen.
- **Spel som Steam vägrar:** Utan licens på ditt konto misslyckades de som ett fel i varje körning. Vägrar Steam ett två gånger fast det är online utelämnas det nu ett tag och frågas om igen senare.
- **Förråd och marknad:** Känner Steam-communityn inte till din inloggning visar förrådssidan nu knappen som tar dig dit. Programmet väntar inte heller längre upp till 20 sekunder om och om igen.
- **Evenemangshjälpen:** Efter köns sista spel ger den Steam en stund att lägga till reaföremålet innan den slutar för dagen.
- **Tester:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Ändrat – Bara ett fönster
- **Det klassiska fönstret är borta:** Det ritades med Tkinter, som hackade. Den som använde det får det nya fönstret (Qt) efter uppdateringen utan att göra något; inställningar och spel som körs stannar. Du kan gå tillbaka med de äldre versionerna i uppdateringsfönstret eller med avskedsversionen.
- **Nu även i det nya fönstret:** En knapp för den kostnadsfria IsThereAnyDeal-nyckeln, ”32/32 fullt” överst, en anmärkning när en API-nyckel har fel längd, ett meddelande när sparandet misslyckas och fler rader i loggen.
- **Sällsynt krasch direkt efter starten:** Minnet städas nu bara i tråden som ritar fönstret, aldrig mitt i ritandet. Det var den troligaste orsaken.
- **Tester:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Rättat – Paketsökning
- **Gamla paket försvinner:** När paketkatalogen var komplett för första gången kunde paketsökningen fortsätta visa föråldrade paket. De försvinner nu direkt.
- **Tester:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Rättat
- **Inställningar i det nya fönstret:** alternativ under ett infällt *Avancerat*-block försvann med det, till exempel cachetabellen. De syns igen.

- **Tester:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Tillagt – Filtrera speltidslistan
- **Flikar ovanför speltidslistan:** *Alla*, *Öppna*, *Klara* och *Överhoppade*, var och en med sitt antal spel, precis som i Prestationer och Free Packages. I det klassiska och det nya fönstret.
- **Alltid aktuellt:** ett spel som når sitt mål flyttar av sig självt från *Öppna* till *Klara*. Den valda ordningen stannar, och Speltid och Prestationer minns var sin flik.
- **Tester:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Tillagt – Datorns belysning i fönstrets färger
- **Tangentbord, mus, fläktar och minne är med:** de visar samma rörliga färger som fönstrets löpande ljus, i takt med det. En långsam komet glider från lampa till lampa i stället för att hoppa.
- **Två vägar, inget att installera:** genom OpenRGB om du redan använder det (slå på ”SDK Server” där), annars genom Dynamisk belysning i Windows, som bara fungerar medan fönstret är längst fram.
- **Den gamla belysningen kommer tillbaka:** när du stänger av det, när programmet stängs och, efter en krasch, vid nästa start. Färgerna skrivs aldrig in i enheternas minne.
- **Av som standard, med många alternativ:** effekt, färger, riktning, hastighet, ljusstyrka, ett ljus genom alla enheter eller ett helt varv på var och en, bara medan spel körs, och en bock för varje enhet. I båda fönstren.
- Experimentellt: inte testat med riktiga RGB-enheter än. Vare sig det fungerar för dig eller inte, berätta gärna i ett GitHub-ärende.
- **Tester:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Förbättrat – Det nya fönstret går mjukt
- **Utseenden och sidor:** ett nytt utseende fryser inte längre fönstret. Det du ser ändras direkt, resten följer. Sidor och menyer öppnas utan långsam animering, och stora inställningsgrupper byggs upp bit för bit.
- **Löpande ljus:** en långsam komet glider nu jämnt i stället för att röra sig ryckigt.
- **Listor:** alla spel som körs är gröna. Ett klick på en tom yta tar bort markeringen, och markeringen stannar på sitt spel när listan blir kortare eller längre. Enter öppnar det markerade spelet, spelmenyn säger när en licens saknas, och kopiering av ett AppID bekräftas.
- **Tester:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Förbättrat – Fönstret först, allt annat sedan
- **Fönstret hänger sig inte längre efter starten:** den dolda inställningssidan byggdes förut upp vid varje start och blockerade fönstret så länge biblioteket lästes. Det sker nu när du öppnar sidan. I ett test med ett bibliotek på 8 sekunder sjönk den längsta hängningen från 8 sekunder till en halv sekund (Linux).
- **En i taget:** spel som körs och översikten kommer först. Steam-inloggningen, Steam-katalogen och profilkontrollen följer i tur och ordning. Biblioteket väntar inte heller längre upp till 20 sekunder på den osynliga webbläsaren som förnyar inloggningen. Du kan välja *Allt på en gång* och ställa in pauserna under ”Allmänt” (nya fönstret) eller ”Extramaterial” (klassiska fönstret).
- **Rättat – en start precis före en uppdatering gick förlorad:** tryckte du på Starta och programmet startade om för en uppdatering medan biblioteket ännu lästes visste den nya versionen inget om det. Nu startar den körningen. Efter en uppdatering läses biblioteket en gång i stället för två.
- **Rättat – det stängda fönstret avslutas nu verkligen:** på en dator blev det klassiska fönstrets program kvar osynligt efter stängningen och höll 2 GB reserverade i timmar. Det avslutas nu direkt efter sparandet, som det nya fönstret.
- **Tester:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Förbättrat – En fjärdedel av minnet
- **Mycket mindre minne:** med hela Steam-katalogen (317 000 appar) behövde fönstret 1 393 MB, nu 331 MB (uppmätt på Linux).
- **Du väljer:** under ”Cache och Steam-katalog” finns *Automatiskt*, *Allt i minnet* och *Bara den aktiva delen* (210 MB i samma test). *Automatiskt* behåller allt från 24 GB inbyggt minne; gränsen och antalet appar som stannar går att ställa in. Med *Bara den aktiva delen* tar en butikssökning med filter några sekunder.
- **Lättare spelprocesser:** den lilla processen för varje spel läser inte längre in inställningarna. Med 32 spel samtidigt gör det skillnad.
- **Tester:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Rättat
- **Nytt fönster och serverläge:** att svara ”Ja” på att avsluta ett serverläge som körs gjorde inget annat än att påstå att det hade avslutats. Nu avslutas det verkligen.

## [2.0.1] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Rättat – Qt
- **Det nya fönstret (Qt) hänger sig mycket mer sällan:** bakgrundsarbete kliver nu åt sidan medan fönstret ritar.
- **Tester:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Tillagt – Årsöversikt
- **Din dators personalakt:** knappen *Årsöversikt* på statistiksidan öppnar en akt med fem sidor: stämpelkort, skift, arbetsuppgifter, utmärkelser, arbetsintyg. Varje sida går att spara som bild.
- **Bara det som är belagt:** den räknar antecknade körningar och upplåsningstiderna från Steam, uppskattar inget och säger från vilken dag det finns data. Vid första starten läser den äldre körningar ur programmets egen logg. Med flera Steam-konton utelämnar den det, eftersom loggen inte säger vems körning det var.
- **Sex alternativ:** till exempel antalet spel på listan, dölja spelnamn, eller sakliga meningar i stället för glimten i ögat.
- **Tester:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Rättat – Cachelistan
- Ett klick på *Taggnamn* eller *Workshop-namn och versioner* i cachelistan visar igen vad cachen är till för, i stället för ingenting.
- **Tester:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Rättat – Fönstret stannar på sin skärm
- **Efter en uppdatering i minimerat läge:** ett litet fönster kunde öppnas på huvudskärmen efteråt. Det sätts nu på sin plats innan det minimeras.
- **Flyttat eller dolt:** ett maximerat fönster som flyttats till en annan skärm med Win + Skift + piltangent öppnas där nästa gång, och ett fönster som dolts bredvid klockan behåller sin senaste plats.
- **Tester:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Rättat – Speltid räknas en gång
- **Efter ett stopp eller en paus:** en körning läggs inte längre till timmar som Steam redan har uppdaterat. Förut togs sådana spel för klara och utelämnades vid nästa start, tills programmet startades om.
- **Tester:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Ändrat – Ett prydligt nytt fönster med zoom
- **Varje uppgift har sin egen menypost:** *Speltid*, *Prestationer* och *Free Packages* står nu sida vid sida, sorterade under *Idlande*, *Spel* och *Resultat*. Menyn visar sina namn och hur många spel som körs.
- **Ett byte är ett byte:** ett klick på *Prestationer* lämnar inte längre den gamla speltidslistan stående medan programmet är upptaget. Sökrutorna står ovanför sina kolumner igen.
- **Zoom:** gör listorna större eller mindre med knapparna bredvid sökningen, Ctrl + mushjulet eller Ctrl + och Ctrl − (70–250 %). Hela fönstret går också att förstora (80–200 %, efter en omstart).
- **Inställningar som i Windows:** kompakta, i mitten och sorterade i fem områden i stället för utdragna över hela skärmen. Uppdateringar har en egen sida.
- **Tester:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nytt – Radnummer i varje spellista
- **Nummer längst till vänster:** listorna *Speltid* och *Prestationer* räknar nu sina rader, som Free Packages redan gjorde: enkla nummer som visar vilken plats i listan du tittar på när du rullar. De börjar om på 1 efter varje ny ordning, flik eller sökning.
- **Bara en orientering:** numren sorterar inget; ordningen kommer fortfarande från menyn. Ett klick på ”#” ändrar inget, och sökrutan ovanför det i Free Packages, som inte var till någon nytta, är borta.
- **Går att stänga av:** nytt alternativ i båda fönstrens inställningar, sparat som `row_numbers` i `config.json`.
- **Tester:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

- **Tester:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Rättat – Det nya fönstret går mjukt och visar sina listor
- **Filtren visar sina spel igen:** *Öppna*, *Klara* och de andra filtren i Prestationer förblev tomma när man klickade. *Free Packages*, lagringshanteraren och marknaden hade samma fel. Ett byte tar nu några hundradels sekunder.
- **Rullningen ombyggd:** en glidning som följer hjulet direkt och aldrig tar längre tid när programmet är upptaget. Styrplattor och frisnurrande hjul glider också. Rader ritas en gång och flyttas sedan bara.
- **Bilderna är där före dig:** sparade bilder från hela biblioteket läses in i minnet efter starten. Saknade hämtas tyst från Steam.
- **Speltid och Prestationer växlar direkt,** och ett långsamt svar från Steam efter ett misslyckat spel håller inte längre upp fönstret.
- **Går att ställa in:** glidningens känsla, ritade rader, läsning i förväg, hämtning i förväg och minne för bilder (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` i `config.json`).
- **Tester:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Rättat – Små fönster
- **Nytt fönster:** i ett smalt fönster fortsätter knappraderna på en andra rad, filterpanelen fälls undan, och spelnamn förblir läsbara i stället för att krympa till tre bokstäver.
- **Klassiskt fönster:** statusraden längst ned och knapparna för SteamDB-importen trycktes ut ur bild och syns igen. Knapprader fortsätter på en andra rad, och filtren i *Free Packages* fälls ihop till en rad i ett lågt fönster (ett klick på rubriken öppnar dem).
- **Kommandorad och server:** ändrade inställningar för familj och mål märks även medan biblioteket läses in.
- **Tester:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Ändrat – Nytt fönster (Qt)
- **Mjukt och modernt:** programmet öppnas med ett nytt fönster. Listor rullar mjukt och stannar på hela rader, och det ser likadant ut på Windows, macOS och Linux. Varje sida och varje alternativ har flyttat med.
- **Utseenden och löpande ljus:** färdiga utseenden eller egna färger, och ett färgat ljus som löper runt fönstret, korten eller tabellen. Allt det går att ställa in och stänga av.
- **Ingen grafiköverläggning:** fönstret ritar utan Direct3D och OpenGL, så MSI Afterburner och RivaTuner håller sig borta.
- **Det klassiska fönstret stannar tills vidare:** *Klassiskt fönster* längst ned till vänster startar om programmet med det, *Nytt fönster (Qt)* i dess inställningar leder tillbaka. Spel som körs fortsätter köra.
- **Bra att veta:** hämtningen är större eftersom Qt följer med. Där det nya fönstret inte kan öppnas (till exempel på macOS före 14) öppnas det klassiska av sig självt.
- **Rättat – efter en paus:** när programmet hade pausat för att du spelade, en annan enhet användes eller ett schema sade det avslutades de pausade spelen direkt efter omstarten igen och föll ur körningen. Nu fortsätter de.
- **Tester:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Rättat – Omstart efter en uppdatering
- **Fönstret går att använda direkt:** butikskatalogen och prislistan läses i bakgrunden. Förut kunde programmet visa ”svarar inte” i omkring tio sekunder efter starten.
- **Spel som körs visas inte längre som stoppade:** tills den nya versionen har tagit över dem står det ”tas över”. *Starta* är låst så länge, så inget spel körs dubbelt.
- **Rätt skärm:** ett maximerat fönster öppnas på skärmen det var på, inte på huvudskärmen.
- **Tester:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Tillagt – Kommandorad och serverläge
- **Skriv i stället för att klicka:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` med flera styr programmet som körs, med `--json` och slutkoder för skript.
- **Serverläge:** `steam-idle serve` körs helt utan fönster, med samma inställningar, scheman, pauser, telefonfjärrkontroll och AI-åtkomst. Det väntar på Steam, pausar när Steam är borta och stannar snyggt.
- **Docker-avbild:** `ghcr.io/rheinwolf/steam-idle-automation:server` med Steam och ett webbläsarfönster för inloggningen. Du loggar in själv. Inloggning och idlande i containern är inte testade med ett riktigt konto än.
- **Går att ställa in:** ny inställningsgrupp *Kommandorad och serverläge* (`cli_*`, `server_*` i `config.json`). Prestationer behöver `--yes` varje gång.
- **Tester:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Rättat – Mushjulet rullade två fönster samtidigt
- **Bara fönstret under musen rullar:** med fliken *Inställningar* öppen rullade mushjulet i ett andra fönster (sparfiler, prestationer, listor, valfri dialog) också inställningssidan bakom. Inställningssidan lyssnade på varje hjulrörelse i hela programmet. Nu rullar den bara när musen är över själva sidan; en textruta eller lista i sidan som ännu kan rulla behåller hjulet, och en rullgardinslista eller sifferruta flyttar inte längre sidan medan dess värde ändras.
- **Tester:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Rättat – Fönstret frös vid ”Leta efter uppdateringar”
- **Ingen frysning längre:** när Windows inte låter programmet skriva i sin egen mapp (oftast en installation för alla användare i Program Files) frös *Leta efter uppdateringar* – och den automatiska kontrollen var 6:e timme – hela fönstret så snart en ny version hittades. De idlande spelen fortsatte i bakgrunden tills programmet stängdes. Orsaken var den inbyggda uppdaterarens skrivtest: Windows svarar ”åtkomst nekad”, och Pythons funktion för tillfälliga filer läser det som ”namnet är upptaget” och provar nästa namn – upp till omkring två miljarder gånger. Testet skriver nu en enkel provfil och svarar direkt.
- **Viktigt för 1.3.8–1.4.3:** installera 1.4.4 en gång med `…-Windows-Setup.exe` från releasesidan; den gamla versionens uppdateringsfönster skulle frysa igen.
- **Tester:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Tillagt – Programmet talar 17 språk
- **15 nya språk:** franska, spanska, italienska, portugisiska (Brasilien), nederländska, polska, ryska, ukrainska, turkiska, japanska, kinesiska (förenklad), kinesiska (traditionell), koreanska, arabiska och hindi sällar sig till engelska och tyska – programmets alla omkring 1 530 texter, med samma platshållare (ett test kontrollerar varenda en).
- **Följer systemspråket:** *Inställningar → Språk* börjar på *Auto / System* (rekommenderas). Programmet använder då Windows visningsspråk (på macOS/Linux systemets språkinställning) och går över till engelska om det språket inte är ett av de 17. Vilket språk som helst går också att välja för hand; `config.json` sparar det som `language` (tomt = automatiskt). En ändring gäller efter en omstart, och programmet säger det.
- **Tal och Steam-texter stämmer:** språk som skriver 1,5 får decimalkomma, och Steam-sidor och prestationsnamn begärs på det valda språket (hindi använder engelska, eftersom Steam inte har hindi).
- Arabiska visas från vänster till höger, eftersom Tkinter inte har någon höger-till-vänster-layout. Flutter-programmet talar fortfarande engelska och tyska.
- **Tester:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Inga enskilda ändringar – se den [gemensamma ändringsloggen](CHANGELOG.md).
- **Tester:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Tillagt – Cacha hela Steam-katalogen, cacheminnen i en egen mapp
- **Hela Steam-katalogen (tillval, av som standard):** *Inställningar → Cacha hela Steam-katalogen* hämtar applistan och prestationsantalen för **varje app på Steam** (Web API-nyckel + SteamID64) och kör kontrollen av Steam-profilen (”Steam lär sig om det här spelet”) för varje spel med prestationer – dina egna spel först. Ett nytt spel är då redan känt när det kommer. Sparas, sorterat 0 till ∞, i `steam_catalog.json`.
- **Uppdatera eller bygg om:** *Uppdatera katalogen* frågar bara om nya och ändrade appar (också automatiskt en gång om dagen); *Bygg om katalogen …* raderar `steam_catalog.json` och `profile_features_cache.json` efter en fråga och börjar från noll. Den första fulla profilkontrollen tar omkring två dagar i bakgrunden (en butikssida var 2,5:e sekund), därefter tillkommer bara nya spel.
- **Free Packages** återanvänder katalogens prestationsantal och frågar inte längre Steam om dem.
- **Cachemapp:** varje cache ligger nu i en egen mapp, skild från inställningar och framsteg – standard `<datamapp>\cache`, valfri annan mapp går att välja i inställningarna. Befintliga cacheminnen flyttar dit en gång, inget skrivs över eller hämtas igen; appuppdateringar rör dem aldrig. Båda programmen använder samma mapp (nyckeln `cache_dir` i `config.json`).
- **Tester:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Tillagt – Äkta hämtningar för Windows ARM64
- **Windows ARM64:** nya hämtningar för ARM-laptoppar (t.ex. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Fönstret körs som äkta ARM64-kod i stället för i Windows x64-emulering.
- **Steam-delen förblir x64:** Valve levererar Steam-biblioteket (`steam_api64.dll`) bara för x64, och ett ARM64-program kan inte läsa in det. Så den lilla processen per spel förblir x64 och körs i Windows emulering, precis som Steam självt på ARM-laptoppar. Den följer med i ARM64-hämtningen som `steam_worker_x64.exe`.
- **Uppdateringar förblir ARM64:** ARM64-versionen uppdaterar bara till ARM64-filer, x64-versionen väljer dem aldrig.
- **Tester:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI bygger båda programmen på en riktig Windows ARM64-maskin

## [1.1.7] – 2026-12-20

### Ändrat – Varje JSON-fil är läsbar och sorterad
- **Sorterat A till Ö, 0 till oändligheten:** varje datafil som programmet skriver (inställningar, listor över klara spel, kontroll av Steam-profilen, butikscacheminnen, priser …) listar nu sina poster i läsordning: namn alfabetiskt, AppID efter värde (9 före 10 före 100). Ett nykontrollerat spel läggs in på sin plats i stället för att hängas på i slutet.
- **Läsbart överallt:** alla JSON-filer använder nu den läsbara uppställningen med en post per rad, ingen är en ändlös rad längre. Loggfilen förblir som den är.
- **Ordning som betyder något stannar:** listor vars ordning spelar roll (samlingsregler, sökordning, tidslinjer) behåller den. AppID-listor (undantagslista, extra AppID, pausundantag) sparas sorterade.
- **Likadant i båda apparna:** Python och Flutter skriver exakt samma fil. Befintliga filer sorteras nästa gång de sparas.
- **Tester:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` utökat

## [1.1.6] – 2026-12-20

### Tillagt – Varje release har ett paket
- **Paket för varje release:** arbetsflödet *Record a deployment* kontrollerar nu också att versionen har sitt paket på ghcr.io. Saknas det bygger det paketet en gång från den versionens tagg och publicerar det. Bara 0.0.3 saknades; alla andra releaser hade redan ett.
- **Distributioner för varje release:** alla 111 releaser, från 0.0.3 till 1.1.4, är nu registrerade som GitHub-distributioner som länkar till sin releasesida.
- **Tester:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Ändrat – Windows .exe-filer ser inte längre ut som skadeprogram för Microsoft Defender
- **Egen startladdare:** Microsoft Defenders maskininlärning kallade v1.1.4 Portable en ”trojan” – ett falsklarm. Orsaken är den färdiga startladdaren från PyInstaller (den lilla uppackaren i början av .exe-filen), som tusentals skadeprogram delar byte för byte. Varje release kompilerar nu sin egen startladdare från källkod, och en kontroll stoppar releasen om standardladdaren smyger sig tillbaka.
- **Filuppgifter:** varje Windows .exe anger nu sin utgivare (Rheinwolf), produkt, version och upphovsrätt (högerklick → *Egenskaper* → *Information*).
- **Vanliga frågor:** vad du gör när Defender eller ett annat virusskydd reagerar på programmet.
- **Tester:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Tillagt – Komplett färdplan, varje release blir en distribution
- **Färdplanen komplett igen:** färdplanen i README (engelska och alla 16 översättningar) listar varje släppt version igen, från 0.0.2 till 1.1.4. Ett nytt test ser till att ingen version kan släppas utan sin rad i färdplanen.
- **Distributioner:** varje färdig release registreras nu som en GitHub-distribution (miljön *release*) som länkar till sin releasesida – först när alla filer är uppladdade. Äldre versioner går att registrera med det nya arbetsflödet *Record a deployment*.
- **Tester:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Tillagt – Kontroll av Steam-profilen: förklarad i inställningarna + börja om
- **Inställningarna visar kontrollen:** under *Som Steam-profilen* säger en liverad hur långt den har kommit (t.ex. *1 514 av 2 600 spel kontrollerade – körs, högst omkring 45 min kvar*; när den är klar: hur många som räknas, hur många Steam utelämnar, hur många som saknar butikssida), plus en enkel förklaring av varför talet börjar som en uppskattning och blir exakt spel för spel.
- **Börja om kontrollen …** (frågar först) raderar `profile_features_cache.json` helt, säkerhetskopian inräknad, och kontrollerar varje spel igen – för när talet ser fel ut eller kontrollen stannade med fel. En kontroll som ännu körs stannar och kan inte skriva tillbaka den gamla filen.
- **Rättat – Steam-profilens tal för högt:** genvägarna ”fler än 100 prestationer” och ”Steam-samlarkort” räknades som ”räknas i profilen” – fel för äldre spel (”18+”: 5 000 prestationer, ”Deuterium Wars”: kort, båda utelämnade av Steam). Varje spels butikssida läses nu; gamla cacheminnen glömmer sina ”räknas”-svar en gång och kontrollerar dem igen.
- **Tester:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Tillagt – Fortsätt köra bredvid klockan + fönsterminne
- **Vad krysset gör:** *Inställningar → Extramaterial → Fönstrets X-knapp*: fråga varje gång, fortsätt köra bredvid klockan, eller avsluta. Frågan har *Kom ihåg mitt val*.
- **Ikon bredvid klockan (meddelandefältet):** vänsterklick = liten överblick i appens färger (Speltid, Prestationer, Free Packages med status, förloppsstapel, tal och tid kvar), dubbelklick = öppna fönstret, högerklick = meny med status, *Öppna fönstret*, starta/stoppa Speltid och Prestationer och *Avsluta*. Verktygstipset visar en sammanfattning på en rad. Tillval: minimeraknappen döljer den också dit. Talar direkt med Windows, inga extra paket.
- **Fönsterminne:** skärm, plats, storlek och maximerat/helskärm (**F11**) kommer tillbaka vid nästa start. Är den skärmen borta öppnas fönstret på huvudskärmen i stället för utanför bild.
- **Autostart *minimerat*** hamnar bredvid klockan när ikonen används.
- **Tester:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Rättat – *Anslut Claude Desktop* med nyare versioner av Claude Desktop
- **Rätt fil igen:** nyare versioner av Claude Desktop flyttade sina data till `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Knappen skrev ännu i den gamla mappen, där bara en lapp om flytten ligger kvar, så Claude såg aldrig programmet. Den hittar nu den nya mappen (direkt eller genom lappen) och skriver där; när Claude har flyttat lämnas de gamla mapparna i fred.
- **”Ansluten” säger sanningen:** en gammal post i en mapp som Claude inte längre läser räknas inte längre som ansluten.
- 🔒 Fortfarande bara filer med namnet `claude_desktop_config.json`, i en `Claude`-mapp eller i en `claude_<id>`-mapp direkt i `Claude-Data`. Från lappen tas bara mappnamnet, aldrig en sökväg.
- **Tester:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Tillagt – AI-assistenter (MCP)
- **AI-assistenter (MCP):** Programmet talar **MCP** (Model Context Protocol), den öppna standarden som Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio och många fler förstår. Ett gränssnitt för varje AI – ingen av dem behöver ett eget.
- *Inställningar → AI-assistenter (MCP) → Tillåt AI-assistenter.* Klicka på **Anslut Claude Desktop** – eller **Andra AI-appar…**, välj din app och kopiera texten som visas.
- **Alltid (bara läsning):** status för alla tre lägen med tid kvar · sök i de stora listorna (tusentals spel) efter namn, läge, framsteg, timmar eller öppna prestationer · statistik för en lista · hitta ett spel överallt · loggen (hemligheter filtrerade) · händelser (körning klar, mål nått, paket tillagda) · den här handboken på 17 språk.
- **Bara med *Tillåt styrning*:** starta/stoppa Speltid, Prestationer och Free Packages · läs in biblioteket igen · spel samtidigt · starta/stoppa ett spel. Prestationer behöver dessutom ett *ja* från dig i chatten: AI:n måste fråga först.
- 🔒 Lyssnar **bara på 127.0.0.1** – inget i ditt nätverk eller på internet kan nå det. Behöver en **egen nyckel** (inte telefonkoden). 10 fel nycklar låser det i en minut. Lämnar aldrig ut Steam Web API-nyckeln, inloggningskakor, telefonkoden eller dess hemlighet. Loggrader filtreras.
- **Tester:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Tillagt – Antal prestationer som i Steam-profilen
- **Två siffror, båda går att slå på och av:** *Hela biblioteket* lägger ihop varje prestation i varje spel du äger (som förut). *Som Steam-profilen* utelämnar spelen vars butikssida säger ”Steam lär sig om det här spelet” – Steam räknar dem inte i profilens tal för prestationer och klara spel, och därför visade profilen färre. Båda brytarna finns i Inställningar bredvid *Naturlig upplåsning*; *Varför två siffror?* förklarar det i detalj.
- **Så tar appen reda på det:** fler än 100 prestationer eller Steam-samlarkort räknas alltid; annars läses butikssidan en gång (en sida varannan sekund, så Steam aldrig spärrar) och sparas i `profile_features_cache.json` (delas av båda programmen).
- **Tester:** 9 nya tester (`test_profile_features.py`), 579 totalt.

## [1.0.8] – 2026-12-20

### Tillagt – Kombinerat mål: köpta spel efter pris, allt annat efter speltid
- **Nytt målläge *Kombinerat*:** spel med ett pris idlas till sitt mål för pris per timme (till exempel 0,00 €/h), medan gratisspel, gratislicenser, appar, verktyg och spel utan pris idlas till den fasta målspeltiden – båda i en körning.
- **Säker start:** medan priserna ännu läses in startar inget; med en målspeltid på 0 idlas bara spel med ett pris.
- **Ändra målet under en körning:** att växla mellan fast speltid, ändlöst, pris per timme och kombinerat (eller ändra timmar eller €/h-målet) medan Speltid körs frågar nu först. Efter ett ja byggs kön om, och spel som körs och vars tid kvar ändras startar om direkt med den nya tiden kvar – tiden de redan har kört räknas.
- **Tester:** 6 nya tester (`test_price_target.py`, `test_live_retarget.py`), 570 totalt.

## [1.0.7] – 2026-12-20

### Tillagt – Total tid kvar för alla tre lägen
- **En sluttid för allt:** En ny remsa *Total tid kvar (alla lägen)* överst på översikten säger hur lång tid det tar tills Free Packages har löst in allt, varje prestation är upplåst och varje spel har nått sina måltimmar. Lägena körs sida vid sida, så det är inte summan av de tre tiderna utan ögonblicket då det långsammaste läget är klart – *flaskhalsen*, som nämns precis bredvid datumet.
- **Parallellt med avsikt:** inlösta spel kommer in med den uppmätta Free Packages-hastigheten, ett spel med prestationer låses upp först och idlas sedan, Prestationer och Speltid behåller sina egna gränser och delar Steams 32 platser. Din dagsrytm gör om körtiden till ett verkligt datum. När inget körs visar den i förväg Free Packages-stegen du kryssat i. Håll musen över för uträkningen steg för steg.
- **Tester:** 13 nya tester (`test_total_eta.py`, fall som delas med Flutter-programmet), 564 totalt.

## [1.0.6] – 2026-12-20

### Ändrat – inställningssidan använder stora skärmars bredd
- **Upp till tre kolumner:** i ett brett fönster (från omkring 2100 px, t.ex. en 32-tumsskärm i helskärm) visar fliken Inställningar sina grupper i tre kolumner, från omkring 1300 px i två, därunder i en som förut. Vilken grupp som står i vilken kolumn är fast, så inget hoppar runt.
- **Rader bryts i stället för att klippas av:** rader med knappar och fält som inte längre får plats i en smalare kolumn fortsätter på nästa rad, och långa hjälptexter bryts till kolumnens bredd.
- **Tester:** 3 nya tester (`test_settings_layout.py`), 551 totalt.

## [1.0.5] – 2026-12-19

### Rättat – ”sessionen har gått ut” fast du var inloggad
- **Inget falskt ”sessionen har gått ut” längre:** efter omkring 30 inlösningar på några minuter svarade Steam på de följande genom att skicka dem till sin inloggningssida – medan själva inloggningen var bra (kontrollen sade *inloggad* varje gång). Appen tog det för en utgången session, förnyade den om och om igen och bad till slut om nya kakor. Nu kontrollerar den inloggningen: inloggad men ändå skickad till inloggningssidan = Steams aktiveringsgräns, så den normala väntetiden börjar och sessionen lämnas i fred.

### Ändrat – Free Packages löser bara in paket
- **Ingen automatisk kedja längre:** *Starta* i Free Packages löser nu bara in paket – med väntetid och, om den är på, den ändlösa slingan som hämtar nästa paket efter väntetiden. Brytarna *Läs in biblioteket igen*, *Lås upp prestationer* och *Idla speltid* är borta: Prestationer och Speltid startas i sina egna flikar, och Free Packages tar inte längre över dem. Gamla inställningar stängs av automatiskt.
- **Tester:** 7 nya tester (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 totalt.

## [1.0.4] – 2026-12-19

### Rättat – Varje release innehåller exakt sin egen version
- **Releasen bygger rätt commit:** varje byggjobb i en release hämtar nu exakt den commit som startade den. Förut tog ett jobb det `main` pekade på när det startade, så en pull request som slogs samman under ett bygge kunde hamna under det förra versionsnumret, eller en version hoppades över (v1.0.0 fick inga hämtningar på det sättet).
- **Tester:** 3 nya tester (`test_release_workflow.py`), 541 totalt.

## [1.0.3] – 2026-12-19

### Rättat – paket läggs till i den ordning listan visar
- **Det synliga överst tas först:** med *Butikssökning: nyaste* och listan sorterad efter prestationer tog inlösaren de nyaste titlarna (ofta utan känt prestationsantal, alltså långt ned i listan) medan toppen av listan aldrig rörde sig. Den tar nu paketen exakt i den ordning listan visar: titeln överst kontrolleras, läggs till och lämnar listan *Öppna*, sedan flyttar nästa upp.
- **Tester:** 3 nya tester (`test_claim_follows_view.py`), 538 totalt.

## [1.0.2] – 2026-12-19

### Rättat – Kraschsäkert sparande, båda programmen samtidigt
- **Inga förlorade eller halvskrivna filer längre:** varje datafil (inställningar, klara spel, gratispaketens historik, cacheminnen, telefonfjärrkontrollens certifikat …) skrivs till en tillfällig fil med ett unikt namn, kontrolleras och byts in först därefter. En krasch, ett strömavbrott eller en full disk behåller den förra versionen.
- **Automatisk reparation:** den senaste bra versionen stannar som `<fil>.bak`. En skadad fil återställs ur den vid start, den skadade sparas som `<fil>.corrupt`, och programmet säger till.
- **Python och Flutter samtidigt:** sparandet skriver bara inställningarna du har ändrat och behåller det som det andra programmet ändrat under tiden (samma inställning: det senare sparandet vinner); listor över klara spel slås ihop.
- **Misslyckade sparanden visas:** en full disk eller saknad skrivrätt ger nu ett tydligt meddelande i stället för att misslyckas i tysthet.
- **Fler hemligheter dolda i loggen:** telefonfjärrkontrollens token och kopplingskod och IsThereAnyDeal-nyckeln maskeras också.
- **Release bara med gröna tester:** en release byggs först när alla Python- och Flutter-tester har gått igenom.
- **Dokument:** README-inledning, banderoll och rubriker rättade på alla 17 språk; wikisidan *Data och integritet* förklarar säkert sparande.
- **Tester:** 35 nya tester (säkert sparande, inställningar som passar ihop med Flutter-programmet med gemensamma testdata, gränssnittstexter, Setup-AppId), 535 totalt.

## [1.0.1] – 2026-12-19

### Ändrat – Design Alpha: lista över kopierade filer i stället för snurran
- **Design Alpha Setup – fillista live:** på installationssidan visar Design Alpha Setup nu varje fil den just har kopierat, i en lista som rullar med, med en räknare (*123 filer kopierade*). Den kretsande kometen är borta. Den vanliga Setup är oförändrad.
- **Tester:** Setup-tester uppdaterade, 500 totalt.

## [1.0.0] – 2026-12-19

### Rättat – Early Access kändes inte igen, en felaktig väntetid
- **Early Access känns igen nu:** 0.9.8 skrev fortfarande ”inget gratis SubID” för Idle Medieval Tavern. Orsaken: varje Steam-butikssida bär en stilregel som nämner köprutan, även när sidan inte har någon köpruta alls, och kontrollen tog den för en. Bara en verklig köpruta räknas nu, så listan säger *Early Access utan köpalternativ – säljs inte längre till nya spelare*. När `/api/appdetails` inte vet något om en app (borttagna spel) läses också själva butikssidan i stället för ”ingen butikssida för ditt konto”.
- **Stängda speltester:** Gridiron, NightSpawn och liknande sidor erbjuder bara *Begär åtkomst* – listan säger nu *stängt speltest – bara via ”Begär åtkomst” på butikssidan*.
- **Steam bestämmer om gränsen, inte vår räknare:** den egna räknaren (omkring 30 per 90 minuter) gissar bara Steams gräns; tillägg för hand och den andra appen kan få den att springa före (den visade 32/30 medan det ännu gick att lägga till för hand). När den säger ”full” provas nästa paket ändå: godtar Steam det bestämmer Steam därefter tills Steam självt rapporterar gränsen; först då börjar väntetiden.
- **Tester:** 8 nya tester (`test_store_page_reason_real.py`), 500 totalt.

## [0.9.9] – 2026-12-19

### Ändrat – Smartare Setup, valfritt nytt utseende
- **Ett program som körs stängs först:** före installationen kontrollerar Windows-Setup om programmet körs från sin installationsmapp och frågar om det ska stängas. Den stänger det först varsamt (som ett klick på krysset, så idlandet stannar snyggt), och med kraft om det fortfarande körs efter 6 sekunder. Portabla kopior på andra ställen fortsätter köra.
- **Skrivbordsgenväg vid uppdatering:** en uppdatering visar nu kryssrutan *Behåll genvägen på skrivbordet*, ikryssad när genvägen finns på ditt skrivbord. Ta bort krysset så tas genvägen bort. Kombi-Setup gör likadant för båda programmen.
- **Design Alpha:** en extra Setup `…-Setup-Design-Alpha.exe` med ett nytt mörkt utseende (bakgrundsbild, välkomstsida, intoning, animering under installationen). Den installerar exakt samma program.
- **Tester:** 5 nya Setup-tester (`test_combo_installer.py`), 492 totalt; Windows-provkörningen kontrollerar nu också stängningen och genvägen.

## [0.9.8] – 2026-12-19

### Ändrat – En tydlig orsak för varje titel utan gratislicens
- **Tydliga orsaker i stället för ”inget gratis SubID”:** när en butikssida inte erbjuder något att lägga till säger listan nu varför: *kostar pengar (17,49€, -75%)* för spel som bara är rabatterade eller i en gratishelg, *Early Access utan köpalternativ – säljs inte längre till nya spelare*, *borttaget ur försäljning*, *inte släppt än (kommer snart)*, *gratis att spela bara via Steam-klienten* eller *inget köpalternativ på butikssidan – borttaget eller säljs inte i din region*. Betaltitlar hamnar i gruppen *kostar pengar* och kontrolleras igen efter en vecka. Poster som hoppats över tidigare behåller sin gamla text tills du använder *Försök överhoppade igen*.
- **Tester:** 10 nya tester (`test_no_free_sub_reason.py`), 487 totalt.

## [0.9.7] – 2026-12-19

### Rättat – Räknare under sökningen, fönster på rätt skärm
- **Räknare medan sökningen pågår:** *Inlästa / Totalt* visar Steams summa med ett *~* tills varje sida är inläst (Steam uppskattar den bara), och *öppna* räknar bara titlar som redan är inlästa – samma tal som fliken *Öppna*, t.ex. *10 530 öppna · ~13 104 inte inlästa än*. Förut räknades titlar som inte var inlästa som öppna (23 634 i stället för 10 530). Förloppsraden lyder *Inlästa: 11 600 / ~24 704*.
- **Fönster öppnas på rätt skärm:** extra fönster (dialogen för ny inläsning, historik, licensstädning …) och meddelanderutor öppnas centrerade över programfönstret, på samma skärm. Förut lade Windows dem längst upp till vänster på huvudskärmen – med programmet i helskärm på en andra skärm såg det ut som en krasch.
- **Tester:** 8 nya tester (`test_dialog_place_and_counts.py`), 477 totalt.

## [0.9.6] – 2026-12-19

### Ändrat – Försök med skyddade prestationer igen
- **Försök igen-knappen flyttad:** *Försök med skyddade igen* ligger inte längre mellan prestationsflikarna som en extra flik. Den syns bara på fliken *Kontrollerade – skyddade*, avskild och utan siffra: *🔁 Försök igen ▾* öppnar en meny med *Alla skyddade titlar (n)*. En enskild titel går tillbaka till *Öppna* med högerklick › *🔁 Försök med den här skyddade titeln igen*.
- **Tester:** 4 nya tester (`test_retry_protected_menu.py`), 469 totalt.

## [0.9.5] – 2026-12-19

### Ändrat – Free Packages-cachen är läsbar
- **Läsbara cachefiler:** `free_cache.json` (Free Packages-sökningen) och `appdetails_cache.json` (priser, grundspel) sparas nu som en prydlig lista: indragen, en post per rad, i stället för en ändlös rad. Du kan öppna dem i valfri textredigerare och rulla nedåt. Befintliga filer blir läsbara nästa gång de sparas (valfri sökning eller *🔄 Läs in igen*). Programmet läser båda uppställningarna.
- **Tester:** 3 nya tester (`test_readable_json.py`), 465 totalt.

## [0.9.4] – 2026-12-19

### Tillagt – Försök med skyddade prestationer igen, en riktig ny inläsning av Free Packages, radmarkering
- **Försök med skyddade igen:** prestationsflikarna har en ny knapp *🔁 Försök med skyddade igen (n)*, som *Försök överhoppade igen* i Free Packages. Den skickar varje titel från *Kontrollerade – skyddade* tillbaka till *Öppna*, och nästa prestationskörning kontrollerar den igen mot Steams aktuella lista. Prestationer som Steam märker som skyddade (bara på servern) kan fortfarande inte låsas upp av något verktyg – ett nytt försök hjälper när ett spel har uppdaterats eller något misslyckades förut.
- **🔄 Läs in igen börjar verkligen från noll:** en kort dialog frågar vad som ska tömmas: sökcachen (lista, summa, prestationsantal), cachen för appuppgifter (priser, grundspel), automatiska överhopp (kostar pengar, grundspelet saknas, inget gratispaket …) och, om du vill, dina egna överhopp för hand. Valet sparas. Titlar som redan lagts till stannar alltid. Räknarna börjar på 0 och växer igen medan hela butiken söks igenom. *⚡ Läs in ALLA* däremot behåller allt och fortsätter bara där den senaste sökningen slutade.
- **Radmarkeringen försvinner:** ett klick någonstans utanför en lista (ovanför den, på en knapp, i en annan lista) eller på en tom del av listan tar nu bort den markerade raden. Att välja något ur en högerklicksmeny behåller den.
- **Uppdateringsfel visas igen:** misslyckades hämtningen av en uppdatering visar fönstret nu Steam Idle Automations felmeddelande i stället för att krascha i tysthet.
- **Tester:** 12 nya tester (`test_retry_protected_reload.py`), 462 totalt.

## [0.9.3] – 2026-12-19

### Rättat – Free Packages: gratis grundspel, betalspel, försök igen-knappen
- **Gratis grundspel först:** när ett DLC behöver ett grundspel som självt är gratis (gratis att spela eller en utdelning med -100 %) lägger programmet till grundspelet först och sedan DLC:t, i stället för att hoppa över DLC:t för gott. Vissa gratisspel (t.ex. *Simutrans*) går bara att lägga till i Steam-klienten – då säger DLC:t det, och högerklick › *Lägg till grundspelet i Steam (klienten)* öppnar Steams installationsfönster (stäng det bara, spelet stannar i ditt bibliotek).
- **Överhoppade kommer tillbaka av sig själva:** DLC som väntar på ett grundspel går tillbaka till *Öppna* så snart du äger grundspelet.
- **Betalspel provas inte längre:** Steams ”gratis”-sökning listar också spel i en gratishelg eller provperiod (t.ex. *Battlefield 6* för 17,49 €). De hoppas nu över som *Kostar pengar* innan programmet ens letar efter en licens.
- **Försök igen-knappen rättad:** *Försök överhoppade igen ▾* öppnar en meny: alla överhoppade paket (utom redan ägda och för hand överhoppade) eller en sort av överhopp, var och en med sitt antal. Förut tog den bara tillbaka ”avvisade” paket, så den verkade inte göra något. Överhopp med ”Kostar pengar” kontrolleras igen efter en vecka.
- **Tester:** 13 nya tester (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Rättat – DLC och moddar utan sitt grundspel
- **Grundspelet känns igen ordentligt:** moddar från communityn (t.ex. *Turok 2: Rok Match*) kontrolleras nu också – Steams butiksdata nämner inget grundspel för dem, så programmet läser det från butikssidan. När Steams tjänst för appuppgifter är upptagen (omkring 200 förfrågningar per 5 minuter) tillfrågas butikssidan i stället, så inget DLC slinker igenom längre.
- **Ett naket HTTP 500 är inte längre en ”möjlig väntetid”:** Steam avvisar ett DLC utan sitt grundspel med ett tomt HTTP 500. Programmet kontrollerar nu butiken direkt; saknas grundspelet hoppas paketet över för gott (*behöver grundspelet … – Steam avvisade inlösningen*) och räknas inte in i gissningen om väntetid. Skickar Steam en egen mening visas den ordagrant.
- **Överhoppat förblir överhoppat:** paket som sparats som överhoppade dyker inte längre upp överst i fliken *Öppna* med en gammal *Fel*-märkning efter *Försök med alla avvisade igen*. Inlösning av ett enskilt paket för hand använder samma kontroller.
- **Tester:** 13 nya tester (`test_dlc_base_game.py`), 437 totalt.

## [0.9.1] – 2026-12-19

### Tillagt – Starta med datorn och fortsätt efter en omstart
- **Autostart:** *Inställningar › Starta med datorn* lägger till en inloggningspost för den här utgåvan (Windows-registret *Run*, Linux autostartmapp, macOS LaunchAgent; inga administratörsrättigheter). Alternativ: *fortsätt sedan idla* (på) väntar tills Steam körs plus en betänketid (60 s, går att ställa in) och startar om Speltid och/eller Prestationer om de kördes före omstarten; *minimerat* (på). Stoppa-knappen tar bort anteckningen (`resume.json`, delas av båda utgåvorna); att stänga fönstret gör det inte, så ett strömavbrott eller en omstart för Windows Update avslutar inte längre en lång idlingskörning.
- **Tester:** 13 nya tester (`test_autostart.py`), 424 totalt.

## [0.9.0] – 2026-12-19

### Dokument – Komplett wiki
- **12 wikisidor på 17 språk:** installation, första stegen, speltid, prestationer, Free Packages, extraverktyg, telefonfjärrkontroll, inställningsreferens (varje inställning med sitt standardvärde), data och integritet, vanliga frågor och felsökning, utvecklarguide.
- **Alltid aktuell:** varje ändring av en funktion eller inställning uppdaterar wikin i samma pull request; ett nytt test (`tests/test_wiki.py`) kontrollerar att varje sida finns på alla språk och att wikilänkar fungerar.
- **Inget ändras i själva programmet.**

## [0.8.9] – 2026-12-19

### Rättat – Free Packages fortsätter efter ett internetavbrott
- **Inga falska fel längre:** när internet försvinner märks paket inte längre som misslyckade (”nätverksfel på butikssidan”). Programmet märker att Steam inte går att nå alls, visar ”📡 Inget internet 0:12:34” och väntar.
- **Fortsätter av sig självt:** det kontrollerar var 10:e till 60:e sekund och fortsätter med samma paket så snart anslutningen är tillbaka; loggen säger när den försvann och när den kom tillbaka. Ett avbrott räknas inte längre som ett avslag från Steam, så det kan varken låtsas vara en väntetid eller automatiskt hoppa över bra paket.
- **Butikssökning:** ett avbrott förbrukar inte längre sökningens antal försök – sökningen pausar och fortsätter där den slutade.
- **Tester:** 10 nya tester (`test_offline_resume.py`), 406 totalt.

## [0.8.8] – 2026-12-19

### Dokument – Wikin tillbakadragen tills vidare
- **Kom för tidigt:** wikin från v0.8.7 är borta igen för tillfället, så att v0.8.9 kan komma först. Den återkommer komplett i v0.9.0.
- **Inget ändras i själva programmet.**

## [0.8.7] – 2026-12-19

### Dokument – Komplett wiki
- **12 wikisidor på 17 språk:** installation, första stegen, speltid, prestationer, Free Packages, extraverktyg, telefonfjärrkontroll, inställningsreferens (varje inställning med sitt standardvärde), data och integritet, vanliga frågor och felsökning, utvecklarguide.
- **Alltid aktuell:** varje ändring av en funktion eller inställning uppdaterar wikin i samma pull request; ett nytt test (`tests/test_wiki.py`) kontrollerar att varje sida finns på alla språk och att wikilänkar fungerar.
- **Inget ändras i själva programmet.**

## [0.8.6] – 2026-12-19

### Dokument – Communitystandarder och wiki
- **Communityfiler:** ny uppförandekod, guide för bidrag, säkerhetspolicy (hur du rapporterar en sårbarhet privat), tillgänglighetsredogörelse och supportsida – alla på 17 språk.
- **GitHub-mallar:** formulär för felrapporter och önskemål om funktioner, en länk för privata säkerhetsrapporter och en checklista för pull requests.
- **Wiki:** startsida, installation och vanliga frågor på 17 språk; sidorna ligger i `docs/wiki/` och kopieras automatiskt till GitHub-wikin vid varje push.
- **Inget ändras i själva programmet.**

## [0.8.5] – 2026-12-19

### Tillagt – Statistiköversikt
- **Ny statistiksida:** titlar, spelade mot aldrig startade, total speltid, medelvärde och median per spelat spel, ett diagram över speltidens fördelning och dina mest spelade spel. Prestationer: upplåsta av totalt, perfekta spel, påbörjade spel och genomsnittligt framsteg.
- **Kontovärde som SteamDB:** ditt biblioteks värde till ordinarie pris, aktuellt pris och lägsta pris någonsin (IsThereAnyDeal-nyckel), värdet av spel du aldrig spelat, ditt totala pris per timme, hur många spel som redan avrundas till 0,00 €/h och två listor: dyraste timmarna och spel nästan på 0,00 €/h. *Läs in priser* hämtar butikspriser utan API-nyckel; egna priser går alltid före.
- **Tester:** 6 nya tester (`test_stats_dashboard.py`), 396 totalt.

## [0.8.4] – 2026-12-19

### Säkerhet – Säkrare uppdateringar och telefonfjärrkontroll
- **Kontrollerade uppdateringar:** den inbyggda uppdateraren hämtar bara från GitHub över HTTPS, kontrollerar SHA-256-kontrollsumman som GitHub publicerar för varje releasefil och avvisar en fil som inte stämmer – innan Setup startar med administratörsrättigheter. Hämtningar hamnar nu i en ny privat tillfällig mapp, och ett filnamn kan inte längre peka utanför den.
- **Telefonfjärrkontroll:** felsvar innehåller inte längre intern feltext (den kunde avslöja mappnamn på datorn), och listan över försök med fel kod är begränsad så att många gissande adresser inte kan fylla minnet.
- **Kodgranskningen kontrollerad:** alla 118 fynd från GitHubs kodgranskning (CodeQL) gicks igenom. De är falsklarm: de ”okontrollerade” sökvägarna kommer från dina egna inställningar, miljövariabler, tester och byggskript, och program startas alltid utan skal. Det enda som var värt att härda rättades: platsen för Linux-AppImage litas det på bara om den verkligen pekar på en `.AppImage`-fil.
- **Tester:** 6 nya tester för uppdateringshämtningen (fel kontrollsumma, främmande värdar, omdirigeringar, osäkra filnamn).

## [0.8.3] – 2026-12-19

### Tillagt – Idlingsmål ”pris per timme”
- **Nytt mål per spel:** i stället för en fast målspeltid kan varje spel köras tills dess pris per timme når ett mål (Inställningar › Mål). Standardmål 0,00 €: spelet körs tills pris ÷ timmar avrundas till 0,00 € (under 0,005 €), t.ex. 0,49 € → 98 h, 1,79 € → 358 h. En valfri övre gräns hindrar dyra spel från att behöva tusentals timmar. Gratisspel och spel utan pris utelämnas.
- **Fyra priskällor:** ordinarie Steam-pris (standard), aktuellt pris med rea, lägsta Steam-pris någonsin (IsThereAnyDeal, kräver din egen kostnadsfria nyckel; utan den används det ordinarie priset) eller bara dina egna priser. Butikspriser kommer utan API-nyckel och cachas en dag i `prices_cache.json`.
- **Egna priser:** högerklicka på ett spel › *Ange mitt eget pris* eller importera en CSV (`AppID;pris` eller `namn;pris`). Ett eget pris går alltid före och sparas i `own_prices.json`, som båda apparna delar. Översikten visar varje spels eget mål (t.ex. 12,3 / 98).
- **Tester:** 8 nya tester (`test_price_target.py`), 384 totalt.

## [0.8.2] – 2026-12-19

### Säkerhet – Certifikat från beprövade bibliotek
- **Ingen egen kryptografi längre:** telefonfjärrkontrollens nyckel och certifikat görs nu av paketet `cryptography` (OpenSSL) i stället för vår egen kurvmatematik.
- **Inget ändras för dig:** samma filer, kopplade telefoner fortsätter fungera, fingeravtrycket ändras bara när ett nytt certifikat ändå är på tur.
- **Körning från källkod:** `start.bat` / `start.sh` installerar själva `cryptography` om det saknas; utan det körs fjärrkontrollen okrypterad och säger det i loggen.
- **Tester:** certifikattester omskrivna (kontrollerade med OpenSSL), 376 totalt.

## [0.8.1] – 2026-12-19

### Ändrat – Smartare tidsuppskattningar (tid kvar)
- **Free Packages i etapper:** uppskattningen delar nu den öppna listan i väntade inlösningar och snabba överhopp (inlärt från dina körningar) och börjar med Steams verkliga gräns på omkring 30 licenser per 90 minuter (≈ 20 i timmen) i stället för appens egen räknarinställning. Därefter går den över till din uppmätta hastighet; de senaste dagarna räknas mer än gamla.
- **Dagsrytm:** programmet lär sig vilka timmar det verkligen körs. Sluttiden är nu ett verkligt kalenderdatum i stället för ”om datorn aldrig sover”.
- **Förklaras när du pekar:** peka på ett kort med tid kvar för att se varje etapp: öppna paket, väntade inlösningar och överhopp, uppmätt hastighet, ren körtid, din rytm och ett realistiskt spann (från – till).
- **Speltid och Prestationer:** medan Free Packages körs visar kortet också hur lång tid det tar med spelen som ännu kommer in. Prestationer lär sig starttiden och sekunderna per prestation från klara spel (en pytteliten linjär modell – en enda konstgjord nervcell).
- **Gemensam inlärningsfil:** båda programmen läser och skriver nu samma `eta_stats.json` (version 2) och behåller varandras data.
- **Tester:** 5 nya tester, 376 totalt.

## [0.8.0] – 2026-12-19

### Tillagt – Valfri biblioteksstädning, smartare städning av gratislicenser
- **Ordna samlingar (tillval):** en ny knapp i Inställningar bygger extra Steam-samlingar efter regler du kryssar i: butikens huvudgenre, speltid (aldrig / under 1 h / 1–10 h / över 10 h), installerat på den här datorn, gratislicenser / appar, och 100 % prestationer. Inget händer som standard. Dina egna samlingar och din sortering rörs aldrig: appen skriver och tar bara bort samlingar den själv har skapat (märkta med ett namnprefix). Steam måste vara stängt, varje skrivning gör en säkerhetskopia först, och *Återställ säkerhetskopia* lägger tillbaka den.
- **Städningen av gratislicenser vet vad ett paket är:** ny kolumn *Typ* (spel, demo, DLC, programvara, annat) och kolumnen *Prestationer*, lästa från Steam-butiken och cachade i 30 dagar, plus ett typfilter, t.ex. bara *Demo*.
- **Spel med prestationer är skyddade:** *Skydda spel med prestationer* är på som standard. Sådana licenser är grå, går inte att välja och utelämnas vid en borttagning, så gratisspel med prestationer stannar medan demon kan försvinna.
- **Tester:** 12 nya tester (`test_collections_tidy.py, test_license_cleanup.py`), 371 totalt.

## [0.7.9] – 2026-12-19

### Rättat – För höga timmar för spel som körs
- **Timmar för spel som körs:** medan ett spel idlades lade översikten hela körtiden ovanpå Steams tal. Men biblioteket uppdateras med några minuters mellanrum, och Steams tal innehåller redan en del av körningen – så körningen räknades två gånger. Ett spel visade t.ex. 30,8 / 26 h medan det egentligen hade 25,9 h, och det såg ut som om målstoppet inte fungerade. Själva stoppet var alltid rätt (varje spel körs bara till målet + 6 min). Nu visar listan *timmar vid start + körd tid* (Steams tal vinner bara när det är högre).
- **Tester:** 3 nya tester (`test_live_hours.py`), 348 totalt.

## [0.7.8] – 2026-12-19

### Tillagt – Sparfilshanterare
- **Sparfiler:** en ny knapp i Inställningar listar varje spel med sparfiler i Steam Cloud på den här datorn (filer, storlek, senaste ändring). Säkerhetskopiera valda spel eller alla som ZIP-filer till en valfri säkerhetskopieringsmapp, behåll de N nyaste per spel och återställ valfri säkerhetskopia. För att flytta sparfiler till en annan dator kopierar du säkerhetskopieringsmappen, väljer den där och återställer. Båda apparna använder samma ZIP-format.
- **Säker återställning:** före varje återställning säkerhetskopieras de aktuella filerna först (de säkerhetskopiorna rensas aldrig), filer som inte finns i säkerhetskopian lämnas i fred, osäkra sökvägar i en ZIP avvisas, och appen varnar när Steam ännu körs.
- **Rättat:** knappen *Öppna* bredvid datamappen visade texten från diskutrymmesknappen sedan v0.7.6.
- **Tester:** 12 nya tester (`test_savegames.py`), 345 totalt.

## [0.7.7] – 2026-12-19

### Säkerhet – Krypterad telefonfjärrkontroll
- **HTTPS med datorns eget certifikat:** telefonfjärrkontrollen körs nu krypterad (TLS). Programmet gör sitt eget certifikat vid första starten; båda programmen delar det (`remote_tls_cert.pem` bredvid `config.json`).
- **Fast bundet:** QR-koden bär certifikatets fingeravtryck. Telefonappen godtar bara det certifikatet, så ingen på samma wifi kan lyssna eller låtsas vara din dator. *Inställningar → Telefonfjärrkontroll* visar fingeravtrycket.
- **Nytt certifikat – du väljer:** *aldrig*, *vid varje programstart* (standard) eller *var X:e dag/vecka*. Kopplade telefoner tar själva över det nya, skyddade av en hemlighet från QR-koden – ingen ny skanning behövs.
- **Webbläsare:** webbfjärrkontrollen visar en engångsvarning per certifikat (egengjort, inte från en utfärdare); det är väntat. Krypteringen går att stänga av.
- **Tester:** 11 nya tester, 344 totalt.

## [0.7.6] – 2026-12-19

### Tillagt – Diskutrymme och installationer
- **Diskutrymme och installationer:** en ny knapp i Inställningar öppnar ett fönster med varje Steam-biblioteksmapp (ledigt utrymme och en fyllnadsstapel), varje installerat spel efter storlek med datum för senaste spel, en knapp *Öppna mappen* och en knapp *Avinstallera i Steam* (Steam sköter avinstallationen).
- **Rester:** shadercache och Workshop-filer för spel som inte längre är installerade, plus övergivna hämtningar och tillfälliga mappar, med sina storlekar. Valda rester hamnar bara i papperskorgen (Windows, macOS och Linux papperskorg) – raderas aldrig för gott, och aldrig en spelmapp.
- **Tester:** 7 nya tester (`test_storage.py`), 333 totalt.

## [0.7.5] – 2026-12-19

### Tillagt – Önskelista och rea-alarm
- **Önskelista:** en ny knapp *Önskelista …* i fliken Free Packages visar din Steam-önskelista med dagens priser, rabatter och när varje rea slutar – största rabatten först. Dubbelklick öppnar butikssidan.
- **Rea-alarm:** ange en lägsta rabatt (standard 50 %) och/eller en prisgräns och hur ofta det kontrolleras (timmar, 0 = av). Nya erbjudanden skrivs i loggen en gång per pris; när en rea slutar glöms spelet, så nästa rea rapporteras igen (`wishlist_alerts.json`). Fungerar utan Free Packages-inloggningen – önskelistan måste vara offentlig, eller en Web API-nyckel angiven.
- **Tester:** 8 nya tester (`test_wishlist.py`), 326 totalt.

## [0.7.4] – 2026-12-19

### Tillagt – Lös in många Steam-nycklar på en gång
- **Lös in nycklar:** en ny knapp *Lös in nycklar …* i fliken Free Packages öppnar ett fönster. Klistra in valfri text (ett mejl, en buntsida, en lista) – appen hittar varje Steam-nyckel i den och löser in dem på ditt konto en efter en, med några sekunders mellanrum, med Free Packages-inloggningen.
- Varje nyckel visar sitt resultat (inlöst, ägs redan, ogiltig, redan använd, grundspelet saknas, regionslåst …). När Steams timgräns är nådd stannar appen och resten förblir *väntar*. Historikfilen `keys_redeemed.json` sparar nycklar bara förkortade (`ABCDE-*****-*****`).
- **Tester:** 8 nya tester (`test_key_redeem.py`), 318 totalt.

## [0.7.3] – 2026-12-19

### Tillagt – Steams egen steamclient64.dll
- **Steams eget bibliotek:** vid sidan av ett spels `steam_api64.dll` kan appen nu tala med Steam genom Steam-klientens egen `steamclient64.dll` (som Steam Achievement Manager gör). Den passar alltid din Steam-version och kräver inget installerat spel alls.
- *Automatiskt* (standard) fortsätter använda ett spels `steam_api64.dll` och växlar till Steams eget bibliotek bara när inget hittas. *Alltid Steams eget* (Inställningar) använder det varje gång.
- **Tester:** 8 nya tester (`test_steamclient.py`), 310 totalt.

## [0.7.2] – 2026-12-19

### Tillagt – Paus medan du själv spelar
- **Paus medan du själv spelar:** var 10:e sekund tittar appen på vilka Steam-appar som körs (Windows-registret, registry.vdf på Linux). När ett spel körs som appen inte har startat pausar Speltid, Prestationer och kortinsamlingen – deras spel stannar, och de som klipptes av går tillbaka längst fram i kön med tiden de redan har kört.
- När ditt spel har varit stängt i omkring 20 sekunder fortsätter allt av sig självt. Verktyg som alltid körs (Wallpaper Engine, SteamVR, redistributables, Linux-runtimes) räknas inte; lägg till fler AppID under *Räknas inte som spelande*. På som standard, går att stänga av i Inställningar.
- **Tester:** 8 nya tester (`test_play_detect.py`), 302 totalt.

## [0.7.1] – 2026-12-19

### Tillagt – Samla samlarkort
- **Samla samlarkort:** en ny knapp *Samlarkort* i speltidsvyn läser din märkessida på steamcommunity.com (med inloggningen från fliken Free Packages) och listar varje spel som ännu har kort kvar, de med minst kvar först.
- *Starta insamlingen* idlar upp till N av de här spelen samtidigt (standard 4), tittar på märkessidan igen med några minuters mellanrum (standard 20), stoppar spel vars kort är slut och startar nästa tills inga kort finns kvar. Undantagna spel utelämnas; insamlingen delar Steams gräns på 32 spel med de andra lägena.
- **Tester:** 10 nya tester (`test_card_farming.py`), 294 totalt.

## [0.7.0] – 2026-12-19

### Tillagt – Städa gratislicenser
- **Städa gratislicenser:** en ny knapp *Städa gratislicenser …* i fliken Free Packages listar gratislicenserna på ditt Steam-konto som Steam låter dig ta bort – samma lista som Steam › Konto › Licenser – med sökning och ett filter *bara de som den här appen löst in*.
- Markera rader, bekräfta, så tas de bort en efter en med en kort paus. Inget tas bort av sig självt. Borttagna paket löses inte in igen av Free Packages-körningen eller väktaren; att få tillbaka ett går bara medan det ännu är gratis.
- **Tester:** 6 nya tester (`test_license_cleanup.py`), 289 totalt.

## [0.6.9] – 2026-12-19

### Tillagt – Väktare för tidsbegränsade utdelningar
- **Väktare:** en ny rad i fliken Free Packages frågar Steam-butiken med några timmars mellanrum (du väljer hur många, 0 = av) vilka betalspel som har 100 % rabatt just nu – gratis att behålla – och löser in de nya av sig själv, medan appen är öppen. Titlar som är gratis att spela utelämnas.
- Den respekterar din aktiveringsgräns, hoppar över det du äger, redan har löst in eller hoppat över, och rapporterar bara fynden när automatisk inlösning är av eller du inte är inloggad. *Kontrollera nu* kör den direkt; raden visar nästa och senaste kontroll. Av som standard; båda apparna delar filen free_watch.json.
- **Tester:** 7 nya tester (`test_free_watch.py`), 283 totalt.

## [0.6.8] – 2026-12-19

### Tillagt – Naturlig upplåsning av prestationer
- **Lås upp naturligt:** en ny brytare i inställningarna låser upp de vanligaste prestationerna först – sorterade efter hur många spelare i världen som har dem – så din profil fylls som hos en verklig spelare i stället för i spelets interna ordning.
- **Slumpvisa pauser:** bredvid *Fördröjning* finns nu ett *till*-fält. När det är större än fördröjningen får varje paus mellan två prestationer en slumpvis längd däremellan (t.ex. 5–30 minuter). Förhandsvisningen och bekräftelsen säger det. Båda är av som standard; det gamla beteendet är oförändrat.
- **Tester:** 4 nya tester (`test_natural_unlock.py`), 276 totalt.

## [0.6.7] – 2026-12-19

### Tillagt – Prestationsvy för varje spel (lås upp eller lås enskilda prestationer)
- **Högerklicka på ett spel → Visa prestationer:** ett fönster listar varje prestation i spelet med läge, beskrivning, datumet då du låste upp den och hur många spelare i världen som har den. Sökning och filtret *Alla / Upplåsta / Låsta* ingår. Texterna kommer på din Steam-klients språk.
- **Lås upp eller lås igen exakt det du markerar** – med en bekräftelse, sparat på Steam direkt. Att låsa igen (som Steam Achievement Manager) tar också bort upplåsningsdatumet. Skyddade 🔒 prestationer (bara spelets server får ändra dem) utelämnas. De automatiska körningarna rör fortfarande aldrig prestationer på eget bevåg.
- **Så fungerar det:** processen har två nya lägen, `--list-achievements` och `--unlock` / `--lock` med prestationsnamn; Steam visar spelet som igång i några sekunder medan den läser eller sparar.
- **Tester:** 8 nya tester (`test_achievement_view.py`), 272 totalt.

## [0.6.6] – 2026-12-19

### Tillagt – Free Packages: bara utdelningar, demon verkligen av
- **Bara utdelningar (−100 %):** ett nytt filter utelämnar spel som alltid är gratis (gratis att spela) och behåller bara tidsbegränsade utdelningar – de som du behåller för alltid när de väl är inlösta. Appen frågar Steam-butiken precis före inlösningen (svaren cachas en vecka i `appdetails_cache.json`).
- **Demon verkligen av:** med *Demon* avstängt känns demon som slinker igenom Steams sökning nu igen på sina butiksuppgifter och utelämnas också. Båda filtren döljer bara paket och sparas aldrig som överhopp, så att stänga av dem tar tillbaka allt.
- **Tester:** 5 nya tester (`test_cost_filter.py`), 264 totalt.

## [0.6.4] – 2026-12-19

### Säkerhet – Steam-inloggningskakor i Autentiseringshanteraren i Windows
- **Inga kakor i klartext längre:** i Windows ligger de två Steam-kakorna för Free Packages (`sessionid`, `steamLoginSecure`) nu i Autentiseringshanteraren (*Kontrollpanelen › Autentiseringshanteraren › Windows-autentiseringsuppgifter*, posten `SteamIdleAutomation/FreePackagesCookies`), krypterade med din Windows-inloggning. `config.json` har bara tomma fält kvar, så en kopierad eller synkad datamapp bär inte längre med sig din Steam-inloggning.
- **Flyttas automatiskt:** kakor som en äldre version lämnat i `config.json` flyttas dit vid nästa start och tas bort ur filen. Båda programmen delar posten, så det räcker att logga in en gång. Att stänga av *Spara kakor* raderar den. macOS och Linux behåller det gamla beteendet tills vidare.
- **Tester:** 7 nya tester (`test_credstore.py`), 259 totalt.

## [0.6.3] – 2026-12-19

### Tillagt – Skyddade prestationer och återbetalningsskydd
- **Skyddade prestationer hoppas över:** vissa prestationer kan bara delas ut av spelets egen server (Steam Achievement Manager kallar dem *protected*). Appen läser dem ur Steams lokala cache (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), försöker inte längre låsa upp dem och räknar ett spel som klart när bara skyddade är kvar. Listan visar dem som `🔒 n`.
- **Återbetalningsskydd:** Steam betalar tillbaka ett spel inom 14 dagar efter köpet med mindre än 2 timmar spelade. Spel som appen ser för första gången lämnas nu i fred tills 14 dagar har gått eller 2 timmar är nådda, så idlandet aldrig äter upp din återbetalningsfrist. Appen minns när den först såg varje spel (`first_seen.json`, delas av båda programmen); vid den allra första starten räknas varje spel som gammalt, så inget hålls tillbaka. Gratislicenser räknas inte, och att starta ett spel för hand fungerar fortfarande. Inställning: *Återbetalningsskydd* (på), dagar och timmar går att ställa in.
- **Tester:** 8 nya tester (`test_refund_protected.py`), 252 totalt.

## [0.6.2] – 2026-12-19

### Tillagt – Free Packages: kontroller före inlösningen
- **Ägda spel direkt från ditt Steam-konto:** en förfrågan till Steam (`/dynamicstore/userdata`) listar varje app och paket du äger, plus din önskelista och ignoreringslista. Paket du redan har provas inte ens längre. Inställning: *Ägda från Steam-kontot* (på).
- **Förkontroll:** före en inlösning frågar appen Steam-butiken om paketet är ett DLC eller soundtrack vars grundspel du inte äger, eller saknar butikssida för ditt konto (regionslås, borttaget). De hoppas över direkt och sparas med orsaken, så de kostar ingen av de ~30 aktiveringarna per 90 minuter. Svaren cachas en vecka (`appdetails_cache.json`). Inställning: *Förkontroll* (på).
- **Nya filter:** *Utelämna ignorerade spel* (på) och *Bara önskelistan* (av). De döljer bara paket och sparas inte som överhopp, så att stänga av dem tar tillbaka allt.
- **Tester:** 9 nya tester (`test_store_userdata.py`), 244 totalt.

## [0.6.1] – 2026-12-19

### Tillagt – Portabla versioner för Linux och macOS
- **Linux-AppImage:** varje release har nu `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` och `…-linux-arm64-Portable.AppImage` – en fil, `chmod +x`, dubbelklick. Inget installeras; `.tar.gz` och `.deb` är som förut.
- **macOS Portable ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` innehåller samma ad hoc-signerade `SteamIdleAutomation.app` som `.dmg`-filen plus en kort lapp *First Launch*. Packa upp, lägg den var du vill, starta den (första gången: högerklick → *Öppna*).
- **Datamapp bredvid AppImage-filen:** en AppImage körs från en tillfällig mapp som ändras vid varje start. Programmet använder nu mappen som innehåller `.AppImage`-filen som sin egen mapp, så *Datamapp → Bredvid programmet* och en `libsteam_api.so` som läggs bredvid fungerar.
- **Kontrolleras i varje pull request:** en ny kontroll bygger och snabbtestar AppImage-filen (x86_64 + ARM64) och macOS-ZIP-filen. 4 nya tester (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Rättat – Free Packages: Steams verkliga gräns och tydliga felmeddelanden
- **Ingen inloggningsslinga längre:** HTTP 403 från Steam betyder nu *det här paketet är spärrat för ditt konto* (regionslås eller indraget), inte *utloggad*. Förut fick ett enda sådant paket (t.ex. SubID 105502) appen att förnya inloggningen tusentals gånger. En nödbroms stoppar också kedjan efter 3 sessionsförnyelser inom 10 minuter.
- **Steams verkliga gräns:** omkring 30 gratislicenser per 90 minuter, inte 50 i timmen. Appen räknar sina egna aktiveringar (delas av båda programmen) och pausar av sig själv innan Steam vägrar. Inställningar: *Steams gräns: högst antal aktiveringar* och *per (min)*, 0 = av, fritt inställbart. Nya installationer börjar med 30 / 90; befintliga behåller 50 / 60 tills du ändrar det.
- **Alla Steams 84 resultatkoder:** varje svar sorteras först efter sitt nummer (ägs, gräns, grundspelet saknas, inte tillgängligt, tillfälligt, konto), och anteckningskolumnen visar Steams meddelande på appens språk – ordagrant när Steam skickar en felsida. Paket som behöver ett grundspel eller är regionslåsta hoppas över direkt i stället för att provas igen.
- **Mindre logg:** över 10 MB döps loggfilen om till `.1` (högst 3 gamla filer behålls).
- **Egna loggränser (fliken Logg):** dela loggen vid valfri storlek eller aldrig, behåll valfritt antal gamla delar (0 = alla, den äldsta försvinner först). En anmärkning förklarar att utan delning raderas inget automatiskt och bara ”Töm filen” frigör utrymme. ”Töm filen” tar nu också bort de gamla delarna; loggnivån flyttade från Inställningar till fliken Logg.
- **Tester:** 21 nya tester (`test_claim_limits.py`), 231 totalt.

## [0.5.9] – 2026-12-18

### Tillagt – en sökruta i varje kolumn
- **Sökning per kolumn:** varje tabell har nu en rad med sökrutor precis vid kolumnrubrikerna – skriv i *Namn*, *AppID*, *Speltid*, *Status* … så stannar bara de rader som stämmer. Flera rutor verkar tillsammans.
- **Litet sökspråk:** vanlig text (skiftläge och ordföljd spelar ingen roll), `!demo` döljer träffar, `>20`, `<5`, `>=`, `<=`, `=` och `5..10` jämför det första talet i cellen (timmar, %, prestationer), `a | b` hittar endera. *Esc* tömmer en ruta; aktiva rutor är framhävda.
- **Var:** bibliotekstabellen (⏱ Speltid / 🏆 Prestationer) och tabellen 🎁 Free Packages. Spel som körs fortsätter uppdateras medan ett filter är satt; kolumnen *#* behåller platsen i hela listan.
- **Tester:** 10 nya tester (`test_column_filter.py`), 209 totalt.

## [0.5.8] – 2026-12-18

### Tillagt – Kombi-Setup för Windows
- **En Setup för båda programmen:** den nya `SteamIdleAutomation-v…-Combo-Setup.exe` installerar Python/Tkinter och Flutter/Dart på en gång. Varje program får ändå sitt eget namn, sin mapp, startmenypost, avinstallation och uppdateringskontroll – kombi-Setup kör bara de två vanliga Setup-filerna efter varandra, tyst.
- **Också uppdaterare:** startad igen uppdaterar den programmen som redan är installerade, i deras befintliga mapp och för samma användare. Sidan *Redo* visar vad som händer, t.ex. *uppdatering 0.5.7 → 0.5.8* eller *ny installation*.
- **Välj:** båda är ikryssade; ta bort krysset för den du inte vill ha. Skrivbordsikoner och *Starta efter installationen* är tillval.
- **Varje Setup är också uppdaterare:** Setup för Python/Tkinter och Flutter/Dart märker nu en befintlig installation och frågar bara om det som behövs – inga sidor för licens, mapp, Startmeny eller uppgifter igen. De behåller mappen, genvägarna och installationssättet, stänger programmet som körs och visar *Uppdatering 0.5.7 → 0.5.8* innan de uppdaterar på plats. Inställningar och framsteg stannar.
- **Kontrolleras i varje pull request:** ett Windows-test bygger kombi-Setup med ersättnings-Setups, kör den två gånger (installera, uppdatera) och kontrollerar att det blir två skilda program i två mappar.

## [0.5.7] – 2026-12-18

### Tillagt – Telefonfjärrkontroll
- **Styrning från telefonen:** *Inställningar → Telefonfjärrkontroll*. Slå på den, skanna QR-koden, så visar telefonens webbläsare översikten: framsteg, tid kvar, spel som körs och start/stopp för ⏱ Speltid, 🏆 Prestationer och 🎁 Free Packages.
- **Som en app på hemskärmen:** iPhone *Dela → Lägg till på hemskärmen*, Android *Installera appen*. Mörkt Steam-utseende, engelska och tyska.
- **Listor och enskilda spel:** Speltid, Prestationer och Free Packages med sökning och filter; starta eller stoppa ett spel med ett tryck; ändra antalet spel samtidigt; läs loggen.
- **Aviseringar:** körning startad, klar eller stoppad, spelet nådde sitt mål, paket tillagda.
- **Säker:** av som standard. Varje förfrågan kräver kopplingskoden på 8 tecken; 10 fel koder låser den adressen i en minut; *Ny kod* kopplar bort varje telefon. Prestationer startar bara efter en bekräftelse i telefonen. På språng: Tailscale.
- **En fjärrkontroll för båda programmen:** Python/Tkinter och Flutter/Dart levererar samma sida och samma API.
- **Redo för en äkta app:** ett dokumenterat, versionerat API (`docs/REMOTE_API.md`) med en lista över möjligheter, ett händelseflöde för pushmeddelanden och ett QR-format som en app kan läsa.
- **Tester:** 13 nya tester (`test_remote_server.py`), 191 totalt.

## [0.5.6] – 2026-12-18

### Rättat – En lista i startordning, och statusflikar för Prestationer
- **Inga dolda spel vid starten:** med en målspeltid avgör bara Steams verkliga timmar vad som är klart. Spel som stod i `done.json` från en tidigare körning visades som öppna men hoppades tyst över vid starten (till exempel 30 spel på 25,x av 26 h).
- **En lista, avverkad uppifrån och ned:** i ⏱ Speltid delar spel som körs, väntar och är öppna en lista i den valda ordningen. Ett spel som körs hoppar inte längre in i ett block överst; det står där dess timmar placerar det och klättrar live.
- **Prestationsflikar:** *Alla / Öppna / Klara / Kontrollerade – skyddade / Överhoppade* ovanför tabellen, som flikarna i Free Packages. De ersätter det separata fönstret *Visa listan*.
- **Free Packages:** länken *Överhoppade* öppnar fliken *Överhoppade* i stället för ett separat fönster; *Försök med avvisade igen* finns bredvid flikarna.
- **Tester:** 178 totalt.

## [0.5.5] – 2026-12-18

### Tillagt och rättat – Speltidsordning och ett pålitligt stopp vid målet
- **Ordning för ⏱ Speltid:** en ny ruta *Ordning* ovanför tabellen: *minst tid kvar först* (standard – spelen närmast målet startar först), *mest tid kvar först*, *namn A → Ö / Ö → A* och *slumpvis* (med *Blanda om*). Den sorterar tabellen och startkön på samma sätt och sparas som `playtime_order`.
- **Väntande spel visas i verklig startordning:** tabellen listade dem efter namn, så nästa spel såg slumpmässiga ut. Nästa spel som startar är nu alltid överst.
- **Nya spel behåller ordningen:** spel som den automatiska uppdateringen hittar läggs in i den valda ordningen i stället för att hamna i slutet.
- **Aldrig förbi målet:** väntande spel får sin färska speltid vid varje uppdatering, så ett spel som fått speltid på annat håll startas inte igen med sin gamla, för långa tid kvar. Spel som redan nått målet tas bort och startas aldrig.
- **Tester:** 12 nya tester (`test_playtime_order.py`), 175 totalt.

## [0.5.4] – 2026-12-18

### Rättat – hela biblioteket hittas igen (1 500+ titlar i stället för ~600)
- **Nytt cacheformat i Steam:** nyare Steam-klienter har inte längre den lokala applistan i en fil (`appcache/appinfo.vdf`) utan i 256 små filer (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Appen kände inte till formatet, hittade inga lokala titlar och visade bara det Steam Web API ger (omkring 600 ägda och spelade spel). Gratislicenser, ospelade gratisspel, verktyg och programvara från den lokala Steam-klienten är tillbaka.
- Äldre Steam-klienter med den enda filen fortsätter fungera.
- **Tester:** 2 nya tester, 163 totalt.

## [0.5.3] – 2026-12-18

### Tillagt – ett eget program med eget namn, egen ändringslogg och uppdateringskontroll
- **Tydligt namn överallt:** fönstertiteln, *Appar och funktioner* i Windows, Startmenyn och skrivbordsgenvägen lyder nu *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Gamla genvägar med namnet *(Python)* ersätts vid uppdateringen.
- **Egen ändringslogg:** den här filen. Flutter/Dart-programmet har sin egen (`CHANGELOG-Flutter.md`).
- **Uppdateringskontroll:** vid start letar appen efter en nyare release och visar bara ändringarna i det här programmet. *Uppdatera nu* hämtar och startar dess egen Setup; portabla kopior öppnar hämtningssidan. Inställningar: *Leta efter en nyare version vid start* och *Leta efter uppdateringar nu*.
- **Nya filnamn:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tester:** 7 nya tester (`test_updater.py`), 161 totalt.

## [0.5.2] – 2026-12-16

### Rättat – rena Windows-paket, verkliga prestationsantal och rätt versionsnummer
- **Python och Flutter skriver inte längre över varandra:** båda Windows-installationsprogrammen använde samma AppId, mapp och genvägsnamn, så att installera det ena ersatte det andra och genvägen kunde starta fel app. Python-utgåvan har nu eget AppId, egen mapp och genvägen *Steam Idle Automation (Python)*; Flutter-utgåvan installeras som *Steam Idle Automation (Flutter)* och tar bort gamla Python-rester ur sin mapp.
- **Tydliga filnamn:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` och `…-Python-Portable.exe`.
- **Prestationsantal hämtas för hela biblioteket:** Flutter-appen frågade Steam en gång per spel (omkring 1 800 förfrågningar på en gång); Steam bromsade de flesta, och de spelen förblev *öppen (?)*. Den frågar nu om 100 spel per förfrågan som Python-appen, försöker bromsade förfrågningar igen med växande mellanrum, och spel utan prestationer (dedikerade servrar, verktyg) känns igen som sådana.
- **Rätt version överallt:** fönstertiteln och sidofältet visade ett fast *v2.2* / *v2.3*; versionen kommer nu från en enda konstant.
- **Tester:** 2 nya Flutter-tester (`ach_counts_test.dart`), 43 totalt.

## [0.5.0] – 2026-12-15

### Tillagt – Python-appen: listordning, statusflikar och klickbara brickor för Free Packages
- **Listordning** med samma 8 val som Flutter-appen: prestationer (flest/minst först), namn A–Ö / Ö–A, AppID (nyaste/äldsta först), status och slumpvis. Den sorterar bara om det som redan är inläst – ingen ny butikssökning.
- **Statusflikar** ovanför Free Packages-tabellen: *Alla*, *Öppna*, *Tillagda* och *Överhoppade*, var och en med sitt antal.
- **Klickbara brickor:** *Träffar* visar alla, *Tillagda* hoppar till de tillagda, *Tid kvar* till de öppna.
- **Separat ordning för butikssökningen** (relevans, nyaste, bästa recensioner) sparad som `free_store_sort_by`. Gamla inställningar följer med automatiskt, så båda apparna läser nu `free_sort_by` på samma sätt (listordning).
- **Sparandet behåller den andra appens inställningar:** Python-appen tappar inte längre nycklar som bara Flutter-appen känner till när den sparar `config.json`.
- **Tester:** 8 nya tester (`test_free_view.py`), 154 Python-tester totalt.

## [0.4.1] – 2026-12-14

### Rättat
- **Klick genom stängknappen på ett maximerat fönster i Windows 10/11 med HiDPI och flera skärmar (`src/steam_idle/app.py`):**
  - Windows inbyggda **Per-Monitor V2 DPI Awareness** aktiverat (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` med reserv) innan `tk.Tk()` skapas, och fönstrets geometri och tabellernas radhöjder skalas rent via `get_ui_scale()`. Det tar bort felet i Windows 10/11 med blandad DPI, där ett klick på knappen **X** längst upp till höger på ett maximerat fönster kunde gå rakt igenom och stänga ett maximerat fönster bakom (t.ex. en webbläsare), och gör gränssnittet skarpt på 4K-/HiDPI-skärmar.
  - Ett återinträdesskydd (`_closing`) och en `root.destroy()` fördröjd med 50 ms i `on_close()` tillagda, så att Windows alltid avslutar händelsecykeln `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` på vårt fönster innan det försvinner.

## [0.4.0] – 2026-12-14

### Tillagt och förbättrat
- **Free Packages → Speltid och Prestationer i realtid (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Varje paket som tråden **🎁 Free Packages** löser in – från den löpande kedjan, ett tidigt prov under väntetiden eller en enskild inlösning med högerklick – läggs nu **omedelbart i realtid (0 ms)** direkt in i `self.games` och i översiktstabellerna, siffrorna och tid kvar för både **⏱ Speltid** och **🏆 Prestationer** (även när Speltid/Prestationer är overksamma, utan att vänta på en ny inläsning för hand eller Steams Web API-cache).
  - Pågående körningar av **⏱ Speltid** och **🏆 Prestationer** får det nyinlösta spelet direkt i sina köer (med hänsyn till den aktiva prestationsordningen); körningar i **⏸ Standby** vaknar automatiskt efter en kort fördröjning på 2,5 s, så att den lokala Steam-klienten har registrerat den nya licensen före `SteamAPI_Init`.
  - `_merge_live_library()` behåller nyss tillagda realtidsspel trots eftersläpande svar från Steam Web API, så ett nyinlöst spel aldrig blinkar bort, och importer med bara SubID schemalägger automatiskt en avstämning av biblioteket i bakgrunden.

## [0.3.9] – 2026-12-14

### Tillagt och förbättrat
- **Mörk titelrad i Windows 10/11 som förblir mörk utan fokus (`src/steam_idle/app.py`):**
  - Windows inbyggda DWM-attribut (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) används för huvudfönstret och varje dialog (`tk.Toplevel`), vilket tar bort den kritvita raden överst när fönstret tappar fokus.
- **Rena rullgardinslistor utan kvarhängande blå markering (`src/steam_idle/app.py`):**
  - `TCombobox` `selectbackground` / `selectforeground` anpassade till det mörka utseendet, och textmarkeringen tas automatiskt bort efter `<<ComboboxSelected>>` i varje rullgardinslista (prestationsordning, sortering i Free Packages, inställningar, loggnivå med flera).
- **Start och inlösning av ett enskilt objekt med högerklick i alla 3 lägen (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Speltid:** Högerklicka på valfritt spel → **▶ Idla det här spelet nu** (startar en körning med bara det spelet, eller flyttar det allra längst fram i en aktiv speltidskö via `enqueue_games(..., front=True)`).
  - **🏆 Prestationer:** Högerklicka på valfritt spel → **🏆 Lås upp prestationer för det här spelet nu** (startar direkt eller flyttar det längst fram i en aktiv prestationskö).
  - **🎁 Free Packages:** Högerklicka på valfritt paket → **➕ Lös in det här paketet nu** (slår upp SubID vid behov, löser in direkt i bakgrunden, uppdaterar den levande tabellen och `claimed_free.json` och väcker pågående Speltid/Prestationer).

## [0.3.8] – 2026-12-14

### Tillagt – Första stabila release för flera plattformar (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 och ARM64)
- **Fullt stöd för macOS Apple Silicon (ARM64) och Linux (x86_64 + ARM64):**
  - **Steamworks-sökning för alla plattformar (`src/steam_idle/steamworks.py`):** Hittar och kontrollerar automatiskt inbyggda Steamworks-bibliotek som passar datorns operativsystem och processorarkitektur — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (går prydligt ned i `.app`- och Unity-`.bundle`-träd) och **Linux** ELF64 (`x86_64` och `aarch64`) `libsteam_api.so`.
  - **Steam-mappar, inställningar och städning för alla plattformar (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Hittar automatiskt Steam på **macOS** (`~/Library/Application Support/Steam`) och **Linux** (inbyggt `~/.steam/steam`, `~/.local/share/Steam`, samt installationer via **Flatpak** och **Snap**).
    - Operativsystemets egna inställningssökvägar (`~/Library/Application Support/Steam Idle Automation` på macOS, `$XDG_CONFIG_HOME/steam-idle-automation` på Linux, `app_dir()` som känner till macOS-paketet `.app`).
    - Steam-klienten känns igen på alla plattformar (`pgrep`), och **Starta om Steam** går skonsamt på macOS (`Steam.app`) och Linux (inbyggt och Flatpak).
    - Utökad sökning efter Chromium/Chrome/Edge/Brave/Vivaldi för miniwebbläsaren på macOS och Linux, och säker POSIX-städning av gamla profiler.
  - **Finslipat Tkinter-gränssnitt för macOS och Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Äkta högerklick på macOS (`<Button-2>` och `Ctrl+Click`), mjuk rullning med styrplatta på macOS och mushjulsrullning med X11 `<Button-4>`/`<Button-5>` på Linux överallt, typsnitt som passar operativsystemet, fönsterikoner i PNG (`root.iconphoto`), plattformsneutrala `dll_missing`-meddelanden och en körbar startare `start.sh` för källkoden.
- **Automatisk paketering för flera plattformar och CI på 4 operativsystem (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - En ikongenerator med enbart standardbiblioteket som skapar `assets/icon.ico`, `assets/icon.png` (256×256) och Apples `assets/icon.icns` (16–512 px).
  - Varje release bygger, snabbtestar och publicerar nu **8 filer** på 4 riktiga GitHub Actions-maskiner (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` och `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc-signerat `.app`-paket + länk till `Applications` + lapp om första starten)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portabel + `install.sh` / `uninstall.sh` / `.desktop`) och `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portabel + `install.sh` / `uninstall.sh` / `.desktop`) och `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **Käll-ZIP och GHCR-paket:** `steam-idle-automation-0.3.8.zip` och `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Rättat
- **Prestationstabellen och startkön stämmer nu 1:1 (inget hoppande vid klick på Starta) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Förut visades spel som redan fanns i `achievements_done.json` men ännu hade serverskyddade prestationer eller DLC-prestationer kvar (t.ex. `244 / 1001`) fortfarande som **`○ öppen`** överst i tabellen **🏆 Prestationer** före klicket på Starta – och hoppades sedan över vid starten, så att hela listan hoppade till helt andra spel och tillbaka igen vid Stoppa.
  - De redan behandlade titlarna får nu sitt eget tydliga läge **`✔ kontrollerad (skyddad)`** (`ROW_CHECKED`) direkt under verkligt öppna titlar, så de öppna raderna före starten stämmer 1:1 med `select_achievement_games()` (i exakt den valda ordningen) och aldrig hoppar vid start eller stopp, och brickan **Klart** stämmer med det exakta antal som är kvar.
- **Högerklicksmeny i översiktstabellen (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Högerklick på ett spel med **`✔ kontrollerad (skyddad)`** / **`✔ klar`** i **🏆 Prestationer** erbjuder **↻ Kontrollera prestationer igen** (tar bort det ur `achievements_done.json` och lägger det direkt i kön om prestationskörningen är aktiv), vid sidan av **🌐 Öppna sidan i Steams butik** och **📋 Kopiera AppID**.

## [0.3.6] – 2026-12-14

### Tillagda
- **Ställbar ordning för upplåsning och översikt av prestationer (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Ny rullgardinslista **Ordning** precis ovanför tabellen **🏆 Prestationer** (och synkad i **Inställningar → Extramaterial**), sparad som `achievements_order` i `config.json`, med **7 sorteringslägen**:
    - **📈 Framsteg (närmast 100 %)** *(standard)*
    - **🏆 Flest prestationer först (många → få)** — från spelet med flest troféer totalt ned till det med minst
    - **🏆 Minst antal prestationer först (få → många)**
    - **🎯 Flest öppna prestationer först**
    - **🔤 Namn (A → Ö)** och **🔤 Namn (Ö → A)**
    - **🎲 Slumpvis** — stabil mellan uppdateringar, med en egen knapp **🔀 Blanda om** som skapar en ny slumpordning vid klick
  - **Omsortering av kön i realtid och exakt tabellsynk:** Att ändra ordningen (eller klicka på **🔀 Blanda om**) uppdaterar genast översiktstabellen, förhandsvisningen av kön och varje prestationskö som **just körs** (`Scheduler.reorder_pending`) utan att avbryta aktiva spel; nyss inlösta eller hittade spel placeras själva in i den valda ordningen, och väntande rader visas i exakt körordning.

## [0.3.5] – 2026-12-14

### Rättat
- **Misslyckade slumpprov och väntetidsprov går genast tillbaka till sin ursprungliga plats (inga gröna rader som fastnar) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Förut skickade slumpproven i `run_deep_sanity_probe()` ut `CLAIM_CLAIMING` (som fäster paketet i grönt överst i listan **🎁 Free Packages**) och återställde det aldrig när provet misslyckades, så nekade slumpprov samlades permanent överst i listan genom flera väntetider.
  - Misslyckade slumpprov (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) och misslyckade väntetidsprov i bakgrunden långt nere i katalogen skickar nu genast `"waiting"`, så varje nekat prov hamnar direkt på sin exakta ursprungliga plats (`○ Väntar`) utan att fästas överst.
  - En kapplöpning mellan process och gränssnitt i `_upsert_free_row(..., update_state=False)` borttagen, så en köad `CLAIM_CLAIMING`-ritning aldrig kan skriva över ett läge som processen redan satt tillbaka till `"waiting"`, och kvarhängande `CLAIM_CHECKING` / `CLAIM_CLAIMING` rensas vid omstart efter väntetiden eller när kedjan stoppas.
- **Tydligare statusfärger i tabellen Free Packages (`src/steam_idle/app.py`):**
  - **Varm bärnsten (`#f0b429`)** används nu för pågående förfrågningar (`⏳ Kontrollerar…` / `▶ Lägger till…`), medan **grönt (`#a4d007`)** är reserverat enbart för paket som **verkligen lagts till** (`✔ Tillagd`) — så pågående prov inte ser ut som tillagda paket.

## [0.3.4] – 2026-12-14

### Förbättrat
- **Slumpprov över hela katalogen mot grupper av 3+ spärrade gratispaket (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Före en väntetid på 50/h efter 3 nekanden i rad från Steam (`HTTP 500`) provar inlösningen nu upp till **2 nya slumpvisa paket** ur **hela** den kvarvarande katalogen (ett helt nytt slumpvis paket vid varje försök, aldrig något som redan provats).
  - Om ett slumpvis paket lyckas (`CLAIM_OK`) är det 100 % bevisat att Steam **inte** har någon väntetid: alla 3 fel i rad räknas genast mot sin gräns på 3 för automatiskt överhopp, och inlösningen fortsätter utan falsk väntetid – även när 3, 10 eller fler regionlåsta eller åldersspärrade paket ligger på rad allra överst i katalogen (och även om slumpprov nr 1 otursamt träffar ännu ett spärrat!).
  - De automatiska väntetidsproven väljer också slumpvis ur hela den väntande katalogen, så ingen grupp längst fram någonsin kan hindra att väntetidens slut märks tidigt.
- **Renare sammanfattning av inställningarna i `debug_log.py`:** Det reguljära uttrycket som döljer `sessionid=` / `steamLoginSecure=` är finslipat, så städade platshållare som `free_sessionid=<set len=24>` inte skrivs om två gånger, medan varje verkligt inloggningsvärde fortfarande döljs.

## [0.3.3] – 2026-12-14

### Tillagda
- **Högerklicksmeny för manuellt överhopp av gratispaket (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Högerklick på valfri rad i **🎁 Free Packages** markerar den genast och öppnar en mörk meny i Steam-stil med **⏭ Hoppa över paketet** (eller **↻ Ångra överhopp** om det redan är överhoppat), **🌐 Öppna sidan i Steams butik** och **📋 Kopiera AppID / SubID**.
  - **Fungerar direkt även under en pågående väntetid:** Ett trådsäkert lager för över manuella överhopp direkt till en pågående Free Packages-kedja eller provslinga under väntetiden, så ett paket som fastnat hoppas över redan vid nästa prov utan stopp eller omstart.
  - **Egen kategori ”👤 Överhoppat för hand” (`SKIP_CAT_MANUAL`):** Sparas i `claimed_free.json`, visas korrekt som *Överhoppat – Överhoppat för hand* i huvudtabellen (även efter omstart) och listas under en egen färgad kategori med filter i det klickbara detaljfönstret **`X överhoppade ↗`** (med **↻ Försök med markerade igen** i ett klick).

## [0.3.2] – 2026-12-14

### Förbättrat
- **Alltid synliga, större rullningslister med hög kontrast för jättekataloger (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Handtaget är minst 10 % stort (`MIN_THUMB_FRACTION = 0.10`):** Även med 25 000–100 000+ rader i **🎁 Free Packages** förblir rullningslistens handtag rejält stort (~35–45 px högt) i stället för att krympa till en mikroskopisk strimma på 1–2 px, medan hela listan avbildas linjärt från rad 1 till den allra sista raden.
  - **Permanent, bredare (~19 px) utseende med hög kontrast:** Stålblått handtag (`#5a84ab` med 3 greppränder, ljusnar till `#7cc7f4` / `#66c0f4` när du pekar eller drar) på ett mörkt spår `#12161d` – smälter aldrig in i panelen och döljer sig aldrig.
  - **Klipps aldrig av någonstans:** Lodräta rullningslister placeras först (`side="right"`) i `VirtualTable`, Inställningar, fönstret för överhoppade och köfönstren, och den inbyggda, självdöljande listen i loggflikens `ScrolledText` är ersatt av samma permanenta `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Tillagda
- **Hoppar automatiskt över gratispaket som inte går att lösa in eller är regionlåsta efter 3 bekräftade nekanden (`src/steam_idle/freepackages.py`):**
  - Om ett enskilt gratispaket misslyckas för sig med ett Steam-fel (t.ex. `HTTP 500` på grund av regionspärr, åldersspärr eller trasig licens) **3 gånger** (går att ställa in via `Hoppa över automatiskt efter antal fel`, `0 = av` i **Inställningar → Free Packages**) hoppas det automatiskt över och sparas i `claimed_free.json`, så det inte längre blockerar köns början.
  - **100 % säker mot väntetider:** Nekanden räknas **bara** upp när en senare inlösning i samma körning lyckas (`CLAIM_OK`), vilket bevisar att Steam inte har någon väntetid på 50/h – giltiga paket som nekas tillsammans under en verklig väntetid hoppas aldrig falskt över. Nya försök med enstaka fel blandas säkert med fungerande paket, och väntetidsproven roterar förbi det som misslyckats förut, så inget trasigt paket kan hindra att väntetidens slut märks tidigt.
- **Klickbart detaljfönster ”Överhoppade ↗” under ”Tillagda” (`src/steam_idle/app.py`):**
  - Klick på **`X överhoppade ↗`** direkt under brickan **Tillagda** i **🎁 Free Packages** öppnar en översikt med sökning och kategorifilter som listar **varje** överhoppat paket med AppID/SubID, kategori (**✖ Nekat (3×)**, **🔒 Grundspel krävs**, **– Inget gratis-SubID**, **● Ägs redan**), exakt orsak och tidpunkt.
  - Med **dubbelklick / `Enter`** öppnas paketets sida i Steams butik, och knapparna **↻ Försök med markerade igen** och **↻ Försök med alla nekade igen** fungerar med ett klick.

## [0.3.0] – 2026-12-14

### Tillagda
- **Ställbar löpande felsökningslogg (`src/steam_idle/debug_log.py`):**
  - **Tre loggnivåer** att välja i **Inställningar → Extramaterial** och direkt i verktygsraden på fliken **📜 Logg** (gäller genast och sparas i `config.json`):
    - **Av (`off`):** Skriver ingenting alls till disken (ingen loggfil skapas).
    - **Bara viktigt (`important`, standard):** Antecknar sessionens början och slut, ändringar i inställningar och lagring, inläsning av biblioteket, starter/stopp/Standby/sammanfattningar, varningar, fel och ohanterade undantag.
    - **Allt (`all`):** Fullständigt spår genom varje del av programmet (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` med butikens HTTP/nya försök/429/SubID/inlösning/väntetidsprov, `cleanup`, undantagskrokarna `crash`/`tk`).
  - **En enda löpande fil med blankrader mellan sessionerna:** Alla loggar läggs till löpande i `steam_idle.log` (skrivs aldrig över vid omstart); varje ny start infogar **3 blankrader** och ett tydligt sessionshuvud (version, PID, operativsystem, Python, nivå, datamapp).
  - **Hemligheter döljs automatiskt:** Nycklar till Steam Web API, `sessionid`, `steamLoginSecure` och råa Steam-token tas alltid bort (`<REDACTED>`) innan något skrivs till disken eller visas i gränssnittet.
  - **Bättre verktygsrad på fliken 📜 Logg:** Byte av nivå i realtid, en valfri kryssruta **Visa felsökningsdetaljer här** (för att följa spåren `[DEBUG/...]` i fönstret), filens sökväg och storlek i realtid, samt knapparna **📄 Öppna loggfilen**, **📂 Öppna mappen**, **🧹 Töm fönstret** och **🗑 Töm filen**.

## [0.2.9] – 2026-12-14

### Rättat
- **Kakor från inloggningen i miniwebbläsaren med Microsoft Edge i Windows 11 (`src/steam_idle/steam_login.py`):**
  - I Windows 11 startade Edges omstartare för kompatibilitetslagret en underprocess (`--edge-skip-compat-layer-relaunch`) och avslutade den första startprocessen efter ~0,3 s, så `capture_steam_login()` rapporterade ”avbruten” medan inloggningsfönstret var öppet och aldrig fångade kakorna efter inloggningen.
  - Skickar nu med `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` och `--no-service-autorun`, följer om miniwebbläsaren lever via CDP (`/json/list` och WebSocket) i stället för att lita på startprocessens PID, stänger den isolerade instansen skonsamt med CDP `Browser.close` (inga övergivna processer, och kakorna skrivs rent), tar bort ett gammalt lås på `steam_login_profile` före starten och öppnar Steam-butikens vanliga startsida i stället för `/account/licenses/` innan den stängs automatiskt.

## [0.2.8] – 2026-12-14

### Tillagda
- **Inbyggd Steam-inloggning i miniwebbläsaren och automatisk sessionsförnyelse var 24:e timme (`src/steam_idle/steam_login.py`):**
  - **Knappen `🌐 Steam-inloggning` med ett klick** direkt i **🎁 Free Packages** och under **Inställningar → Free Packages** – inget mer letande för hand efter `sessionid` och `steamLoginSecure` i webbläsarens utvecklarverktyg (F12)!
  - Öppnar ett rent litet webbläsarfönster utan ramar (med Microsoft Edge som redan finns i Windows, eller Chrome/Brave) direkt på Valves officiella sida `store.steampowered.com/login/` med en isolerad profil (`Documents\Steam Idle Automation\steam_login_profile`). Fungerar med lösenord, Steam Guard och QR-koden i Steams mobilapp; fångar och kontrollerar båda kakorna automatiskt via CDP enbart på localhost och stänger miniwebbläsaren av sig själv.
  - **Automatisk förnyelse av kakorna över natten var 24:e timme:** När du en gång kryssar i Steams ruta *”Kom ihåg mig”* i miniwebbläsaren förnyar Free Packages-kedjan automatiskt utgångna 24-timmarstoken `steamLoginSecure` tyst i bakgrunden (`--headless=new`) och fortsätter dygnet runt utan avbrott. Knappen **✖ Rensa inloggningsprofilen** i Inställningar loggar ut dig rent när du vill.

## [0.2.7] – 2026-12-14

### Tillagda
- **Hela raden markeras, och dubbelklick öppnar Steams butik i alla översiktstabeller (`VirtualTable`):**
  - Klick på en rad i **🎁 Free Packages**, **⏱ Speltid** eller **🏆 Prestationer** framhäver hela raden från vänster till höger (`#2e5c8a`) och håller markeringen fast vid just det spelet även när du rullar eller listan sorteras om i realtid.
  - Dubbelklick på en rad (eller `Enter`) öppnar spelets eller paketets sida i Steams butik direkt i din webbläsare (`store.steampowered.com/app/<appid>/` eller `/sub/<subid>/`).

### Rättat
- **Processens krasch `UnicodeEncodeError: 'charmap'` i den paketerade `.exe`-filen (`entry.py` och `worker.py`):** UTF-8 med `errors="replace"` framtvingat på `stdout`/`stderr`, en UTF-8-buffert som reserv i `say()` och ett skydd runt starten med `--worker`, så prestationsnamn med icke-latinska tecken eller emoji aldrig mer utlöser en felruta från PyInstaller.
- **Komplett täckning av Free Packages-katalogen, 100 % (`29,082 / 29,082` i stället för `20,704 / 29,082`):** Bläddringen genom hela katalogen vid sökningar efter Relevans / Flest prestationer använder nu Valves fasta ordning `Released_DESC` (vilket tar bort de ~15–35 % dubbletterna mellan sidorna från Steams rörliga relevansindex) och uppgraderar automatiskt ofullständiga gamla cacheposter medan alla sparade prestationsantal behålls.
- **När Steam-sessionen går ut över natten blockerar det inget, och `sessionid` förnyas automatiskt:** Innan den stannar på `CLAIM_AUTH_ERROR` kontrollerar `claim_free_license` nu `verify_session()` en gång till, för att förnya bytta `sessionid`-kakor eller utesluta tillfälliga störningar; om kakorna verkligen går ut över natten (Steams gräns på ~24 h) visar Free Packages en varning i statusraden i stället för att låsa gränssnittet med en ruta, medan Speltid och Prestationer fortsätter.

## [0.2.6] – 2026-12-14

### Rättat
- **Free Packages-genomsökningen stannar inte längre efter några tusen poster (`src/steam_idle/freepackages.py`):**
  - **Tålmodig automatisk fortsättning efter `HTTP 429` med nedräkning i realtid:** Valves butikssökning bromsar snabba förfrågningar efter ~20–30 sidor i 1–3 minuter (vilket förut överskred gränsen på 30 s och avbröt genomsökningen). Genomsökningen sparar nu cachen direkt, saktar anpassat ned takten mellan sidorna (`0.4 s` som grund, försiktigt längre efter 429), väntar automatiskt ut Valves gräns (`15 s → 30 s → 60 s …`) med nedräkning i statusraden och fortsätter sömlöst tills den är 100 % klar (eller du pausar).
  - **Återhämtning efter tillfälliga nätfel, `IncompleteRead` och tomma sidor mitt i katalogen:** Fångar nu `http.client.HTTPException` (t.ex. `IncompleteRead`), försöker automatiskt igen efter `5xx`, tidsgräns och avklippta JSON-svar, hämtar tomma sidor mitt i katalogen igen i stället för att felaktigt märka genomsökningen som klar i förtid, och fångar varje oväntat undantag i gränssnittsprocessen, så genomsökningar aldrig slutar i tysthet.

## [0.2.5] – 2026-12-14

### Tillagda
- **Automatisk uppdatering vid start och under körning + Standby / bevakning av nya spel:**
  - **Färskt bibliotek vid start:** Klick på **▶ Starta** i **⏱ Speltid** eller **🏆 Prestationer** hämtar nu alltid först ditt senaste Steam-bibliotek (med aktuella prestationsframsteg för Prestationer), så nya spel kommer med direkt.
  - **Regelbunden automatisk uppdatering i realtid (`auto_refresh_minutes`, standard `3 min`, `0 = av`):** Medan Speltid eller Prestationer är aktiv eller i Standby uppdateras biblioteket automatiskt i bakgrunden (med säker sammanslagning av skillnaderna, så framsteg aldrig räknas dubbelt eller flimrar bakåt), och nyhittade spel läggs genast i köerna som körs.
  - **Free Packages väcker direkt:** När **🎁 Free Packages** löser in nya spel väcker en samlad uppdatering i bakgrunden automatiskt **🏆 Prestationer** och **⏱ Speltid**, så nya spel låses upp och idlas sömlöst.
  - **Standby / pausläge (`watch_for_new_games`, på som standard):** När Speltid eller Prestationer är klar med alla öppna spel (eller startar med 0 öppna spel) står den redo i **⏸ Standby** (bärnstensfärgad bricka i huvudet + nedräkning till nästa kontroll) och väntar på nya spel tills du själv klickar på **■ Stoppa**. **Läs in igen** fungerar nu också under körningar och Standby.

## [0.2.4] – 2026-12-14

### Tillagda
- **Virtuella tabeller för hela katalogen (`src/steam_idle/virtual_table.py`) – ALLA paket går att rulla med 60 FPS:**
  - **🎁 Free Packages:** Den gamla visningsgränsen på 450 rader (`active`/`pending`/`done`) är helt borttagen. Varje inläst och importerat paket (10 000–66 000+ poster) finns nu i den rullbara listan – i ordningen aktiva → alla öppna/väntande → alla tillagda/överhoppade → alla som redan ägs – med en ny rangkolumn **`#`** och en visning av det synliga området (`Rader 1–18 av 66 122`).
  - **⏱ Speltid och 🏆 Prestationer:** Översiktstabellen för biblioteket använder nu också `VirtualTable`, så bibliotek med 10 000+ titlar går mjukt utan fördröjning.
  - **Snabb cachad ägarkontroll:** Kontroller av ägande i Steams lokala `packageinfo.vdf` cachas (30 s, töms när biblioteket läses in igen), så realtidsströmmen av 66 000+ paket aldrig bromsar gränssnittet.

## [0.2.3] – 2026-12-14

### Tillagda
- **Anpassad tid kvar i alla 3 lägen (`src/steam_idle/eta.py` + varaktig `eta_stats.json`):**
  - **⏱ Speltid:** Visar återstående tid och väntat slutdatum och klockslag (`I dag HH:MM`, `I morgon HH:MM`, veckodag eller datum) både i förväg och i realtid under körningen, med hänsyn till de gemensamma 32 platserna och processernas uppmätta extratid (eller `∞` i oändligt läge).
  - **🏆 Prestationer:** Använder kända antal öppna prestationer per spel + inställd fördröjning + inlärd extratid i Steam-klienten per spel, och visar beräknad längd, klockslag för slutet, spel per timme och noggrannhet (`grov` → `lär sig` → `exakt`).
  - **🎁 Free Packages:** Egen bricka **Tid kvar (alla öppna)** med en grov uppskattning direkt vid starten, skydd mot den snabba inledningen under de första 90 sekunderna av 50/h-fönstret och en empirisk Bayes-metod som närmar sig den verkliga rytmen över timmar och flera dagar, sparad i `Documents\Steam Idle Automation\eta_stats.json` (så efter 2+ dagars körning visar tiden din exakta långsiktiga rytm även efter omstarter), plus **Tid kvar för genomsökningen** i realtid under `⚡ Läs in ALLA`.

## [0.2.2] – 2026-12-13

### Tillagda
- **Gemensamma 32 Steam-platser (`SteamSlotPool`) och helt oberoende start och stopp:**
  - **⏱ Speltid**, **🏆 Prestationer** och **🎁 Free Packages** kan nu startas och stoppas helt oberoende av varandra – att stoppa en stoppar inte längre de andra, och Speltid + Prestationer kan köras samtidigt medan de delar Valves hårda gräns på 32 processer utan krockande AppID.
  - **Varning för 32 platser** i realtid i både Inställningar och brickan i huvudet så fort den samlade fördelningen når `32 / 32` (t.ex. `31 Speltid + 1 Prestationer`): ett ytterligare riktigt spel som startas i Steam räknar då ingen speltid.
- **Obegränsat antal timmar per omgång (`hours_per_game = 0`) och oändligt läge:**
  - **Max. timmar per omgång** på `0` stänger av gränsen per omgång, så bara **Målspeltid** gäller (varje spel körs rakt till målet + 6 min).
  - Både **Max. timmar per omgång** och **Målspeltid** på `0` ger oändligt idlande (`∞`) tills du stoppar, med en tydlig varning i Inställningar om att spelen inte byts automatiskt.
- **Läs in ALLA gratispaket i realtid + varaktig cache på disken (`Documents\Steam Idle Automation\free_cache.json`):**
  - Hämtar **alla** matchande gratispaket (ingen gräns på 250 poster!) i sidor om 100, hämtar prestationer i realtid, sorterar om fallande direkt i tabellen när titlar med fler prestationer kommer in, fyller på direkt från cachen vid omstart eller filterbyte, och kan pausas och fortsättas (`⚡ Läs in ALLA` / `🔄 Sök igenom igen`).
  - Inlösningen går nu löpande (`free_batch_size = 0` som standard) rakt ur den levande sorterade katalogen medan nya sidor kommer in; `Omgång x/50` är ersatt av en samlad förloppsstapel över alla matchande paket.

### Ändrad
- **Den gamla kryssrutan ”Lås upp prestationer” borttagen ur Inställningar → Extramaterial:** Speltidsidlande och prestationsupplåsning är nu 100 % rent åtskilda i sina egna undervyer i översikten.

## [0.2.1] – 2026-12-13

### Tillagda
- **Automatiskt väntetidsprov (`free_cooldown_probe_enabled`, var 60:e s som standard):**
  - Ställs in under **Inställningar → 🎁 Free Packages – Automatisk kedja och väntetid**: provar det första nekade paketet var N:e sekund (standard 60 s) under Valves rullande väntetid på 50 i timmen. Om platser blir lediga i förtid (t.ex. efter att paket lagts till tidigare i en webbläsare eller på SteamDB) fortsätter inlösningen direkt i stället för att vänta hela 61 minuter.
- **Förlustfri omstart från början efter väntetiden (`probe_cooldown_ready` och `rejected_items`):**
  - Varje paket som nekas under eller strax före väntetiden (oavsett om det är en uttrycklig gräns eller HTTP 500 i rad) bevaras och provas igen från index 0 i fallande prestationsordning när väntetiden är slut – inget spel lämnas kvar.

### Ändrad
- **🎁 Free Packages flyttad till översikten som 3:e undervy (`⏱ Speltid` | `🏆 Prestationer` | `🎁 Free Packages`):**
  - Renare navigering på översta nivån (`Översikt`, `Inställningar`, `Logg`) och en smidig, kompakt Free Packages-översikt med sökning och filter som lämnar så mycket plats som möjligt åt den levande tabellen med 6 kolumner.
- **Inställningar för webbsession och automatisk kedja flyttade till Inställningar:**
  - `sessionid` / `steamLoginSecure`, `✔ Testa sessionen`, lagring av kakor, gränser för omgång, väntetid och fördröjning, provintervall och kedjans steg ligger nu samlade under **Inställningar**, ett klick bort via **⚙ Session och kedja**.

## [0.2.0] – 2026-12-13

### Tillagda
- **Detaljerad liveöversikt på fliken 🎁 Free Packages:**
  - En full, färgkodad översiktstabell med 6 kolumner (`Spel / paket`, `App / SubID`, `🏆 Prestationer`, `Källa`, `Status`, `Detalj / orsak`) som uppdateras på plats i realtid (`○ Väntar` → `⏳ Kontrollerar…` → `▶ Lägger till…` → `✔ Tillagd` / `● Ägs` / `⏸ Väntetid` / `– Överhoppad` / `✖ Fel`) med en förloppsstapel för omgången och en tydlig nedräkning under väntetiden.
- **🏆 Sortering med flest prestationer först (`achievements_desc`, standard för prestationssnabbvalen):**
  - Hämtar exakta prestationsantal för gratispaket du inte äger på ~2 s (`IPlayerService/GetTopAchievementsForGames/v1` i grupper om 100 med API-nyckel, eller parallellt offentligt `GetGlobalAchievementPercentagesForApp/v2` utan nyckel) och rangordnar dem strikt fallande, så spelen med flest prestationer löses in först.
- **Knappen ✔ Testa sessionen och automatisk kontroll vid start (`verify_session`):** Bekräftar dina kakor `sessionid` + `steamLoginSecure` mot `store.steampowered.com/account/licenses/`, visar namnet på det inloggade kontot och förnyar `g_sessionID` automatiskt.

### Rättat
- **Sessionshantering med CookieJar (rättar 302-slingan som fick alla butikssidor att hoppas över):** `SteamWebSession` använder nu en riktig `http.cookiejar.CookieJar`, så Steams omdirigeringar med `Set-Cookie` lyckas och varje gratis-att-spela-sida i butiken hittar sin exakta `AddFreeLicense(subid)` när du är inloggad.
- **Exakt avkänning av Steams väntetid på 50 i timmen:** Känner igen HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, engelska och tyska gränsmeddelanden samt 3 nekanden i rad (t.ex. HTTP 500) som väntetid – och begraver aldrig bromsade eller felande poster för gott i `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Tillagda
- **Fliken 🎁 Free Packages och automatisk kedja (körs löpande i bakgrunden – pausar aldrig som en webbläsarflik):**
  - **Detaljerad sökning efter gratispaket i Steams butik, med filter:**
    - Snabbval med ett klick: **📦 ALLA paket** (~66k+), **🎮 Alla utom demon** (~29k+), **🏆 Inga demon + prestationer** (~10k+) och **🎯 Spel + prestationer** (~7.6k+).
    - Detaljerade kryssrutor för typ (`Spel`, `Demon`, `DLC`, `Programvara / verktyg`, `Soundtrack`, `Moddar`), egenskapsfilter (`Bara med Steam-prestationer`, `Bara med samlarkort`, `Hoppa över ägda`), valfri nyckelordssökning, sortering (`Relevans`, `Nyast först`, `Bäst betyg`) och en levande förhandstabell.
  - **SteamDB-/SubID-import:** Klistra in SubID eller skriptet från `https://steamdb.info/freepackages/` – plockar ut SubID rent och hoppar över redan ägda paket direkt via `appcache/packageinfo.vdf` (<10 ms).
  - **`AddFreeLicense`-inlösning som känner till gränsen:** Respekterar Valves gräns på 50 gratispaket i timmen med ställbar omgångsstorlek (standard 45), väntetid (standard 61 min), fördröjning mellan förfrågningar, hantering av HTTP 429 och sparande i `claimed_free.json`.
  - **Automatisk kedja från början till slut:** Kopplar sömlöst ihop **1. Lägg till gratispaket → 2. Läs in biblioteket igen → 3. Lås upp prestationer → 4. Idla speltid** med en valfri **oändlig slinga** som väntar ut timväntetiden i bakgrunden och hämtar nästa omgång automatiskt.
  - **Steam-webbsessionen sätter integriteten först:** `sessionid` och `steamLoginSecure` stannar som standard bara i minnet (loggas aldrig, skrivs aldrig i `config.json` om användaren inte uttryckligen slår på *Spara kakor*).

## [0.1.8] – 2026-12-13

### Tillagda
- **Automatisk städning av Steam-rester (`cleanup_steam_leftovers`, på som standard):**
  - När en process är klar med ett **avinstallerat** spel (ingen `appmanifest_<appid>.acf` i något Steam-bibliotek) städar appen automatiskt bort den tomma skelettmappen `steamapps/shadercache/<appid>` (0 filer) och den övergivna registernyckeln `HKCU\Software\Valve\Steam\Apps\<appid>` som Steam skapat – verkligt installerade spel och cacheminnen som inte är tomma rörs aldrig.
- **Knappar för Steam-underhåll med ett klick under Inställningar:**
  - **🧹 Städa Steam-rester nu** städar bort tidigare samlade tomma shadercache-mappar och övergivna registernycklar i alla Steam-bibliotek.
  - **🔄 Starta om Steam** startar skonsamt om Steam-klienten (`steam.exe -shutdown` → ny start utan utloggning), så att Steams visning av ”installerad” ur minnet försvinner direkt.
- Ett tydligt tips i gränssnittet (på översikten, i Inställningar och i loggen efter en körning) förklarar att avinstallerade spel som tillfälligt visas som ”installerade” i Steam tar 0 byte på disken och återställs direkt när Steam startas om.

### Ändrad
- Processerna sätter inte längre `SteamOverlayGameId`, så Steams överlägg hakar inte i onödan in sig i bakgrundsprocessen utan fönster.

## [0.1.7] – 2026-12-13

### Tillagda
- **API-nyckel och SteamID64 är valfria (fungerar direkt utan inställning):**
  - När ingen nyckel till Steam Web API är angiven känner appen automatiskt av det aktiva Steam-kontot ur `config/loginusers.vdf` (med `userdata/` som reserv), läser in hela biblioteket direkt ur den lokala Steam-klientens cache och läser lokalt cachade prestationsantal ur `appcache/stats/*.bin` med en snabb hoppande tolk (<1 s för hundratals spel).
  - När en API-nyckel är angiven förblir den aktiv i **hybridläge** (Steam Web API + lokal cache) för fullständiga speltider i molnet från alla enheter och 100 % kompletta prestationsantal från början.
- Levande visning av **Aktivt läge** och jämförelsefönstret **ℹ️ För- och nackdelar** under **Inställningar → Steam-konto (valfritt)**, plus en detaljerad jämförelsetabell i `README.md`.

### Ändrad
- Den första starten tvingar inte längre fram fliken Inställningar när ingen API-nyckel finns – biblioteket läses in direkt från den lokala Steam-klienten.

## [0.1.6] – 2026-12-13

### Tillagda
- Egen inställning **Spel samtidigt (1–32)** för prestationsläget (`achievements_max_parallel`, standard: **1**), helt oberoende av speltidsidlandets gräns för parallella spel.
- Den levande takt-förhandsvisningen, bekräftelsen och brickan **Körs nu** (`0 / 1` i prestationsvyn mot `0 / 30` i speltidsvyn) visar nu prestationslägets egen gräns.

## [0.1.5] – 2026-12-13

### Rättat
- Klick på **Starta** i översikten **🏆 Prestationer** startar nu prestationsläget direkt (i stället för att växla tillbaka till Speltid), och knappens text anpassar sig automatiskt (**▶ Starta (Speltid)** / **▶ Starta (Prestationer)**).
- En levande förhandsvisning i klartext tillagd under **Inställningar → Takt för prestationer**, så `Max. per spel (0 = alla)` mot `Fördröjning (s)` syns tydligt med en blick.
- Speltidsidlande med prestationer påslagna hoppar nu över att fråga statistik för spel utan öppna prestationer, och serverskyddade prestationer gör inte längre att spel aldrig blir klara.

## [0.1.4] – 2026-12-13

### Tillagda
- Komplett **prestationsöversikt** vid sidan av speltidsöversikten, med byte direkt på fliken Översikt (**⏱ Speltid** | **🏆 Prestationer**):
  - Visar varje titel i ditt bibliotek – spel som körs först, sedan spel med öppna prestationer (närmast 100 % först), klara spel (100 %), spel utan prestationer, undantagna och bortfiltrerade titlar – med `upplåsta / totalt`, förloppsstapel per spel och status.
  - En samlad förloppsstapel över alla räknade spel med prestationer visar både klara spel och totalt `upplåsta / totalt` prestationer.
  - Prestationsantal för hela biblioteket läses in automatiskt i bakgrunden via Steams gruppförfrågningar (`IPlayerService/GetTopAchievementsForGames/v1/`), och tabell och framsteg uppdateras i realtid för varje upplåst prestation.
- **Visa listan** anpassar sig nu till det aktiva översiktsläget (speltidskön, eller spel med öppna prestationer och hur många som är kvar).

### Ändrad
- **🏆 Bara prestationer** hoppar automatiskt över spel som redan har 100 % prestationer (och spel med 0 prestationer) utan att starta onödiga processer, prioriterar spel närmast 100 % och växlar översikten till **🏆 Prestationer**.

## [0.1.3] – 2026-12-13

### Tillagda
- Inställningar för prestationernas takt (både för **Bara prestationer** och speltidsidlande):
  - **Max. per spel** (`--achievements-max`, `0 = alla`): begränsar hur många prestationer som låses upp per spel i en körning. Spel med låsta prestationer kvar märks inte som klara i `achievements_done.json`, så nästa körning fortsätter rent.
  - **Fördröjning (s)** (`--achievements-delay`, `0 = direkt`): väntar ett ställbart antal sekunder mellan varje upplåst prestation och anropar `StoreStats()` efter varje enskild upplåsning, så Steam antecknar olika tidpunkter medan Stoppa fortfarande reagerar direkt.
- Valbar gemensam **Datamapp** i Inställningar (standard: `Documents\Steam Idle Automation` – delas av Setup, portabel `.exe` och körning från källkod), med byte mellan **Dokument (gemensam)**, **Bredvid programmet (portabelt)**, **AppData** och **Egen mapp…** med knapparna **Bläddra…** och **Öppna**. Befintliga filer `config.json` / `done.json` / `achievements_done.json` importeras automatiskt vid första starten utan att originalen raderas.

### Ändrad
- Fliken Inställningar går nu att rulla, så Spara och Återställ går att nå även på mindre skärmar eller med hög DPI-skalning i Windows.

## [0.1.2] – 2026-12-13

### Rättat
- Prestationer fungerar nu med kopior av `steam_api64.dll` från SDK 1.35–1.49 som inte exporterar `SteamAPI_SteamUserStats_v011` eller `SteamUserStats()`: programmet hämtar nu `ISteamUserStats` via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` med exakt den ABI-version som känns av ur DLL-filens exporter (vilket förhindrar felaktiga vtable-anrop).
- `load_stats()` väntar nu tills användarens prestationsläge verkligen har kommit från Steam (inte bara schemats antal), försöker `StoreStats()` en gång till efter att ha hanterat återanrop om det behövs, och hoppar över uråldriga DLL-filer före 1.24 utan platta prestationsexporter i den automatiska DLL-sökningen.

## [0.1.1] – 2026-12-13

### Rättat
- Releaseflödet för Windows kör nu snabbtesterna av programfilerna via `python packaging/build.py --smoke-test` (`subprocess.run`) i stället för PowerShell, så portabel `.exe` och Setup `.exe` laddas upp pålitligt till GitHub Releases.

## [0.1.0] – 2026-12-13

### Tillagda
- Läsare för den lokala Steam-klientens bibliotek (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` och `userdata/<id>/config/localconfig.vdf`): hittar gratislicenser, spel med lite eller ingen speltid och ägda appar och verktyg som Steams Web API utelämnar, tillsammans med deras verkliga lokala speltid och prestationsuppgifter.
- Färdiga Windows-program – ingen Python-installation behövs:
  - **Portabel** (`SteamIdleAutomation-v0.1.0-portable.exe`): en enda fristående `.exe` som sparar inställningar, framsteg och loggar bredvid sig själv.
  - **Installationsprogram** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup med startmenypost, valfri skrivbordsgenväg, avinstallation och prydlig lagring av användardata i `%APPDATA%\Steam Idle Automation`.
- Automatisk sökning efter `steam_api64.dll` i dina installerade Steam-spel (helst en modern 64-bitars DLL med prestationsstöd; en DLL som du själv lägger bredvid programmet går fortfarande först).
- Programikon (`assets/icon.ico`), lokalt byggskript (`packaging/build.py`) och automatiska Windows-releaser i GitHub Actions.

### Ändrad
- De paketerade programmen kör bakgrundsprocesser via `--worker` i stället för `python -m steam_idle.worker`.
- Bibliotekssammanfattningen i loggen räknar nu alla lokalt hittade appar och verktyg, inte bara de installerade.

## [0.0.9] – 2026-12-13

### Tillagda
- Fler källor: gratislicenser (`include_free_sub`), titlar som Valve ännu inte granskat, varje app, verktyg och programvara som är installerad i någon Steam-biblioteksmapp, och dina egna AppID.
- Filter i översikten: Spel, Gratis, Appar och verktyg, Egna AppID, plus sökning efter namn. Bara titlar som klarar filtren idlas.
- Knappen 🔄 Läs in igen; biblioteket läses in automatiskt när fönstret öppnas.

### Ändrad
- Översikten visar alltid hela biblioteket: typ, timmar (spelade / mål), framsteg i procent och status (körs, väntar, öppen, klar, undantagen, bortfiltrerad) för varje titel. Titlar som körs står först.
- Den samlade förloppsstapeln täcker nu hela biblioteket (undantagna och bortfiltrerade titlar räknas inte).

### Rättat
- Ett felmeddelande vid inläsning av biblioteket kunde krascha fönstret i stället för att visas.

## [0.0.8] – 2026-12-13

### Tillagda
- Knappen ”🏆 Bara prestationer”: låser upp alla prestationer i varje spel som har några, utan att idla speltid. Varje spel är öppet bara i några sekunder, upp till det inställda antalet samtidigt. Undantagslistan gäller fortfarande; spel utan prestationer hoppas över.
- Egen framstegsfil `achievements_done.json`; listan över klara visar upplåsta prestationer per spel, och loggen visar summan för körningen.
- Processens alternativ `--achievements-only`.

## [0.0.7] – 2026-12-13

### Ändrad
- ”Hoppa över spel över” är nu **målspeltiden**: varje spel körs bara tills det precis har passerat målet (+6 minuters marginal), t.ex. 12,5 h spelade och mål 13 h → körs 0,6 h. ”Timmar per spel” är nu den övre gränsen för en körning.
- Kön börjar med spelen närmast målet. Listan visar hur länge varje spel kommer att köras, och beräkningen av tid kvar använder varje spels egen körtid.
- Ett spel som klippts av den övre gränsen märks inte som klart, så nästa körning fortsätter det.

## [0.0.6] – 2026-12-13

### Tillagda
- Liveöversikt: tabell med spel som körs med status, körtid, tid kvar och en förloppsstapel; brickor för körs, väntar, klara och total tid kvar; samlad förloppsstapel; listorna ”På tur” och ”Klara i den här körningen”.
- Modernt mörkt utseende med flikar (Översikt, Inställningar, Logg).

### Ändrad
- Inställningarna är grupperade och förklarade; fältet för test-AppID är tydligt märkt som att det bara gäller knappen Testa, och översikten säger att Starta läser in hela biblioteket automatiskt.

## [0.0.5] – 2026-12-13

### Tillagda
- Grafiskt gränssnitt (`start.bat`): fält för API-nyckel (dold), SteamID64, timmar per spel, spel samtidigt, speltidsgräns, undantagslista, prestationer och språk; knapparna Testa, Visa listan, Starta, Stoppa och Återställ klarlistan; levande logg och statusrad.
- Biblioteket läses in via `IPlayerService/GetOwnedGames` inklusive spelade gratisspel, med tydliga meddelanden vid fel nyckel eller privat profil.
- Kö med upp till 32 parallella spel som hoppar över klara, undantagna och länge spelade spel; framsteg sparas i `done.json`, inställningar i `config.json`.
- Beräknad total längd i listvyn.
- Ren avslutning av alla spel vid Stoppa och när fönstret stängs.
- Loggfilerna `steam_idle.log` (gränssnitt) och `test_worker.log` (testskript).

## [0.0.4] – 2026-12-13

### Tillagda
- Bakgrundsprocessen `steam_idle.worker`: anmäler sig hos Steam under ett spels AppID via `steam_api64.dll` (ctypes), körs en inställd tid och avslutas rent.
- Stöd för olika SDK-versioner (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 och den gamla åtkomstfunktionen; valfri `RequestCurrentStats`).
- Valfri upplåsning av alla prestationer (`--achievements`, av som standard).
- Stopp via stoppfil, övervakning av huvudprocessen eller Ctrl+C.
- `test_worker.bat`: dubbelklickstest med AppID 480 (Spacewar) i 2 minuter.
- Automatiska tester med låtsade Steam-bibliotek och ett testflöde.

## [0.0.3] – 2026-12-13

### Rättat
- Releaseflödet hämtar nu koden med vanligt git, eftersom `actions/checkout` inte stöder SHA-256-arkiv.

## [0.0.2] – 2026-12-13

### Tillagda
- Projektets stomme: README, MIT-licens, `.gitignore`, ändringslogg.
- Automatiskt release- och paketflöde (GitHub Actions).
- Installationsguide och färdplan.
- Översättningar av README och ändringslogg till 16 språk (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Tillagda
- Första commit: arkivet med sin README.
