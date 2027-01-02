# Zoznam zmien – Steam Idle Automation (Aplikácia pre PC)

> 🌍 [English](../../CHANGELOG-Python.md) · Slovenčina

Verzia, ktorá tu chýba, neobsahuje pre tento program žiadne zmeny.

## [4.1.4] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Pridané – Demá zostávajú mimo a majú vlastné políčko
- **Aplikácie, nástroje a demá osobitne:** každé má teraz vlastné políčko všade, kde sa doteraz vyberali spolu. Demá sú na začiatku vypnuté, a keď ich niečo zapne, objaví sa malá poznámka.
- **Skutočná kontrola:** čo je demo, hovoria údaje samotného Steamu, nie názov. Kým sú demá vypnuté, žiadne nedostane herný čas, nech by sa spustilo akokoľvek. Čakajú aj tituly, ktoré Steam neurčí, a vidíte, koľko ich je.
- **Bezplatné balíky:** každý balík sa pred pridaním skontroluje, či neobsahuje demá.
- **Testy:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Opravené – Program už nezamŕza
- **Koniec zaseknutia:** od v4.0.0 mohli živý uzol a načítavanie obrázkov hier čakať navždy jeden na druhého. Okno zamrzlo, procesor bežal takmer na 100 % a mobilná aplikácia hlásila, že PC je offline. Teraz nečaká ani jeden na druhého.
- **Vypli ste preto uzol?** Môžete ho znova zapnúť.
- **Testy:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Pridané – Kúpiť chýbajúce karty: dokončite začaté sady a pozrite sa, čo to prinesie vašej úrovni Steamu
- **Dokončite, čo ste začali:** zoznam teraz ukazuje len to, čo ešte chýba do ďalšieho odznaku každej sady, takže z 22 kariet na sadu je hŕstka. Počet po zvolenú úroveň odznaku je vzdialený jedno ťuknutie.
- **Zoraďte si to po svojom:** najmenej chýbajúcich kariet, najlacnejšie, najviac hrané alebo podľa názvu, teraz aj v telefóne.
- **Čo to prinesie:** stránka povie, koľko odznakov a približne koľko peňazí treba na ďalšiu úroveň Steamu a koľko XP dajú všetky otvorené sady spolu. Kompletné sady a karty, ktoré ešte padajú zadarmo, sa rátajú zvlášť.
- **Testy:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Pridané – Živý uzol na prehľade
- **Jeden pohľad povie, čo beží:** každá bežiaca hra je svetelný bod, ktorý putuje po oceľových drôtoch, oranžový za hodiny a modrý za achievementy. Zelený bod je na ceste, kým sa pridávajú bezplatné balíky. Kým niečo beží, kolíše sa v priestore aj samotný uzol; keď nebeží nič, stojí ako studená oceľ a nespotrebúva žiadny výkon.
- **Novinky ako svetlo:** každý nový achievement pošle celým uzlom raz modrý prstenec svetla, každý nový bezplatný balík zelený.
- **Je to na vás:** v nastaveniach pod „Dizajn“ sa uzol môže hýbať, stáť alebo byť vypnutý. V malom okne sa presťahuje do dlaždice „Práve beží“, takže zoznam nepríde o žiadny riadok.
- **Testy:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Opravené – Kúpiť chýbajúce karty: PC číta ceny každej sady
- **Všetky, nielen prvých desať:** PC teraz postupne číta ceny všetkých vyhovujúcich sád, či je telefón otvorený, alebo nie. Pýta sa dosť pomaly pre Steam, takže dlhý zoznam trvá niekoľko hodín, a po reštarte pokračuje tam, kde prestal.
- **Stará cena zostáva viditeľná, aj s dátumom:** predtým po šiestich hodinách zmizla a vrátila sa ako „cena neznáma“. Košík sa ani teraz nikdy neplní starými cenami; PC sa najprv znova opýta Steamu.
- **Vidíte, ako ďaleko to je:** PC aj telefón ukazujú napríklad „120 z 507“ a povedia, prečo cena ešte chýba.
- **Testy:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Opravené – Okno zostane na dosah, keď sa monitory vypínajú a zapínajú
- **Späť na svojom mieste:** keď sa monitory vypnú alebo zapnú, Windows okno porozhadzuje. Asi tri sekundy po upokojení ho program vráti tam, kde bolo, na ten istý monitor.
- **Záhlavie okna zostane na obrazovke:** niektoré stránky robili okno vyšším než monitor a to rástlo nahor, až kým na záhlavie nikto nedočiahol. To už žiadna stránka nedokáže.
- **Podržané F11 sa počíta raz:** predtým sa až 31-krát za sekundu prepínalo medzi celou obrazovkou a oknom a panel úloh blikal spolu s ním.
- **Testy:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Pridané – Vrátilo sa dvanásť drobností zo starého okna
- **Opýta sa skôr, než to zabolí:** „Zmazať prihlasovací profil“ sa teraz najprv opýta. A ak mažete katalóg Steamu, otázka vopred povie, že jeho nové načítanie trvá asi pol hodiny.
- **Ozve sa:** ak sa nastavenia nedajú uložiť, správa zostane, kým sa to nepodarí, a program to skúša každú minútu znova. Protokol teraz hovorí, kedy beh prejde do pohotovosti a prečo spustenie ešte čaká na ceny alebo časy prejdenia.
- **Bezplatné balíky:** vypnite „Používať hľadanie v obchode Steam“ v časti „Druhy“ a spracuje sa len váš vložený zoznam zo SteamDB. Pod zoznamom vidíte, ktoré riadky sú práve na obrazovke.
- **Vysvetlivky a kláves:** pomocné texty sú späť na tlačidlách spustenia, pri zálohách, v Hľadaní v obchode a nad ikonou vedľa hodín. Kláves Delete vyberie hru z playlistu a protokol zasa zapisuje viac zmien.
- **Testy:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Pridané – Sami určíte, koľko náhodných balíkov sa skontroluje po odmietnutí
- **Náhodné balíky na kontrolu po odmietnutí:** po odmietnutí rozhoduje 1, 2, 3, 5 alebo 10 náhodných balíkov, alebo toľko, koľko treba, kým jeden neprejde. Začína sa na 2. Nájdete to v časti Nastavenia › Bezplatné balíky.
- **Jeden prepínač namiesto troch:** „Kým jeden neprejde“ skúša ďalej aj počas pauzy, v čoraz dlhších odstupoch od 1 do 10 minút a vždy s iným balíkom. Nahrádza starý test počas čakania, jeho interval aj automatické preskočenie po neúspechoch.
- **Testy:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Opravené – Jeden odmietnutý balík už nezdržiava všetky ostatné bezplatné balíky
- **Front sa zasa hýbe:** keď Steam odmietol balík, program sa druhýkrát opýtal na dôvod, skončil na prihlasovacej stránke a považoval to za limit aktivácií Steamu. Teraz platí prvá odpoveď Steamu. Po odmietnutí rozhodnú dva náhodné balíky: ak jeden prejde, vypadne len odmietnutý balík; ak nie, program sa pozastaví. Každá kontrola vyberie iné.
- **Vlastné slová Steamu sú späť:** balík ukazuje, čo Steam naozaj povedal. Ak chýba základný produkt, balík sa hneď presunie do „Preskočené“, bez pauzy.
- **Testy:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Opravené – Celá obrazovka má viditeľný východ a druhé spustenie neotvorí druhý program
- **Dvere s kľučkou:** po F11 tlačidlo maximalizácie len prepínalo medzi celou obrazovkou a maximalizovaným oknom. Teraz je v záhlaví „Opustiť celú obrazovku“. Von vedie aj Esc, dvojklik, tlačidlo maximalizácie a potiahnutie záhlavia, späť na predchádzajúcu veľkosť.
- **Jeden stačí:** ak program už beží, ďalšie spustenie vytiahne dopredu jeho okno, namiesto toho, aby otvorilo druhý program, ktorý tie isté hry spustí ešte raz. Ak sa práve zatvára, nový počká. Protokol teraz povie, kto ho spustil a ako sa okno mení.
- **Koniec zmenšovania:** okno zatvorené v maximalizovanom stave strácalo pri každom spustení asi 16 pixelov. Teraz si veľkosť drží.
- **Testy:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Zmenené – Každý zoznam vyplní okno, nech je akokoľvek veľké
- **Koniec mŕtveho miesta:** každý veľký zoznam teraz siaha až po spodný okraj, v hernom čase, achievementoch, bezplatných balíkoch aj na všetkých ostatných stránkach, pri každej veľkosti okna. Doteraz výšku ostatným určovala najplnšia stránka a pod nimi ležala ladom zem.
- **Priblíženie zostáva vnútri:** väčšie alebo menšie mení len riadky, text a obrázky. Rám zoznamu sa nehýbe. Riadky sa naďalej nikdy nerežú napoly.
- **O tri možnosti menej:** rovnaká výška, ktoré zoznamy ju zdieľajú, a pevný počet riadkov sú preč. Staré hodnoty vo vašich nastaveniach už nič nerobia.
- **Testy:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Opravené – Tiché aktualizácie nechajú odkaz na ploche a nepodarený inštalátor to povie
- **Vaša plocha zostane, aká je:** keď inštalátor pre Windows beží bez okna, napríklad zo skriptu alebo správcu balíkov, aktualizácia už nezmaže odkaz na ploche. Ten, ktorý ste zmazali sami, sa ani nevráti. Aktualizácie priamo z programu túto chybu nikdy nemali.
- **Zlyhanie sa volá zlyhanie:** ak sa inštalácia nepodarí, inštalátor pre Windows bez okna teraz skončí s chybovým kódom, namiesto toho, aby hlásil úspech. Okno inštalátora v Linuxe robí to isté.

- **Testy:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Pridané – Kocka písma: iné písmo každých pár minút, hodín, dní, týždňov alebo mesiacov
- **Prekvapenie podľa plánu:** s voľbou „Náhodne meniť písmo“ v časti „Písma“ si okno vyžrebuje nové písmo každých 20 minút, každé 3 dni alebo raz za mesiac, ako chcete. Je to vypnuté, kým to nezapnete.
- **Vaše pravidlá:** zvoľte, ktoré písma sa zúčastnia (pribalené, obľúbené, tie na tomto PC alebo všetky), ktoré druhy a či sa mení všetko, len nadpisy, alebo každá časť zvlášť. Žiadne písmo nepríde druhý raz, kým sa nevystriedajú všetky.
- **Cesta späť je vždy:** „Vrátiť moje písmo“ v ozname, v ponuke ikony vedľa hodín alebo Ctrl+Shift+F hneď vráti vaše vlastné písmo. Tieto tlačidlá sú vždy napísané obvyklým písmom, aj keď kocka vybrala hieroglyfy.
- **Neprekáža:** zúčastnia sa len písma, ktoré vedia písať vaším jazykom, z internetu sa nič nenačítava a zmena počká, kým píšete, posúvate alebo odpovedáte na otázku. Idlovanie si z toho nič nevšimne.
- **Vyskúšajte písma na vlastnom texte:** v časti „Písma“ sa váš skúšobný text dá ukázať v každom riadku zoznamu („Aj v zozname“), s hotovými ukážkami písmen a dvojníkov ako 0 a O. Najlepšie si označte hviezdičkou.
- **Vlastné stránky:** nastavenia teraz končia časťou „Písma“ a pod ňou „Jazyky“. Jazyky sa načítajú a odstránia priamo tam, bez ďalšieho okna, a nárečia dostanú vlastný zoznam.

- **Testy:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Pridané – Jazyky a písma žijú len vo svojich priečinkoch
- **Vložte a je to tu:** dajte súbor jazyka do `languages` alebo písmo do `fonts` a po ďalšom spustení si ho môžete zvoliť. Zmažte ho a je preč. Nič iné netreba meniť.
- **Chýbať nie je dráma:** čo je poškodené alebo tu nie je, sa bez slova preskočí, poznámku si urobí len protokol. Ak chýba zvolený jazyk, program hovorí po anglicky, inak ktorýmkoľvek jazykom, ktorý nájde; ak chýba písmo, vezme štandardné. Spustí sa, aj keď sú oba priečinky prázdne.
- **Každý súbor hovorí za seba:** súbor jazyka sám povie svoj názov, smer písania aj formát čísel. Centrálny zoznam je preč, takže jeden súbor nemôže podraziť ostatné.
- **Vaše vlastné súbory zostanú:** inštalátor, aktualizácie ani načítanie sa ich nedotknú. Ak ste zmenili súbor jazyka z programu, vaša verzia sa odloží do priečinka s údajmi, skôr než ju aktualizácia nahradí.
- **Rovno do priečinka:** „Spravovať jazyky“ má nové tlačidlo „Otvoriť priečinok“. Jazyky sú teraz v abecednom poradí, s angličtinou na začiatku.

- **Testy:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Pridané – Rozšírenie prehliadača: trhové hodnoty na stránkach Steamu
- **Akú má čo hodnotu:** v hľadaní na trhu aj vo vašom inventári ukazuje malá značka pri každom predmete, koľko by ste zaň dostali po poplatkoch a koľko ich máte. Hodnoty pochádzajú z toho, čo program už vie, takže plná stránka nestojí Steam ani jednu otázku. „≈“ označuje hrubú hodnotu zo zoznamu celého trhu.
- **Predmet, ktorého stránka je otvorená:** cena, čo dostanete po poplatkoch, koľko ich vlastníte, zmena za 30 dní a za rok, rozpätie posledného roka a predaje za posledných 24 hodín.
- **Váš inventár:** stránka inventára ukazuje, koľko máte predmetov a koľko vynesú po poplatkoch.
- **Odznaky:** na stránke odznaku kliknutie zistí, koľko stoja chýbajúce karty pre ďalšiu a pre najvyššiu úroveň. Ďalšie tlačidlo otvorí nákupnú stránku samotného Steamu s týmito kartami.
- **Len pozerá:** rozšírenie nikdy nič nekupuje, nepredáva ani nepotvrdzuje, to robíte na Steame vy. Každá časť sa dá vypnúť a vy zvolíte, ktorú sumu značky ukazujú a od akej sumy sa objavia.

- **Testy:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Opravené – Jazyky zostanú, odpojené mody sa nestratia, programy sa spúšťajú spoľahlivo
- **Poškodený súbor jazyka ustúpi:** program potom vezme ďalší dobrý, namiesto toho, aby ukazoval medzery. Jedno nepodarené sťahovanie už nezdrží ostatné, chyba sa ohlási raz, a nie znova a znova, a odstránenie jazyka, ktorý je na obrazovke, už nezhodí okno.
- **„Programy pre vaše hry“ sa nezaseknú:** jeden program, ktorý sa nechce spustiť, už nezastaví ostatné a ten, ktorý sa práve zatvára, sa pre ďalšiu hru spustí znova. Vymazaná história zostane vymazaná. V Linuxe sa spúšťajú aj odkazy a jednoduché skripty.
- **Odpojený disk nie je zmiznutie:** „Mody z Workshopu“ už nehlásia vaše mody ako preč len preto, že chýba disk. Jeden mod, ktorý sa nezmestí alebo sa nedá prečítať, už neukončí kopírovanie zvyšku.
- **„Písma“ nič nezabudnú:** písma s apostrofom v názve fungujú, písmo na odpojenom disku zostane vybraté a plný disk vás už nepripraví o zoznam načítaných písiem.
- **Používaný súbor je len používaný:** ak „Hromada hanby“, „Herný denník“, „Sťahovanie v Steame“ alebo história hrania chvíľu nevedia prečítať svoj súbor, už ho nenahradia staršou zálohou. Vo Windows okno menej často čaká, kým sa niečo ukladá.

- **Testy:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Pridané – Vyberte si písmo: 60 pribalených, vyše 1 800 ďalších na požiadanie
- **Každá časť vlastné písmo:** v časti „Vzhľad“ → „Písma“ zvolíte, čím sa píše text, nadpisy, zoznamy a kód. Okno sa zmení hneď a jedno kliknutie vráti obvyklé písmo.
- **Zoznam, ktorý zvládne tisíce:** každý názov je napísaný vlastným písmom, ešte skôr než ho načítate. Hľadajte a filtrujte podľa druhu, pôvodu a sústavy písma a vyskúšajte vlastnú vetu v ľubovoľnej veľkosti.
- **Načítajte len to, čo sa vám páči:** s programom prichádza 60 rodín písma. Vyše 1 800 bezplatných z Google Fonts sa dá načítať po jednej cez „Načítať“, vždy skontrolované a s licenciou.
- **Vlastná zbierka:** cez „Vlastné priečinky“ ukážete programu svoje priečinky s písmami. Len sa čítajú, nič sa v nich nemení ani nekopíruje.
- **Žiadne prázdne štvorčeky:** čo písmo napísať nevie, napríklad arabčinu, hindčinu alebo japončinu, napíše iné vhodné. Pre 19 sústav písma sú pribalené malé písma Noto, ak váš systém žiadne nemá.

- **Testy:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Opravené – Poznámky sa nikdy neprepíšu a žiadny launcher nepríde o svoje hry
- **Nikto neprepíše vašu poznámku:** skôr než „Poznámky o hrách“ uložia, pozrú sa, čo je medzitým v súbore. Ak poznámku medzičasom zmenil iný PC alebo váš telefón, program to povie a váš text zostane v okne.
- **Zatvorené znamená uložené:** okno poznámky sa zatvorí, až keď je naozaj uložená. Súbor, ktorý sa práve používa, ani iný účet Steam vás už nepripravia o text a ten nikdy neskončí pri nesprávnom účte.
- **Pripomienky počítajú poriadne:** režim spánku ani zmenené hodiny už nepokazia herný čas a poznámka, ktorú ste prepísali, sa ukáže znova.
- **Jeden poškodený súbor nezastaví nikoho:** ak má launcher súbor, ktorý sa nedá prečítať, „Hry z iných obchodov“ aj tak ukážu všetko z jeho ostatných súborov a zvyšok si nechajú z minula. Doteraz mohli chýbať všetky hry takého launchera.
- **Novinka je len to, čo je nové:** launcher čítaný prvý raz, iný spôsob porovnávania ani druhý PC s tým istým priečinkom už neprinesú správy o hrách, ktoré máte roky.
- **Skryté zostáva skryté:** skrytá hra sa už neobjaví v časti „Hry z iných obchodov“, keď pochádza len z rodinnej knižnice alebo keď sa vaša knižnica ešte načítava. Hodiny majú desatinné miesto, takže pol hodiny už nie je „0 h“.

- **Testy:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Opravené – Steam Cloud sa naozaj kopíruje a počty hráčov vedia, čo je obvyklé
- **Kópie naozaj prichádzajú samy:** kto každých pár dní otvoril „Uložené hry v Steam Cloude“, automatické kopírovanie tým stále odsúval. A po chybe, zastavení alebo ukončení programu teraz pokračuje o pár hodín alebo pri ďalšom spustení, nie až o dni neskôr.
- **Jedna pokazená stránka nezastaví nikoho:** ak Steam nevie ukázať súbory jednej hry, všetky ostatné sa aj tak skopírujú. A ak Steam svoju stránku prerobí, program už netvrdí, že má úplnú kópiu.
- **Dva účty, dva priečinky:** ak dva účty na jednom PC vlastnia rovnakú hru, každý dostane vlastný priečinok. Doteraz mohol jeden vytlačiť uložené hry druhého zo starších verzií.
- **Zvláštne názvy, hlboké priečinky:** súbory s mäkčeňmi či medzerami v adrese dorazia, rovnako ako veľmi dlhé cesty vo Windows.
- **Žiadne nekonečné čakanie:** sieťový disk, ktorý nikdy neodpovie, už nedrží PC zapnutý. A hra, ktorú otvoríte, kým sa Steamu ešte pýtame, teraz ukáže svoje súbory namiesto prázdneho zoznamu.
- **„Počty hráčov“ sa učia, aj keď sa pozerajú zriedka:** pri pohľade raz za päť dní alebo redšie sa obvyklý počet nikdy nezistil. Hry bez odpovede už nezdržujú všetky ostatné a hra, ktorá sa prebudí z nuly, je úplne hore.
- **Vypnuté znamená vypnuté:** ak „Počty hráčov“ vypnete počas pohľadu, skončí sa hneď. Veľké knižnice už pri ukladaní nezastavia okno a pri ukončení sa nič nestratí.

- **Testy:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Opravené – Možnosti spustenia zostanú celé, heslá skryté a žiadne DLC sa nevynechá
- **Heslá zostávajú na PC:** „Možnosti spustenia“ ich teraz pred telefónom skryjú, aj keď sú v jednoduchých úvodzovkách, za bodkočiarkou alebo vo webovej adrese.
- **Pridanie pridá len to, čo chýba:** šablóna s `-novid -nojoy` už nevloží `-novid` druhý raz. Premenné ako `PROTON_LOG=1` zostanú úplne vpredu, inak by sa hra nespustila.
- **Nič sa nezmaže omylom:** ak upravujete viac hier s rôznymi možnosťami spustenia a na prázdnom riadku stlačíte OK, všetky zostanú, aké sú. Odobratie niečoho sa už nedotkne hier, ktoré to nikdy nemali.
- **Hneď pripravené:** možnosti spustenia sa otvoria aj pred načítaním vašej knižnice. Čo zmeníte v samotnom Steame, si program všimne, aj kým iná zmena ešte čaká.
- **„DLC vašich hier“ na serveri:** bez okna stránka vždy tvrdila, že niet spojenia so Steamom. Teraz aj tam ukazuje vaše DLC.
- **Počíta sa každé DLC:** hry s viac než 500 DLC sa odrezávali, Train Simulator ich má takmer 900. A pri tisíckach zliav okno už nestojí celé sekundy.
- **Žiadny falošný poplach:** ak zmeníte krajinu obchodu, už sa každé DLC nehlási ako nová zľava. Možnosť, ktorú zmeníte počas pohľadu, sa už nezabudne.

- **Testy:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Opravené – Idlovanie sa po sťahovaní vždy vráti a „Zastaviť všetko“ dosiahne na každú otázku pre Steam
- **Uvoľnenie miesta sa vždy skončí:** ak priečinok Steamu prestal odpovedať, napríklad vypnutý sieťový disk, idlovanie mohlo zostať pozastavené natrvalo. Teraz vždy platí najdlhší čas, ktorý ste nastavili.
- **„Sťahovanie v Steame“ prehliadne menej:** malá aktualizácia, ktorá sa začala aj skončila medzi dvoma pohľadmi, sa teraz v zozname objaví. Ignorované hry sa naďalej počítajú, keď program zisťuje, či má Steam prácu, a vrátené hodiny už nemýlia rýchlosť.
- **Možnosti platia hneď:** vypnutie sledovania ukončí aj uvoľňovanie miesta a už nedrží PC hore. Ako dlho sa zoznam uchováva, platí okamžite a „Pozrieť sa teraz“ ukáže výsledok, aj keď je sledovanie vypnuté.
- **„Zastaviť všetko“ dosiahne všade:** teraz zastaví aj otázky pre „Už sa nepredávajú“. Zmena inej možnosti už znova nespustí tie pre vašu úroveň Steam. Kým prepínate účty alebo ste offline, obchod má pokoj.
- **„Už sa nepredávajú“ sa pýta menej:** ak obchod niektorú hru v odpovedi vynechá, opýta sa na ňu znova najskôr o hodinu namiesto každých 30 sekúnd. Obchod, ktorý pozná len pár vašich hier, sa už nepovažuje za zmenený.
- **Poznámky zostanú:** ak hra na chvíľu chýba vo vašej knižnici, deň, keď zmizla z obchodu, sa uchová 90 dní.

- **Testy:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Opravené – „Vitrína trofejí“ sa naplní aj bez režimu achievementov a „Hromada hanby“ pozná vaše skutočné tempo
- **„Vitrína trofejí“ už nezostane prázdna:** poznala len hry, ktorých achievementy predtým spočítal režim achievementov. Teraz sa pýta na každú hru a na hry, ktoré ste hrali nedávno, pri každom pohľade znova.
- **Počíta sa aj ten prvý:** prvý achievement hry aj všetko v hre, ktorú ste práve začali, sa teraz objaví medzi najnovšími aj v správach. Predtým len pri hrách, ktoré už nejaký mali.
- **Menej falošných poplachov:** jediná hra, o ktorej Steam nič nepovie, už nevyvolá dojem, že váš profil je súkromný. Prázdna knižnica už vitrínu nevyprázdni a hra s päťdesiatimi achievementmi na 0,0 % už neskryje svoje ostatné.
- **„Zastaviť všetko“ platí:** zmena možnosti už znova nespustí otázky pre Steam. Čo sa prečítalo pred zastavením, sa ešte ohlási.
- **„Hromada hanby“ drží účty oddelene:** ak zmeníte SteamID, kým sa zoznam číta, hodiny jedného účtu už neskončia v poznámkach druhého.
- **Pravdivejšie tempo:** pre „Hromada hanby“ sa teraz počíta aj to, čo ste hrali na Steam Decku alebo inom PC. Novo zahrnuté hry dostanú čas prejdenia hneď a čas, ktorý napíšete počas čítania zoznamu, sa už nestratí.

- **Testy:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Opravené – „Uvoľniť miesto“ a „Herný denník“ hovoria to isté a nič nezmizne bez otázky
- **Všade rovnaké skutočné hodiny:** „Uvoľniť miesto“, „Herný denník“ a „Čo si dnes zahrám?“ teraz odpočítavajú idlovanie rovnako. Hra, ktorá idlovala od načítania knižnice, mala predtým primálo skutočných hodín alebo vyzerala ako práve hraná.
- **Najprv hraná, potom idlovaná:** Steam si pamätá len posledný dátum. „Uvoľniť miesto“ sa teraz pýta denníka, kedy ste naozaj hrali, takže sa takáto hra už nenavrhuje ako nedotknutá.
- **Vždy najprv otázka:** oba zoznamy nainštalovaných hier sa teraz opýtajú, skôr než niečo pošlú Steamu, aj keď existuje záloha. Neúplná záloha uložených hier sa už za zálohu nepočíta. Steam sa potom ešte opýta sám.
- **„Zastaviť všetko“ platí:** otvorená stránka v telefóne už čítanie hneď znova nespustí. Zoznam starší než desať minút sa pri pohľade naň prečíta znova a knižnica, ktorú Steam pozná pod dvoma názvami, sa počíta raz.
- **Denník** nájde váš účet, aj keď sa zistí až neskôr, príliš staré relácie hneď zahodí a naplní sa, hneď ako je knižnica načítaná.
- **Telefóny:** telefón, ktorý nesmie vidieť niektorú stránku, už nemôže stláčať ani jej tlačidlá. Platí to pre „Uvoľniť miesto“, „Herný denník“, uložené hry, snímky obrazovky, úroveň Steam, kontrolu Steamu, ceny aj zoznam želaní.

- **Testy:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Opravené – Bezpečnejšie kópie snímok obrazovky a šetrnejšia kontrola Steamu
- **Nikdy sa nič nenahradí:** kópia sa zapíše vedľa svojho miesta, porovná s originálom a až potom dostane názov. Ak tam iný program v tej istej chvíli uloží súbor s rovnakým názvom, zostanú oba.
- **Jeden zlý obrázok nezastaví nič:** snímka, ktorá sa nedá prečítať, ani hra, ktorej priečinok odmieta súbory, už nezdržia obrázky ostatných hier. Plný disk sa teraz uvedie ako dôvod.
- **Priečinok:** „Skopírovať chýbajúce znova“ sa najprv presvedčí, že je priečinok dostupný, skôr než niečo zabudne. Priečinok vnútri priečinka Steamu sa spozná, aj keď má iný názov, napríklad cez odkaz.
- **Kontrola Steamu sa pýta šetrne:** medzi každými dvoma otázkami je prestávka. Ak Steam povie, že je to priveľa, táto adresa má 15 minút pokoj, aj keď kontrolu spustíte ručne.
- **Druhý pohľad** sa pýta len na to, čo bolo sporné, nie na všetko znova. Otázka zastavená na polceste sa už nepočíta ako „Steam niečo zmenil“.
- **„Zastaviť všetko“** nechá kontrolu Steamu zastavenú, aj keď hneď potom zmeníte niektorú jej možnosť.

- **Testy:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Opravené – Uložené hry, ktoré zostanú v bezpečí
- **Skontrolované, skôr než sa to počíta:** každá dokončená záloha sa pred uchovaním znova prečíta. Prázdna alebo poškodená už neprejde ako záloha a súbory, ktoré sa nedali prečítať, sa pomenujú.
- **Obnovenie je všetko alebo nič:** najprv sa skontroluje záloha a vaše uložené hry sa nahradia, až keď je pripravený každý súbor. Plný disk vás už nenechá s polovicou uloženej hry.
- **Upratovanie:** práve urobená záloha zostane vždy, neúplné zálohy už nevytlačia úplné a dva účty Steam na jednom PC si už nevytláčajú zálohy navzájom.
- **Vypínanie a sťahovanie:** PC zaspí alebo sa vypne, až keď je hra, ktorú ste práve hrali, zálohovaná, a kým je priečinok záloh na ceste na iné miesto, nové zálohy čakajú.
- **„Zastaviť všetko“** teraz ukončí aj zálohu, ktorú ste spustili ručne, po hre, pri ktorej práve je. Zastavený pohľad na vašu úroveň Steam sa už o pol minúty nespustí znova.
- **Želané ceny:** hlásia sa aj hry, ktoré sa rozdávajú zadarmo, želanie zadané pred prvou cenou si hodnotu nechá a po zmene krajiny sa o ponukách dozviete znova. Dlhé zoznamy želaní dostanú najnižšiu cenu pre každú hru.
- **Úroveň Steam:** ak je na webe Steamu prihlásený iný účet, jeho karty sa už nemiešajú s vašou úrovňou.

- **Testy:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Opravené – Zastavené zostane zastavené
- **Strážca kariet:** hry, ktoré ste zastavili ručne alebo cez „Zastaviť všetko“, teraz naozaj odpočívajú, kým neprídu ďalšie karty. Predtým ich strážca mohol hneď spustiť znova.
- **„Zastaviť všetko“ a ukončenie** teraz ukončia aj kontrolu stratených 100 % a čítanie zaplatených cien. Prerušený pohľad sa neskôr dobehne, namiesto toho, aby sa rátal ako hotový, a správa o lehote na vrátenie sa už nestratí.
- **Zmena účtu Steam:** zaplatené ceny a otvorené karty jedného účtu sa už neobjavia v druhom a váš stav pre priateľov sa vráti, skôr než sa Steam zatvorí.
- **Ochrana vrátenia peňazí:** ak strážca kariet po zmene účtu pokračuje, naďalej nechá na pokoji hry, ktoré môžete vrátiť.
- **Úprimná správa:** ak strážca kariet niektoré hry vynechal, už netvrdí, že sú pozbierané všetky karty.

- **Testy:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Opravené – Predaj sa už neprerušuje
- **Predaj inventára:** kým sa vaše veci ponúkajú, PC zostane zapnutý, aktualizácie čakajú a ukončenie sa najprv opýta. Pred zmenou účtu Steam sa predaj riadne ukončí.
- **Zostávajúci čas predaja:** stojí, kým predaj pozastavíte alebo musíte najprv potvrdiť ponuky. Predtým bežal ďalej.
- **Skryté hry zostávajú mimo správ:** novinky ani stratených 100 % ich už neuvádzajú a čísla na tlačidlách súhlasia so zoznamami.
- **Achievementy priateľov:** priatelia, ktorí skrývajú svoje hodiny, sa opäť čítajú celí, takže sa nové achievementy objavia. Prázdna odpoveď Steamu sa už nepočíta ako „bez achievementov“.
- **Novinky:** starý príspevok sa dá vrátiť medzi neprečítané, aj pri tisíckach príspevkov.

- **Testy:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Opravené – Zoznam zmien opäť ukazuje správne texty
- **Po prechode zo starej 5.x:** okno zoznamu zmien ukazovalo texty starších verzií, ktoré mali kedysi rovnaké číslo. Program si takéto zvyšky teraz všimne sám a načíta správne texty. Ani automatické aktualizácie už pre zabudnutú poznámku nezostanú vypnuté.
- **Poznámka „zobrazené v angličtine“** sa teraz objaví len pri verziách, kde je niečo naozaj po anglicky.
- **Nové tlačidlo „Zmazať a vytvoriť nanovo“** pod zoznamom verzií: zmaže len uložené texty zoznamu zmien a načíta ich znova. Nastavení ani herných časov sa nedotkne a bez internetu staré texty zostanú.
- **Testy:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Pridané – Rozšírenie prehliadača: cena a najnižšia cena na stránkach obchodu
- **Cena a najnižšia cena:** na stránke hry v obchode, ktorú ešte nemáte, pole ukazuje dnešnú cenu, najnižšiu cenu v histórii s jej dňom a aký je medzi nimi rozdiel. Pri najnižšej cene zozelenie. Treba na to váš vlastný bezplatný kľúč IsThereAnyDeal v nastaveniach cien programu.
- **Bez kľúča:** pole ukazuje najnižšiu cenu, ktorú videl sám program, a odkedy sa pozerá. Netvrdí, že bola najnižšia v histórii.
- **Dá sa nastaviť:** vypnite to v programe alebo v rozšírení, ukazujte to aj pri hrách, ktoré máte, a zvoľte, ako blízko k najnižšej cene pole zozelenie.
- **Meny:** ceny v zlotých, frankoch, kanadských dolároch a mnohých ďalších sa teraz spoznajú správne, namiesto toho, aby sa považovali za eurá či americké doláre.
- **Testy:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Opravené – Plány herného času sa už nezaseknú
- **Bloky s „ako je v playliste“:** ak mal playlist za cieľ cenu za hodinu alebo prejdenie hry, blok čakal večne a nič sa nespustilo. Teraz beží a nastavenia ukazujú zodpovedajúce možnosti.
- **Nový cieľ platí pre každú hru:** po zvýšení hodín, prepnutí plánu alebo novom hode kockou zostávali už dokončené hry „Hotovo“. Teraz pokračujú až k novému cieľu.
- **Staršie aplikácie v telefóne a príkazový riadok:** zmena hodín zmení len hodiny. Predtým mohla z bloku urobiť iný druh.
- **Bez okna (server):** plán z telefónu s cenou ako cieľom teraz ceny načíta hneď.
- **Kalkulačka dobiehania:** prijímajú sa aj odkazy Steamu, v ktorých je „=“.

- **Testy:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Bezpečnosť – Bezpečnostné nálezy preverené a medzery zatvorené
- **Priečinky (Linux):** relatívna cesta v `XDG_CONFIG_HOME` alebo `XDG_DATA_HOME` sa teraz ignoruje, ako hovorí štandard. Predtým mohli nastavenia aj kľúč skončiť v hocijakom priečinku, z ktorého sa program spustil.
- **Cesty zvonku:** priečinky zo systémových premenných, priečinok Steamu aj knižnica Steamu teraz prechádzajú jednou spoločnou kontrolou, ktorá prijme len úplné cesty. Vaše údaje zostávajú tam, kde sú.
- **Prihlasovací prehliadač (Linux, macOS):** pred prihlásením sa zatvorí len zabudnutý prihlasovací prehliadač tohto programu. Predtým to mohlo postihnúť aj iný program s podobnou cestou v príkaze.
- **AppImage:** príkazový riadok sa znova spúšťa len zo skutočného súboru `.AppImage`.
- **Plugin pre Steam Deck:** dve hlásené medzery v zostavovacom nástroji sú zatvorené. Samotný plugin sa nezmenil.

- **Testy:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Pridané – Rovnako veľké zoznamy v každom režime a len celé riadky
- **Jedna veľkosť:** zoznamy herného času, achievementov a bezplatných balíkov majú teraz presne rovnakú výšku, takže pri prepínaní nič neposkočí. Ak chcete, platí to pre všetky stránky s veľkým zoznamom.
- **Priblíženie, ktoré zaskočí:** každý krok ukáže presne o jeden riadok viac alebo menej a riadky zoznam vyplnia. Dole sa už žiadny riadok nereže napoly, nech je okno akokoľvek veľké.
- **Riadok po riadku:** posúvanie sa vždy zastaví na celom riadku, teraz aj po potiahnutí posuvníka. Aj koniec zoznamu je celý riadok.
- **Nastavuje sa na jednom mieste:** *Nastavenia → Vzhľad → Veľkosť zoznamov a celé riadky*. Tam zvolíte aj pevný počet riadkov pre všetky režimy, riadky na krok priblíženia a riadky na jedno cvaknutie kolieska.
- **Testy:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Zmenené – Lovec rebríčkov: miesta a hodiny v jednom zozname a karty s číslami hore
- **Jeden zoznam namiesto dvoch:** ďalšie miesta aj ciele v hodinách sú v jednom zozname, zoradené podľa hodín. Každý riadok ukazuje miesto aj hodiny vedľa seba. Pri cieli ako 20 000 h tak vidíte aj to, na ktoré miesto vedie (≈ = odhad).
- **Ľahšie sa číta naprieč:** každý druhý riadok je tieňovaný a riadok pod myšou vynikne. *Nastavenia → Lovec rebríčkov → Tieňovať zoznam miest a cieľov* ponúka riadky, stĺpce, oboje alebo nič.
- **Najprv prehľad:** karty s počtom titulov, celkovým herným časom, hodnotou účtu a achievementmi sú teraz nad lovcom rebríčkov. Dá sa to vypnúť (*Ukazovať karty s číslami nad lovcom rebríčkov*).
- **Lepší odhad:** rýchle či pomalé stúpanie už neskresľuje miesta blízko prvej stovky a každý riadok používa tempo uvedené nad zoznamom.
- **Testy:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Pridané – Sprievodca nastavením: krok za krokom najdôležitejšími nastaveniami
- **Pri prvom spustení** sa pýta vždy jednu otázku, v deviatich krátkych krokoch: jazyk, účet Steam, herný čas, vzhľad, telefón, AI, obrázky a čo urobí zatvorenie okna. Dobré návrhy sú už vybraté alebo označené „odporúčané“.
- **Nič nie je povinné:** „Preskočiť“ ho kedykoľvek zatvorí a všetko sa dá neskôr zmeniť v nastaveniach. Kto program už používa, toho neobťažuje. Kedykoľvek ho znova nájdete v nastaveniach v časti „Všeobecné“.
- **Arabčina:** krúžky volieb sú teraz vpravo a ich text sa už neodrezáva.
- **Testy:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Zmenené – Ovládanie z telefónu: všetko na jednej prehľadnej stránke, s jedným QR kódom
- **Tri kroky zhora nadol:** zapnúť, zvoliť, kde chcete telefón používať, spárovať ho. Vaše spárované telefóny sú hneď pod tým. Všetko zriedkavé je zaradené v časti „Rozšírené“.
- **„Len doma“ alebo „Doma aj na cestách“:** Cloudflare už nie je druhý svet vedľa vašej Wi-Fi, pribudne k nej. Doma všetko beží ďalej cez Wi-Fi.
- **Jeden QR kód namiesto dvoch:** stránka vždy ukazuje ten, ktorý sa hodí k vašej voľbe. Pri „Doma aj na cestách“ ho naskenujete raz a telefón potom sám prepína medzi Wi-Fi a schránkou.

## [2.8.8] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Zmenené – Lovec rebríčkov: jednoduché odpočty, druhý cieľ a súčet v dňoch
- **Odpočet bez dlaždíc:** čas do ďalšieho cieľa sa teraz píše ako celkový herný čas, na jeden jednoduchý riadok: 3 dni · 21 h · 47 min · 49 s. Celá plocha je úspornejšia.
- **Dva ciele naraz:** vedľa ďalšieho cieľa beží druhý odpočet k vzdialenému, 100 000 hodín, ak to nezmeníte (*Nastavenia → Lovec rebríčkov → Druhý cieľ vedľa neho, v hodinách*, 0 = vypnuté). V úzkom okne sú pod sebou.
- **Súčet v dňoch:** pod celkovým herným časom čítate „= spolu 730,4 dňa“. Je to ten istý čas prepočítaný, nič sa nepripočítava. Ak chcete, rozdelí sa na dni, hodiny, minúty a sekundy alebo sa vypne (*Prepočítať pod ním celkový herný čas na dni*).
- **Testy:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Pridané – Rozšírenie prehliadača, ktoré na stránkach Steamu ukáže, ako ďaleko je tu hra
- **Pole na stránke hry:** v obchode, v komunite aj pri zberateľských kartách vidíte hodiny, cieľ, achievementy a či hra beží. Jedno kliknutie ju spustí alebo zastaví. Ak je vo vašom zozname bezplatných, pole to povie.
- **Malé značky na obrázkoch:** v hľadaní, v zoznamoch aj na úvodnej stránke nesie každá hra z vašej knižnice svoje hodiny. ▶ = beží, ✓ = cieľ dosiahnutý.
- **Ikona v prehliadači:** ukazuje, koľko hier beží. Kliknite na ňu, uvidíte ich, jednotlivé zastavíte a herný čas spustíte alebo zastavíte.
- **Ako ho získate:** Nastavenia → Rozšírenie prehliadača → „Nastaviť rozšírenie“ ukáže tie tri kroky. Funguje v Chrome, Edge, Brave, Opere, Vivaldi aj vo Firefoxe. V obchodoch prehliadačov rozšírenie ešte nie je, preto sa načíta z priečinka; po aktualizácii programu sa obnoví samo. Firefox ho po zatvorení zabudne.
- **Súkromné:** rozpráva sa len s programom na tom istom PC, vlastným kľúčom. Nevidí heslá ani vaše prihlásenie do Steamu a nevie odomykať achievementy. Ak chcete, smie sa len pozerať.
- **Testy:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Opravené – Inštalátor to už nevzdá pre program, ktorý sa dávno skončil
- **Zvyšky inštalátor nezastavia:** Windows si niekedy nechá ukončený program v zozname až do ďalšieho reštartu. Inštalátor ho skúšal zatvoriť, nedokázal to a zastavil sa bez akejkoľvek zmeny. Teraz si všimne, že program skončil, a pokračuje.
- **Zlyhanie vyzerá ako zlyhanie:** posledná stránka teraz ukáže krížik, namiesto „Hotovo“ napíše „Zlyhalo“, uvedie dôvod a čo robiť.
- **Kratšie názvy súborov:** súbory na stiahnutie už nemajú v názve „Python-Tkinter“. Nechávajú si ho len dva súbory aktualizácie, lebo ho hľadajú staršie verzie. Stránka vydania ich ukazuje bez neho.
- **Nové inštalácie** idú do priečinka „Steam Idle Automation“. Existujúce zostávajú tam, kde sú.
- **Testy:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Opravené – Jeden záznam na paneli úloh a v ponuke Štart Windows
- **Koniec zvyškov v nastaveniach panela úloh:** záznamy ako „SteamIdleAutomation.exe.sia-old7“ sa odstránia. Pochádzali z aktualizácií starého okna. Záznamov iných programov sa to nedotkne.
- **Ikona zostane zapnutá:** ak ste ju v nastaveniach panela úloh zapli a Windows na to zabudne, program ju zapne znova. Ak ju vypnete, zostane vypnutá. Nové nastavenie: „Držať ikonu v nastaveniach panela úloh zapnutú“.
- **Jeden odkaz s názvom „Steam Idle Automation“:** v ponuke Štart, na ploche ani v časti „Nainštalované aplikácie“ už nie je „Python/Tkinter“. Nainštalované kópie sa premenujú samy. Odinštalujete ich cez „Nainštalované aplikácie“.
- **Testy:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Opravené – Režim sebazničenia na Macu
- **Pamäť Macu je späť:** červené varovanie aj protokol teraz aj na Macu ukazujú voľnú a celkovú pamäť a zaťaženie procesora. Predtým tam bola len pomlčka a hranica „Núdzová brzda“ nikdy nezabrala.
- **Po páde:** aplikácia teraz aj na Macu rozozná, či sa reštartoval celý počítač, alebo spadla len aplikácia.
- **Testy:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Pridané – Steam Replay v ohliadnutí za rokom
- **Šiesta stránka „Steam Replay“:** ohliadnutie za rokom teraz ukazuje aj to, čo napočítal samotný Steam: hodiny, hry, achievementy, dni za sebou, hodiny za mesiac a najhranejšie hry, vedľa toho, čo zaznamenala aplikácia.
- **Nič nie je odhadnuté:** Steam počíta od 1. januára do 14. decembra na všetkých vašich zariadeniach, aplikácia len to, čo spustila na tomto PC. Stránka to aj hovorí. Ak Steam čísla nedá, povie vám prečo a tlačidlo otvorí Replay na stránke samotného Steamu.
- **Úprimná poznámka:** čítanie bolo vyskúšané na skutočných verejných Replay. Súkromný Replay potrebuje vaše prihlásenie do Steamu alebo kľúč Web API; to bolo zatiaľ vyskúšané len so simulovaným Steamom.
- **Testy:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Opravené – Nesprávne nadpisy v nastaveniach
- **Správne názvy sú späť:** „Spárované telefóny“ sa volali „História ceny“ a „Prihlásenie do Steamu cez telefón“ sa volalo „Playlisty“, každé s nesprávnym vysvetlením. Dve časti aplikácie použili ten istý vnútorný názov pre rôzne texty.
- **Už sa to nemôže stať:** nový test nájde vnútorné názvy použité dvakrát.
- **Režim sebazničenia:** keď zatvoríte červené varovanie, jeho štartovací kľúč sa hneď zahodí. Doteraz vydržal, kým okno nezmizlo.
- **Testy:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Pridané – Výmena prebytočných zberateľských kariet s priateľmi
- **„Výmena kariet“ v inventári:** aplikácia porovná vaše prebytočné karty s verejnými inventármi priateľov a uvedie výmeny kus za kus, vždy rovnaká hra a rovnaký druh. Ďalších ľudí môžete pridať ich odkazom na výmenu.
- **Len sa pozerá:** aplikácia nikdy neposiela, neprijíma ani nepotvrdzuje ponuku. Ukáže presný zoznam a otvorí stránku výmen Steamu vo vašom prehliadači; ponuku zostavíte, odošlete a potvrdíte sami. Správa do četu je pripravená na skopírovanie.
- **„Vymeniť karty“ v nastaveniach:** čo smie každý z vás dostať, koľko kusov zostane, lesklé karty, hotové odznaky, cenová hranica, vynechané hry a prestávka medzi dvoma inventármi. V úzkom okne inventár teraz ukazuje zoznam namiesto odrezaných kariet.
- **Testy:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Opravené – Zriedkavý pád pri otváraní alebo zatváraní okna
- **Pamäť sa vždy upratuje na správnom mieste:** od 2.2.8 pamäť pri otvorenom okne upratuje len vlákno, ktoré okno kreslí. Pri štarte a zatváraní to ešte mohlo urobiť iné vlákno a rozobrať okno, ktoré mu nepatrí. Teraz pravidlo platí od prvého okna až do úplného konca.
- **Prečo na tom pri aktualizáciách záleží:** kým sa stará verzia zatvára, odovzdáva novej. Pád v tej chvíli mohol odovzdanie zastaviť.
- **Testy:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Pridané – Zoznam sledovaných s cenovým alarmom pre trh Steamu
- **„Zoznam sledovaných“ v inventári:** predmety naň dáte pravým tlačidlom, z vášho inventára alebo z celého trhu, alebo odkazom na stránku trhu. Pri každom zvolíte najnižšiu a najvyššiu želanú cenu, vzostup alebo pokles v percentách, obdobie a vlastný interval.
- **Len vám to povie:** alarm nikdy nič nekupuje ani nepredáva a Steamu sa pýta bez vášho prihlásenia. Zazvoní raz, je znova pripravený, keď sa cena vráti, a príde na PC aj do telefónu. V tichých hodinách počká, kým sa skončia.
- **„Cenový alarm“ v nastaveniach:** ako často kontroluje, ktorá cena platí, koľko kontrol za sebou treba, pripomienky, tiché hodiny a prestávka medzi dvoma otázkami. Pri veľkom zaťažení sám spomalí.
- **Testy:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Sady achievementov s cieľmi
- **Karta „Sady“:** pravým tlačidlom na hru → achievementy → „Sady“. Každá aktualizácia, DLC alebo trieda, ktorú Steam uvádza ako sadu, dostane vlastný riadok s pásikom, s tým, čo ešte chýba, a s tým, čo je nedosiahnuteľné.
- **Cieľ pre každú sadu:** 50 %, obyčajné číslo alebo 0, ak má sada zostať na pokoji. „Odomknúť po cieľ“ odomkne presne toľko, predvolene najprv tie najbežnejšie.
- **Beh sa toho drží:** keď je každá sada pri svojom cieli, hra sa odškrtne a jej miesto dostane ďalšia. Nový cieľ ju znova otvorí.
- **Aj ručne:** achievementy chýbajúceho DLC a archivované sú označené 🧩 a vynechajú sa, keď odomykáte sami, tak ako to beh robil už predtým.
- **Úprimný výsledok:** po uložení sa program pozrie znova a povie, koľko ich Steam vynechal, odmietol alebo vzal späť.
- **Testy:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Pridané – Uložené hry z hier mimo Steamu, bezpečnejšie obnovenie registra
- **Hry mimo Steamu:** karta *Uložené hry* teraz nájde aj uložené hry z hier, ktoré ste do Steamu pridali sami, a z hier v priečinkoch, ktoré uvediete. Vyhľadá ich v databáze Ludusavi (asi 2 700 hier, ktoré nie sú na Steame, a k tomu tie, ktoré existujú aj inde).
- **Vlastné hry:** pre všetko, čo žiadny zoznam nepozná, zadajte názov a vyberte priečinky alebo súbory. Zálohovanie aj obnovenie fungujú ako pri každej inej hre. Celé disky a priečinky ako Dokumenty sa odmietnu.
- **Register sa obnovuje bezpečne:** pred obnovením sa teraz zálohujú aj súčasné kľúče registra a otázka ich vypíše. Zapisujú sa len kľúče, ktoré databáza priraďuje tejto hre; všetko ostatné v zálohe zostane vonku. Ak je jedna časť zálohy pokazená, nezmení sa vôbec nič.
- **Koniec polovičných hodnôt:** hry v Unity ukladajú niektoré čísla v nezvyčajnej podobe, ktorú zálohy predtým rozrezali napoly. Teraz sa uchovajú bajt po bajte. Nové možnosti: aj kľúče pre všetkých používateľov, ponechať novšie hodnoty alebo obnoviť presne, hranica veľkosti. Záznamy v registri pri hrách, ktoré v Linuxe bežia cez Proton, zatiaľ pokryté nie sú.
- **Testy:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Opravené – Okno stálo, hoci pracovalo len pozadie
- **Bezplatné balíky:** stránka stále dookola čítala dlhý zoznam balíkov Steamu priamo v okne. Teraz sa to deje na pozadí a len vtedy, keď Steam zoznam zmenil.
- **Inventár a štatistika:** ceny po odpočítaní poplatkov sa počítajú raz na cenu namiesto raz na riadok. Štatistika sa počíta popri okne.
- **Pri aktualizácii sa nestratí žiadna hra:** ak Windows alebo čistiaci nástroj vyprázdnil dočasný priečinok, jednotlivé hry sa nedali odovzdať novej verzii. Priečinok sa teraz jednoducho vytvorí znova.
- **Protokol pomenuje vinníka:** ak okno neodpovedá dlhšie než 1,5 sekundy, protokol zapíše aj to, ktorá iná časť programu práve pracovala.
- **Testy:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Opravené – „19 ešte nenačítaných“, hoci tam bolo všetko
- **Správne spočítané:** balíky zo živého prúdu a bezplatné DLC boli v zozname, ale nie v počte *načítaných*. Stránka tak pýtala balíky, ktoré žiadne kliknutie nevedelo načítať. Teraz sa počíta všetko v zozname a niečo chýba len vtedy, keď hľadanie naozaj nie je dokončené.
- ***Načítať VŠETKO* odpovedá:** kým sa balíky pridávali alebo program čakal na Steam, kliknutie neukázalo vôbec nič. Teraz výsledok povie krátka správa.
- **Testy:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nové – Každá hra si privedie svoje bezplatné DLC
- **Najprv hra, DLC hneď za ňou:** pri každom pridaní hry sa program opýta Steamu, ktoré z jej DLC sú zadarmo, a zaradí ich ako ďalšie. Základná hra tam teda už je a „treba základnú hru“ sa im už nestane.
- **Hry, ktoré už máte:** prejdú sa na pozadí a znova po 14 dňoch. Čo sa nájde, je v zozname aj s počtom achievementov. Čo stojí peniaze, vypadne.
- **Zadarmo, ale len cez Steam:** niektoré bezplatné DLC nemajú balík na webe, takže ich vie pridať len samotný Steam. Zoznam ich drží v časti *Preskočené*, pravé tlačidlo ich otvorí v Steame a na želanie to program urobí sám.
- **Vaša voľba:** deväť možností v novom poli *Bezplatné DLC vašich hier*: ktoré hry, čo pôjde dopredu, čo sa pridá bez *Spustiť*, správy a ako často sa pozrieť znova.
- **Testy:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Opravené – Uviaznuté na 244 z 1001: zvyšok patrí k DLC
- **Beh pokračuje:** Steam neodomyká achievementy DLC, ktoré nie je na vašom účte, a program aj tak klopal na každý z nich. Teraz sa najprv opýta Steamu, vynechá ich, hru odškrtne, keď je všetko ostatné hotové, a jej miesto dá ďalšej. Vynechajú sa aj achievementy, ktoré vývojár archivoval.
- **„Chýbajúce DLC“:** tlačidlo nad zoznamom achievementov ukáže každé také DLC s jeho hrou, počtom achievementov a cenou. Bezplatné sa jedným kliknutím otvorí v Steame; program sám nikdy nič nekupuje ani nepridáva.
- **Vráti sa samo:** keď je DLC na účte, 10 minút po tom, čo ste ho otvorili v Steame, alebo po 7 dňoch je hra znova otvorená. Všetko sa dá nastaviť alebo vypnúť.
- **Po odmietnutí žiadna pauza:** ak Steam achievement odmietne, program už pred ďalším nečaká.
- **Testy:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Pridané – História cien celého trhu
- **„História cien celého trhu“ (predvolene vypnutá):** načíta, koľko stál každý z asi 460 000 predmetov, odkedy existuje: najprv vaše vlastné predmety, pomaly a bez vášho prihlásenia. Trvá to zhruba šesť až sedem týždňov behu a asi pol gigabajtu; oboje program vypočíta skôr, než začne. Po každom reštarte pokračuje, dá sa pozastaviť a počká, kým sa načíta váš inventár alebo zoznam trhu. Rozsah, poradie, obdobie, tempo a veľkosť sú možnosti.
- **„Ako často aktualizovať“:** vaše vlastné predmety (denne) a celý trh (každých 7 dní, predtým 30) majú teraz vlastný interval, od denného po ročný alebo len ručne. Skôr než sa celý trh začne načítavať každý deň, program vás varuje číslami: asi 14 GB stiahnutých údajov za mesiac.
- **Raz načítané, ďalej zadarmo:** potom každá aktualizácia zoznamu trhu pridá novú cenu. Pohľad na trh má 30-dňový stĺpec a graf sa otvorí bez ďalšej otázky pre Steam.
- **Testy:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Zmenené – Všetky nastavenia vyrovnávacej pamäte na jednom mieste
- **Všetko v časti Nastavenia → „Vyrovnávacia pamäť a katalóg Steamu“:** možnosti pre inventár, históriu, ceny trhu, balíky hier, ProtonDB, čas prejdenia, podiely achievementov, rodinu, rebríčky, ping a obrázky boli roztrúsené po iných stránkach a oknách. Presťahovali sa sem, zoradené podľa témy; všetky vaše hodnoty zostávajú.
- **Rýchlo nájdené:** tlačidlá hore skočia na každú tému. „Hľadať nastavenie“ nájde aj históriu vašich predmetov a výsledok vedie priamo na jej miesto.
- **História sa načíta ľahšie:** vedľa jej možností sú tlačidlá, ktoré ju otvoria, hneď prečítajú inventár a načítajú históriu cien. Na starých miestach zostalo tlačidlo, ktoré vedie k nastaveniam vyrovnávacej pamäte.
- **Testy:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Opravené – Zamŕzanie pri načítavaní inventára
- **Koniec státia:** pri veľkom inventári sa okno mohlo znova a znova zastaviť na celé sekundy, kým sa načítavali ceny alebo ich história. Naplnenie zoznamu je teraz v našom meraní s 1 137 riadkami asi 14-krát rýchlejšie a nič sa nepočíta, kým je otvorená iná stránka.
- **Trh Steamu povie, prečo čaká:** kým sa váš inventár pýta Steamu, trh má prestávku, ale ukazoval len „Pýtame sa Steamu, ktoré hry majú trh“. Teraz povie, že čaká a že sa nič nestratilo.
- **Po reštarte rovno ďalej:** hneď pokračuje na uloženom mieste, bez toho, aby sa znova pýtal na zoznam hier.
- **Testy:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Jasnejšie nastavenia:** „Načítať všetko znova samo“ sa teraz volá „Aktualizovať automaticky“, pre trh Steamu aj pre balíky. Aktualizácia tam nič nemaže. „Predmety z 1 hier“ je tiež minulosť. Karta trhu navyše povie, ktorú hru práve číta: začína samotným Steamom.
- **Testy:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Pridané – Denník pre inventár
- **Každý predmet má históriu (predvolene vypnuté):** po zapnutí si každé čítanie inventára s dátumom a časom zapíše, čo je nové, čo zmizlo, čoho je viac či menej a čo zdraželo či zlacnelo. Hra, ktorej inventár Steam nevydá, sa neráta ako zmiznutá. Čas pred zapnutím sa doplniť nedá.
- **„História“:** nový pohľad uvádza všetky zmeny; „Čo tam bolo v daný deň“ ukáže, čo ste v ktorýkoľvek deň mali a akú to malo vtedy hodnotu. Pravým tlačidlom na predmet a „Počet a cena v čase“ otvoríte jeho graf, zoznam a export do CSV.
- **Ako dlho, určíte vy:** 3, 7, 14 alebo 30 dní, 3 alebo 6 mesiacov, 1 rok, všetko alebo vlastný počet dní; pre všetky predmety alebo pre jediný. Kratší čas sa opýta, skôr než sa staršie záznamy zmažú. Inventár sa môže čítať sám každých 24 hodín, takže nevynechá ani deň.
- **Grafy** cien a hodnoty teraz ponúkajú aj 3, 7 a 14 dní a 6 mesiacov.

### Opravené – Zriedkavý pád
- **Hľadanie zamrznutia mohlo spôsobiť pád:** od v2.3.9 protokol zapisuje, kde okno uviazlo. Samotný pohľad tam mohol príliš dlho držať nažive napoly nakreslenú časť okna a program mohol spadnúť. Teraz už len číta.
- **Testy:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Opravené – Okno čakalo na vyrovnávaciu pamäť
- **Zoznam zmien bez čakania:** celý čas bol vo vyrovnávacej pamäti, ale otvorenie muselo počkať, kým iná časť programu dokončí ukladanie veľkého zoznamu, čo krátko po štarte mohlo trvať sekundy. Teraz sa číta popri okne.
- **Čítanie už nestojí v rade za ukladaním:** platí to pre každý zoznam vo vyrovnávacej pamäti, napríklad ceny, balíky a knižnicu.
- **Protokol povie, kde to uviazlo:** ak okno neodpovedá dlhšie než 1,5 sekundy, protokol zapíše, čo práve robilo.
- **Testy:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Pridané – Inventár si pamätá všetko
- **Obsah aj ceny zostanú:** stránka inventára sa hneď otvorí s tým, čo poznala naposledy, aj offline alebo bez prihlásenia. Staré ceny zosivejú namiesto toho, aby zmizli. Za starú cenu sa nikdy nič nepredá; Steamu sa program najprv opýta znova.
- **„História ceny“:** pravým tlačidlom na predmet otvoríte jeho graf s počtom predaných kusov, 30-dňový stĺpec s trendom a export do CSV. „Hodnota v čase“ ukáže, akú hodnotu mal váš inventár deň po dni.
- **„Celý trh“ (predvolene vypnuté):** uloží do vyrovnávacej pamäte asi 460 000 predmetov s cenou a ponukami a dá sa v nich hľadať. Pýta sa pomaly a bez vášho prihlásenia, pamätá si svoje miesto a dá sa pozastaviť. Všetky hranice sú možnosti.
- **Testy:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Opravené – Nájdené v protokole bežného používania
- **Používaný súbor sa už nepovažuje za poškodený:** keď antivírus alebo synchronizačný program na chvíľu držal súbor nastavení, program sa vrátil k staršej záložnej kópii. Teraz krátko počká a súbor prečíta znova.
- **Hry, ktoré Steam odmieta:** bez licencie na vašom účte skončili v každom behu ako chyba. Ak Steam niektorú dvakrát odmietne, hoci je online, teraz sa na čas vynechá a neskôr sa opýta znova.
- **Inventár a trh:** ak komunita Steam nepozná vaše prihlásenie, stránka inventára teraz ukáže tlačidlo, ktoré vás k nemu dovedie. Program už ani nečaká znova a znova až 20 sekúnd.
- **Pomocník pre udalosti:** po poslednej hre vo fronte dá Steamu chvíľu, aby pridal predmet výpredaja, skôr než na ten deň skončí.
- **Testy:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Zmenené – Už len jedno okno
- **Klasické okno je preč:** kreslilo sa cez Tkinter, ktorý sekal. Kto ho používal, dostane po aktualizácii nové okno (Qt) bez toho, aby musel niečo robiť; nastavenia aj bežiace hry zostanú. Vrátiť sa môžete cez staršie verzie v okne aktualizácií alebo cez rozlúčkové vydanie.
- **Teraz aj v novom okne:** tlačidlo pre bezplatný kľúč IsThereAnyDeal, „32/32 plné“ hore, upozornenie, keď má kľúč API nesprávnu dĺžku, správa, keď sa ukladanie nepodarí, a viac riadkov v protokole.
- **Zriedkavý pád hneď po štarte:** pamäť sa teraz upratuje len vo vlákne, ktoré kreslí okno, nikdy nie uprostred kreslenia. To bola najpravdepodobnejšia príčina.
- **Testy:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Opravené – Hľadanie balíkov
- **Staré balíky zmiznú:** keď bol katalóg balíkov prvýkrát úplný, hľadanie mohlo ďalej ukazovať zastarané balíky. Teraz zmiznú hneď.
- **Testy:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Opravené
- **Nastavenia v novom okne:** možnosti pod zbaleným blokom *Rozšírené* zmizli spolu s ním, napríklad tabuľka vyrovnávacej pamäte. Sú opäť viditeľné.

- **Testy:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Pridané – Filter pre zoznam herného času
- **Karty nad zoznamom herného času:** *Všetko*, *Otvorené*, *Hotovo* a *Preskočené*, každá s počtom hier, rovnako ako pri achievementoch a bezplatných balíkoch. V klasickom aj novom okne.
- **Vždy naživo:** hra, ktorá dosiahne cieľ, sa sama presunie z *Otvorené* do *Hotovo*. Zvolené poradie zostane a herný čas aj achievementy si pamätajú každý svoju kartu.
- **Testy:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Pridané – Osvetlenie PC vo farbách okna
- **Klávesnica, myš, ventilátory aj pamäť sa pridajú:** ukazujú rovnaké pohyblivé farby ako bežiace svetlo okna, v jeho rytme. Pomalá kométa kĺže od svetielka k svetielku namiesto toho, aby skákala.
- **Dve cesty, nič neinštalujete:** cez OpenRGB, ak ho už používate (zapnite tam „SDK Server“), inak cez Windows Dynamic Lighting, ktoré funguje, len kým je okno v popredí.
- **Staré osvetlenie sa vráti:** keď ho vypnete, keď sa program zatvorí a po páde pri ďalšom štarte. Farby sa nikdy nezapisujú do pamäte zariadení.
- **Predvolene vypnuté, s mnohými možnosťami:** efekt, farby, smer, rýchlosť, jas, jedno svetlo cez všetky zariadenia alebo celé kolo na každom, len kým bežia hry, a zaškrtnutie pre každé zariadenie. V oboch oknách.
- Experimentálne: so skutočnými RGB zariadeniami to ešte nie je vyskúšané. Či vám to funguje, alebo nie, napíšte nám to, prosím, v hlásení na GitHube.
- **Testy:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Vylepšené – Nové okno beží hladko
- **Vzhľady a stránky:** nový vzhľad už okno nezmrazí. Čo vidíte, sa zmení hneď, zvyšok nasleduje. Stránky a ponuky sa otvárajú bez pomalej animácie a veľké skupiny nastavení sa skladajú kúsok po kúsku.
- **Bežiace svetlo:** pomalá kométa teraz kĺže rovnomerne namiesto trhaného pohybu.
- **Zoznamy:** všetky bežiace hry sú zelené. Kliknutie na prázdne miesto zruší označenie a označenie zostane na svojej hre, aj keď sa zoznam predĺži či skráti. Enter otvorí označenú hru, ponuka hry povie, keď chýba licencia, a skopírovanie AppID sa potvrdí.
- **Testy:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Vylepšené – Najprv okno, všetko ostatné potom
- **Okno už po štarte nezamrzne:** skrytá stránka nastavení sa skladala pri každom štarte a blokovala okno, kým sa čítala knižnica. Teraz sa to deje, až keď stránku otvoríte. V teste s 8-sekundovou knižnicou kleslo najdlhšie zamrznutie z 8 sekúnd na pol sekundy (Linux).
- **Jedno po druhom:** bežiace hry a prehľad sú prvé. Prihlásenie do Steamu, katalóg Steamu a kontrola profilu nasledujú postupne. Ani knižnica už nečaká až 20 sekúnd na neviditeľný prehliadač, ktorý obnovuje prihlásenie. Môžete zvoliť *Všetko naraz* a prestávky nastaviť v časti „Všeobecné“ (nové okno) alebo „Extra“ (klasické okno).
- **Opravené – štart tesne pred aktualizáciou sa stratil:** ak ste stlačili Spustiť a program sa kvôli aktualizácii reštartoval, kým sa ešte čítala knižnica, nová verzia o tom nevedela. Teraz beh spustí. Po aktualizácii sa knižnica číta raz namiesto dvakrát.
- **Opravené – zatvorené okno teraz naozaj skončí:** na jednom PC zostal program klasického okna po zatvorení neviditeľne bežať a celé hodiny držal 2 GB pamäte. Teraz skončí hneď po uložení, rovnako ako nové okno.
- **Testy:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Vylepšené – Štvrtina pamäte
- **Oveľa menej RAM:** s celým katalógom Steamu (317 000 aplikácií) okno potrebovalo 1 393 MB, teraz 331 MB (merané v Linuxe).
- **Voľba je na vás:** v časti „Vyrovnávacia pamäť a katalóg Steamu“ sú *Automaticky*, *Všetko v RAM* a *Len aktívna časť* (v tom istom teste 210 MB). *Automaticky* nechá všetko v pamäti od 24 GB zabudovanej RAM; hranica aj počet aplikácií, ktoré zostanú, sa dajú nastaviť. Pri *Len aktívna časť* trvá hľadanie v obchode s filtrami pár sekúnd.
- **Ľahšie procesy hier:** malý proces každej hry už nenačítava nastavenia. Pri 32 hrách naraz sa to nazbiera.
- **Testy:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Opravené
- **Nové okno a režim servera:** odpoveď „Áno“ na ukončenie bežiaceho režimu servera len tvrdila, že skončil. Teraz naozaj skončí.

## [2.0.1] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Opravené – Qt
- **Nové okno (Qt) zamŕza oveľa menej:** práca na pozadí teraz uhne, kým sa okno kreslí.
- **Testy:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Pridané – Ohliadnutie za rokom
- **Osobný spis vášho PC:** tlačidlo *Ohliadnutie za rokom* na stránke štatistiky otvorí spis s piatimi stránkami: Dochádzka, Zmeny, Služby, Vyznamenania, Posudok. Každú stránku si môžete uložiť ako obrázok.
- **Len to, čo je doložené:** počíta zaznamenané behy a časy odomknutia zo Steamu, nič neodhaduje a povie, od ktorého dňa údaje existujú. Pri prvom spustení prečíta staršie behy z vlastného protokolu programu. Pri viacerých účtoch Steam to vynechá, lebo protokol neuvádza, čí beh to bol.
- **Šesť možností:** napríklad počet hier v zozname, skrytie názvov hier alebo obyčajné vety namiesto žmurknutia.
- **Testy:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Opravené – Zoznam vyrovnávacích pamätí
- Kliknutie na *Názvy značiek* alebo *Názvy a verzie z Workshopu* v zozname vyrovnávacích pamätí opäť ukáže, na čo je, namiesto ničoho.
- **Testy:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Opravené – Okno zostane na svojom monitore
- **Po aktualizácii v minimalizovanom stave:** potom sa mohlo na hlavnom monitore otvoriť malé okno. Teraz sa najprv dá na svoje miesto a až potom minimalizuje.
- **Presunuté alebo skryté:** maximalizované okno, ktoré ste cez Win + Shift + šípku presunuli na iný monitor, sa nabudúce otvorí tam, a okno skryté vedľa hodín si pamätá posledné miesto.
- **Testy:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Opravené – Herný čas sa počíta raz
- **Po zastavení alebo pauze:** beh sa už nepripočíta k hodinám, ktoré Steam medzitým aktualizoval. Predtým sa takéto hry považovali za hotové a pri ďalšom štarte sa vynechali, kým ste program nereštartovali.
- **Testy:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Zmenené – Uprataný nový vzhľad okna s priblížením
- **Každá úloha má vlastnú položku ponuky:** *Herný čas*, *Achievementy* a *Bezplatné balíky* sú teraz vedľa seba, zoradené v skupinách *Idlovanie*, *Hry* a *Výsledky*. Ponuka ukazuje svoje názvy a koľko hier beží.
- **Prepnutie je prepnutie:** kliknutie na *Achievementy* už nenechá stáť starý zoznam herného času, kým je program zaneprázdnený. Vyhľadávacie polia sú opäť nad svojimi stĺpcami.
- **Priblíženie:** zoznamy zväčšíte alebo zmenšíte tlačidlami vedľa hľadania, cez Ctrl + koliesko myši alebo Ctrl + a Ctrl − (70–250 %). Zväčšiť sa dá aj celé okno (80–200 %, po reštarte).
- **Nastavenia ako vo Windows:** úsporné, v strede a zoradené do piatich oblastí namiesto roztiahnutia cez celú obrazovku. Aktualizácie majú vlastnú stránku.
- **Testy:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nové – Čísla riadkov v každom zozname hier
- **Čísla úplne vľavo:** zoznamy *Herný čas* a *Achievementy* teraz číslujú riadky, ako to už robili bezplatné balíky: jednoduché čísla, ktoré pri posúvaní ukazujú, na ktorom mieste zoznamu ste. Po každom novom poradí, karte alebo hľadaní začínajú znova od 1.
- **Len pomôcka:** čísla nič nezoraďujú; poradie naďalej určuje ponuka. Kliknutie na „#“ nič nezmení a vyhľadávacie pole nad ním v bezplatných balíkoch, ktoré bolo na nič, je preč.
- **Dá sa vypnúť:** nová možnosť v nastaveniach oboch okien, uložená ako `row_numbers` v `config.json`.
- **Testy:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

- **Testy:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Opravené – Nové okno je plynulé a ukazuje svoje zoznamy
- **Filtre opäť ukazujú svoje hry:** *Otvorené*, *Hotovo* a ostatné filtre pri achievementoch zostávali po kliknutí prázdne. Rovnakú chybu mali *Bezplatné balíky*, správca úložiska aj trh. Zmena teraz trvá pár stotín sekundy.
- **Posúvanie postavené nanovo:** jeden kĺzavý pohyb, ktorý hneď nasleduje koliesko a nikdy netrvá dlhšie, keď je program zaneprázdnený. Kĺžu aj touchpady a voľnobežné kolieska. Riadky sa nakreslia raz a potom sa len posúvajú.
- **Obrázky sú tam skôr než vy:** uložené obrázky celej knižnice sa po štarte načítajú do pamäte. Chýbajúce sa v tichosti stiahnu zo Steamu.
- **Herný čas a achievementy sa prepínajú hneď** a pomalá odpoveď Steamu po neúspešnej hre už okno nezdržuje.
- **Nastaviteľné:** pocit z kĺzania, nakreslené riadky, čítanie dopredu, sťahovanie dopredu a pamäť na obrázky (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` v `config.json`).
- **Testy:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Opravené – Malé okná
- **Nové okno:** v úzkom okne pokračujú rady tlačidiel v druhom riadku, panel filtrov sa zbalí a názvy hier zostanú čitateľné namiesto toho, aby sa skrátili na tri písmená.
- **Klasické okno:** stavový riadok dole a tlačidlá importu zo SteamDB boli vytlačené z obrazu a sú opäť viditeľné. Rady tlačidiel pokračujú v druhom riadku a filtre *Bezplatných balíkov* sa v nízkom okne zbalia do jedného riadka (kliknutie na nadpis ich otvorí).
- **Príkazový riadok a server:** zmenené nastavenia rodiny a cieľa sa zohľadnia, aj kým sa knižnica načítava.
- **Testy:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Zmenené – Nové okno (Qt)
- **Plynulé a moderné:** program sa otvára s novým oknom. Zoznamy sa posúvajú plynulo a zastavia na celých riadkoch a vo Windows, macOS aj Linuxe vyzerá rovnako. Presťahovala sa každá stránka aj každá možnosť.
- **Vzhľady a bežiace svetlo:** hotové vzhľady alebo vaše vlastné farby a farebné svetlo, ktoré beží okolo okna, kariet alebo tabuľky. Všetko sa dá nastaviť aj vypnúť.
- **Žiadna grafická vrstva navyše:** okno sa kreslí bez Direct3D a OpenGL, takže sa doň MSI Afterburner ani RivaTuner nepletú.
- **Klasické okno zatiaľ zostáva:** *Klasické okno* vľavo dole program reštartuje s ním, *Nové okno (Qt)* v jeho nastaveniach vedie späť. Bežiace hry bežia ďalej.
- **Dobré vedieť:** súbor na stiahnutie je väčší, lebo Qt je v ňom. Kde sa nové okno nedá otvoriť (napríklad v macOS pred verziou 14), otvorí sa samo klasické.
- **Opravené – po pauze:** keď sa program pozastavil, lebo ste hrali, používalo sa iné zariadenie alebo to tak určil plán, pozastavené hry hneď po reštarte znova skončili a vypadli z behu. Teraz pokračujú.
- **Testy:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Opravené – Reštart po aktualizácii
- **Okno sa dá hneď používať:** katalóg obchodu a cenník sa čítajú na pozadí. Predtým mohol program po štarte asi desať sekúnd ukazovať „neodpovedá“.
- **Bežiace hry sa už neukazujú ako zastavené:** kým ich nová verzia neprevezme, stojí tam „preberá sa“. *Spustiť* zostane dovtedy zamknuté, takže žiadna hra nebeží dvakrát.
- **Správny monitor:** maximalizované okno sa otvorí na monitore, na ktorom bolo, nie na hlavnom.
- **Testy:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Pridané – Príkazový riadok a režim servera
- **Písať namiesto klikania:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` a ďalšie ovládajú bežiaci program, s `--json` a návratovými kódmi pre skripty.
- **Režim servera:** `steam-idle serve` beží úplne bez okna, s rovnakými nastaveniami, plánmi, pauzami, ovládaním z telefónu aj prístupom pre AI. Čaká na Steam, pozastaví sa, keď Steam zmizne, a čisto skončí.
- **Obraz pre Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` so Steamom a oknom prehliadača na prihlásenie. Prihlasujete sa sami. Prihlásenie a idlovanie v kontajneri ešte nie sú vyskúšané so skutočným účtom.
- **Nastaviteľné:** nová skupina nastavení *Príkazový riadok a režim servera* (`cli_*`, `server_*` v `config.json`). Achievementy zakaždým potrebujú `--yes`.
- **Testy:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Opravené – Koliesko myši posúvalo dve okná naraz
- **Posúva sa len okno pod myšou:** pri otvorenej karte *Nastavenia* otáčanie kolieska v druhom okne (uložené hry, achievementy, zoznamy, akýkoľvek dialóg) posúvalo aj stránku nastavení za ním. Stránka nastavení počúvala každé otočenie kolieska v celom programe. Teraz sa posúva, len keď je myš nad samotnou stránkou; textové pole alebo zoznam na stránke, ktoré sa ešte dajú posúvať, si koliesko nechajú a rozbaľovací zoznam ani číselné pole už stránkou nehýbu, kým sa mení ich hodnota.
- **Testy:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Opravené – Okno zamrzlo pri „Vyhľadať aktualizácie“
- **Koniec zamŕzania:** keď Windows nedovolí programu zapisovať do vlastného priečinka (typicky pri inštalácii pre všetkých používateľov v Program Files), *Vyhľadať aktualizácie* – aj automatická kontrola každých 6 hodín – zmrazilo celé okno, len čo sa našla nová verzia. Idlované hry bežali na pozadí ďalej, kým ste program nezatvorili. Príčinou bola skúška zápisu vstavaného aktualizátora: Windows odpovie „prístup odmietnutý“ a funkcia Pythonu pre dočasné súbory to číta ako „tento názov je obsadený“ a skúša ďalší – až asi dve miliardy ráz. Skúška teraz zapíše jeden obyčajný súbor a odpovie hneď.
- **Dôležité pre 1.3.8–1.4.3:** nainštalujte 1.4.4 raz cez `…-Windows-Setup.exe` zo stránky vydania; okno aktualizácií starej verzie by zamrzlo znova.
- **Testy:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Pridané – Program hovorí 17 jazykmi
- **15 nových jazykov:** francúzština, španielčina, taliančina, portugalčina (Brazília), holandčina, poľština, ruština, ukrajinčina, turečtina, japončina, čínština (zjednodušená), čínština (tradičná), kórejčina, arabčina a hindčina sa pridávajú k angličtine a nemčine – všetkých približne 1 530 textov programu, s rovnakými zástupnými znakmi (test kontroluje každý jeden).
- **Riadi sa jazykom systému:** *Nastavenia → Jazyk* začína na *Automaticky / Systém* (odporúčané). Program potom použije jazyk zobrazenia Windows (v macOS/Linuxe jazyk systému) a vráti sa k angličtine, ak ten jazyk nie je medzi 17. Ktorýkoľvek jazyk sa dá vybrať aj ručne; `config.json` ho drží ako `language` (prázdne = automaticky). Zmena platí po reštarte a program to povie.
- **Čísla a texty Steamu sedia:** jazyky, ktoré píšu 1,5, dostanú desatinnú čiarku a stránky Steamu aj názvy achievementov sa žiadajú vo zvolenom jazyku (hindčina používa angličtinu, lebo Steam hindčinu nemá).
- Arabčina sa zobrazuje zľava doprava, lebo Tkinter nevie rozloženie sprava doľava. Program vo Flutteri naďalej hovorí anglicky a nemecky.
- **Testy:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Žiadne jednotlivé zmeny – pozrite si [spoločný zoznam zmien](CHANGELOG.md).
- **Testy:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Pridané – Celý katalóg Steamu vo vyrovnávacej pamäti, vyrovnávacie pamäte vo vlastnom priečinku
- **Celý katalóg Steamu (voliteľné, predvolene vypnuté):** *Nastavenia → Uložiť celý katalóg Steamu do vyrovnávacej pamäte* načíta zoznam aplikácií a počty achievementov **každej aplikácie na Steame** (kľúč Web API + SteamID64) a spustí kontrolu profilu Steam („Steam is learning about this game“) pre každú hru s achievementmi – najprv pre vaše vlastné hry. Nová hra je tak známa už vo chvíli, keď príde. Uložené, zoradené od 0 po ∞, v `steam_catalog.json`.
- **Aktualizovať alebo vytvoriť nanovo:** *Aktualizovať katalóg* sa pýta len na nové a zmenené aplikácie (aj automaticky raz denne); *Vytvoriť katalóg nanovo …* po otázke zmaže `steam_catalog.json` a `profile_features_cache.json` a začne od nuly. Prvá úplná kontrola profilu trvá na pozadí asi dva dni (jedna stránka obchodu každých 2,5 sekundy), potom pribúdajú len nové hry.
- **Bezplatné balíky** používajú počty achievementov z katalógu a už sa na ne Steamu nepýtajú.
- **Priečinok vyrovnávacej pamäte:** každá vyrovnávacia pamäť má teraz vlastný priečinok, oddelený od nastavení a postupu – predvolene `<data folder>\cache`, v nastaveniach sa dá zvoliť ktorýkoľvek iný. Existujúce sa tam raz presunú, nič sa neprepíše ani nenačíta znova; aktualizácie aplikácie sa ich nikdy nedotknú. Oba programy používajú ten istý priečinok (kľúč `cache_dir` v `config.json`).
- **Testy:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Pridané – Natívne súbory pre Windows ARM64
- **Windows ARM64:** nové súbory na stiahnutie pre notebooky s ARM (napr. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Okno beží ako natívny kód ARM64 namiesto emulácie x64 vo Windows.
- **Časť pre Steam zostáva x64:** Valve dodáva knižnicu Steamu (`steam_api64.dll`) len pre x64 a program ARM64 ju nevie načítať. Malý pomocný proces každej hry preto zostáva x64 a beží v emulácii Windows, rovnako ako samotný Steam na notebookoch s ARM. V súbore pre ARM64 je pribalený ako `steam_worker_x64.exe`.
- **Aktualizácie zostávajú ARM64:** verzia ARM64 sa aktualizuje len na súbory ARM64, verzia x64 si ich nikdy nevyberie.
- **Testy:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI zostavuje oba programy na skutočnom počítači s Windows ARM64

## [1.1.7] – 2026-12-20

### Zmenené – Každý súbor JSON je čitateľný a zoradený
- **Zoradené od A po Z, od 0 po nekonečno:** každý súbor s údajmi, ktorý program zapisuje (nastavenia, zoznamy dokončených hier, kontrola profilu Steam, vyrovnávacie pamäte obchodu, ceny …), teraz uvádza záznamy v poradí na čítanie: názvy podľa abecedy, AppID podľa hodnoty (9 pred 10 pred 100). Novo skontrolovaná hra sa zaradí na svoje miesto namiesto na koniec.
- **Čitateľné všade:** všetky súbory JSON majú teraz čitateľné usporiadanie s jedným záznamom na riadok, žiadny už nie je jeden nekonečný riadok. Súbor protokolu zostáva, aký je.
- **Poradie, ktoré niečo znamená, zostáva:** zoznamy, pri ktorých na poradí záleží (pravidlá kolekcií, poradie hľadania, časové osi), si ho nechajú. Zoznamy AppID (zoznam výnimiek, ďalšie AppID, výnimky pauzy) sa ukladajú zoradené.
- **Rovnako v oboch aplikáciách:** Python aj Flutter zapisujú úplne rovnaký súbor. Existujúce súbory sa zoradia pri najbližšom uložení.
- **Testy:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` rozšírené

## [1.1.6] – 2026-12-20

### Pridané – Každé vydanie má balík
- **Balíky pre každé vydanie:** pracovný postup *Record a deployment* teraz kontroluje aj to, či má verzia svoj balík na ghcr.io. Ak chýba, raz ho zostaví zo značky tejto verzie a zverejní. Chýbal len 0.0.3; každé iné vydanie ho už malo.
- **Nasadenia pre každé vydanie:** všetkých 111 vydaní, od 0.0.3 po 1.1.4, je teraz zaznamenaných ako nasadenia na GitHube, ktoré odkazujú na stránku svojho vydania.
- **Testy:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Zmenené – Súbory .exe pre Windows už Microsoft Defenderu nepripadajú ako malvér
- **Vlastný zavádzač:** strojové učenie Microsoft Defenderu označilo Portable v1.1.4 za „trójskeho koňa“ – falošný poplach. Príčinou je hotový zavádzač PyInstalleru (malý rozbaľovač na začiatku .exe), ktorý majú tisíce vzoriek malvéru rovnaký bajt po bajte. Každé vydanie si teraz kompiluje vlastný zavádzač zo zdrojového kódu a kontrola vydanie zastaví, ak by sa vrátil ten hotový.
- **Údaje o súbore:** každý .exe pre Windows teraz uvádza vydavateľa (Rheinwolf), produkt, verziu a autorské práva (pravé tlačidlo → *Vlastnosti* → *Podrobnosti*).
- **Časté otázky:** čo robiť, keď program nahlási Defender alebo iný antivírus.
- **Testy:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Pridané – Úplný plán vývoja, z každého vydania je nasadenie
- **Plán vývoja je opäť úplný:** plán v README (po anglicky aj vo všetkých 16 prekladoch) znova uvádza každú vydanú verziu, od 0.0.2 po 1.1.4. Nový test dbá na to, aby žiadna verzia nemohla vyjsť bez svojho riadka.
- **Nasadenia:** každé dokončené vydanie sa teraz zaznamená ako nasadenie na GitHube (prostredie *release*), ktoré odkazuje na stránku vydania – až keď sú nahrané všetky súbory. Staršie verzie sa dajú zaznamenať novým pracovným postupom *Record a deployment*.
- **Testy:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Pridané – Kontrola profilu Steam: vysvetlená v nastaveniach a spustenie odznova
- **Nastavenia ukazujú kontrolu:** pod *Ako profil Steam* živý riadok hovorí, ako je ďaleko (napr. *skontrolované hry: 1 514 z 2 600 – beží, zostáva najviac asi 45 min*; po dokončení: koľko sa počíta, koľko Steam vynecháva, koľko nemá stránku v obchode), a k tomu jednoduché vysvetlenie, prečo číslo začína ako odhad a spresňuje sa hru po hre.
- **Spustiť kontrolu odznova …** (najprv sa opýta) úplne zmaže `profile_features_cache.json` aj so zálohou a skontroluje každú hru znova – keď číslo vyzerá nesprávne alebo sa kontrola zastavila s chybami. Kontrola, ktorá ešte beží, sa zastaví a nemôže zapísať starý súbor späť.
- **Opravené – príliš vysoké číslo podľa profilu Steam:** skratky „viac než 100 achievementov“ a „zberateľské karty Steam“ platili ako „počíta sa v profile“ – pri starších hrách nesprávne („18+“: 5 000 achievementov, „Deuterium Wars“: karty, obe Steam vynecháva). Teraz sa prečíta stránka každej hry v obchode; staré vyrovnávacie pamäte raz zabudnú svoje odpovede „počíta sa“ a preveria ich znova.
- **Testy:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Pridané – Nechať bežať vedľa hodín a pamäť okna
- **Čo urobí krížik:** *Nastavenia → Extra → Krížik okna*: zakaždým sa opýtať, nechať bežať vedľa hodín alebo ukončiť. Otázka má *Zapamätať si moju voľbu*.
- **Ikona vedľa hodín (oblasť oznámení):** ľavé kliknutie = malý prehľad vo farbách aplikácie (herný čas, achievementy, bezplatné balíky so stavom, ukazovateľom priebehu, číslami a zostávajúcim časom), dvojité kliknutie = otvoriť okno, pravé kliknutie = ponuka so stavom, *Otvoriť okno*, spustením a zastavením herného času a achievementov a *Ukončiť*. Bublina ukazuje zhrnutie v jednom riadku. Voliteľne sa tam skryje aj tlačidlo minimalizovania. Hovorí priamo s Windows, bez ďalších balíkov.
- **Pamäť okna:** monitor, poloha, veľkosť a maximalizácia či celá obrazovka (**F11**) sa pri ďalšom štarte vrátia. Ak ten monitor zmizol, okno sa otvorí na hlavnom namiesto mimo obrazovky.
- **Automatické spustenie *minimalizovane*** ide vedľa hodín, ak sa ikona používa.
- **Testy:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Opravené – *Pripojiť Claude Desktop* s novšími verziami Claude Desktop
- **Opäť správny súbor:** novšie verzie Claude Desktop presťahovali svoje údaje do `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Tlačidlo ďalej zapisovalo do starého priečinka, kde zostala len poznámka o presťahovaní, takže Claude program nikdy nevidel. Teraz nájde nový priečinok (priamo alebo podľa poznámky) a zapisuje tam; keď sa Claude presťahoval, staré priečinky nechá na pokoji.
- **„Pripojené“ hovorí pravdu:** starý záznam v priečinku, ktorý Claude už nečíta, sa už neráta ako pripojený.
- 🔒 Naďalej len súbory s názvom `claude_desktop_config.json`, v priečinku `Claude` alebo v priečinku `claude_<id>` priamo v `Claude-Data`. Z poznámky sa berie len názov priečinka, nikdy nie cesta.
- **Testy:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Pridané – Asistenti AI (MCP)
- **Asistenti AI (MCP):** program hovorí jazykom **MCP** (Model Context Protocol), otvoreným štandardom, ktorému rozumejú Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio a mnohé ďalšie. Jedno rozhranie pre každú AI – žiadna nepotrebuje vlastné.
- *Nastavenia → Asistenti AI (MCP) → Povoliť asistentov AI.* Kliknite na **Pripojiť Claude Desktop** – alebo na **Iné aplikácie AI…**, vyberte svoju aplikáciu a skopírujte text, ktorý ukáže.
- **Vždy (len na čítanie):** stav všetkých troch režimov so zostávajúcim časom · hľadanie vo veľkých zoznamoch (tisíce hier) podľa názvu, stavu, postupu, hodín alebo otvorených achievementov · štatistika zoznamu · nájdenie jednej hry všade · protokol (tajomstvá odfiltrované) · udalosti (beh skončil, cieľ dosiahnutý, balíky pridané) · táto príručka v 17 jazykoch.
- **Len s *Povoliť ovládanie*:** spustiť a zastaviť herný čas, achievementy a bezplatné balíky · načítať knižnicu znova · počet hier naraz · spustiť a zastaviť jednu hru. Achievementy navyše potrebujú vaše *áno* v čete: AI sa musí najprv opýtať.
- 🔒 Počúva **len na 127.0.0.1** – nič vo vašej sieti ani na internete sa k tomu nedostane. Potrebuje **vlastný kľúč** (nie kód telefónu). 10 nesprávnych kľúčov to na minútu zamkne. Nikdy nevydá kľúč Steam Web API, prihlasovacie cookies, kód telefónu ani jeho tajomstvo. Riadky protokolu sa filtrujú.
- **Testy:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Pridané – Počet achievementov ako v profile Steam
- **Dva počty, každý sa dá zapnúť alebo vypnúť:** *Celá knižnica* sčíta každý achievement každej hry, ktorú máte (ako doteraz). *Ako profil Steam* vynechá hry, ktorých stránka v obchode hovorí „Steam is learning about this game“ – Steam ich v profile nepočíta medzi achievementy ani dokončené hry, a preto profil ukazoval menej. Oba prepínače sú v nastaveniach vedľa *Prirodzené odomykanie*; *Prečo dve čísla?* to vysvetlí podrobne.
- **Ako to aplikácia zistí:** viac než 100 achievementov alebo zberateľské karty Steam sa počítajú vždy; inak sa raz prečíta stránka v obchode (jedna stránka každé 2 sekundy, aby Steam nikdy neblokoval) a zapamätá sa v `profile_features_cache.json` (spoločné pre oba programy).
- **Testy:** 9 nové testy (`test_profile_features.py`), 579 spolu.

## [1.0.8] – 2026-12-20

### Pridané – Kombinovaný cieľ: platené hry podľa ceny, všetko ostatné podľa herného času
- **Nový režim cieľa *Kombinovaný*:** hry s cenou idlujú, kým nedosiahnu cenu za hodinu (napríklad 0,00 €/h), kým bezplatné hry, bezplatné licencie, aplikácie, nástroje a hry bez ceny idlujú do pevného cieľového herného času – oboje v jednom behu.
- **Bezpečný štart:** kým sa ceny ešte načítavajú, nič sa nespustí; pri cieľovom hernom čase 0 sa idlujú len hry s cenou.
- **Zmena cieľa počas behu:** prepnutie medzi pevným herným časom, bez konca, cenou za hodinu a kombinovaným (alebo zmena hodín či cieľa v €/h), kým herný čas beží, sa teraz najprv opýta. Po potvrdení sa fronta zostaví nanovo a bežiace hry, ktorým sa zmení zostávajúci čas, sa hneď reštartujú s novým – čas, ktorý už odbehli, sa počíta.
- **Testy:** 6 nové testy (`test_price_target.py`, `test_live_retarget.py`), 570 spolu.

## [1.0.7] – 2026-12-20

### Pridané – Celkový odhad pre všetky tri režimy
- **Jeden čas konca pre všetko:** nový pás *Celkový odhad (všetky režimy)* hore v prehľade vám povie, ako dlho potrvá, kým bezplatné balíky všetko pridajú, každý achievement bude odomknutý a každá hra dosiahne cieľové hodiny. Režimy bežia vedľa seba, takže to nie je súčet troch odhadov, ale chvíľa, keď je hotový ten *najpomalší* – uvedený hneď vedľa dátumu.
- **Zámerne súbežne:** pridané hry prichádzajú nameranou rýchlosťou bezplatných balíkov, hra s achievementmi sa najprv odomkne a potom idluje, achievementy aj herný čas si držia vlastné hranice a delia sa o 32 miest Steamu. Váš denný rytmus premení čas behu na skutočný dátum. Keď nič nebeží, ukazuje výhľad pre zaškrtnuté kroky bezplatných balíkov. Podržte nad ním myš a uvidíte výpočet krok za krokom.
- **Testy:** 13 nové testy (`test_total_eta.py`, prípady spoločné s programom vo Flutteri), 564 spolu.

## [1.0.6] – 2026-12-20

### Zmenené – stránka Nastavenia využíva šírku veľkých obrazoviek
- **Až tri stĺpce:** v širokom okne (asi od 2100 px, napr. 32" obrazovka na celú plochu) ukazuje karta Nastavenia svoje skupiny v troch stĺpcoch, asi od 1300 px v dvoch a pod tým v jednom ako predtým. Ktorá skupina je v ktorom stĺpci, je pevne dané, takže nič neposkakuje.
- **Riadky sa zalomia namiesto odrezania:** rady tlačidiel a polí, ktoré sa do užšieho stĺpca nezmestia, pokračujú v ďalšom riadku a dlhé vysvetlivky sa zalamujú podľa šírky stĺpca.
- **Testy:** 3 nové testy (`test_settings_layout.py`), 551 spolu.

## [1.0.5] – 2026-12-19

### Opravené – „relácia vypršala“, hoci ste boli prihlásení
- **Koniec falošného „relácia vypršala“:** asi po 30 pridaniach za pár minút Steam ďalšie posielal na svoju prihlasovaciu stránku – hoci samotné prihlásenie bolo v poriadku (kontrola zakaždým hovorila *prihlásené*). Aplikácia to považovala za vypršanú reláciu, obnovovala ju znova a znova a nakoniec si pýtala nové cookies. Teraz prihlásenie preverí: prihlásené, a predsa poslané na prihlasovaciu stránku = aktivačný limit Steamu, takže sa začne bežné čakanie a relácia zostane na pokoji.

### Zmenené – Bezplatné balíky len pridávajú balíky
- **Koniec automatického reťazca:** *Spustiť* v bezplatných balíkoch teraz len pridáva balíky – s čakaním a, ak je zapnutá, s nekonečnou slučkou, ktorá po čakaní vezme ďalšie. Prepínače *Načítať knižnicu znova*, *Odomykať achievementy* a *Idlovať herný čas* sú preč: achievementy a herný čas sa spúšťajú na vlastných kartách a bezplatné balíky ich už nepreberajú. Staré nastavenia sa vypnú samy.
- **Testy:** 7 nové testy (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 spolu.

## [1.0.4] – 2026-12-19

### Opravené – Každé vydanie obsahuje presne svoju verziu
- **Vydanie zostavuje správny commit:** každá zostavovacia úloha vydania teraz vezme presne ten commit, ktorý ju spustil. Predtým vzala to, na čo `main` ukazoval pri jej štarte, takže pull request zlúčený počas zostavovania mohol skončiť pod číslom predošlej verzie alebo sa verzia vynechala (v1.0.0 takto nedostala súbory na stiahnutie).
- **Testy:** 3 nové testy (`test_release_workflow.py`), 541 spolu.

## [1.0.3] – 2026-12-19

### Opravené – balíky sa pridávajú v poradí, ktoré ukazuje zoznam
- **Najprv to, čo je viditeľne hore:** pri *Prehľadávanie obchodu: najnovšie* a zozname zoradenom podľa achievementov sa brali najnovšie tituly (často bez známeho počtu achievementov, teda hlboko v zozname) a vrch zoznamu sa nikdy nepohol. Teraz sa balíky berú presne v poradí, ktoré zoznam ukazuje: titul navrchu sa skontroluje, pridá, opustí zoznam *Otvorené* a posunie sa ďalší.
- **Testy:** 3 nové testy (`test_claim_follows_view.py`), 538 spolu.

## [1.0.2] – 2026-12-19

### Opravené – Ukladanie odolné proti pádu, oba programy naraz
- **Koniec stratených a polovičných súborov:** každý súbor s údajmi (nastavenia, dokončené hry, história bezplatných balíkov, vyrovnávacie pamäte, certifikát ovládania z telefónu …) sa zapíše do dočasného súboru s jedinečným názvom, skontroluje a až potom vymení. Pád, výpadok prúdu alebo plný disk nechajú predošlú verziu.
- **Automatická oprava:** posledná dobrá verzia zostáva ako `<file>.bak`. Poškodený súbor sa z nej pri štarte obnoví, poškodený sa odloží ako `<file>.corrupt` a program vám to povie.
- **Python a Flutter súčasne:** ukladanie zapíše len nastavenia, ktoré ste zmenili, a ponechá, čo medzitým zmenil druhý program (pri rovnakom nastavení vyhráva neskoršie uloženie); zoznamy dokončených hier sa spoja.
- **Neúspešné ukladanie vidno:** plný disk alebo chýbajúce právo na zápis teraz dajú jasnú správu namiesto tichého zlyhania.
- **Viac tajomstiev skrytých v protokole:** zakryjú sa aj token ovládania z telefónu, párovací kód a kľúč IsThereAnyDeal.
- **Vydanie len so zelenými testami:** vydanie sa zostaví, až keď prejdú všetky testy Pythonu aj Flutteru.
- **Dokumentácia:** úvod README, banner a nadpisy opravené vo všetkých 17 jazykoch; wiki *Údaje a súkromie* vysvetľuje bezpečné ukladanie.
- **Testy:** 35 nové testy (bezpečné ukladanie, zhoda nastavení s programom vo Flutteri na spoločných skúšobných údajoch, texty rozhrania, AppId inštalátorov), 535 spolu.

## [1.0.1] – 2026-12-19

### Zmenené – Design Alpha: zoznam skopírovaných súborov namiesto krúžku
- **Inštalátor Design Alpha – živý zoznam súborov:** na stránke inštalácie teraz inštalátor Design Alpha ukazuje každý práve skopírovaný súbor v zozname, ktorý sa posúva s ním, a s počítadlom (*skopírované súbory: 123*). Krúžiaca kométa je preč. Bežný inštalátor sa nezmenil.
- **Testy:** Testy inštalátora aktualizované, 500 spolu.

## [1.0.0] – 2026-12-19

### Opravené – Predbežný prístup sa nerozpoznal, nesprávne čakanie
- **Predbežný prístup sa teraz rozpozná:** 0.9.8 pri hre Idle Medieval Tavern stále písala „žiadne bezplatné SubID“. Dôvod: každá stránka obchodu Steam má v štýloch pravidlo, ktoré spomína nákupné pole, aj keď na stránke žiadne nie je, a kontrola ho zaň považovala. Teraz sa počíta len skutočné nákupné pole, takže zoznam povie *Predbežný prístup bez možnosti kúpy – novým hráčom sa už nepredáva*. Keď `/api/appdetails` o aplikácii nič nevie (stiahnuté hry), prečíta sa namiesto „žiadna stránka v obchode pre váš účet“ samotná stránka.
- **Uzavreté testovania:** Gridiron, NightSpawn a podobné stránky ponúkajú len *Požiadať o prístup* – zoznam teraz hovorí *uzavreté testovanie – len cez „Požiadať o prístup“ na stránke v obchode*.
- **O limite rozhoduje Steam, nie naše počítadlo:** vlastné počítadlo (asi 30 za 90 minút) limit Steamu len háda; ručné pridania a druhá aplikácia ho môžu predbehnúť (ukazovalo 32/30, hoci ručné pridávanie ešte fungovalo). Keď hlási „plné“, ďalší balík sa aj tak skúsi: ak ho Steam prijme, od tej chvíle rozhoduje Steam, kým limit nenahlási sám; až potom sa začne čakanie.
- **Testy:** 8 nové testy (`test_store_page_reason_real.py`), 500 spolu.

## [0.9.9] – 2026-12-19

### Zmenené – Múdrejší inštalátor, voliteľný nový vzhľad
- **Bežiaci program sa najprv zatvorí:** inštalátor pre Windows pred inštaláciou skontroluje, či program beží zo svojho inštalačného priečinka, a opýta sa, či ho má zatvoriť. Najprv to urobí jemne (ako kliknutie na krížik, takže idlovanie čisto skončí) a natvrdo, ak beží ešte po 6 sekundách. Prenosné kópie inde bežia ďalej.
- **Odkaz na ploche pri aktualizácii:** aktualizácia teraz ukazuje políčko *Nechať odkaz na ploche*, zaškrtnuté, ak odkaz na ploche máte. Zrušte zaškrtnutie a odkaz sa odstráni. Kombinovaný inštalátor to robí pre oba programy.
- **Design Alpha:** ďalší inštalátor `…-Setup-Design-Alpha.exe` v novom tmavom vzhľade (obrázok na pozadí, uvítacia stránka, plynulé rozsvietenie, animácia počas inštalácie). Inštaluje presne ten istý program.
- **Testy:** 5 nové testy inštalátora (`test_combo_installer.py`), 492 spolu; skúšobný beh vo Windows teraz kontroluje aj zatvorenie a odkaz.

## [0.9.8] – 2026-12-19

### Zmenené – Jasný dôvod pri každom titule bez bezplatnej licencie
- **Jasné dôvody namiesto „žiadne bezplatné SubID“:** keď stránka v obchode neponúka nič na pridanie, zoznam teraz povie prečo: *stojí peniaze (17,49€, -75%)* pri hrách, ktoré sú len zľavnené alebo majú bezplatný víkend, *Predbežný prístup bez možnosti kúpy – novým hráčom sa už nepredáva*, *stiahnuté z predaja*, *ešte nevydané (už čoskoro)*, *hranie zadarmo len cez klient Steam* alebo *bez možnosti kúpy na stránke v obchode – stiahnuté alebo sa vo vašom regióne nepredáva*. Platené tituly skončia v skupine *Stojí peniaze* a po týždni sa preveria znova. Skôr preskočené záznamy si nechajú starý text, kým nepoužijete *Skúsiť preskočené znova*.
- **Testy:** 10 nové testy (`test_no_free_sub_reason.py`), 487 spolu.

## [0.9.7] – 2026-12-19

### Opravené – Počítadlá počas hľadania, okná na správnom monitore
- **Počítadlá, kým beží hľadanie:** *Načítané / spolu* ukazuje celkový počet zo Steamu so znakom *~*, kým nie je načítaná každá stránka (Steam ho len odhaduje), a *otvorené* počíta len už načítané tituly – rovnaké číslo ako karta *Otvorené*, napr. *otvorené: 10 530 · ešte nenačítané: ~13 104*. Predtým sa nenačítané tituly rátali ako otvorené (23 634 namiesto 10 530). Riadok priebehu znie *Načítané: 11 600 / ~24 704*.
- **Okná sa otvárajú na správnom monitore:** ďalšie okná (dialóg načítania, história, upratanie licencií …) a správy sa otvárajú v strede nad oknom programu, na tom istom monitore. Predtým ich Windows dával vľavo hore na hlavný monitor – pri programe na celej obrazovke druhého monitora to vyzeralo ako pád.
- **Testy:** 8 nové testy (`test_dialog_place_and_counts.py`), 477 spolu.

## [0.9.6] – 2026-12-19

### Zmenené – Skúsiť chránené achievementy znova
- **Tlačidlo sa presunulo:** *Skúsiť chránené znova* už nie je medzi kartami achievementov ako ďalšia karta. Ukazuje sa len na karte *Skontrolované – chránené*, oddelene a bez čísla: *🔁 Skúsiť znova ▾* otvorí ponuku s *Všetky chránené tituly (n)*. Jeden titul sa vráti do *Otvorené* pravým tlačidlom › *🔁 Skúsiť tento chránený titul znova*.
- **Testy:** 4 nové testy (`test_retry_protected_menu.py`), 469 spolu.

## [0.9.5] – 2026-12-19

### Zmenené – Vyrovnávacia pamäť bezplatných balíkov je čitateľná
- **Čitateľné súbory:** `free_cache.json` (hľadanie bezplatných balíkov) a `appdetails_cache.json` (ceny, základné hry) sa teraz ukladajú ako uprataný zoznam: odsadené, jeden záznam na riadok, namiesto jedného nekonečného riadka. Otvoríte ich v ktoromkoľvek textovom editore a môžete v nich listovať. Existujúce súbory sa stanú čitateľnými pri najbližšom uložení (každé hľadanie alebo *🔄 Načítať znova*). Program číta obe usporiadania.
- **Testy:** 3 nové testy (`test_readable_json.py`), 465 spolu.

## [0.9.4] – 2026-12-19

### Pridané – Chránené achievementy znova, skutočné načítanie bezplatných balíkov, označenie riadka
- **Skúsiť chránené znova:** karty achievementov majú nové tlačidlo *🔁 Skúsiť chránené znova (n)*, ako *Skúsiť preskočené znova* v bezplatných balíkoch. Každý titul zo *Skontrolované – chránené* vráti do *Otvorené* a ďalší beh achievementov ho preverí podľa aktuálneho zoznamu Steamu. Achievementy, ktoré Steam označuje ako chránené (len server), stále neodomkne žiadny nástroj – nový pokus pomôže, keď sa hra aktualizovala alebo predtým niečo zlyhalo.
- **🔄 Načítať znova naozaj začína od nuly:** krátky dialóg sa opýta, čo vymazať: vyrovnávaciu pamäť hľadania (zoznam, celkový počet, počty achievementov), pamäť podrobností aplikácií (ceny, základné hry), automatické preskočenia (stojí peniaze, chýba základná hra, žiadny bezplatný balík …) a na želanie aj vaše ručné preskočenia. Voľba sa zapamätá. Už pridané tituly zostanú vždy. Počítadlá začnú na 0 a znova rastú, kým sa prehľadáva celý obchod. *⚡ Načítať VŠETKO* naproti tomu všetko ponechá a len pokračuje tam, kde sa posledné hľadanie zastavilo.
- **Označenie riadka zmizne:** kliknutie kamkoľvek mimo zoznamu (nad neho, na tlačidlo, do iného zoznamu) alebo na jeho prázdnu časť teraz označenie riadka zruší. Výber položky z ponuky pravého tlačidla ho ponechá.
- **Chyby aktualizácie opäť vidno:** ak sa aktualizáciu nepodarilo stiahnuť, okno teraz ukáže chybovú správu Steam Idle Automation namiesto tichého pádu.
- **Testy:** 12 nové testy (`test_retry_protected_reload.py`), 462 spolu.

## [0.9.3] – 2026-12-19

### Opravené – Bezplatné balíky: bezplatné základné hry, platené hry, tlačidlo nového pokusu
- **Najprv bezplatná základná hra:** keď DLC potrebuje základnú hru, ktorá je sama zadarmo (bezplatné hranie alebo darovaná s -100 %), program pridá najprv ju a potom DLC, namiesto toho, aby DLC preskočil natrvalo. Niektoré hry zadarmo (napr. *Simutrans*) sa dajú pridať len v klientovi Steam – vtedy to DLC povie a pravé tlačidlo › *Pridať základnú hru v Steame (klient)* otvorí inštalačné okno Steamu (stačí ho zatvoriť, hra vám v knižnici zostane).
- **Preskočené sa vracajú samy:** DLC, ktoré čakajú na základnú hru, sa vrátia do *Otvorené*, len čo základnú hru máte.
- **Platené hry sa už neskúšajú:** „bezplatné“ hľadanie Steamu uvádza aj hry s bezplatným víkendom alebo skúšobnou verziou (napr. *Battlefield 6* za 17,49 €). Teraz sa preskočia ako *Stojí peniaze* ešte skôr, než program hľadá licenciu.
- **Tlačidlo nového pokusu opravené:** *Skúsiť preskočené znova ▾* otvorí ponuku: všetky preskočené balíky (okrem už vlastnených a ručne preskočených) alebo jeden druh preskočenia, každý s počtom. Predtým vracalo len „odmietnuté“ balíky, takže vyzeralo, že nerobí nič. Preskočenia „Stojí peniaze“ sa po týždni preveria znova.
- **Testy:** 13 nové testy (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Opravené – DLC a mody bez základnej hry
- **Základná hra sa správne rozpozná:** teraz sa kontrolujú aj komunitné mody (napr. *Turok 2: Rok Match*) – údaje obchodu Steam pri nich základnú hru neuvádzajú, preto ju program prečíta zo stránky v obchode. Keď je služba podrobností aplikácií Steamu vyťažená (asi 200 otázok za 5 minút), opýta sa namiesto nej stránky v obchode, takže žiadne DLC už neprekĺzne.
- **Holé HTTP 500 už nie je „možné čakanie“:** Steam odmieta DLC bez základnej hry prázdnym HTTP 500. Program teraz hneď skontroluje obchod; ak základná hra chýba, balík sa preskočí natrvalo (*treba základnú hru … – Steam pridanie odmietol*) a do odhadu čakania sa nepočíta. Ak Steam pošle vlastnú vetu, ukáže sa doslova.
- **Preskočené zostane preskočené:** balíky uložené ako preskočené sa po *Skúsiť všetky odmietnuté znova* už neobjavia hore na karte *Otvorené* so starým označením *Chyba*. Ručné pridanie jedného balíka používa rovnaké kontroly.
- **Testy:** 13 nové testy (`test_dlc_base_game.py`), 437 spolu.

## [0.9.1] – 2026-12-19

### Pridané – Štart s PC a pokračovanie po reštarte
- **Automatické spustenie:** *Nastavenia › Spustiť s PC* pridá pre toto vydanie záznam pri prihlásení (register Windows *Run*, priečinok automatického spustenia v Linuxe, LaunchAgent v macOS; bez práv správcu). Možnosti: *potom pokračovať v idlovaní* (zapnuté) počká, kým beží Steam, a k tomu čas navyše (60 s, nastaviteľné), a znova spustí herný čas alebo achievementy, ak pred reštartom bežali; *minimalizovane* (zapnuté). Tlačidlo Zastaviť poznámku vymaže (`resume.json`, spoločná pre obe vydania); zatvorenie okna nie, takže výpadok prúdu ani reštart kvôli aktualizácii Windows už neukončí dlhé idlovanie.
- **Testy:** 13 nové testy (`test_autostart.py`), 424 spolu.

## [0.9.0] – 2026-12-19

### Dokumentácia – Úplná wiki
- **12 stránok wiki v 17 jazykoch:** inštalácia, prvé kroky, herný čas, achievementy, bezplatné balíky, ďalšie nástroje, ovládanie z telefónu, prehľad nastavení (každé nastavenie s predvolenou hodnotou), údaje a súkromie, časté otázky a riešenie problémov, príručka pre vývojárov.
- **Vždy aktuálna:** každá zmena funkcie či nastavenia aktualizuje wiki v tom istom pull requeste; nový test (`tests/test_wiki.py`) kontroluje, že každá stránka existuje vo všetkých jazykoch a odkazy na wiki fungujú.
- **V samotnom programe sa nič nemení.**

## [0.8.9] – 2026-12-19

### Opravené – Bezplatné balíky po výpadku internetu pokračujú
- **Koniec falošných chýb:** keď vypadne internet, balíky sa už neoznačia ako neúspešné („chyba siete na stránke obchodu“). Program si všimne, že Steam nie je vôbec dostupný, ukáže „📡 Bez internetu 0:12:34“ a čaká.
- **Pokračuje sám:** kontroluje každých 10 až 60 sekúnd a pokračuje tým istým balíkom, len čo je spojenie späť; protokol povie, kedy zmizlo a kedy sa vrátilo. Výpadok sa už nepočíta ako odmietnutie Steamom, takže nevie predstierať čakanie ani automaticky preskočiť dobré balíky.
- **Prehľadávanie obchodu:** výpadok už nespotrebuje pokusy prehľadávania – to sa pozastaví a pokračuje tam, kde prestalo.
- **Testy:** 10 nové testy (`test_offline_resume.py`), 406 spolu.

## [0.8.8] – 2026-12-19

### Dokumentácia – Wiki zatiaľ stiahnutá
- **Prišla priskoro:** wiki z v0.8.7 je zatiaľ opäť preč, aby mohla najprv vyjsť v0.8.9. Úplná sa vráti vo v0.9.0.
- **V samotnom programe sa nič nemení.**

## [0.8.7] – 2026-12-19

### Dokumentácia – Úplná wiki
- **12 stránok wiki v 17 jazykoch:** inštalácia, prvé kroky, herný čas, achievementy, bezplatné balíky, ďalšie nástroje, ovládanie z telefónu, prehľad nastavení (každé nastavenie s predvolenou hodnotou), údaje a súkromie, časté otázky a riešenie problémov, príručka pre vývojárov.
- **Vždy aktuálna:** každá zmena funkcie či nastavenia aktualizuje wiki v tom istom pull requeste; nový test (`tests/test_wiki.py`) kontroluje, že každá stránka existuje vo všetkých jazykoch a odkazy na wiki fungujú.
- **V samotnom programe sa nič nemení.**

## [0.8.6] – 2026-12-19

### Dokumentácia – Štandardy komunity a wiki
- **Súbory pre komunitu:** nový kódex správania, návod na prispievanie, bezpečnostné pravidlá (ako súkromne nahlásiť zraniteľnosť), vyhlásenie o prístupnosti a stránka podpory – všetko v 17 jazykoch.
- **Šablóny GitHubu:** formuláre na hlásenie chýb a návrhy funkcií, odkaz na súkromné bezpečnostné hlásenia a kontrolný zoznam pre pull requesty.
- **Wiki:** úvodná stránka, inštalácia a časté otázky v 17 jazykoch; stránky sú v `docs/wiki/` a pri každom push sa samy kopírujú do wiki na GitHube.
- **V samotnom programe sa nič nemení.**

## [0.8.5] – 2026-12-19

### Pridané – Prehľad štatistík
- **Nová stránka Štatistika:** tituly, hrané a nikdy nespustené, celkový herný čas, priemer a medián na hranú hru, graf rozdelenia herného času a vaše najhranejšie hry. Achievementy: odomknuté zo všetkých, dokonalé hry, rozohrané hry a priemerné dokončenie.
- **Hodnota účtu ako na SteamDB:** hodnota vašej knižnice za bežnú cenu, dnešnú cenu a najnižšiu cenu v histórii (kľúč IsThereAnyDeal), hodnota hier, ktoré ste nikdy nehrali, vaša celková cena za hodinu, koľko hier sa už zaokrúhli na 0,00 €/h a dva zoznamy: najdrahšie hodiny a hry takmer na 0,00 €/h. *Načítať ceny* stiahne ceny obchodu bez kľúča API; vlastné ceny majú vždy prednosť.
- **Testy:** 6 nové testy (`test_stats_dashboard.py`), 396 spolu.

## [0.8.4] – 2026-12-19

### Bezpečnosť – Bezpečnejšie aktualizácie a ovládanie z telefónu
- **Overené aktualizácie:** vstavaný aktualizátor sťahuje len z GitHubu cez HTTPS, overí kontrolný súčet SHA-256, ktorý GitHub zverejňuje pri každom súbore vydania, a súbor, ktorý nesedí, odmietne – skôr než sa inštalátor spustí s právami správcu. Sťahuje sa teraz do čerstvého súkromného dočasného priečinka a názov súboru už nemôže ukazovať mimo neho.
- **Ovládanie z telefónu:** chybové odpovede už neobsahujú vnútorný text chyby (mohol prezradiť názvy priečinkov v PC) a zoznam pokusov s nesprávnym kódom má strop, takže množstvo hádajúcich adries nezaplní pamäť.
- **Preverené skenovanie kódu:** všetkých 118 nálezov skenovania kódu na GitHube (CodeQL) sme prešli. Sú to falošné poplachy: „nekontrolované“ cesty pochádzajú z vašich vlastných nastavení, premenných prostredia, testov a zostavovacích skriptov a programy sa vždy spúšťajú bez shellu. Jediný, ktorý sa oplatilo spevniť, je opravený: umiestneniu AppImage v Linuxe sa verí, len ak naozaj ukazuje na súbor `.AppImage`.
- **Testy:** 6 nové testy pre sťahovanie aktualizácií (nesprávny súčet, cudzie servery, presmerovania, nebezpečné názvy súborov).

## [0.8.3] – 2026-12-19

### Pridané – Cieľ idlovania „cena za hodinu“
- **Nový cieľ pre každú hru:** namiesto jedného pevného cieľového herného času môže každá hra bežať, kým jej cena za hodinu nedosiahne cieľ (Nastavenia › Cieľ). Predvolený cieľ 0,00 €: hra beží, kým sa cena ÷ hodiny zaokrúhli na 0,00 € (pod 0,005 €), napr. 0,49 € → 98 h, 1,79 € → 358 h. Voliteľná horná hranica zabráni tomu, aby drahé hry potrebovali tisíce hodín. Bezplatné hry a hry bez ceny sa vynechajú.
- **Štyri zdroje cien:** bežná cena na Steame (predvolená), dnešná cena so zľavou, najnižšia cena na Steame v histórii (IsThereAnyDeal, treba vlastný bezplatný kľúč; bez neho sa použije bežná cena) alebo len vaše vlastné ceny. Ceny obchodu prichádzajú bez kľúča API a deň sa držia v `prices_cache.json`.
- **Vlastné ceny:** pravým tlačidlom na hru › *Zadať vlastnú cenu* alebo importujte CSV (`AppID;price` alebo `name;price`). Vlastná cena má vždy prednosť a ukladá sa do `own_prices.json`, spoločného pre obe aplikácie. Prehľad ukazuje vlastný cieľ každej hry (napr. 12,3 / 98).
- **Testy:** 8 nové testy (`test_price_target.py`), 384 spolu.

## [0.8.2] – 2026-12-19

### Bezpečnosť – Certifikáty z overených knižníc
- **Koniec vlastnej kryptografie:** kľúč a certifikát ovládania z telefónu teraz vytvára balík `cryptography` (OpenSSL) namiesto našich vlastných výpočtov na krivkách.
- **Pre vás sa nič nemení:** rovnaké súbory, spárované telefóny fungujú ďalej a odtlačok sa zmení, len keď je aj tak na rade nový certifikát.
- **Spustenie zo zdrojového kódu:** `start.bat` / `start.sh` si `cryptography` nainštalujú samy, ak chýba; bez neho ovládanie beží nešifrovane a protokol to povie.
- **Testy:** testy certifikátov napísané nanovo (overené cez OpenSSL), 376 spolu.

## [0.8.1] – 2026-12-19

### Zmenené – Múdrejšie odhady času
- **Bezplatné balíky po etapách:** odhad teraz delí otvorený zoznam na očakávané pridania a rýchle preskočenia (naučené z vašich behov) a vychádza zo skutočného limitu Steamu, asi 30 licencií za 90 minút (≈ 20 za hodinu), namiesto vlastného nastavenia počítadla. Potom prejde na vašu nameranú rýchlosť; nedávne dni vážia viac než staré.
- **Denný rytmus:** program sa učí, v ktorých hodinách naozaj beží. Čas konca je teraz skutočný dátum v kalendári namiesto „ak PC nikdy nezaspí“.
- **Vysvetlenie pod myšou:** ukážte na kartu odhadu a uvidíte každú etapu: otvorené balíky, očakávané pridania a preskočenia, nameranú rýchlosť, čistý čas behu, váš rytmus a realistické rozpätie (od – do).
- **Herný čas a achievementy:** kým bežia bezplatné balíky, karta ukazuje aj to, ako dlho to potrvá vrátane hier, ktoré ešte prichádzajú. Achievementy sa z dokončených hier učia čas rozbehu a sekundy na achievement (maličký lineárny model – jeden umelý neurón).
- **Spoločný súbor učenia:** oba programy teraz čítajú a zapisujú ten istý `eta_stats.json` (verzia 2) a údaje toho druhého nechávajú.
- **Testy:** 5 nové testy, 376 spolu.

## [0.8.0] – 2026-12-19

### Pridané – Voliteľné upratanie knižnice, múdrejšie upratanie bezplatných licencií
- **Upratať kolekcie (voliteľné):** nové tlačidlo v nastaveniach vytvorí ďalšie kolekcie Steam podľa pravidiel, ktoré zaškrtnete: hlavný žáner v obchode, herný čas (nikdy / pod 1 h / 1–10 h / nad 10 h), nainštalované na tomto PC, bezplatné licencie / aplikácie a 100 % achievementov. Predvolene sa nedeje nič. Vašich vlastných kolekcií a triedenia sa to nikdy nedotkne: aplikácia zapisuje a odstraňuje len kolekcie, ktoré vytvorila sama (označené predponou v názve). Steam musí byť zatvorený, pred každým zápisom sa urobí záloha a *Obnoviť zálohu* ju vráti.
- **Upratanie licencií vie, čo je v balíku:** nový stĺpec *Druh* (hra, demo, DLC, softvér, iné) a stĺpec *Achievementy*, prečítané z obchodu Steam a držané 30 dní, k tomu filter podľa druhu, napr. len *Demo*.
- **Hry s achievementmi sú chránené:** *Chrániť hry s achievementmi* je predvolene zapnuté. Také licencie sú zosivené, nedajú sa vybrať a pri odstraňovaní sa vynechajú, takže bezplatné hry s achievementmi zostanú, kým demá môžu preč.
- **Testy:** 12 nové testy (`test_collections_tidy.py, test_license_cleanup.py`), 371 spolu.

## [0.7.9] – 2026-12-19

### Opravené – Hodiny bežiacich hier sa ukazovali privysoké
- **Hodiny bežiacich hier:** kým hra idlovala, prehľad pripočítal k číslu Steamu celý čas behu. Knižnica sa však obnovuje každých pár minút a číslo Steamu už časť behu obsahuje – beh sa teda počítal dvakrát. Hra ukazovala napr. 30,8 / 26 h, hoci mala naozaj 25,9 h, a vyzeralo to, že zastavenie na cieli nefunguje. Samotné zastavenie bolo vždy správne (každá hra beží len po cieľ + 6 min). Zoznam teraz ukazuje *hodiny na začiatku + čas behu* (číslo Steamu vyhráva, len keď je vyššie).
- **Testy:** 3 nové testy (`test_live_hours.py`), 348 spolu.

## [0.7.8] – 2026-12-19

### Pridané – Správca uložených hier
- **Uložené hry:** nové tlačidlo v nastaveniach uvádza každú hru s uloženými hrami Steam Cloudu na tomto PC (súbory, veľkosť, posledná zmena). Vybrané hry alebo všetky zálohujete ako súbory ZIP do priečinka podľa vlastného výberu, necháte najnovších N na hru a ktorúkoľvek zálohu obnovíte. Na iné PC ich prenesiete tak, že priečinok so zálohami skopírujete, tam ho vyberiete a obnovíte. Obe aplikácie používajú rovnaký formát ZIP.
- **Bezpečné obnovenie:** pred každým obnovením sa najprv zálohujú súčasné súbory (tieto poistné kópie sa nikdy nepremazávajú), súbory, ktoré v zálohe nie sú, zostanú na pokoji, nebezpečné cesty v ZIP sa odmietnu a aplikácia varuje, keď Steam ešte beží.
- **Opravené:** tlačidlo *Otvoriť* vedľa priečinka s údajmi ukazovalo od v0.7.6 text tlačidla pre miesto na disku.
- **Testy:** 12 nové testy (`test_savegames.py`), 345 spolu.

## [0.7.7] – 2026-12-19

### Bezpečnosť – Šifrované ovládanie z telefónu
- **HTTPS s vlastným certifikátom PC:** ovládanie z telefónu teraz beží šifrovane (TLS). Program si pri prvom štarte vytvorí vlastný certifikát; oba programy ho zdieľajú (`remote_tls_cert.pem` vedľa `config.json`).
- **Pevné spojenie:** QR kód nesie odtlačok certifikátu. Aplikácia v telefóne prijme len tento certifikát, takže nikto v tej istej Wi-Fi nemôže odpočúvať ani sa vydávať za vaše PC. Odtlačok ukazuje *Nastavenia → Ovládanie z telefónu*.
- **Nový certifikát – voľba je vaša:** *nikdy*, *pri každom spustení programu* (predvolené) alebo *každých X dní/týždňov*. Spárované telefóny nový prevezmú samy, zabezpečene tajomstvom z QR kódu – skenovať znova netreba.
- **Prehliadač:** webové ovládanie pri každom certifikáte raz ukáže varovanie (je vlastný, nie od úradu); to je v poriadku. Šifrovanie sa dá vypnúť.
- **Testy:** 11 nové testy, 344 spolu.

## [0.7.6] – 2026-12-19

### Pridané – Miesto na disku a inštalácie
- **Miesto na disku a inštalácie:** nové tlačidlo v nastaveniach otvorí okno s každým priečinkom knižnice Steamu (voľné miesto a pásik zaplnenia), každou nainštalovanou hrou podľa veľkosti s dátumom posledného hrania a tlačidlami *Otvoriť priečinok* a *Odinštalovať v Steame* (odinštaluje ju Steam).
- **Zvyšky:** vyrovnávacia pamäť shaderov a súbory Workshopu hier, ktoré už nie sú nainštalované, a k tomu opustené sťahovania a dočasné priečinky, aj s veľkosťami. Vybrané zvyšky idú len do koša (Kôš vo Windows, macOS aj Linuxe) – nikdy sa nemažú natrvalo a nikdy to nie je priečinok hry.
- **Testy:** 7 nové testy (`test_storage.py`), 333 spolu.

## [0.7.5] – 2026-12-19

### Pridané – Zoznam želaní a alarm zliav
- **Zoznam želaní:** nové tlačidlo *Zoznam želaní …* na karte bezplatných balíkov ukáže váš zoznam želaní na Steame s dnešnými cenami, zľavami a koncom každej akcie – najväčšia zľava prvá. Dvojité kliknutie otvorí stránku v obchode.
- **Alarm zliav:** nastavte najmenšiu zľavu (predvolene 50 %) alebo cenovú hranicu, alebo oboje, a ako často kontrolovať (hodiny, 0 = vypnuté). Nové ponuky sa zapíšu do protokolu raz za cenu; keď akcia skončí, hra sa zabudne, takže ďalšia sa ohlási znova (`wishlist_alerts.json`). Funguje bez prihlásenia pre bezplatné balíky – zoznam želaní musí byť verejný alebo treba zadať kľúč Web API.
- **Testy:** 8 nové testy (`test_wishlist.py`), 326 spolu.

## [0.7.4] – 2026-12-19

### Pridané – Uplatniť veľa kľúčov Steam naraz
- **Uplatniť kľúče:** nové tlačidlo *Uplatniť kľúče …* na karte bezplatných balíkov otvorí okno. Vložte akýkoľvek text (e-mail, stránku balíka, zoznam) – aplikácia v ňom nájde každý kľúč Steam a uplatní ich na vašom účte jeden po druhom, s odstupom pár sekúnd, cez prihlásenie pre bezplatné balíky.
- Každý kľúč ukáže výsledok (uplatnený, už vlastníte, neplatný, už použitý, chýba základná hra, regionálne uzamknutý …). Po dosiahnutí hodinového limitu Steamu aplikácia prestane a zvyšok zostane ako *čaká*. Súbor histórie `keys_redeemed.json` drží kľúče len skrátené (`ABCDE-*****-*****`).
- **Testy:** 8 nové testy (`test_key_redeem.py`), 318 spolu.

## [0.7.3] – 2026-12-19

### Pridané – Vlastná steamclient64.dll Steamu
- **Vlastná knižnica Steamu:** okrem `steam_api64.dll` niektorej hry sa teraz aplikácia vie so Steamom rozprávať cez `steamclient64.dll` samotného klienta Steam (ako to robí Steam Achievement Manager). Vždy zodpovedá vašej verzii Steamu a nepotrebuje vôbec žiadnu nainštalovanú hru.
- *Automaticky* (predvolené) ďalej používa `steam_api64.dll` niektorej hry a na vlastnú knižnicu Steamu prejde, len keď žiadnu nenájde. *Vždy vlastná Steamu* (Nastavenia) ju použije zakaždým.
- **Testy:** 8 nové testy (`test_steamclient.py`), 310 spolu.

## [0.7.2] – 2026-12-19

### Pridané – Pauza, kým hráte sami
- **Pauza, kým hráte sami:** každých 10 sekúnd sa aplikácia pozrie, ktoré aplikácie Steamu bežia (register Windows, registry.vdf v Linuxe). Keď beží hra, ktorú nespustila ona, herný čas, achievementy aj zbieranie kariet sa pozastavia – ich hry sa zastavia a tie prerušené sa vrátia na začiatok fronty aj s časom, ktorý už odbehli.
- Keď je vaša hra asi 20 sekúnd zatvorená, všetko samo pokračuje. Nástroje, ktoré bežia stále (Wallpaper Engine, SteamVR, sprievodné knižnice, behové prostredia Linuxu), sa nepočítajú; ďalšie AppID pridáte v *Nepočíta sa ako hranie*. Predvolene zapnuté, dá sa vypnúť v nastaveniach.
- **Testy:** 8 nové testy (`test_play_detect.py`), 302 spolu.

## [0.7.1] – 2026-12-19

### Pridané – Zbieranie zberateľských kariet
- **Zbieranie zberateľských kariet:** nové tlačidlo *Zberateľské karty* v pohľade herného času prečíta vašu stránku odznakov na steamcommunity.com (s prihlásením z karty bezplatných balíkov) a uvedie každú hru, v ktorej ešte zostávajú karty, od najmenšieho počtu.
- *Spustiť zbieranie* idluje až N týchto hier naraz (predvolene 4), každých pár minút (predvolene 20) sa znova pozrie na stránku odznakov, zastaví hry, v ktorých sa karty minuli, a spúšťa ďalšie, kým nezostanú žiadne. Vylúčené hry sa vynechajú; zbieranie sa s ostatnými režimami delí o limit Steamu 32 hier.
- **Testy:** 10 nové testy (`test_card_farming.py`), 294 spolu.

## [0.7.0] – 2026-12-19

### Pridané – Upratanie bezplatných licencií
- **Upratať bezplatné licencie:** nové tlačidlo *Upratať bezplatné licencie …* na karte bezplatných balíkov uvedie bezplatné licencie na vašom účte Steam, ktoré vám Steam dovolí odstrániť – ten istý zoznam ako Steam › Účet › Licencie – s hľadaním a filtrom *len tie, ktoré získala táto aplikácia*.
- Vyberte riadky, potvrďte a odstránia sa jeden po druhom s krátkou prestávkou. Samo sa neodstráni nič. Odstránené balíky už beh bezplatných balíkov ani strážca znova nepridá; vrátiť ich ide, len kým sú ešte zadarmo.
- **Testy:** 6 nové testy (`test_license_cleanup.py`), 289 spolu.

## [0.6.9] – 2026-12-19

### Pridané – Strážca časovo obmedzených darov
- **Strážca:** nový riadok na karte bezplatných balíkov sa každých pár hodín (počet volíte vy, 0 = vypnuté) opýta obchodu Steam, ktoré platené hry sú práve so zľavou 100 % – na stálo zadarmo – a nové si pridá sám, kým je aplikácia otvorená. Hry, ktoré sú zadarmo vždy, sa vynechajú.
- Rešpektuje váš limit aktivácií, preskočí, čo už máte, čo je pridané alebo preskočené, a nálezy len ohlási, keď je automatické pridávanie vypnuté alebo nie ste prihlásení. *Skontrolovať teraz* ho spustí hneď; riadok ukazuje ďalšiu aj poslednú kontrolu. Predvolene vypnutý; obe aplikácie zdieľajú súbor free_watch.json.
- **Testy:** 7 nové testy (`test_free_watch.py`), 283 spolu.

## [0.6.8] – 2026-12-19

### Pridané – Prirodzené odomykanie achievementov
- **Odomykať prirodzene:** nový prepínač v nastaveniach odomyká najprv najbežnejšie achievementy – zoradené podľa toho, koľko hráčov na svete ich má – takže sa váš profil plní ako u skutočného hráča, a nie vo vnútornom poradí hry.
- **Náhodné prestávky:** vedľa poľa *Odstup* je teraz pole *do*. Ak je väčšie než odstup, každá prestávka medzi dvoma achievementmi má náhodnú dĺžku medzi nimi (napr. 5–30 minút). Hovorí to náhľad aj potvrdenie. Oboje je predvolene vypnuté; staré správanie zostáva.
- **Testy:** 4 nové testy (`test_natural_unlock.py`), 276 spolu.

## [0.6.7] – 2026-12-19

### Pridané – Prehľad achievementov každej hry (odomknúť alebo zamknúť jednotlivé)
- **Pravým tlačidlom na hru → Zobraziť achievementy:** okno uvedie každý achievement hry s jeho stavom, popisom, dátumom odomknutia a tým, koľko hráčov na svete ho má. Nechýba hľadanie ani filter *Všetko / Odomknuté / Zamknuté*. Texty prichádzajú v jazyku vášho klienta Steam.
- **Odomknúť alebo znova zamknúť presne to, čo vyberiete** – s potvrdením, hneď uložené na Steame. Opätovné zamknutie (ako v Steam Achievement Manageri) odstráni aj dátum odomknutia. Chránené 🔒 achievementy (meniť ich smie len server hry) sa vynechajú. Automatické behy sa samy od seba achievementov stále nedotknú.
- **Ako to funguje:** pomocný proces má dva nové režimy, `--list-achievements` a `--unlock` / `--lock` s názvami achievementov; kým číta alebo ukladá, Steam pár sekúnd ukazuje hru ako spustenú.
- **Testy:** 8 nové testy (`test_achievement_view.py`), 272 spolu.

## [0.6.6] – 2026-12-19

### Pridané – Bezplatné balíky: len darované hry, demá naozaj vypnuté
- **Len darované hry (−100 %):** nový filter vynechá hry, ktoré sú zadarmo vždy, a nechá len časovo obmedzené dary – tie, ktoré vám po pridaní zostanú navždy. Aplikácia sa tesne pred pridaním opýta obchodu Steam (odpovede sa týždeň držia v `appdetails_cache.json`).
- **Demá naozaj vypnuté:** keď sú *Demá* vypnuté, tie, ktoré prekĺznu hľadaním Steamu, sa teraz spoznajú podľa podrobností obchodu a vynechajú sa tiež. Oba filtre balíky len skrývajú a nikdy sa neukladajú ako preskočenia, takže po vypnutí sa všetko vráti.
- **Testy:** 5 nové testy (`test_cost_filter.py`), 264 spolu.

## [0.6.4] – 2026-12-19

### Bezpečnosť – Prihlasovacie cookies Steamu v Správcovi poverení Windows
- **Koniec cookies v čitateľnom texte:** vo Windows sú teraz obe cookies Steamu pre bezplatné balíky (`sessionid`, `steamLoginSecure`) v Správcovi poverení (*Ovládací panel › Správca poverení › Poverenia systému Windows*, záznam `SteamIdleAutomation/FreePackagesCookies`), zašifrované vaším prihlásením do Windows. `config.json` má už len prázdne polia, takže skopírovaný alebo synchronizovaný priečinok s údajmi už nenesie vaše prihlásenie do Steamu.
- **Presunuté samo:** cookies, ktoré staršia verzia nechala v `config.json`, sa pri ďalšom štarte presunú tam a zo súboru odstránia. Oba programy záznam zdieľajú, takže stačí prihlásiť sa raz. Vypnutie *Uložiť cookies* ho zmaže. macOS a Linux si zatiaľ nechávajú staré správanie.
- **Testy:** 7 nové testy (`test_credstore.py`), 259 spolu.

## [0.6.3] – 2026-12-19

### Pridané – Chránené achievementy a ochrana vrátenia peňazí
- **Chránené achievementy sa preskočia:** niektoré achievementy vie udeliť len vlastný server hry (Steam Achievement Manager ich volá *protected*). Aplikácia ich prečíta z miestnej vyrovnávacej pamäte Steamu (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), už sa ich nepokúša odomknúť a hru počíta ako hotovú, keď zostanú len chránené. Zoznam ich ukazuje ako `🔒 n`.
- **Ochrana vrátenia peňazí:** Steam vráti peniaze za hru do 14 dní od nákupu, ak ste hrali menej než 2 hodiny. Hry, ktoré aplikácia vidí prvýkrát, teraz zostanú na pokoji, kým neprejde 14 dní alebo sa nedosiahnu 2 hodiny, takže idlovanie vám lehotu nikdy nezje. Aplikácia si pamätá, kedy každú hru prvýkrát videla (`first_seen.json`, spoločné pre oba programy); pri úplne prvom štarte sa každá hra počíta ako stará, takže sa nič nezdrží. Bezplatné licencie sa nepočítajú a ručné spustenie hry funguje ďalej. Nastavenie: *Ochrana vrátenia peňazí* (zapnutá), dni a hodiny sa dajú upraviť.
- **Testy:** 8 nové testy (`test_refund_protected.py`), 252 spolu.

## [0.6.2] – 2026-12-19

### Pridané – Bezplatné balíky: kontroly pred pridaním
- **Vlastnené hry priamo z vášho účtu Steam:** jediná otázka pre Steam (`/dynamicstore/userdata`) uvedie každú aplikáciu a balík, ktoré máte, a k tomu zoznam želaní a zoznam ignorovaných. Balíky, ktoré už máte, sa už ani neskúšajú. Nastavenie: *Vlastnené podľa účtu Steam* (zapnuté).
- **Predbežná kontrola:** pred pridaním sa aplikácia opýta obchodu Steam, či balík nie je DLC alebo soundtrack, ktorého základnú hru nemáte, alebo či nemá pre váš účet stránku v obchode (regionálny zámok, odstránené). Také sa hneď preskočia a uložia s dôvodom, takže nestoja ani jednu z ~30 aktivácií za 90 minút. Odpovede sa držia týždeň (`appdetails_cache.json`). Nastavenie: *Predbežná kontrola* (zapnutá).
- **Nové filtre:** *Vynechať ignorované hry* (zapnuté) a *Len zo zoznamu želaní* (vypnuté). Balíky len skrývajú a neukladajú sa ako preskočenia, takže po vypnutí sa všetko vráti.
- **Testy:** 9 nové testy (`test_store_userdata.py`), 244 spolu.

## [0.6.1] – 2026-12-19

### Pridané – Prenosné verzie pre Linux a macOS
- **Linux AppImage:** každé vydanie má teraz `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` a `…-linux-arm64-Portable.AppImage` – jeden súbor, `chmod +x`, dvojité kliknutie. Nič sa neinštaluje; `.tar.gz` a `.deb` zostávajú ako predtým.
- **Prenosný ZIP pre macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` obsahuje tú istú ad-hoc podpísanú `SteamIdleAutomation.app` ako `.dmg` a krátku poznámku *First Launch*. Rozbaľte, majte kdekoľvek, spustite (prvýkrát: pravé tlačidlo → *Otvoriť*).
- **Priečinok s údajmi vedľa AppImage:** AppImage beží z dočasného priečinka, ktorý sa pri každom štarte mení. Program teraz za svoj priečinok považuje ten, v ktorom je súbor `.AppImage`, takže fungujú *Priečinok s údajmi → Vedľa programu* aj `libsteam_api.so` položená vedľa neho.
- **Kontrolované v každom pull requeste:** nová kontrola zostaví a krátko vyskúša AppImage (x86_64 + ARM64) aj ZIP pre macOS. 4 nové testy (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Opravené – Bezplatné balíky: skutočný limit Steamu a jasné chybové správy
- **Koniec slučky prihlasovania:** HTTP 403 zo Steamu teraz znamená *tento balík je pre váš účet zablokovaný* (regionálny zámok alebo vyradený), nie *odhlásené*. Predtým jediný taký balík (napr. SubID 105502) spôsobil, že aplikácia obnovila prihlásenie tisíckrát. Núdzová brzda navyše zastaví beh po 3 obnoveniach relácie do 10 minút.
- **Skutočný limit Steamu:** asi 30 bezplatných licencií za 90 minút, nie 50 za hodinu. Aplikácia počíta vlastné aktivácie (spoločne pre oba programy) a zastaví sa sama skôr, než Steam odmietne. Nastavenia: *Limit Steamu: najviac aktivácií* a *za (min)*, 0 = vypnuté, voľne nastaviteľné. Nové inštalácie začínajú na 30 / 90; existujúce si nechajú 50 / 60, kým to nezmeníte.
- **Všetkých 84 kódov výsledku Steamu:** každá odpoveď sa najprv zaradí podľa čísla (vlastnené, limit, chýba základná hra, nedostupné, dočasné, účet) a stĺpec poznámky ukáže správu Steamu v jazyku aplikácie – doslova, keď Steam pošle chybovú stránku. Balíky, ktoré potrebujú základnú hru alebo majú regionálny zámok, sa hneď preskočia namiesto ďalších pokusov.
- **Menší protokol:** nad 10 MB sa súbor protokolu premenuje na `.1` (uchovajú sa najviac 3 staré súbory).
- **Hranice protokolu podľa vášho výberu (karta Protokol):** rozdeľte protokol pri ľubovoľnej veľkosti alebo nikdy a nechajte si ľubovoľný počet starých častí (0 = všetky, najstaršia odíde prvá). Poznámka vysvetľuje, že bez delenia sa nič nemaže samo a miesto uvoľní len „Vyprázdniť súbor“. Ten teraz odstráni aj staré časti; úroveň protokolu sa presunula z nastavení na kartu Protokol.
- **Testy:** 21 nové testy (`test_claim_limits.py`), 231 spolu.

## [0.5.9] – 2026-12-18

### Pridané – vyhľadávacie pole v každom stĺpci
- **Hľadanie podľa stĺpca:** každá tabuľka má teraz rad vyhľadávacích polí priamo pri nadpisoch stĺpcov – píšte do *Názov*, *AppID*, *Herný čas*, *Stav* … a zostanú len zodpovedajúce riadky. Viac polí funguje spolu.
- **Malý jazyk hľadania:** obyčajný text (na veľkosti písmen ani poradí slov nezáleží), `!demo` skryje zhody, `>20`, `<5`, `>=`, `<=`, `=` a `5..10` porovnajú prvé číslo v bunke (hodiny, %, achievementy), `a | b` nájde jedno aj druhé. *Esc* pole vyprázdni; aktívne polia sú zvýraznené.
- **Kde:** tabuľka knižnice (⏱ Herný čas / 🏆 Achievementy) a tabuľka 🎁 Bezplatné balíky. Bežiace hry sa aktualizujú aj pri nastavenom filtri; stĺpec *#* si drží poradie v celom zozname.
- **Testy:** 10 nové testy (`test_column_filter.py`), 209 spolu.

## [0.5.8] – 2026-12-18

### Pridané – Kombinovaný inštalátor pre Windows
- **Jeden inštalátor pre oba programy:** nový `SteamIdleAutomation-v…-Combo-Setup.exe` nainštaluje Python/Tkinter aj Flutter/Dart naraz. Každý program má ďalej vlastný názov, priečinok, položku v ponuke Štart, odinštalátor a kontrolu aktualizácií – kombinovaný inštalátor len potichu spustí oba bežné inštalátory jeden po druhom.
- **Aj na aktualizácie:** pri ďalšom spustení aktualizuje programy, ktoré už sú nainštalované, v ich existujúcom priečinku a pre tých istých používateľov. Stránka *Pripravené* ukáže, čo sa stane, napr. *aktualizácia 0.5.7 → 0.5.8* alebo *nová inštalácia*.
- **Vyberte si:** zaškrtnuté sú oba; zrušte ten, ktorý nechcete. Ikony na ploche a *Spustiť po inštalácii* sú voliteľné.
- **Každý inštalátor je aj aktualizátor:** inštalátory Python/Tkinter aj Flutter/Dart si teraz všimnú existujúcu inštaláciu a pýtajú sa len na to, čo treba – žiadne stránky s licenciou, priečinkom, ponukou Štart či úlohami znova. Ponechajú priečinok, odkazy aj režim inštalácie, zatvoria bežiaci program a pred aktualizáciou na mieste ukážu *Aktualizácia 0.5.7 → 0.5.8*. Nastavenia a postup zostanú.
- **Kontrolované v každom pull requeste:** test vo Windows zostaví kombinovaný inštalátor s náhradnými inštalátormi, spustí ho dvakrát (inštalácia, aktualizácia) a overí dva oddelené programy v dvoch priečinkoch.

## [0.5.7] – 2026-12-18

### Pridané – Ovládanie z telefónu
- **Ovládanie z telefónu:** *Nastavenia → Ovládanie z telefónu*. Zapnite ho, naskenujte QR kód a prehliadač telefónu ukáže prehľad: postup, zostávajúci čas, bežiace hry a spustenie či zastavenie pre ⏱ Herný čas, 🏆 Achievementy a 🎁 Bezplatné balíky.
- **Ako aplikácia na ploche:** iPhone *Zdieľať → Pridať na plochu*, Android *Inštalovať aplikáciu*. Tmavý vzhľad Steamu, angličtina a nemčina.
- **Zoznamy a jednotlivé hry:** herný čas, achievementy a bezplatné balíky s hľadaním a filtrami; jednu hru spustíte či zastavíte ťuknutím; zmeníte počet hier naraz; prečítate si protokol.
- **Oznámenia:** beh sa spustil, dokončil alebo zastavil, hra dosiahla cieľ, balíky pridané.
- **Bezpečné:** predvolene vypnuté. Každá požiadavka potrebuje 8-znakový párovací kód; 10 nesprávnych kódov zamkne danú adresu na minútu; *Nový kód* odpojí každý telefón. Achievementy sa spustia až po potvrdení v telefóne. Na cestách: Tailscale.
- **Jedno ovládanie pre oba programy:** Python/Tkinter aj Flutter/Dart dávajú tú istú stránku a to isté API.
- **Pripravené na natívnu aplikáciu:** zdokumentované API s verziami (`docs/REMOTE_API.md`) so zoznamom schopností, prúdom udalostí pre oznámenia a formátom QR, ktorý vie aplikácia prečítať.
- **Testy:** 13 nové testy (`test_remote_server.py`), 191 spolu.

## [0.5.6] – 2026-12-18

### Opravené – Jeden zoznam v poradí spúšťania a karty stavu pre achievementy
- **Na začiatku žiadne skryté hry:** pri cieľovom hernom čase rozhodujú o tom, čo je hotové, len skutočné hodiny Steamu. Hry uvedené v `done.json` zo skoršieho behu vyzerali ako otvorené, ale pri štarte sa ticho preskočili (napríklad 30 hier na 25.x z 26 h).
- **Jeden zoznam, zhora nadol:** v ⏱ Herný čas majú bežiace, čakajúce aj otvorené hry jeden spoločný zoznam vo zvolenom poradí. Bežiaca hra už neskočí do bloku navrchu; je tam, kam ju radia jej hodiny, a stúpa naživo.
- **Karty achievementov:** *Všetko / Otvorené / Hotovo / Skontrolované – chránené / Preskočené* nad tabuľkou, ako karty bezplatných balíkov. Nahrádzajú samostatné okno *Ukázať zoznam*.
- **Bezplatné balíky:** odkaz *Preskočené* otvorí kartu *Preskočené* namiesto samostatného okna; *Skúsiť odmietnuté znova* je vedľa kariet.
- **Testy:** 178 spolu.

## [0.5.5] – 2026-12-18

### Pridané a opravené – Poradie herného času a spoľahlivé zastavenie na cieli
- **Poradie pre ⏱ Herný čas:** nové pole *Poradie* nad tabuľkou: *najprv tie s najmenším zvyškom času* (predvolené – hry najbližšie k cieľu sa spustia prvé), *najprv tie s najväčším zvyškom času*, *názov A → Z / Z → A* a *náhodne* (so *Znova zamiešať*). Tabuľku aj frontu spúšťania zoradí rovnako a uloží sa ako `playtime_order`.
- **Čakajúce hry v skutočnom poradí spúšťania:** tabuľka ich uvádzala podľa názvu, takže ďalšie hry vyzerali náhodne. Hra, ktorá sa spustí ako ďalšia, je teraz vždy navrchu.
- **Nové hry držia poradie:** hry nájdené automatickou obnovou sa zaradia do zvoleného poradia namiesto na koniec.
- **Nikdy za cieľ:** čakajúce hry dostanú pri každej obnove čerstvý herný čas, takže hra, ktorá získala čas inde, sa už nespustí so starým, pridlhým zvyškom. Hry, ktoré už cieľ dosiahli, sa vyradia a nikdy sa nespustia.
- **Testy:** 12 nové testy (`test_playtime_order.py`), 175 spolu.

## [0.5.4] – 2026-12-18

### Opravené – opäť sa nájde celá knižnica (1 500+ titulov namiesto ~600)
- **Nový formát vyrovnávacej pamäte Steamu:** novšie klienty Steam už nedržia miestny zoznam aplikácií v jednom súbore (`appcache/appinfo.vdf`), ale v 256 malých (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Aplikácia tento formát nepoznala, nenašla žiadne miestne tituly a ukazovala len to, čo vráti Steam Web API (asi 600 vlastnených a hraných hier). Bezplatné licencie, nehrané hry zadarmo, nástroje a softvér z miestneho klienta Steam sú späť.
- Staršie klienty Steam s jediným súborom fungujú ďalej.
- **Testy:** 2 nové testy, 163 spolu.

## [0.5.3] – 2026-12-18

### Pridané – vlastný program s vlastným názvom, zoznamom zmien a kontrolou aktualizácií
- **Všade jasný názov:** titulok okna, *Aplikácie a funkcie* vo Windows, ponuka Štart aj odkaz na ploche teraz znejú *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Staré odkazy s názvom *(Python)* sa pri aktualizácii nahradia.
- **Vlastný zoznam zmien:** tento súbor. Program vo Flutter/Dart má svoj (`CHANGELOG-Flutter.md`).
- **Kontrola aktualizácií:** pri štarte aplikácia hľadá novšie vydanie a ukáže len zmeny tohto programu. *Aktualizovať teraz* stiahne a spustí jeho vlastný inštalátor; prenosné kópie otvoria stránku na stiahnutie. Nastavenia: *Pri štarte hľadať novšiu verziu* a *Hľadať aktualizácie teraz*.
- **Nové názvy súborov:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testy:** 7 nové testy (`test_updater.py`), 161 spolu.

## [0.5.2] – 2026-12-16

### Opravené – čisté balíky pre Windows, skutočné počty achievementov a správne číslo verzie
- **Python a Flutter sa už navzájom neprepisujú:** oba inštalátory pre Windows používali rovnaké AppId, priečinok aj názov odkazu, takže inštalácia jedného nahradila druhý a odkaz mohol spustiť nesprávnu aplikáciu. Vydanie v Pythone má teraz vlastné AppId, priečinok a odkaz *Steam Idle Automation (Python)*; vydanie vo Flutteri sa inštaluje ako *Steam Idle Automation (Flutter)* a zo svojho priečinka odstráni staré zvyšky po Pythone.
- **Jasné názvy súborov:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` a `…-Python-Portable.exe`.
- **Počty achievementov sa načítajú pre celú knižnicu:** aplikácia vo Flutteri sa pýtala Steamu na každú hru zvlášť (asi 1 800 otázok naraz); Steam väčšinu pribrzdil a tie hry zostali *otvorené (?)*. Teraz sa pýta na 100 hier jednou otázkou ako aplikácia v Pythone, pribrzdené otázky opakuje s rastúcim odstupom a hry bez achievementov (servery, nástroje) ako také spozná.
- **Všade správna verzia:** titulok okna a bočný panel ukazovali pevné *v2.2* / *v2.3*; verzia teraz pochádza z jedinej konštanty.
- **Testy:** 2 nové testy Flutteru (`ach_counts_test.dart`), 43 spolu.

## [0.5.0] – 2026-12-15

### Pridané – Aplikácia v Pythone: poradie zoznamu, karty stavu a klikateľné dlaždice pre bezplatné balíky
- **Poradie zoznamu** s rovnakými 8 voľbami ako v aplikácii vo Flutteri: achievementy (najprv najviac/najmenej), názov A–Z / Z–A, AppID (najprv najnovšie/najstaršie), stav a náhodne. Len preradí, čo je už načítané – obchod sa znova neprehľadáva.
- **Karty stavu** nad tabuľkou bezplatných balíkov: *Všetko*, *Otvorené*, *Pridané* a *Preskočené*, každá s počtom.
- **Klikateľné dlaždice:** *Zhody* ukážu všetko, *Pridané* skočí na pridané, *Zostávajúci čas* na otvorené.
- **Oddelené poradie prehľadávania obchodu** (relevantnosť, najnovšie, najlepšie recenzie), uložené ako `free_store_sort_by`. Staré nastavenia sa presunú samy, takže obe aplikácie teraz čítajú `free_sort_by` rovnako (poradie zoznamu).
- **Ukladanie ponechá nastavenia druhej aplikácie:** aplikácia v Pythone pri ukladaní `config.json` už nezahadzuje kľúče, ktoré pozná len aplikácia vo Flutteri.
- **Testy:** 8 nové testy (`test_free_view.py`), 154 testov Pythonu spolu.

## [0.4.1] – 2026-12-14

### Opravené
- **Kliknutie cez krížik maximalizovaného okna vo Windows 10/11 s HiDPI a viacerými monitormi (`src/steam_idle/app.py`):**
  - Pred vytvorením `tk.Tk()` sa zapína natívne rozpoznanie mierky **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` s náhradným riešením) a rozmery okna aj výška riadkov tabuliek sa čisto prepočítajú cez `get_ui_scale()`. Tým mizne nezhoda Windows 10/11 pri zmiešanom DPI, pre ktorú mohlo kliknutie na krížik **X** vpravo hore v maximalizovanom okne prejsť cezeň a zatvoriť maximalizované okno za ním (napr. prehliadač), a rozhranie je ostré aj na displejoch 4K/HiDPI.
  - Pribudla poistka proti opakovanému vstupu (`_closing`) a `root.destroy()` v `on_close()` odložené o 50 ms, takže Windows pred zrušením okna vždy dokončí na ňom cyklus udalostí `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)`.

## [0.4.0] – 2026-12-14

### Pridané a vylepšené
- **Bezplatné balíky → herný čas a achievementy naživo (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Každý balík, ktorý vlákno **🎁 Bezplatné balíky** úspešne pridá — zo súvislého behu, zo skoršieho pokusu počas čakania alebo pravým tlačidlom na jeden balík — sa teraz **okamžite naživo (0 ms)** odovzdá priamo do `self.games` a do oboch prehľadov **⏱ Herný čas** a **🏆 Achievementy**, do kariet s číslami aj odhadov času (aj keď herný čas a achievementy stoja, bez čakania na ručné načítanie či vyrovnávaciu pamäť Steam Web API).
  - Bežiace plánovače **⏱ Herný čas** a **🏆 Achievementy** dostanú novo pridanú hru priamo do živej fronty (v zvolenom poradí achievementov); nečinné plánovače v **⏸ Pohotovosť** sa samy zobudia po krátkych 2,5 s na usadenie licencie, aby miestny klient Steam novú licenciu zaevidoval ešte pred `SteamAPI_Init`.
  - `_merge_live_library()` uchová čerstvo odovzdané hry aj pri oneskorených odpovediach Steam Web API, takže novo pridaná hra nikdy neprebliká preč, a importy len so SubID si samy naplánujú zosúladenie knižnice na pozadí.

## [0.3.9] – 2026-12-14

### Pridané a vylepšené
- **Tmavý titulný pruh Windows 10/11, ktorý zostane tmavý aj v pozadí (`src/steam_idle/app.py`):**
  - Hlavné okno aj každý dialóg (`tk.Toplevel`) používajú natívne atribúty DWM Windows (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`), takže žiarivo biely pruh pri okne v pozadí je preč.
- **Čistý výber v rozbaľovacích poliach bez prilepeného modrého zvýraznenia (`src/steam_idle/app.py`):**
  - `selectbackground` / `selectforeground` pri `TCombobox` ladia s tmavým vzhľadom polí a po `<<ComboboxSelected>>` sa výber textu sám zruší v každom rozbaľovacom poli (poradie achievementov, zoradenie bezplatných balíkov, nastavenia, úroveň ladenia atď.).
- **Spustiť alebo pridať jednu položku pravým tlačidlom vo všetkých 3 režimoch (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Herný čas:** pravým tlačidlom na hru → **▶ Idlovať túto hru teraz** (spustí beh len s touto hrou alebo ju cez `enqueue_games(..., front=True)` posunie na úplný začiatok bežiacej fronty).
  - **🏆 Achievementy:** pravým tlačidlom na hru → **🏆 Odomknúť achievementy tejto hry teraz** (spustí sa hneď alebo ide na začiatok bežiacej fronty achievementov).
  - **🎁 Bezplatné balíky:** pravým tlačidlom na balík → **➕ Získať tento balík teraz** (ak treba, zistí SubID, pridá ho priamo na pozadí, aktualizuje živú tabuľku aj `claimed_free.json` a zobudí bežiaci herný čas a achievementy).

## [0.3.8] – 2026-12-14

### Pridané – Prvé stabilné vydanie pre viac systémov (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 a ARM64)
- **Plná podpora macOS Apple Silicon (ARM64) a Linuxu (x86_64 + ARM64):**
  - **Hľadanie Steamworks na každom systéme (`src/steam_idle/steamworks.py`):** samo nájde a overí natívne knižnice Steamworks, ktoré zodpovedajú systému a architektúre procesora — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (čisto prejde aj `.app` a stromy `.bundle` z Unity) a **Linux** ELF64 (`x86_64` a `aarch64`) `libsteam_api.so`.
  - **Priečinky Steamu, nastavenia a upratovanie na každom systéme (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Samo nájde Steam v **macOS** (`~/Library/Application Support/Steam`) a v **Linuxe** (natívne `~/.steam/steam`, `~/.local/share/Steam` a k tomu inštalácie **Flatpak** a **Snap**).
    - Cesty k nastaveniam podľa zvyklostí systému (`~/Library/Application Support/Steam Idle Automation` v macOS, `$XDG_CONFIG_HOME/steam-idle-automation` v Linuxe, `app_dir()`, ktorá pozná balík `.app` v macOS).
    - Rozpoznanie klienta Steam na každom systéme (`pgrep`) a šetrné **Reštartovať Steam** v macOS (`Steam.app`) aj v Linuxe (natívne a Flatpak).
    - Rozšírené hľadanie Chromium/Chrome/Edge/Brave/Vivaldi pre miniprehliadač v macOS a Linuxe a bezpečné upratanie zabudnutých profilov na systémoch POSIX.
  - **Vyladené rozhranie Tkinter v macOS a Linuxe (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Natívne pravé kliknutie v macOS (`<Button-2>` a `Ctrl+Click`), plynulé posúvanie touchpadom v macOS a kolieskom v Linuxe X11 `<Button-4>`/`<Button-5>` všade, písma vhodné pre systém, ikony okna PNG (`root.iconphoto`), správy `dll_missing` nezávislé od systému a spustiteľný `start.sh` na štart zo zdrojového kódu.
- **Automatické balenie pre viac systémov a CI na 4 systémoch (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Generátor ikon len zo štandardnej knižnice vytvorí `assets/icon.ico`, `assets/icon.png` (256×256) a pre Apple `assets/icon.icns` (16–512 px).
  - Každé vydanie teraz zostaví, krátko vyskúša a zverejní **8 súborov** na 4 natívnych strojoch GitHub Actions (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` a `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad-hoc podpísaný balík `.app` + odkaz `Applications` + poznámka k prvému spusteniu)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (prenosný + `install.sh` / `uninstall.sh` / `.desktop`) a `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (prenosný + `install.sh` / `uninstall.sh` / `.desktop`) a `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP so zdrojovým kódom a balík GHCR:** `steam-idle-automation-0.3.8.zip` a `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Opravené
- **Tabuľka achievementov a fronta spúšťania teraz sedia 1:1 (po kliknutí na Spustiť nič neskočí) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Predtým sa hry uložené v `achievements_done.json`, ktorým ešte zostávali achievementy chránené serverom alebo z DLC (napr. `244 / 1001`), pred kliknutím na Spustiť ukazovali ako **`○ open`** hore v tabuľke **🏆 Achievementy** — po kliknutí sa však preskočili, takže celý zoznam skočil na úplne iné hry a po zastavení zasa späť.
  - Tieto už spracované tituly majú teraz vlastný jasný stav **`✔ checked (protected)`** (`ROW_CHECKED`) hneď pod naozaj otvorenými, takže otvorené riadky pred štartom zodpovedajú `select_achievement_games()` 1:1 (v presne zvolenom poradí), pri spustení ani zastavení nikdy neskočia a karta **Hotovo** ukazuje presný zvyšok.
- **Ponuka pravého tlačidla v prehľade (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Pravé tlačidlo na hru v stave **`✔ checked (protected)`** / **`✔ done`** v **🏆 Achievementy** ponúkne **↻ Znova preveriť achievementy** (odstráni ju z `achievements_done.json` a zaradí naživo do fronty, ak achievementy bežia), vedľa **🌐 Otvoriť stránku v obchode Steam** a **📋 Kopírovať AppID**.

## [0.3.6] – 2026-12-14

### Pridané
- **Nastaviteľné poradie odomykania a prehľadu achievementov (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nové rozbaľovacie pole **Poradie** priamo nad tabuľkou **🏆 Achievementy** (zosúladené s **Nastavenia → Extra**), uložené ako `achievements_order` v `config.json`, so **7 spôsobmi zoradenia**:
    - **📈 Postup (najbližšie k 100 %)** *(predvolené)*
    - **🏆 Najprv najviac achievementov (veľa → málo)** — od najvyššieho počtu trofejí na hru po najnižší
    - **🏆 Najprv najmenej achievementov (málo → veľa)**
    - **🎯 Najprv najviac otvorených achievementov**
    - **🔤 Názov (A → Z)** a **🔤 Názov (Z → A)**
    - **🎲 Náhodne** — stále rovnaké pri obnovách, s vlastným tlačidlom **🔀 Znova zamiešať**, ktoré po kliknutí vytvorí nové náhodné poradie
  - **Preradenie živej fronty a presná zhoda s tabuľkou:** zmena poradia (alebo kliknutie na **🔀 Znova zamiešať**) hneď upraví prehľad, náhľad fronty aj každú **práve bežiacu** frontu achievementov (`Scheduler.reorder_pending`) bez prerušenia bežiacich hier; novo pridané či nájdené hry sa samy zaradia do zvoleného poradia a čakajúce riadky sú presne v poradí spúšťania.

## [0.3.5] – 2026-12-14

### Opravené
- **Neúspešné náhodné pokusy sa hneď vrátia na pôvodné miesto (žiadne uviaznuté zelené riadky) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Predtým náhodné pokusy v `run_deep_sanity_probe()` hlásili `CLAIM_CLAIMING` (balík sa zeleno pripol navrch zoznamu **🎁 Bezplatné balíky**) a pri neúspechu to nikdy nezrušili, takže sa odmietnuté pokusy cez viaceré čakania natrvalo hromadili hore.
  - Neúspešné náhodné pokusy (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) aj neúspešné pokusy na pozadí počas čakania z hĺbky katalógu teraz hneď hlásia `"waiting"`, takže sa každý odmietnutý balík vráti presne na svoje pôvodné miesto (`○ Waiting`) a nepripne sa hore.
  - Odstránený súbeh medzi pracovným vláknom a rozhraním v `_upsert_free_row(..., update_state=False)`, takže čakajúce vykreslenie `CLAIM_CLAIMING` už neprepíše stav, ktorý vlákno vrátilo na `"waiting"`, a zvyšné stavy `CLAIM_CHECKING` / `CLAIM_CLAIMING` sa pri novom štarte po čakaní alebo pri zastavení vyčistia.
- **Jasnejšie farby stavu v tabuľke bezplatných balíkov (`src/steam_idle/app.py`):**
  - **Teplá jantárová (`#f0b429`)** sa teraz používa pre prebiehajúce otázky (`⏳ Checking…` / `▶ Adding…`), kým **zelená (`#a4d007`)** patrí výhradne balíkom, ktoré sa **naozaj pridali** (`✔ Added`) — prebiehajúce pokusy tak už nevyzerajú ako pridané balíky.

## [0.3.4] – 2026-12-14

### Vylepšené
- **Náhodný pokus z celého katalógu proti zhlukom 3 a viac zablokovaných balíkov (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Skôr než sa po 3 odmietnutiach Steamom za sebou (`HTTP 500`) začne čakanie pri 50/h, vyskúšajú sa teraz až **2 nové náhodné balíky** z **celého** zvyšku katalógu (pri každom pokuse úplne nový, nikdy nie už skúšaný).
  - Ak náhodný balík uspeje (`CLAIM_OK`), je na 100 % dokázané, že Steam **nie je** v čakaní: všetky 3 neúspechy sa hneď započítajú k ich 3× hranici automatického preskočenia a pridáva sa ďalej bez falošného čakania — aj keď sú na samom vrchu katalógu 3, 10 alebo viac balíkov s regionálnym zámkom či vekovým obmedzením hneď za sebou (a aj keď prvý náhodný pokus smolou trafí ďalší zablokovaný!).
  - Aj automatické pokusy počas čakania náhodne vyberajú z celého zvyšku katalógu, takže žiadny zhluk vpredu už nezdrží skoré rozpoznanie jeho konca.
- **Čistejšie zhrnutie nastavení v `debug_log.py`:** spresnený regulárny výraz na zakrytie `sessionid=` / `steamLoginSecure=`, takže už zakryté zástupné texty ako `free_sessionid=<set len=24>` sa neprepisujú dvakrát a každá skutočná hodnota sa naďalej zakryje.

## [0.3.3] – 2026-12-14

### Pridané
- **Ručné preskočenie bezplatných balíkov pravým tlačidlom (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Pravé tlačidlo na riadok v **🎁 Bezplatné balíky** ho hneď vyberie a otvorí tmavú ponuku v štýle Steamu s **⏭ Preskočiť balík** (alebo **↻ Zrušiť preskočenie**, ak je už preskočený), **🌐 Otvoriť stránku v obchode Steam** a **📋 Kopírovať AppID / SubID**.
  - **Funguje naživo aj počas čakania:** vrstva bezpečná pre vlákna prenáša ručné preskočenia priamo do bežiacich bezplatných balíkov aj do slučky pokusov počas čakania, takže uviaznutý balík sa preskočí hneď pri ďalšom pokuse, bez zastavenia a nového spustenia.
  - **Vlastná kategória „👤 Ručne preskočené“ (`SKIP_CAT_MANUAL`):** uložená v `claimed_free.json`, v hlavnej tabuľke správne uvedená ako *Preskočené – Ručne preskočené* (aj po reštarte) a v klikateľnom okne podrobností **`X skipped ↗`** s vlastnou farebne odlíšenou kategóriou a filtrom (a s **↻ Skúsiť vybrané znova** na jedno kliknutie).

## [0.3.2] – 2026-12-14

### Vylepšené
- **Vždy viditeľné, väčšie a kontrastné posuvníky pre obrovské katalógy (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Jazdec má aspoň 10 % (`MIN_THUMB_FRACTION = 0.10`):** aj pri 25 000–100 000+ riadkoch v **🎁 Bezplatné balíky** zostane úchyt posuvníka pohodlne veľký (vysoký ~35–45 px) namiesto toho, aby sa scvrkol na mikroskopické 1–2 px, a pritom lineárne pokrýva celý zoznam od riadka č. 1 po úplne posledný.
  - **Stály, širší (~19 px) a kontrastný vzhľad:** oceľovomodrý úchyt (`#5a84ab` s 3 ryhami, pri prejdení myšou a ťahaní zosvetlie na `#7cc7f4` / `#66c0f4`) na tmavej dráhe `#12161d` — nikdy nesplynie s panelom a sám sa neskryje.
  - **Všade bezpečné pred odrezaním:** zvislé posuvníky sa ukladajú ako prvé (`side="right"`) vo `VirtualTable`, v nastaveniach, v okne preskočených aj v oknách fronty a samoskrývací posuvník `ScrolledText` na karte Protokol nahradil ten istý stály `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Pridané
- **Nepridateľné alebo regionálne uzamknuté balíky sa po 3 potvrdených odmietnutiach preskočia samy (`src/steam_idle/freepackages.py`):**
  - Ak jediný bezplatný balík zlyhá na chybe Steamu (napr. `HTTP 500` pre regionálne obmedzenie, vekovú hranicu alebo pokazenú licenciu) **3-krát** (nastaviteľné cez `Auto-skip after failures`, `0 = off` v **Nastavenia → Bezplatné balíky**), preskočí sa automaticky a uloží do `claimed_free.json`, takže už neblokuje začiatok fronty.
  - **Na 100 % bezpečné pri čakaní:** odmietnutia sa počítajú **len** vtedy, keď neskoršie pridanie v tom istom behu uspeje (`CLAIM_OK`) a dokáže, že Steam nie je v čakaní pri 50/h — platné balíky, ktoré sa odmietli spolu počas skutočného čakania, sa nikdy nepreskočia neprávom. Opakované pokusy sa bezpečne striedajú s fungujúcimi balíkmi a pokusy počas čakania obchádzajú tie, ktoré už zlyhali, takže žiadny pokazený balík nezdrží skoré rozpoznanie konca čakania.
- **Klikateľné okno podrobností „Preskočené ↗“ pod „Pridané“ (`src/steam_idle/app.py`):**
  - Kliknutie na **`X skipped ↗`** hneď pod kartou **Pridané** v **🎁 Bezplatné balíky** otvorí prehľad s hľadaním a filtrom kategórií, ktorý uvádza **každý** preskočený balík s jeho AppID/SubID, kategóriou (**✖ Odmietnuté (3×)**, **🔒 Treba základnú hru**, **– Žiadne bezplatné SubID**, **● Už vlastnené**), presným dôvodom a časom.
  - **Dvojité kliknutie / `Enter`** otvorí stránku balíka v obchode Steam a na jedno kliknutie sú tu tlačidlá **↻ Skúsiť vybrané znova** a **↻ Skúsiť všetky odmietnuté znova**.

## [0.3.0] – 2026-12-14

### Pridané
- **Nastaviteľný priebežný ladiaci protokol (`src/steam_idle/debug_log.py`):**
  - **Tri úrovne protokolu** na výber v **Nastavenia → Extra** aj priamo na paneli karty **📜 Protokol** (platia hneď a uložia sa do `config.json`):
    - **Vypnuté (`off`):** na disk sa nezapisuje vôbec nič (nevznikne ani súbor protokolu).
    - **Len dôležité (`important`, predvolené):** zaznamenáva začiatok a koniec relácie, zmeny nastavení a úložiska, načítania knižnice, spustenia, zastavenia, pohotovosť a zhrnutia, varovania, chyby a nezachytené výnimky.
    - **Všetko (`all`):** úplný záznam každej časti programu (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` HTTP obchodu/opakovania/429/SubID/pridania/pokusy počas čakania, `cleanup`, zachytávanie výnimiek `crash`/`tk`).
  - **Jeden súvislý súbor s prázdnymi riadkami medzi reláciami:** všetko sa priebežne pripisuje do `steam_idle.log` (po reštarte sa nikdy neprepíše); každé nové spustenie vloží **3 prázdne riadky** a jasnú hlavičku relácie (verzia, PID, systém, Python, úroveň, priečinok s údajmi).
  - **Automatické zakrytie tajomstiev:** kľúče Steam Web API, `sessionid`, `steamLoginSecure` aj surové tokeny Steamu sa pred zápisom na disk či zobrazením vždy začiernia (`<REDACTED>`).
  - **Vylepšený panel karty 📜 Protokol:** prepínač úrovne naživo, voliteľné políčko **Ukazovať tu podrobnosti ladenia** (na sledovanie záznamov `[DEBUG/...]` v okne), živá cesta a veľkosť súboru a na jedno kliknutie tlačidlá **📄 Otvoriť súbor protokolu**, **📂 Otvoriť priečinok**, **🧹 Vyprázdniť okno** a **🗑 Vyprázdniť súbor**.

## [0.2.9] – 2026-12-14

### Opravené
- **Zachytenie prihlasovacích cookies v miniprehliadači s Microsoft Edge vo Windows 11 (`src/steam_idle/steam_login.py`):**
  - Vo Windows 11 spustil Edge cez svoju vrstvu kompatibility ďalší proces (`--edge-skip-compat-layer-relaunch`) a pôvodný po ~0,3 s skončil, takže `capture_steam_login()` hlásila zrušenie, hoci prihlasovacie okno zostalo otvorené, a cookies po prihlásení nikdy nezachytila.
  - Teraz sa odovzdávajú `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` a `--no-service-autorun`, či miniprehliadač žije, sa sleduje cez CDP (`/json/list` a WebSocket) namiesto PID spúšťača, oddelená inštancia sa šetrne zatvorí cez CDP `Browser.close` (nezostanú žiadne opustené procesy a cookies sa čisto uložia), pred štartom sa odstráni zabudnutý zámok `steam_login_profile` a pred automatickým zatvorením sa otvorí bežná úvodná stránka obchodu Steam namiesto `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Pridané
- **Vstavané prihlásenie do Steamu v miniprehliadači a automatické obnovenie relácie po 24 h (`src/steam_idle/steam_login.py`):**
  - **Tlačidlo `🌐 Steam Login` na jedno kliknutie** priamo v **🎁 Bezplatné balíky** aj v **Nastavenia → Bezplatné balíky** – koniec ručného lovenia `sessionid` a `steamLoginSecure` vo vývojárskych nástrojoch prehliadača (F12)!
  - Otvorí čisté okienko miniprehliadača bez zbytočností (vo Windows predinštalovaný Microsoft Edge alebo Chrome/Brave) priamo na oficiálnej stránke Valve `store.steampowered.com/login/`, s oddeleným profilom (`Documents\Steam Idle Automation\steam_login_profile`). Funguje s heslom, Steam Guardom aj QR kódom mobilnej aplikácie Steam; obe cookies sám zachytí a overí cez CDP len na tomto počítači a miniprehliadač sa sám zatvorí.
  - **Automatické nočné obnovenie 24-hodinových cookies:** ak v miniprehliadači raz zaškrtnete *„Zapamätať si ma“* od Steamu, bezplatné balíky samy na pozadí potichu obnovia vypršané 24-hodinové tokeny `steamLoginSecure` (`--headless=new`) a bežia 24/7 bez prerušenia. V nastaveniach je aj tlačidlo **✖ Zmazať prihlasovací profil**, ktorým sa kedykoľvek čisto odhlásite.

## [0.2.7] – 2026-12-14

### Pridané
- **Zvýraznenie celého riadka a obchod Steam dvojitým kliknutím vo všetkých prehľadoch (`VirtualTable`):**
  - Kliknutie na riadok v **🎁 Bezplatné balíky**, **⏱ Herný čas** alebo **🏆 Achievementy** zvýrazní celý riadok zľava doprava (`#2e5c8a`) a výber zostane prilepený na tej istej hre aj pri posúvaní či zoraďovaní naživo.
  - Dvojité kliknutie na riadok (alebo `Enter`) otvorí stránku hry či balíka v obchode Steam priamo vo vašom prehliadači (`store.steampowered.com/app/<appid>/` alebo `/sub/<subid>/`).

### Opravené
- **Pád pomocného procesu `UnicodeEncodeError: 'charmap'` v zabalenom `.exe` (`entry.py` a `worker.py`):** na `stdout`/`stderr` sa vynucuje UTF-8 s `errors="replace"`, `say()` má náhradnú cestu cez UTF-8 a štart `--worker` je zabezpečený, takže názvy achievementov v inom písme alebo s emoji už nikdy nevyvolajú okno s výnimkou PyInstalleru.
- **Úplné 100 % pokrytie katalógu bezplatných balíkov (`29,082 / 29,082` namiesto `20,704 / 29,082`):** stránkovanie celého katalógu pri relevantnosti a pri najviac achievementoch používa pevné poradie `Released_DESC` od Valve (tým mizne ~15–35 % duplikátov medzi stránkami z posúvajúceho sa poradia relevantnosti Steamu) a neúplné staré záznamy vo vyrovnávacej pamäti sa samy doplnia, pričom všetky počty achievementov zostanú.
- **Nočné vypršanie relácie Steamu bez blokovania a automatické obnovenie `sessionid`:** skôr než `claim_free_license` skončí na `CLAIM_AUTH_ERROR`, raz znova zavolá `verify_session()`, aby obnovila vymenené cookies `sessionid` alebo vylúčila krátky výpadok; ak cookies v noci naozaj vypršia (limit Steamu ~24 h), bezplatné balíky ukážu varovanie priamo v stave namiesto okna, ktoré by zmrazilo rozhranie, a herný čas aj achievementy bežia ďalej.

## [0.2.6] – 2026-12-14

### Opravené
- **Prehľadávanie bezplatných balíkov už neskončí po pár tisíckach položiek (`src/steam_idle/freepackages.py`):**
  - **Trpezlivé pokračovanie po `HTTP 429` so živým odpočtom:** hľadanie v obchode Valve rýchle otázky po ~20–30 stránkach na 1–3 minúty pribrzdí (predtým to prekročilo hranicu čakania 30 s a prehľadávanie sa prerušilo). Teraz sa medzivýsledok hneď uloží, tempo stránok sa prispôsobuje (základ `0.4 s`, po 429 mierne spomalí), limit Valve sa samo prečká (`15 s → 30 s → 60 s …`) so živým odpočtom a pokračuje sa plynulo až do 100 % (alebo do ručnej pauzy).
  - **Zotavenie pri výpadkoch siete, `IncompleteRead` a prázdnych stránkach uprostred katalógu:** zachytáva sa teraz `http.client.HTTPException` (napr. `IncompleteRead`), odpovede `5xx`, vypršaný čas aj orezaný JSON sa samy opakujú, prázdne stránky uprostred katalógu sa skúsia znova namiesto toho, aby sa prehľadávanie mylne označilo za hotové, a pracovné vlákno zachytí každú neočakávanú výnimku, takže nikdy neskončí potichu.

## [0.2.5] – 2026-12-14

### Pridané
- **Automatická obnova pri štarte aj počas behu + pohotovosť pre nové hry:**
  - **Čerstvá knižnica pri štarte:** kliknutie na **▶ Spustiť** v **⏱ Herný čas** alebo **🏆 Achievementy** teraz vždy najprv načíta vašu najnovšiu knižnicu Steamu (pri achievementoch aj s aktuálnym postupom), takže novo pridané hry sú hneď v hre.
  - **Pravidelná obnova naživo (`auto_refresh_minutes`, predvolene `3 min`, `0 = off`):** kým herný čas alebo achievementy bežia či sú v pohotovosti, knižnica sa sama obnovuje na pozadí (s bezpečným spájaním rozdielov, takže sa postup nikdy nepočíta dvakrát ani neskáče späť) a novo nájdené hry hneď zaradí do bežiacich front.
  - **Okamžité zobudenie bezplatnými balíkmi:** keď **🎁 Bezplatné balíky** pridajú nové hry, zlúčená obnova na pozadí sama zobudí **🏆 Achievementy** aj **⏱ Herný čas**, takže nové hry sa plynulo odomknú a idlujú.
  - **Pohotovosť / pauza (`watch_for_new_games`, predvolene zapnuté):** keď herný čas alebo achievementy dokončia všetky otvorené hry (alebo začnú s 0 otvorenými), zostanú v **⏸ Pohotovosť** (jantárový štítok v hlavičke a živý odpočet do ďalšej kontroly) a čakajú na nové hry, kým ručne nekliknete na **■ Zastaviť**. **Načítať znova** teraz funguje naživo aj počas behov a pohotovosti.

## [0.2.4] – 2026-12-14

### Pridané
- **Virtuálne tabuľky celého katalógu (`src/steam_idle/virtual_table.py`) – VŠETKY balíky sa posúvajú pri 60 snímkach za sekundu:**
  - **🎁 Bezplatné balíky:** starý strop 450 zobrazených riadkov (hranice `active`/`pending`/`done`) je úplne preč. Každý načítaný a importovaný balík (10 000–66 000+ záznamov) je teraz v posúvateľnom zozname – v poradí aktívne → všetky otvorené/čakajúce → všetky pridané/preskočené → všetky už vlastnené – s novým stĺpcom poradia **`#`** a živým údajom o viditeľnom rozsahu (`Rows 1–18 of 66,122`).
  - **⏱ Herný čas a 🏆 Achievementy:** aj prehľad knižnice beží na `VirtualTable`, takže knižnice s 10 000+ titulmi zostanú plynulé bez sekania.
  - **Rýchle zisťovanie vlastníctva z vyrovnávacej pamäte:** výsledky z miestneho `packageinfo.vdf` Steamu sa pamätajú (30 s, pri načítaní knižnice sa zahodia), takže prúd 66 000+ balíkov naživo nikdy nezdrží vlákno rozhrania.

## [0.2.3] – 2026-12-14

### Pridané
- **Prispôsobivý odhad času vo všetkých 3 režimoch (`src/steam_idle/eta.py` + trvalý `eta_stats.json`):**
  - **⏱ Herný čas:** ukazuje zostávajúci čas a očakávaný dátum a hodinu konca (`Today HH:MM`, `Tomorrow HH:MM`, deň v týždni alebo dátum) vopred aj naživo počas behu a ráta so spoločnými 32 miestami aj nameranou réžiou procesov (alebo `∞` v režime bez konca).
  - **🏆 Achievementy:** používa známe počty otvorených achievementov na hru + nastavený odstup + naučenú réžiu klienta Steam na hru a ukazuje odhadovaný čas, čas konca, počet hier za hodinu a stupeň presnosti (`rough` → `learning` → `precise`).
  - **🎁 Bezplatné balíky:** vlastná karta **Odhad (všetky otvorené)** s hrubým odhadom hneď pri štarte, ochranou proti nárazu v prvých 90 sekundách okna 50/h a empiricko-bayesovským ustálením rytmu cez hodiny aj viacdňové behy, uloženým v `Documents\Steam Idle Automation\eta_stats.json` (po 2 a viac dňoch tak odhad zodpovedá vášmu presnému dlhodobému rytmu aj po reštartoch), a k tomu živý **odhad prehľadávania** počas `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Pridané
- **Spoločných 32 miest Steamu (`SteamSlotPool`) a úplne nezávislé spustenie a zastavenie:**
  - **⏱ Herný čas**, **🏆 Achievementy** a **🎁 Bezplatné balíky** sa teraz dajú spúšťať a zastavovať úplne nezávisle – zastavenie jedného už nezastaví ostatné a herný čas s achievementmi môžu bežať súbežne v rámci pevného limitu Valve 32 procesov, bez zrážok AppID.
  - Živé **varovanie pri 32 miestach** v nastaveniach aj v štítku v hlavičke vždy, keď spoločné obsadenie dosiahne `32 / 32` (napr. `31 Playtime + 1 Achievements`): každej ďalšej skutočnej hre spustenej na Steame sa herný čas nezapočíta.
- **Neobmedzené hodiny na jeden prechod (`hours_per_game = 0`) a režim bez konca:**
  - Nastavenie **Najviac hodín na prechod** na `0` vypne hranicu prechodu, takže platí len **cieľový herný čas** (každá hra beží rovno po cieľ + 6 min).
  - Ak sú **najviac hodín na prechod** aj **cieľový herný čas** na `0`, idluje sa bez konca (`∞`), kým nezastavíte, a nastavenia jasne varujú, že sa hry nebudú samy striedať.
- **Načítanie VŠETKÝCH bezplatných balíkov naživo + trvalá vyrovnávacia pamäť na disku (`Documents\Steam Idle Automation\free_cache.json`):**
  - Prúdom načíta **všetky** zodpovedajúce bezplatné balíky (žiadny strop 250 položiek!) po stránkach so 100 položkami, s achievementmi naživo, so zostupným preradením priamo v tabuľke, keď prídu tituly s viacerými achievementmi, s okamžitým naplnením z vyrovnávacej pamäte po reštarte či zmene filtra a s pauzou a pokračovaním (`⚡ Load ALL` / `🔄 Rescan`).
  - Pridáva sa teraz nepretržite (`free_batch_size = 0` predvolene) priamo z naživo zoradeného katalógu, kým prichádzajú ďalšie stránky, a namiesto `Batch x/50` je celkový ukazovateľ priebehu cez všetky zodpovedajúce balíky.

### Zmenené
- **Zrušené staré políčko „Odomykať achievementy“ v Nastavenia → Extra:** idlovanie herného času a odomykanie achievementov sú teraz na 100 % čisto oddelené vlastnými pohľadmi v prehľade.

## [0.2.1] – 2026-12-13

### Pridané
- **Automatický pokus počas čakania (`free_cooldown_probe_enabled`, predvolene každých 60 s):**
  - Nastavuje sa v **Nastavenia → 🎁 Bezplatné balíky – automatický postup a čakanie**: počas kĺzavého čakania Valve pri 50/hodinu skúša každých N sekúnd (predvolene 60 s) prvý odmietnutý balík. Ak sa miesta uvoľnia skôr (napr. po pridaní balíkov v prehliadači alebo cez SteamDB), pridáva sa hneď ďalej namiesto čakania celých 61 minút.
- **Bezstratový nový štart od začiatku po čakaní (`probe_cooldown_ready` a `rejected_items`):**
  - Každý balík odmietnutý počas čakania alebo tesne pred ním (výslovným limitom alebo sériou odmietnutí HTTP 500) sa uchová a po skončení čakania skúša znova od indexu 0, zostupne podľa achievementov – žiadna hra nezostane pozadu.

### Zmenené
- **🎁 Bezplatné balíky presunuté do prehľadu ako 3. pohľad (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Čistejšia hlavná navigácia (`Overview`, `Settings`, `Log`) a elegantný úsporný prehľad bezplatných balíkov s hľadaním a filtrami, ktorý necháva čo najviac miesta živej tabuľke so 6 stĺpcami.
- **Webová relácia a nastavenia automatického postupu presunuté do nastavení:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, ukladanie cookies, hranice dávky, čakania a odstupu, interval automatických pokusov a kroky postupu sú teraz prehľadne v časti **Nastavenia**, na jedno kliknutie cez **⚙ Relácia a postup**.

## [0.2.0] – 2026-12-13

### Pridané
- **Podrobný živý prehľad na karte 🎁 Bezplatné balíky:**
  - Úplná farebne odlíšená tabuľka so 6 stĺpcami (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`), ktorá sa mení naživo na mieste (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), s ukazovateľom priebehu dávky a výrazným pruhom s odpočtom čakania.
- **🏆 Zoradenie od najväčšieho počtu achievementov (`achievements_desc`, predvolené pri predvoľbách s achievementmi):**
  - Asi za 2 s zistí presné celkové počty achievementov nevlastnených bezplatných balíkov (`IPlayerService/GetTopAchievementsForGames/v1` po 100 s kľúčom API alebo súbežne verejné `GetGlobalAchievementPercentagesForApp/v2` bez kľúča) a zoradí kandidátov prísne zostupne, takže hry s najväčším počtom achievementov prídu na rad prvé.
- **Tlačidlo ✔ Overiť reláciu a automatické overenie pri štarte (`verify_session`):** overí vaše cookies `sessionid` + `steamLoginSecure` na `store.steampowered.com/account/licenses/`, ukáže názov prihláseného účtu a sám obnoví `g_sessionID`.

### Opravené
- **Práca s reláciou cez CookieJar (opravuje slučku presmerovaní 302, pre ktorú sa preskakovali všetky stránky obchodu):** `SteamWebSession` teraz používa skutočný `http.cookiejar.CookieJar`, takže presmerovania Steamu s `Set-Cookie` čisto prejdú a každá stránka hry zadarmo po prihlásení nájde svoje presné `AddFreeLicense(subid)`.
- **Presné rozpoznanie čakania Steamu pri 50/hodinu:** za čakanie považuje HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, anglické a nemecké hlásenia o limite a 3 odmietnutia za sebou (napr. HTTP 500) – a položky s limitom či chybou nikdy natrvalo nepochová v `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Pridané
- **Karta 🎁 Bezplatné balíky a automatický postup (beží nepretržite na pozadí – nikdy sa nezastaví ako karta prehliadača):**
  - **Podrobné hľadanie a filtre bezplatných balíkov v obchode Steam:**
    - Predvoľby na 1 kliknutie: **📦 VŠETKY balíky** (~66 tisíc+), **🎮 Všetko bez diem** (~29 tisíc+), **🏆 Bez diem + achievementy** (~10 tisíc+) a **🎯 Hry + achievementy** (~7,6 tisíca+).
    - Jemné políčka druhov (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), filtre vlastností (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), voliteľné hľadanie slova, zoradenie (`Relevance`, `Newest first`, `Best rated`) a živá tabuľka s náhľadom.
  - **Import zo SteamDB / SubID:** vložte SubID alebo skript z `https://steamdb.info/freepackages/` – čisto z neho vyberie SubID a už vlastnené balíky preskočí priamo podľa `appcache/packageinfo.vdf` (<10 ms).
  - **Pridávanie cez `AddFreeLicense`, ktoré pozná limit:** rešpektuje limit Valve 50 bezplatných balíkov za hodinu, s nastaviteľnou veľkosťou dávky (predvolene 45), čakaním (predvolene 61 min), odstupom medzi otázkami, spracovaním HTTP 429 a uložením v `claimed_free.json`.
  - **Automatický postup od začiatku do konca:** plynulo spája **1. Pridať bezplatné balíky → 2. Načítať knižnicu znova → 3. Odomknúť achievementy → 4. Idlovať herný čas**, voliteľne s **nepretržitou slučkou**, ktorá hodinové čakanie prečká na pozadí a sama vezme ďalšiu dávku.
  - **Webová relácia Steamu s ohľadom na súkromie:** `sessionid` a `steamLoginSecure` zostávajú predvolene len v RAM (nikdy nie sú v protokole a do `config.json` sa nezapíšu, kým výslovne nezapnete *Uložiť cookies*).

## [0.1.8] – 2026-12-13

### Pridané
- **Automatické upratanie zvyškov po Steame (`cleanup_steam_leftovers`, predvolene zapnuté):**
  - Keď pomocný proces dokončí **nenainštalovanú** hru (v žiadnej knižnici Steamu nie je `appmanifest_<appid>.acf`), aplikácia sama uprace prázdny priečinok `steamapps/shadercache/<appid>` (0 súborov) a opustený kľúč registra `HKCU\Software\Valve\Steam\Apps\<appid>`, ktoré vytvoril Steam – skutočne nainštalovaných hier a neprázdnych pamätí sa to nikdy nedotkne.
- **Tlačidlá údržby Steamu na jedno kliknutie v nastaveniach:**
  - **🧹 Upratať zvyšky po Steame teraz** odstráni všetky skôr nahromadené prázdne priečinky shaderov a opustené kľúče registra vo všetkých knižniciach Steamu.
  - **🔄 Reštartovať Steam** šetrne reštartuje klienta Steam (`steam.exe -shutdown` → nové spustenie bez odhlásenia), aby hneď zmizlo klamlivé „nainštalované“ v jeho pamäti.
- Jasný tip v rozhraní (v prehľade, v nastaveniach aj v protokole po behu): nenainštalované hry, ktoré Steam dočasne ukazuje ako „nainštalované“, zaberajú na disku 0 bajtov a po reštarte Steamu sa to hneď napraví.

### Zmenené
- Pomocné procesy už nenastavujú `SteamOverlayGameId`, takže sa vrstva Steamu zbytočne nevešia na proces bez okna na pozadí.

## [0.1.7] – 2026-12-13

### Pridané
- **Voliteľný kľúč API a SteamID64 (funguje hneď bez nastavovania):**
  - Bez zadaného kľúča Steam Web API aplikácia sama zistí aktívny účet Steam z `config/loginusers.vdf` (náhradne z `userdata/`), celú knižnicu načíta priamo z miestnej vyrovnávacej pamäte klienta Steam a počty achievementov uložené v tomto počítači prečíta z `appcache/stats/*.bin` rýchlym čítačom (<1 s pri stovkách hier).
  - S nastaveným kľúčom API beží v **hybridnom režime** (Steam Web API + miestna vyrovnávacia pamäť) s úplnými hernými časmi z cloudu zo všetkých zariadení a na 100 % úplnými počtami achievementov hneď od začiatku.
- Živý údaj **Aktívny režim** a porovnávacie okno **ℹ️ Výhody a nevýhody** v **Nastavenia → Účet Steam (voliteľné)**, k tomu podrobná porovnávacia tabuľka v `README.md`.

### Zmenené
- Prvé spustenie už bez kľúča API nenúti otvoriť nastavenia – knižnica sa hneď načíta z miestneho klienta Steam.

## [0.1.6] – 2026-12-13

### Pridané
- Samostatné nastavenie **Hier naraz (1–32)** pre režim achievementov (`achievements_max_parallel`, predvolene: **1**), úplne nezávislé od počtu hier naraz pri hernom čase.
- Živý náhľad tempa, potvrdenie aj karta **Práve beží** (`0 / 1` v pohľade achievementov, `0 / 30` v pohľade herného času) teraz zohľadňujú vlastnú hranicu achievementov.

## [0.1.5] – 2026-12-13

### Opravené
- Kliknutie na **Spustiť** v prehľade **🏆 Achievementy** teraz spustí priamo režim achievementov (namiesto prepnutia späť na herný čas) a nápis tlačidla sa prispôsobí (**▶ Spustiť (Herný čas)** / **▶ Spustiť (Achievementy)**).
- Pribudol živý náhľad obyčajnými slovami v **Nastavenia → Tempo achievementov**, takže rozdiel medzi `Max. per game (0 = all)` a `Delay (sec.)` je jasný na prvý pohľad.
- Idlovanie herného času so zapnutými achievementmi už nezisťuje štatistiky hier bez otvorených achievementov a achievementy chránené serverom už nenechávajú hry navždy nedokončené.

## [0.1.4] – 2026-12-13

### Pridané
- Úplný **prehľad achievementov** vedľa prehľadu herného času, prepínaný priamo na karte prehľadu (**⏱ Herný čas** | **🏆 Achievementy**):
  - Ukazuje každý titul vašej knižnice – najprv bežiace hry, potom hry s otvorenými achievementmi (najbližšie k 100 % prvé), dokončené hry (100 %), hry bez achievementov, vylúčené a odfiltrované tituly – s `unlocked / total`, ukazovateľom priebehu a stavom pri každej hre.
  - Celkový ukazovateľ postupu achievementov cez všetky započítané hry s achievementmi, s dokončenými hrami aj celkovým počtom `unlocked / total`.
  - Automatické načítanie počtov achievementov celej knižnice na pozadí cez hromadné API Steamu (`IPlayerService/GetTopAchievementsForGames/v1/`), tabuľka aj postup sa menia naživo s každým odomknutím.
- **Ukázať zoznam** sa teraz riadi aktívnym pohľadom (ukáže frontu herného času alebo hry s otvorenými achievementmi a ich zvyšným počtom).

### Zmenené
- **🏆 Len achievementy** samo preskočí hry, ktoré už majú 100 % achievementov (a hry s 0), bez spúšťania zbytočných procesov, uprednostní hry najbližšie k 100 % a prepne prehľad na **🏆 Achievementy**.

## [0.1.3] – 2026-12-13

### Pridané
- Nastavenia tempa achievementov (pre **Len achievementy** aj idlovanie herného času):
  - **Najviac na hru** (`--achievements-max`, `0 = all`): obmedzí, koľko achievementov sa v jednom behu na hru odomkne. Hry so zvyšnými zamknutými achievementmi sa v `achievements_done.json` neoznačia za hotové, takže ďalší beh čisto pokračuje.
  - **Odstup (s)** (`--achievements-delay`, `0 = instant`): medzi jednotlivými achievementmi počká nastavený počet sekúnd a po každom odomknutí zavolá `StoreStats()`, takže Steam zaznamená rôzne časy a zastavenie pritom reaguje hneď.
- Spoločný **Priečinok s údajmi** na výber v nastaveniach (predvolene: `Documents\Steam Idle Automation` – spoločný pre inštalátor, prenosný `.exe` aj štart zo zdrojového kódu), prepínateľný medzi **Dokumenty (spoločné)**, **Vedľa programu (prenosné)**, **AppData** a **Vlastný priečinok…** s tlačidlami **Vybrať…** a **Otvoriť**. Existujúce súbory `config.json` / `done.json` / `achievements_done.json` sa pri prvom štarte samy importujú, pôvodné sa nemažú.

### Zmenené
- Karta nastavení sa teraz dá posúvať, takže Uložiť a Obnoviť zostanú dosiahnuteľné aj na menších obrazovkách či pri veľkej mierke DPI vo Windows.

## [0.1.2] – 2026-12-13

### Opravené
- Achievementy teraz fungujú aj s kópiami `steam_api64.dll` zo SDK 1.35–1.49, ktoré neexportujú `SteamAPI_SteamUserStats_v011` ani `SteamUserStats()`: `ISteamUserStats` sa získa cez `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` s presnou verziou ABI zistenou z exportov DLL (predíde sa tak nezhode tabuliek funkcií).
- `load_stats()` teraz čaká, kým zo Steamu naozaj príde stav achievementov používateľa (nielen počet zo schémy), v prípade potreby po spracovaní spätných volaní raz zopakuje `StoreStats()` a pri automatickom hľadaní preskočí prastaré DLL spred 1.24 bez jednoduchých exportov pre achievementy.

## [0.1.1] – 2026-12-13

### Opravené
- Postup vydania pre Windows teraz spúšťa krátke skúšky programu cez `python packaging/build.py --smoke-test` (`subprocess.run`) namiesto PowerShellu, takže sa prenosný `.exe` aj inštalačný `.exe` spoľahlivo nahrajú do GitHub Releases.

## [0.1.0] – 2026-12-13

### Pridané
- Čítanie knižnice miestneho klienta Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` a `userdata/<id>/config/localconfig.vdf`): nájde bezplatné licencie, málo hrané či nehrané hry a vlastnené aplikácie a nástroje, ktoré Steam Web API vynecháva, aj s ich skutočným miestnym herným časom a značkami achievementov.
- Hotové programy pre Windows – inštalácia Pythonu netreba:
  - **Prenosný** (`SteamIdleAutomation-v0.1.0-portable.exe`): jediný samostatný `.exe`, ktorý si nastavenia, postup aj protokoly ukladá hneď vedľa seba.
  - **Inštalátor** (`SteamIdleAutomation-v0.1.0-setup.exe`): inštalátor Inno Setup s položkou v ponuke Štart, voliteľným odkazom na ploche, odinštalátorom a čistým uložením údajov v `%APPDATA%\Steam Idle Automation`.
- Automatické hľadanie `steam_api64.dll` vo vašich nainštalovaných hrách zo Steamu (prednosť má moderná 64-bitová DLL s podporou achievementov; ručne položená DLL vedľa programu má stále prednosť).
- Ikona aplikácie (`assets/icon.ico`), skript na miestne zostavenie (`packaging/build.py`) a automatické zostavenie vydaní pre Windows v GitHub Actions.

### Zmenené
- Zabalené programy spúšťajú procesy na pozadí cez `--worker` namiesto `python -m steam_idle.worker`.
- Zhrnutie knižnice v protokole teraz počíta všetky miestne nájdené aplikácie a nástroje, nielen nainštalované.

## [0.0.9] – 2026-12-13

### Pridané
- Viac zdrojov: bezplatné licencie (`include_free_sub`), tituly, ktoré Valve ešte nepreverilo, každá aplikácia, nástroj či softvér nainštalovaný v ktoromkoľvek priečinku knižnice Steamu a vaše vlastné AppID.
- Filtre v prehľade: hry, bezplatné, aplikácie a nástroje, vlastné AppID a hľadanie podľa názvu. Idlujú sa len tituly, ktoré filtrami prejdú.
- Tlačidlo 🔄 Načítať znova; knižnica sa pri otvorení okna načíta sama.

### Zmenené
- Prehľad vždy ukazuje celú knižnicu: druh, hodiny (odohrané / cieľ), postup v percentách a stav (beží, čaká, otvorené, hotovo, vylúčené, odfiltrované) pri každom titule. Bežiace tituly sú prvé.
- Celkový ukazovateľ priebehu teraz pokrýva celú knižnicu (vylúčené a odfiltrované tituly sa nepočítajú).

### Opravené
- Chybová správa pri načítaní knižnice mohla zhodiť okno namiesto toho, aby sa ukázala.

## [0.0.8] – 2026-12-13

### Pridané
- Tlačidlo „🏆 Len achievementy“: odomkne všetky achievementy každej hry, ktorá nejaké má, bez idlovania herného času. Každá hra je otvorená len pár sekúnd, najviac nastavený počet naraz. Zoznam výnimiek platí ďalej; hry bez achievementov sa preskočia.
- Samostatný súbor postupu `achievements_done.json`; zoznam dokončených ukazuje odomknuté achievementy na hru a protokol súčet za beh.
- Voľba pomocného procesu `--achievements-only`.

## [0.0.7] – 2026-12-13

### Zmenené
- „Preskočiť hry nad“ je teraz **cieľový herný čas**: každá hra beží len tesne za cieľ (rezerva +6 minút), napr. odohrané 12,5 h a cieľ 13 h → beží 0,6 h. „Hodiny na hru“ sú teraz horná hranica jedného behu.
- Fronta začína hrami najbližšie k cieľu. Zoznam ukazuje, ako dlho každá hra pobeží, a odhad zostávajúceho času používa vlastný čas každej hry.
- Hra prerušená hornou hranicou sa neoznačí za hotovú, takže v nej ďalší beh pokračuje.

## [0.0.6] – 2026-12-13

### Pridané
- Živý prehľad: tabuľka bežiacich hier so stavom, časom behu, zostávajúcim časom a ukazovateľom priebehu; karty pre bežiace, čakajúce, hotové a celkový zostávajúci čas; celkový ukazovateľ; zoznamy „Ďalšie na rade“ a „Dokončené v tomto behu“.
- Moderný tmavý vzhľad s kartami (Prehľad, Nastavenia, Protokol).

### Zmenené
- Nastavenia sú zoskupené a vysvetlené; pole so skúšobným AppID je jasne označené, že je len pre tlačidlo Test, a prehľad hovorí, že Spustiť samo načíta celú knižnicu.

## [0.0.5] – 2026-12-13

### Pridané
- Grafické rozhranie (`start.bat`): polia pre kľúč API (skrytý), SteamID64, hodiny na hru, počet hier naraz, hranicu herného času, zoznam výnimiek, achievementy a jazyk; tlačidlá Test, Ukázať zoznam, Spustiť, Zastaviť a Vynulovať zoznam dokončených; živý protokol a stavový riadok.
- Načítanie knižnice cez `IPlayerService/GetOwnedGames` vrátane hraných hier zadarmo, s jasnými správami pri nesprávnom kľúči alebo súkromnom profile.
- Fronta s až 32 hrami súbežne, ktorá preskočí dokončené, vylúčené a dlho hrané hry; postup uložený v `done.json`, nastavenia v `config.json`.
- Odhadovaný celkový čas v zozname.
- Čisté ukončenie všetkých hier pri zastavení aj pri zatvorení okna.
- Súbory protokolu `steam_idle.log` (rozhranie) a `test_worker.log` (skúšobný skript).

## [0.0.4] – 2026-12-13

### Pridané
- Pomocný proces na pozadí `steam_idle.worker`: cez `steam_api64.dll` (ctypes) sa u Steamu prihlási pod AppID hry, beží nastavený čas a čisto skončí.
- Podpora rôznych verzií SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 a starší prístup; voliteľné `RequestCurrentStats`).
- Voliteľné odomknutie všetkých achievementov (`--achievements`, predvolene vypnuté).
- Zastavenie cez súbor, stráženie nadradeného procesu alebo Ctrl+C.
- `test_worker.bat`: skúška dvojitým kliknutím s AppID 480 (Spacewar) na 2 minúty.
- Automatické testy s falošnými knižnicami Steamu a postup na testovanie.

## [0.0.3] – 2026-12-13

### Opravené
- Postup vydania teraz získava kód obyčajným gitom, lebo `actions/checkout` nepodporuje repozitáre so SHA-256.

## [0.0.2] – 2026-12-13

### Pridané
- Kostra projektu: README, licencia MIT, `.gitignore`, zoznam zmien.
- Automatický postup vydania a balíka (GitHub Actions).
- Návod na inštaláciu a plán vývoja.
- Preklady README a zoznamu zmien do 16 jazykov (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Pridané
- Prvý commit: repozitár so svojím README.
